#!/usr/bin/env python3
"""Read live SEdit/TEdit dispatch tables in one private Medley computer-use session."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
SESSIONS = ROOT / "build/medley-computer-use"
PROBE = "museum-editor-bindings.lisp"
OUTPUT = "museum-editor-bindings.tsv"
EVALUATE = f'(with-open-file (s "{{UNIX}}/state/{PROBE}") (eval (read s)))'
EXPECTED_LAUNCH = {
    "source_kind": "full",
    "release": "medley-261130-635f9f8f_260319-9259716e",
    "source_sysout_sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    "maiko_sha256": "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
    "greet_sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "archive_sha256": "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1",
}

# Treat exported command identifiers as printed data only. Never evaluate guest
# output on the host. Do not invoke any enumerated command.
GUEST = r'''(progn
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")

(defun museum-editor-binding-row (stream kind code name value)
  (let ((*package* (find-package "KEYWORD")) (*print-base* 10)
        (*print-radix* nil) (*print-pretty* nil) (*print-level* nil)
        (*print-length* nil))
    (format stream "~A~C~A~C~A~C~S~%" kind #\Tab code #\Tab name #\Tab value)))

(let* ((context (sedit::sedit (list 'museum-scratch "text" (list 17 23))
                            (list :name 'museum-scratch :region
                                  (il:createregion 585 470 510 230))
                            '(:dontwait)))
       (win (il:createw (il:createregion 585 115 510 245) "Museum TEdit Scratch"))
       (text (il:textstream (il:tedit nil win nil '(il:leavetty t))))
       (profile (il:fetch (sedit::edit-context sedit::profile) il:of context))
       (env (il:fetch (sedit::edit-context sedit::environment) il:of context))
       (commands (il:fetch (sedit::edit-env sedit::command-table) il:of env))
       (rt (il:textprop text 'il:readtable))
       (limit 65535))
  (unless (and (il:charcodep limit) (not (il:charcodep (1+ limit))))
    (error "Unexpected editor charcode domain"))
  (with-open-file (out "{UNIX}/state/museum-editor-bindings.tsv"
                       :direction :output :if-exists :error)
    (museum-editor-binding-row out "schema" 1 "charcodes" limit)
    (maphash #'(lambda (key command)
               (museum-editor-binding-row out
                 (if (integerp key) "sedit-direct" "sedit-symbol")
                 (if (integerp key) key "-")
                 (if (integerp key) (il:charcode.encode key) (symbol-name key))
                 command)) commands)
    (museum-editor-binding-row out "sedit-meta" "-" "hash-count"
                              (hash-table-count commands))
    (xcl::with-profile profile
      (loop for code from 0 to limit
            for syntax = (il:getsyntax code)
            for direct = (gethash code commands)
            for syntax-leaf = (gethash syntax commands)
            when (and syntax-leaf (not direct))
            do (museum-editor-binding-row out "sedit-syntax" code
                   (il:charcode.encode code) syntax-leaf)))
    (let ((names (il:tedit.get.all.charactions rt t)))
      (museum-editor-binding-row out "tedit-meta" "-" "named-count" (length names))
      (loop for code from 0 to limit
            for impl = (il:tedit.getfunction code rt)
            when impl
            do (museum-editor-binding-row out "tedit-function" code
                  (il:charcode.encode code) (list (cdr (assoc code names)) impl))))
    (museum-editor-binding-row out "end" 1 "complete" limit))))
'''


def invoke(*args):
    out = subprocess.run([sys.executable, str(HARNESS), *args], cwd=ROOT,
                         check=True, capture_output=True, text=True, timeout=90)
    return json.loads(out.stdout)


def parse_dump(data):
    """Validate row structure; only comparison to a pinned digest proves equality."""
    entries = [tuple(line.split("\t")) for line in data.splitlines()]
    if any(len(item) != 4 or not all(item) for item in entries):
        raise ValueError("expected four nonempty TSV fields per row")
    if not entries or entries[0][:3] != ("schema", "1", "charcodes"):
        raise ValueError("invalid binding dump header")
    limit = int(entries[0][3])
    if limit != 65535 or entries[-1] != ("end", "1", "complete", str(limit)):
        raise ValueError("incomplete binding scan or unexpected character domain")
    body = entries[1:-1]
    kinds = {"sedit-direct", "sedit-symbol", "sedit-syntax", "sedit-meta",
             "tedit-function", "tedit-meta"}
    index = {}
    counts = dict.fromkeys(kinds, 0)
    for kind, code, name, value in body:
        if kind not in kinds:
            raise ValueError(f"unknown kind: {kind}")
        if kind.endswith(("-meta", "-symbol")):
            if code != "-":
                raise ValueError(f"unexpected numeric field in {kind}")
            key = kind, name
        else:
            if (not code.isascii() or not code.isdecimal() or len(code) > 5
                    or str(int(code)) != code or not 0 <= int(code) <= limit):
                raise ValueError(f"invalid charcode: {code}")
            key = kind, int(code)
        if key in index:
            raise ValueError(f"duplicate input: {key}")
        index[key] = value
        counts[kind] += 1
    if not all(counts.values()):
        raise ValueError("missing command families")
    if counts["sedit-meta"] != 1 or counts["tedit-meta"] != 1:
        raise ValueError("unexpected metadata")
    if counts["sedit-direct"] + counts["sedit-symbol"] != int(index["sedit-meta", "hash-count"]):
        raise ValueError("SEdit hash count disagrees with enumeration")
    named = sum(kind == "tedit-function" and value.startswith("((")
                for kind, _, _, value in body)
    if named != int(index["tedit-meta", "named-count"]):
        raise ValueError("TEdit named action count disagrees with raw lookup")
    if any(("sedit-direct", code) in index for kind, code in index if kind == "sedit-syntax"):
        raise ValueError("SEdit syntax rows must exclude shadowed codes")
    canonical = "\n".join("\t".join(item) for item in sorted(body)) + "\n"
    return {"counts": counts, "sha256": sha256(canonical.encode("utf-8")).hexdigest()}


def probe(session):
    """Start, sample, and stop; never use an already-running user's session."""
    started = invoke("start", session)
    try:
        for key, expected in EXPECTED_LAUNCH.items():
            if started["launch_plan"].get(key) != expected:
                raise ValueError(f"unexpected launch identity: {key}")
        run = SESSIONS / session / started["generation"]
        guest = run / "guest"
        with (guest / PROBE).open("x", encoding="ascii") as file:
            file.write(GUEST)
        invoke("type", session, EVALUATE)
        invoke("key", session, "Return")
        deadline = time.monotonic() + 25
        while time.monotonic() < deadline:
            path = guest / OUTPUT
            if path.is_file():
                raw = path.read_bytes()
                # The writer may still have a partial row buffered.
                if raw.endswith((b"end\t1\tcomplete\t65535\n", b"end\t1\tcomplete\t65535\r")):
                    result = describe_dump(raw)
                    break
            time.sleep(0.15)
        else:
            invoke("screenshot", session, "editor-dump-incomplete")
            raise TimeoutError("no complete editor dispatch dump; see private session logs")
        result.update(session=session, generation=started["generation"],
                      guest_probe_sha256=sha256(GUEST.encode("ascii")).hexdigest(),
                      capture=invoke("screenshot", session, "startup-scratch-contexts"))
    finally:
        stopped = invoke("stop", session)
    result["stop"] = {key: stopped[key] for key in
                      ("status", "termination_reason", "forced_stop", "state_may_be_incomplete",
                       "private_sysout", "base_sysout_after", "live_processes")}
    if result["stop"]["base_sysout_after"]["sha256"] != EXPECTED_LAUNCH["source_sysout_sha256"]:
        raise ValueError("base sysout changed during dispatch sampling")
    return result


def describe_dump(raw):
    return {**parse_dump(raw.decode("utf-8")), "raw_tsv_sha256": sha256(raw).hexdigest()}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("session", nargs="?", help="unique disposable session name")
    cli.add_argument("--dump", type=Path, help="analyze an existing TSV without starting Medley")
    args = cli.parse_args()
    if bool(args.session) == bool(args.dump):
        cli.error("specify either a session name or --dump TSV")
    result = describe_dump(args.dump.read_bytes()) if args.dump else probe(args.session)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
