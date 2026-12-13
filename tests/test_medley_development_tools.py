"""Opt-in pinned Medley development-tool oracle; all guest input uses the Xvfb harness.

Run with MEDLEY_DEVTOOLS_LIVE=1 and the harness tools on PATH. The oracle creates
one fresh session and retains its ignored evidence, even when a probe fails.
"""

import json
import os
from pathlib import Path
import re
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

DEBUG_COMMANDS = ('?=', '@', 'BT', 'BT!', 'BTV', 'BTV!', 'DBT', 'DBT!', 'EDIT',
                  'EVAL', 'OK', 'PR', 'PR!', 'PROCEED', 'RETURN', 'REVERT', 'STOP',
                  'UB', 'VALUE', '^')
DEBUG_MENU = ('EVAL', 'EDIT', 'REVERT', '^', 'PROCEED', 'OK', 'BT', 'BT!', '?=')


@unittest.skipUnless(os.environ.get('MEDLEY_DEVTOOLS_LIVE') == '1',
                     'set MEDLEY_DEVTOOLS_LIVE=1 to run the pinned Xvfb oracle')
class DevelopmentToolsOracle(unittest.TestCase):
    def invoke(self, action, *args):
        result = subprocess.run([sys.executable, str(HARNESS), action, self.session,
                                 *map(str, args)], cwd=ROOT, text=True,
                                capture_output=True, timeout=60, check=False)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout[-1000:])
        return json.loads(result.stdout)

    def setUp(self):
        self.session = 'devtools-test-' + uuid.uuid4().hex[:10]
        self.addCleanup(self.stop)
        run = self.invoke('start', '--sysout', 'full')
        self.assertEqual({k: run['launch_plan'][k] for k in PROFILE_HASHES}, PROFILE_HASHES)
        self.assertEqual(run['sysout_evidence'], 'verified-launch-plan')
        self.guest = SESSIONS / self.session / run['generation'] / 'guest'
        self.invoke('mouse', 156, 300)

    def stop(self):
        self.invoke('stop')

    def type(self, *pieces):
        for text in pieces:
            self.assertEqual(self.invoke('type', text)['result'], 'dispatched')
        time.sleep(.2)

    def key(self, name):
        self.assertEqual(self.invoke('key', name)['result'], 'dispatched')
        time.sleep(.2)

    def line(self, text):
        self.type(text)
        self.key('Return')

    def snapshot(self, label):
        shot = self.invoke('screenshot', label)
        self.assertEqual(shot['session'], self.session)
        self.assertEqual((shot['width'], shot['height']), (1222, 822))

    def export(self, name, *body):
        self.type(f'(with-open-file (s "{{UNIX}}/state/{name}" :direction :output :if-exists :error)',
                  *body, ')')
        return self.read_export(name)

    def read_export(self, name):
        path = self.guest / name
        deadline = time.monotonic() + 3
        while time.monotonic() < deadline:
            if path.exists():
                data = path.read_text(encoding='ascii')
                if data.endswith('\n'):
                    return data
            time.sleep(.05)
        self.snapshot('export-failed')
        self.fail(f'{name} missing or incomplete in session {self.session}')

    def test_bounded_tools(self):
        self.type("(defun dvt-names (h) (let (a) (maphash #'(lambda (n e) (declare (ignore e)) (push n a)) h) (sort a #'string<)))")
        bindings = self.export('bindings.out',
            '(let ((*print-pretty* nil))',
            '(format s "~s~%~s~%~s~%" (dvt-names il::*debugger-command-table*) xcl:*debugger-menu-items*',
            '(and (gethash "." il::*exec-command-table*) (eq il::autobacktraceflg \'il::always))))')
        debug, menu, dot_and_auto = bindings.splitlines()
        self.assertEqual(tuple(re.findall('"([^"]+)"', debug)), DEBUG_COMMANDS)
        self.assertEqual(tuple(re.findall('"([^"]+)"', menu)), DEBUG_MENU)
        self.assertEqual(dot_and_auto, 'T')
        code = self.export('step-code.out',
            '(disassemble (symbol-function (find-symbol "STEP-COMMAND" "LISP")) :radix 10 :output s)')
        step_table = next((span for span in re.findall(r'GCONST\s+(.*?)\s+\d+:', code, re.S)
                           if span.startswith('((IL:')), '')
        self.assertEqual(re.findall(r'\(IL:(\\ |[NFD^]) "', step_table), ['\\ ', 'N', 'F', 'D', '^'])

        self.type('(defparameter *dvt-count* 0)',
                  '(defun dvt-leaf (n) (list n))',
                  '(defun dvt-root (n) (dvt-leaf n))')
        self.line('. ANALYZE (DVT-ROOT DVT-LEAF)')
        self.line('. WHO DVT-LEAF')
        self.line('. WHO CALLS DVT-LEAF')
        before = self.export('before.out',
            '(format s "~s~%" (il::masterscope \'(who calls dvt-leaf) t))')
        self.assertEqual(before.strip(), '(DVT-ROOT)')
        self.type('(defun dvt-root (n) (cons n nil))')
        self.line('. WHO CALLS DVT-LEAF')
        self.line('. WHO DOES DVT-ROOT CALL')
        self.snapshot('masterscope')
        after = self.export('after.out', '(format s "~s ~s~%"',
            '(il::masterscope \'(who calls dvt-leaf) t) (il::masterscope \'(who does dvt-root call) t))')
        self.assertEqual(after.strip(), 'NIL (CONS)')

        self.type('(defun dvt-double (n) (incf *dvt-count*) (+ n n))',
                  "(xcl:break-function 'dvt-double)",
                  '(defparameter *dvt-ok* (dvt-double 7))')
        self.snapshot('breakpoint')
        self.assertEqual(self.export('active-debugger.out', '(format s "~s~%"',
            '(and (= (length il::*this-exec-commands*) 2)',
            '(eq (first il::*this-exec-commands*) il::*debugger-command-table*)',
            '(eq (second il::*this-exec-commands*) il::*exec-command-table*)))').strip(), 'T')
        self.line('OK')
        self.type('(defparameter *dvt-cached* (dvt-double 6))')
        self.line('EVAL')
        self.line('VALUE')
        self.line('OK')
        self.type('(defparameter *dvt-return* (dvt-double 8))')
        self.line('RETURN 99')
        self.type('(defparameter *dvt-aborted* (dvt-double 9))')
        self.line('^')
        dbg = self.export('breaks.out', '(format s "~s~%"',
            '(list *dvt-ok* *dvt-cached* *dvt-return* (boundp \'*dvt-aborted*) *dvt-count*',
            '(xcl:unbreak-function \'dvt-double) (dvt-double 9)))')
        self.assertEqual(dbg.strip(), '(14 12 99 NIL 2 (DVT-DOUBLE) 18)')

        self.type('(trace dvt-double)', '(dvt-double 7)', '(untrace dvt-double)', '(dvt-double 8)')
        self.snapshot('trace-window')
        trace = self.export('trace.out', '(let ((log (make-string-output-stream)))',
            '(let ((*trace-output* log)) (trace dvt-double) (format s "~s~%" (dvt-double 7)) (untrace dvt-double)',
            '(format s "~s~%" (dvt-double 8))) (format s "~a~%" (get-output-stream-string log)))')
        self.assertRegex(trace, r'(?s)^14\n16\n.*Enter DVT-DOUBLE:.*N = 7.*Exit DVT-DOUBLE =>.*14')
        self.assertEqual(trace.count('Enter DVT-DOUBLE:'), 1)
        self.assertEqual(trace.count('Exit DVT-DOUBLE =>'), 1)

        self.type('(defparameter *dvt-step* (step (dvt-double (+ 1 2))))')
        self.snapshot('step-first')
        self.key('question')
        self.snapshot('step-help')
        self.key('z')
        self.key('space')
        self.key('n')
        self.key('f')
        self.snapshot('step-result')
        self.assertEqual(self.export('step.out', '(format s "~s~%" *dvt-step*)').strip(), '6')
        self.type('(setq *dvt-count* 0)', '(defparameter *dvt-step-debug* (step (dvt-double 4)))')
        self.key('D')
        self.snapshot('step-debug')
        self.line('OK')
        self.snapshot('step-reprompt')
        self.key('N')
        self.type('(defparameter *dvt-step-abort* (step (dvt-double 4)))')
        self.key('asciicircum')
        step_exits = self.export('step-exits.out', '(format s "~s~%"',
                                  '(list *dvt-step-debug* *dvt-count* (boundp \'*dvt-step-abort*)))')
        self.assertEqual(step_exits.strip(), '(8 2 NIL)')

        self.type('(defparameter *dvt-advice* nil)',
                  "(xcl:advise-function 'dvt-double '(push xcl:arglist *dvt-advice*) :when :before)")
        advice = self.export('advice.out', '(format s "~s~%" (list (dvt-double 7) (xcl:unadvise-function \'dvt-double)',
                             '(dvt-double 8) *dvt-advice*))')
        self.assertEqual(advice.strip(), '(14 (DVT-DOUBLE) 16 ((7)))')
        self.type('(il:logout)')
        end = self.invoke('wait')
        self.assertFalse(end['forced_stop'])
        self.assertFalse(end['state_may_be_incomplete'])


if __name__ == '__main__':
    unittest.main()
