"""Opt-in MAKEGRAPH.LCOM construction and native redraw oracle.

Set MEDLEY_MAKEGRAPH_LIVE=1 and discover this test with the private Xvfb
harness tools on PATH. Guest input uses scripts/medley-computer-use.py only.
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
PROFILE_HASHES = {
    'archive_sha256': 'c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1',
    'source_sysout_sha256': '895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b',
    'greet_sha256': '73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034',
    'maiko_sha256': 'f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc',
}


@unittest.skipUnless(os.environ.get('MEDLEY_MAKEGRAPH_LIVE') == '1',
                     'set MEDLEY_MAKEGRAPH_LIVE=1 for the private Xvfb oracle')
class MakeGraphOracle(unittest.TestCase):
    def harness(self, command, *args):
        result = subprocess.run([sys.executable, str(HARNESS), command, self.session,
                                 *map(str, args)], cwd=ROOT, text=True, capture_output=True,
                                timeout=60, check=False)
        self.assertEqual(result.returncode, 0, f'{self.session}: {result.stderr or result.stdout}')
        return json.loads(result.stdout)

    def setUp(self):
        self.session = 'idx-makegraph-' + uuid.uuid4().hex[:12]
        self.addCleanup(self.harness, 'stop')
        run = self.harness('start', '--sysout', 'full')
        self.assertEqual({k: run['launch_plan'][k] for k in PROFILE_HASHES}, PROFILE_HASHES)
        self.assertEqual(run['sysout_evidence'], 'verified-launch-plan')
        self.guest = ROOT / 'build/medley-computer-use' / self.session / run['generation'] / 'guest'
        self.input('mouse', 156, 300)

    def input(self, command, *args):
        self.assertEqual(self.harness(command, *args)['result'], 'dispatched')

    def forms(self, *pieces):
        for piece in pieces:
            self.input('type', piece)
            time.sleep(.2)

    def held_click(self, x, y):
        self.input('mouse', x, y, '--button', 1, '--phase', 'down')
        try:
            time.sleep(.35)
        finally:
            self.input('mouse', x, y, '--button', 1, '--phase', 'up')
        time.sleep(.4)

    def capture(self, label):
        shot = self.harness('screenshot', label)
        self.assertEqual(shot['session'], self.session)
        self.assertEqual((shot['width'], shot['height']), (1222, 822))

    def check(self, stem, expected, *body):
        self.forms(f'(with-open-file (s "{{UNIX}}/state/{stem}.out" :direction :output :if-exists :error)',
                   '(let ((*print-pretty* nil)) (format s "~s~%"', *body, ')))')
        path = self.guest / f'{stem}.out'
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            if path.is_file():
                data = path.read_text(encoding='ascii')
                if data.endswith('\n'):
                    if data.strip() != expected:
                        self.capture(stem + '-failed')
                    self.assertEqual(data.strip(), expected, self.session)
                    return
            time.sleep(.05)
        self.capture(stem + '-failed')
        self.fail(f'{stem}.out missing or incomplete in {self.session}')

    def test_data_walk_and_same_window_update(self):
        self.check('cold', 'NIL', "(fboundp 'il::make.graph)")
        self.forms('(il:load "{MEDLEY}/lispusers/MAKEGRAPH.LCOM")')
        self.forms("(defparameter *mg-context* (list (list 'mg-root 'mg-west 'mg-east)",
                   " (list 'mg-west 'mg-join) (list 'mg-east 'mg-join) (list 'mg-join 'mg-tip)))",
                   "(defparameter *mg-roots* '((mg-root . mg-walk)))",
                   "(defparameter *mg-spec* '(mg-walk (il::label il::datum",
                   " il::sons ((cdr (assoc il::datum il::context)) (quote mg-walk)))))",
                   '(defvar *mg-win* nil)',
                   '(defun mg-graph () (il:windowprop *mg-win* \'il::graph))',
                   '(defun mg-row (n) (list (il::make.graph.datum n)',
                   ' (not (null (il:fetch (il::graphnode il::nodeborder) il:of n)))',
                   ' (sort (mapcar #\'car (il:fetch (il::graphnode il::tonodes) il:of n)) #\'string<)))',
                   '(defun mg-nodes (graph) (il:fetch (il::graph il::graphnodes) il:of graph))',
                   '(defun mg-shape (graph) (sort (mapcar #\'mg-row (mg-nodes graph)) #\'string< :key #\'prin1-to-string))',
                   '(defun mg-id (node) (il:fetch (il::graphnode il::nodeid) il:of node))',
                   '(defun mg-target (source) (let* ((nodes (mg-nodes (mg-graph)))',
                   ' (node (find source nodes :key #\'il::make.graph.datum))',
                   ' (id (first (il:fetch (il::graphnode il::tonodes) il:of node))))',
                   ' (find id nodes :key #\'mg-id :test #\'eq)))')
        self.check('depth-one', '((MG-EAST NIL NIL) (MG-ROOT NIL (MG-EAST MG-WEST)) (MG-WEST NIL NIL))',
                   '(mg-shape (il::make.graph.construct *mg-spec* *mg-roots* *mg-context* 1))')
        self.forms('(setq *mg-win* (il::make.graph nil "Synthetic MakeGraph"',
                   ' *mg-spec* *mg-roots* *mg-context* nil nil t 4))')
        self.capture('placement')
        self.held_click(680, 480)
        self.input('mouse', 156, 300)
        old_shape = ('((MG-EAST NIL (MG-JOIN)) (MG-JOIN NIL (MG-TIP)) (MG-JOIN T NIL) '
                     '(MG-ROOT NIL (MG-EAST MG-WEST)) (MG-TIP NIL NIL) (MG-WEST NIL (MG-JOIN)))')
        self.check('original', f'(T T {old_shape} T (MG-JOIN NIL (MG-TIP)) (MG-JOIN T NIL))',
                   '(list (not (null (il:windowp *mg-win*)))',
                   ' (equal (il:windowprop *mg-win* \'il::title) "Synthetic MakeGraph") (mg-shape (mg-graph))',
                   ' (let ((west (mg-target \'mg-west)) (east (mg-target \'mg-east)))',
                   '   (and (equal (mg-id west) (mg-id east)) (not (eq (mg-id west) (mg-id east)))))',
                   ' (mg-row (mg-target \'mg-west)) (mg-row (mg-target \'mg-east)))')
        self.capture('original')

        self.forms('(defparameter *mg-old-graph* (mg-graph))',
                   "(setf (cdr (assoc 'mg-west *mg-context*)) (list 'mg-fresh))")
        self.check('still-original', f'(T {old_shape})',
                   '(list (eq *mg-old-graph* (mg-graph)) (mg-shape (mg-graph)))')
        self.forms('(defparameter *mg-updated* (il::make.graph.update.window *mg-win*))')
        self.check('updated', '(T T ((MG-EAST NIL (MG-JOIN)) (MG-FRESH NIL NIL) (MG-JOIN NIL (MG-TIP)) '
                   '(MG-ROOT NIL (MG-EAST MG-WEST)) (MG-TIP NIL NIL) (MG-WEST NIL (MG-FRESH))))',
                   '(list (eq *mg-win* *mg-updated*) (not (eq *mg-old-graph* (mg-graph))) (mg-shape (mg-graph)))')
        self.capture('updated')
        self.forms('(il:logout)')
        end = self.harness('wait')
        self.assertEqual(end['termination_reason'], 'launcher_exited')
        self.assertIs(end['forced_stop'], False)
        self.assertIs(end['state_may_be_incomplete'], False)
        self.assertEqual(end['termination']['launcher']['returncode'], 0)
        self.assertEqual(end['base_sysout_after']['sha256'], PROFILE_HASHES['source_sysout_sha256'])
