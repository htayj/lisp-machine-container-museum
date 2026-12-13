"""Native MasterScope Browser oracle for the pinned full.sysout.

Set MEDLEY_MASTERSCOPE_UPDATE_LIVE=1 and run ``unittest discover -s tests
-p test_medley_masterscope_update.py`` with the harness tools on PATH.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / 'scripts/medley-computer-use.py'
SESSIONS = ROOT / 'build/medley-computer-use'
PROFILE_HASHES = {
    'archive_sha256': 'c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1',
    'source_sysout_sha256': '895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b',
    'greet_sha256': '73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034',
    'maiko_sha256': 'f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc',
}


@unittest.skipUnless(os.environ.get('MEDLEY_MASTERSCOPE_UPDATE_LIVE') == '1',
                     'set MEDLEY_MASTERSCOPE_UPDATE_LIVE=1 for the private Xvfb oracle')
class MasterScopeUpdateOracle(unittest.TestCase):
    def harness(self, command, *args):
        result = subprocess.run([sys.executable, str(HARNESS), command, self.session,
                                 *map(str, args)], cwd=ROOT, text=True, capture_output=True,
                                timeout=60, check=False)
        self.assertEqual(result.returncode, 0, f'{self.session}: {result.stderr or result.stdout}')
        return json.loads(result.stdout)

    def setUp(self):
        self.session = 'deep-devtools-' + uuid.uuid4().hex[:12]
        self.addCleanup(self.harness, 'stop')
        run = self.harness('start', '--sysout', 'full')
        self.assertEqual({k: run['launch_plan'][k] for k in PROFILE_HASHES}, PROFILE_HASHES)
        self.assertEqual(run['sysout_evidence'], 'verified-launch-plan')
        self.guest = SESSIONS / self.session / run['generation'] / 'guest'
        self.input('mouse', 156, 300)

    def input(self, command, *args):
        self.assertEqual(self.harness(command, *args)['result'], 'dispatched')

    def forms(self, *pieces):
        for piece in pieces:
            self.input('type', piece)
            time.sleep(.2)

    def command(self, text):
        self.forms(text)
        self.input('key', 'Return')
        time.sleep(.4)

    def held_click(self, x, y):
        # A single XTEST click can be shorter than the guest's polling interval.
        self.input('mouse', x, y, '--button', 1, '--phase', 'down')
        try:
            time.sleep(.35)
        finally:
            self.input('mouse', x, y, '--button', 1, '--phase', 'up')
        time.sleep(.4)

    def snapshot(self, label):
        shot = self.harness('screenshot', label)
        self.assertEqual(shot['session'], self.session)
        self.assertEqual((shot['width'], shot['height']), (1222, 822))

    def check(self, stem, value, *form):
        self.forms(f'(with-open-file (s "{{UNIX}}/state/{stem}.out" :direction :output :if-exists :error)',
                   '(let ((*print-pretty* nil)) (format s "~s~%"', *form, ')))')
        path = self.guest / f'{stem}.out'
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            if path.is_file():
                actual = path.read_text(encoding='ascii')
                if actual.endswith('\n'):
                    if actual.strip() != value:
                        self.snapshot(stem + '-failed')
                    self.assertEqual(actual.strip(), value, self.session)
                    return
            time.sleep(.05)
        self.snapshot(stem + '-failed')
        self.fail(f'{stem}.out missing or incomplete in {self.session}')

    def test_native_browser_invalidates_and_redraws_in_place(self):
        self.forms('(il:load "{MEDLEY}/library/BROWSER.LCOM")')
        # Use Interlisp FNS (DEFINEQ), not the distinct CL FUNCTIONS type (DEFUN).
        self.forms('(il:defineq (dd-root (lambda (x) (dd-mid x)))',
                   ' (dd-mid (lambda (x) (dd-old x)))',
                   ' (dd-old (lambda (x) (list x))) (dd-new (lambda (x) (list x))))')
        self.command('. ANALYZE (DD-ROOT DD-MID DD-OLD DD-NEW)')
        self.command('. SHOW PATHS FROM DD-ROOT')
        self.snapshot('placement')
        self.held_click(680, 460)
        self.input('mouse', 156, 300)
        self.forms('(defparameter *dd-win* (third (first il::browserwindows)))',
                   '(defun dd-window-graph () (il:windowprop *dd-win* \'il::graph))',
                   '(defun dd-handler () (il:windowprop *dd-win* \'il::buttoneventfn))',
                   '(defun dd-shape (g) (sort (mapcar #\'(lambda (n)',
                   ' (cons (il:fetch (il::graphnode il::nodelabel) il:of n)',
                   '       (il:fetch (il::graphnode il::tonodes) il:of n)))',
                   ' (il:fetch (il::graph il::graphnodes) il:of g)) #\'string< :key #\'car))')
        self.check('initial', '(T T ((DD-MID DD-OLD) (DD-OLD) (DD-ROOT DD-MID)))',
                   '(list (not (null (il:windowp *dd-win*))) (eq (dd-handler) \'il::applytoselectednode)',
                   ' (dd-shape (dd-window-graph)))')
        self.snapshot('before')

        self.forms('(defparameter *dd-old-graph* (dd-window-graph))',
                   '(il:defineq (dd-mid (lambda (x) (dd-new x))))')
        self.check('invalidated', '(NIL T T T)',
                   '(list (second (first il::browserwindows)) (eq *dd-old-graph* (dd-window-graph))',
                   ' (eq (dd-handler) \'il::redrawbrowsegraph) (not (null (gethash \'dd-mid il::mschangedarray))))')
        self.snapshot('invalidated')

        # Entering/leaving the blank interior is not enough to refresh the graph.
        self.input('mouse', 735, 410)
        time.sleep(.4)
        self.input('mouse', 156, 300)
        self.check('after-hover', '(T T)',
                   '(list (eq *dd-old-graph* (dd-window-graph)) (eq (dd-handler) \'il::redrawbrowsegraph))')

        # Clicking the blank interior triggers redraw without selecting a node.
        self.held_click(735, 410)
        self.input('mouse', 156, 300)
        self.check('redrawn', '(1 T T T T ((DD-MID DD-NEW) (DD-NEW) (DD-ROOT DD-MID)) NIL)',
                   '(list (length il::browserwindows) (eq *dd-win* (third (first il::browserwindows)))',
                   ' (not (eq *dd-old-graph* (dd-window-graph)))',
                   ' (eq (second (first il::browserwindows)) (dd-window-graph))',
                   ' (eq (dd-handler) \'il::applytoselectednode) (dd-shape (dd-window-graph))',
                   ' (gethash \'dd-mid il::mschangedarray))')
        self.snapshot('redrawn')
        self.forms('(il:logout)')
        end = self.harness('wait')
        self.assertEqual(end['termination_reason'], 'launcher_exited')
        self.assertIs(end['forced_stop'], False)
        self.assertIs(end['state_may_be_incomplete'], False)
        self.assertEqual(end['termination']['launcher']['returncode'], 0)
        self.assertEqual(end['base_sysout_after']['sha256'], PROFILE_HASHES['source_sysout_sha256'])
