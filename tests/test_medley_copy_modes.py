"""Opt-in native FileBrowser typed Copy and multi-selection on disposable DSK files.

RUN_MEDLEY_COPY_MODES=1 python3 -m unittest discover -v -s tests -p test_medley_copy_modes.py
Requires the pinned offline Full release and private Xvfb harness tools on PATH.
"""
import hashlib
import os
from pathlib import Path
import subprocess
import time
import unittest
import uuid

from test_medley_filebrowser_operations import FULL, GREET, MAIKO, ROOT, invoke
from test_medley_hardcopy import read_bounded

ASCII = b'LF\nCR\rPAIR\r\nEND\n'
BINARY = b'\x00\xff\x80\r\n\r\n\x7f\x00\x01'
LATE = b'late\x00\xff\r\n'
PRIOR = b'prior destination\n'
TTY = {
    'text': '9e491410486875cca8a7af9cb92d18f3b3beef4e851523550e63ed65a0f91111',
    'binary': '3a172c6c0b1b740a017e42b043b36d1d7abc3d2a96c8f85a1aed951b80e7de54',
    'plain': 'b06ecf6f7a12d5ba84d8b7577c69c4d9db221edabd77fc90e40e0833431d3491',
}
# Matching glyphs, not a fixed absolute y: the roll-out origin varies after a
# previous pick. In particular the same y can land on a different leaf later.
LEAF = {
    'text': ('3ef1f3a6aead090ca0598ef81a02d371b7ed9f02fa317baabc2c271721f05101',
             'd3a6eaf32a57704354fb70977c39286c2c20655d1c0e720ed3395b729adb436b'),
    'binary': ('6e338a69f51c00ae3e0a6123e785b4ea2b2a6609d39fddedc18c2293cd476767',
               'ae624412e4c292b8fd5c19efdd54c0be6f430374bc7ffe7d979efd8b9a8f5c9b'),
}
ROW_NAMES = '104x58+443+305'
ALL_SELECTED = '4b795262e941aa88feebcca9b1ab028c36037154d51af99eb2f864420211816a'
SINGLES_DEFAULT = ('262x9+443+215', 'b3ef71ad2d27b2fee1e0fb772585e656f14ace37227330e71f062e7f1a98d169')
# Fixed RGB8 regions exclude mutable startup/date text and caret pixels.
BITMAPS = {
    'initial': (ROW_NAMES, '6f7dbe469fd2894f52f0cc74cc8dbcc0d451559c4f30f1a2e358f8aa792a955e'),
    'selected-four': (ROW_NAMES, ALL_SELECTED),
    'multi-cancel-prompt': SINGLES_DEFAULT,
    'multi-after-cancel-prompt': SINGLES_DEFAULT,
    'multi-cancelled': ('334x10+443+215', 'c9c9e67ee806d057016274d53e278f79ddb4152ef0bf918dfbbb68bb8bd25638'),
    'multi-results': ('506x37+443+215', '295d5b3acf2dcb1f44372e69e94d1be00f49582706d1a6babaabf19bafa8ae84'),
    'multi-after-failure-prompt': ('241x9+443+215', 'd9902c4062750acfaa152d8e272f95703b842c5af0ecce4cf381fc61ee6decfa'),
    'single-failed': ('505x11+443+239', 'eeea408a87c9655982ec3cf3d7c115120ce487578f7e4a1add281a6d64d5f3c8'),
    'single-after-failure-prompt': ('430x9+443+215',
                                    '8b57c76f9fa0f448bd054c5878a0cb2b3faca49eff4473cf58e00173fb50ecbf'),
}


