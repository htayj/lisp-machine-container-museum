"""Byte transport for preserved CADR QFASL streams."""

from typing import Iterable


MASK36 = (1 << 36) - 1


class QfaslError(ValueError):
    """The input cannot be decoded under the reviewed inert-QFASL grammar."""


def _text_byte(byte: int) -> tuple[int, ...]:
    """Undo one byte of the ITS tape extractor's evacuated representation."""

    if 0 <= byte <= 0o11:
        return (byte,)
    if byte == 0o12:
        return (0o15, 0o12)
    if 0o13 <= byte <= 0o14:
        return (byte,)
    if byte == 0o15:
        return (0o12,)
    if 0o16 <= byte <= 0o176:
        return (byte,)
    if byte == 0o177:
        return (0o177, 0o7)
    if 0o200 <= byte <= 0o206:
        return (0o177, byte - 0o200)
    if byte == 0o207:
        return (0o177, 0o177)
    if 0o210 <= byte <= 0o211:
        return (0o177, byte - 0o200)
    if byte == 0o212:
        return (0o177, 0o15)
    if 0o213 <= byte <= 0o214:
        return (0o177, byte - 0o200)
    if byte == 0o215:
        return (0o177, 0o12)
    if 0o216 <= byte <= 0o355:
        return (0o177, byte - 0o200)
    if byte == 0o356:
        return (0o15,)
    if byte == 0o357:
        return (0o177,)
    raise QfaslError(f"invalid evacuated text byte {byte:#o}")


def evacuated_words(raw: bytes) -> list[int]:
    """Reconstruct the historical PDP-10 36-bit words from host bytes."""

    words: list[int] = []
    characters: list[int] = []
    position = 0

    def flush() -> None:
        nonlocal characters
        if len(characters) == 5:
            words.append(
                sum(
                    character << shift
                    for character, shift in zip(characters, (29, 22, 15, 8, 1))
                )
            )
            characters = []

    while position < len(raw):
        byte = raw[position]
        position += 1
        if byte >= 0o360:
            if characters:
                raise QfaslError("quoted binary word occurs inside a text word")
            if position + 4 > len(raw):
                raise QfaslError("truncated quoted binary word")
            byte1, byte2, byte3, byte4 = raw[position : position + 4]
            position += 4
            left = ((byte & 0o17) << 14) | (byte1 << 6) | (byte2 >> 2)
            right = ((byte2 & 0o3) << 16) | (byte3 << 8) | byte4
            words.append((left << 18) | right)
            continue
        for character in _text_byte(byte):
            characters.append(character)
            flush()

    if characters:
        characters.extend([0o3] * (5 - len(characters)))
        flush()
    return words


def qfasl_nibbles(words: Iterable[int]) -> list[int]:
    """Return the two 16-bit QFASL nibbles stored in each PDP-10 word."""

    result = []
    for word in words:
        if not 0 <= word <= MASK36:
            raise QfaslError("PDP-10 word is outside 36-bit range")
        if word & 0xF:
            raise QfaslError("QFASL PDP-10 word has nonzero low padding bits")
        result.extend(((word >> 20) & 0xFFFF, (word >> 4) & 0xFFFF))
    return result