@unittest.skipUnless(os.environ.get('RUN_MEDLEY_COPY_MODES') == '1', 'private Medley oracle opt-in')
class CopyModesOracle(unittest.TestCase):
    def test_copy_leaves_and_multi_selection(self):
        session = 'bind-fbcopy-' + uuid.uuid4().hex[:12]
        area = ROOT / 'build/medley-computer-use' / session
        area.parent.mkdir(parents=True, exist_ok=True)
        area.mkdir(mode=0o700)
        self.addCleanup(lambda: invoke('stop', session) if (area / 'current').is_file() else None)
        run = invoke('start', session, '--sysout', 'full')
        self.assertEqual(run['sysout_evidence'], 'verified-launch-plan')
        plan = run['launch_plan']
        self.assertEqual((plan['source_sysout_sha256'], plan['greet_sha256'], plan['maiko_sha256']),
                         (FULL, GREET, MAIKO))
        generation = area / run['generation']
        guest = generation / 'guest'
        self.assertEqual(run['window']['geometry'],
                         {'width': 1222, 'height': 822, 'x': 0, 'y': 0, 'screen': 0})
        for name in ('cpm', 'singles', 'out', 'reject'):
            (guest / name).mkdir(mode=0o700)
        inputs = {'alpha.bin.~2~': BINARY, 'alpha.bin.~7~': LATE,
                  'middle.dat': b'missing after select\n', 'zulu.txt': ASCII}
        for name, payload in inputs.items():
            (guest / 'cpm' / name).write_bytes(payload)
        sentinel = guest / 'out/alpha.bin'
        sentinel.write_bytes(PRIOR)
        inode = sentinel.stat().st_ino

        def files(directory, expected):
            self.assertEqual({p.name: read_bounded(p, 64) for p in (guest / directory).iterdir()},
                             expected, f'{session}/{directory}')

        def mouse(x, y, button=None, phase='click'):
            args = ('--button', button, '--phase', phase) if button else ()
            invoke('mouse', session, x, y, *args)

        def press(x, y, button=1):
            mouse(x, y, button, 'down')
            time.sleep(.20)
            mouse(x, y, button, 'up')
            time.sleep(.30)

        def snap(label):
            cap = invoke('screenshot', session, label)
            self.assertEqual((cap['generation'], cap['window']), (run['generation'], run['window']))
            png = generation / 'captures' / Path(cap['png']).name
            self.assertEqual(hashlib.sha256(png.read_bytes()).hexdigest(), cap['png_sha256'])
            if label in BITMAPS:
                crop, expected = BITMAPS[label]
                self.assertEqual(digest(png, crop), expected, f'{session} {label}')
            if label in ('multi-cancelled', 'multi-results'):
                self.assertEqual(digest(png, ROW_NAMES), ALL_SELECTED, f'{session} {label} rows')
            return png

        def rgb(png, crop):
            return subprocess.check_output(
                [run['provenance']['tools']['magick']['path'], str(png), '-crop', crop,
                 '+repage', '-depth', '8', 'RGB:-'], timeout=5)

        def digest(png, crop):
            return hashlib.sha256(rgb(png, crop)).hexdigest()

        def copy(mode, name):
            if mode == 'plain':
                press(989, 301)
            else:
                mouse(989, 301)
                time.sleep(.25)
                mouse(989, 301, 1, 'down')
                time.sleep(.35)
                mouse(1060, 301)
                time.sleep(.30)
                pixels = rgb(snap(f'{name}-rollout'), '140x55+1045+275')
                stride = 140 * 3
                positions = [y for y in range(46)
                             if hashlib.sha256(pixels[y * stride:(y + 10) * stride]).hexdigest()
                             in LEAF[mode]]
                self.assertEqual(len(positions), 1, f'{session} {name}: unique Copy leaf')
                y = positions[0] + 275
                mouse(1100, y + 4)
                time.sleep(.25)
                leaf = snap(f'{name}-leaf')
                self.assertEqual(digest(leaf, f'140x10+1045+{y}'), LEAF[mode][0], name)
                mouse(1100, y + 4, 1, 'up')
                time.sleep(.30)
            prompt = snap(f'{name}-prompt')
            # Do not type a destination if Exec or the other leaf owns input.
            self.assertEqual(digest(prompt, '108x12+453+1'), TTY[mode], f'{session} {name} TTY')
            return prompt

        def submit(value=None):
            invoke('key', session, 'ctrl+u')
            if value:
                invoke('type', session, value)
            invoke('key', session, 'Return')
            time.sleep(.45)

        time.sleep(1)
        press(325, 420)
        invoke('type', session, '(il:filebrowser "{DSK}/state/cpm/*" nil (list 440 220 600 370))')
        time.sleep(.75)
        snap('initial')
        singles = {}
        for origin, y, payload in (('mixed', 355, ASCII), ('bytes', 326, BINARY)):
            press(580, y)
            for mode in ('text', 'binary'):
                label = f'{origin}-{mode}'
                copy(mode, label)
                submit(f'{{DSK}}/state/singles/{label}.dat')
                snap(f'{label}-result')
                singles[f'{label}.dat'] = payload
                files('singles', singles)
                files('cpm', inputs)
        press(580, 355)
        for y in (341, 312, 326):
            press(580, y, 2)
        snap('selected-four')
        copy('plain', 'multi-cancel')
        submit()
        snap('multi-cancelled')
        files('out', {'alpha.bin': PRIOR})
        files('singles', singles)
        files('cpm', inputs)
        (guest / 'cpm/middle.dat').unlink()
        inputs.pop('middle.dat')
        copy('binary', 'multi-after-cancel')
        submit('{DSK}/state/out/')
        snap('multi-results')
        out = {'alpha.bin.~1~': PRIOR, 'alpha.bin.~2~': BINARY, 'alpha.bin.~3~': LATE,
               'alpha.bin': LATE, 'zulu.txt': ASCII}
        files('out', out)
        self.assertEqual((guest / 'out/alpha.bin.~1~').stat().st_ino, inode)
        self.assertTrue(sentinel.samefile(guest / 'out/alpha.bin.~3~'))
        copy('plain', 'multi-after-failure')
        submit()
        press(580, 341)
        copy('plain', 'single-stale')
        submit('{DSK}/state/reject/missing.dat')
        snap('single-failed')
        copy('plain', 'single-after-failure')
        submit()
        press(325, 420)
        invoke('type', session, '(il:logout)')
        final = invoke('wait', session, '--timeout', 20)
        self.assertEqual((final['status'], final['termination_reason']), ('stopped', 'launcher_exited'))
        self.assertFalse(final['forced_stop'])
        self.assertFalse(final['state_may_be_incomplete'])
        self.assertEqual(final['base_sysout_after']['sha256'], FULL)
        self.assertEqual([final['termination'][p]['returncode'] for p in ('launcher', 'xvfb')], [0, 0])
        for name, expected in [('cpm', inputs), ('singles', singles), ('out', out), ('reject', {})]:
            files(name, expected)
