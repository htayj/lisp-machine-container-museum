"""Opt-in pinned Medley development-tool oracle; all guest input uses the Xvfb harness.

Run with MEDLEY_DEVTOOLS_LIVE=1 and the harness tools on PATH. The oracle creates
a fresh session per case and retains ignored evidence, even on failure.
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
        self.logout()

    def logout(self):
        self.type('(il:logout)')
        end = self.invoke('wait')
        self.assertEqual(end['termination_reason'], 'launcher_exited')
        self.assertIs(end['forced_stop'], False)
        self.assertIs(end['state_may_be_incomplete'], False)
        self.assertEqual(end['termination']['launcher']['returncode'], 0)
        self.assertEqual(end['base_sysout_after']['sha256'], PROFILE_HASHES['source_sysout_sha256'])

    def test_masterscope_grammar_and_index(self):
        self.type('(defparameter *dvt-runs* 0)',
                  '(defun dvt-a (n) (incf *dvt-runs*) (dvt-b n))',
                  '(defun dvt-b (n) (list n))',
                  '(defun dvt-c (n) (dvt-b n))',
                  '(defun dvt-d (n) (cons n nil))',
                  '(defun dvt-edges () (list (member \'dvt-b (il::getrelation \'dvt-a \'(il::call il::directly) nil))',
                  ' (sort (copy-list (il::getrelation \'dvt-b \'(il::call il::directly) t)) #\'string<)',
                  ' (il::getrelation \'dvt-c \'(il::call il::directly) nil)',
                  ' (il::getrelation \'dvt-d \'(il::call il::directly) t)))')
        self.line('. ANALYZE (DVT-A DVT-B DVT-C)')
        grammar = self.export('grammar.out', '(format s "~s~%" (list',
            '(il::masterscope \'(who do dvt-a call) t)',
            '(il::masterscope \'(who is called by dvt-c) t)',
            '(il::masterscope \'(who calls (dvt-b)) t)',
            '(il:errorset \'(il::msparse \'(who calls dvt-b dvt-nonsense)) nil nil)',
            '(not (null (il::gethash \'il::call il::mswords)))))')
        self.assertEqual(grammar.strip(), '((DVT-B) (DVT-B) (DVT-A DVT-C) NIL T)')
        self.line('.')
        self.snapshot('empty-query')
        self.line('. WHO CALLS DVT-B OUTPUT "{UNIX}/state/query.out"')
        output = self.read_export('query.out')
        self.assertRegex(output, r'(?im)^\. WHO CALLS DVT-B OUTPUT .*\n\(DVT-A DVT-C\)$')
        self.type('(defun dvt-c (n) (dvt-d n))')
        pending = self.export('pending.out', '(format s "~s~%" (list (dvt-edges)',
            '(not (null (il::gethash \'dvt-c il::mschangedarray))) *dvt-runs*))')
        self.assertEqual(pending.strip(), '(((DVT-B) (DVT-A DVT-C) (DVT-B) NIL) T 0)')
        self.line('. REANALYZE DVT-C')
        fresh = self.export('reanalyzed.out', '(format s "~s~%" (list (dvt-edges)',
            '(il::gethash \'dvt-c il::mschangedarray) *dvt-runs*))')
        self.assertEqual(fresh.strip(), '(((DVT-B) (DVT-A) (DVT-D) (DVT-C)) NIL 0)')
        self.line('. FORGET DVT-C')
        forgotten = self.export('forgotten.out', '(format s "~s~%" (list (dvt-edges) (fboundp \'dvt-c) *dvt-runs*))')
        self.assertEqual(forgotten.strip(), '(((DVT-B) (DVT-A) NIL NIL) T 0)')
        self.logout()

    def test_debugger_command_effects(self):
        self.type('(defparameter *dvt-hits* 0)',
                  '(defun dvt-break (n) (incf *dvt-hits*) (values (* n 3) n))',
                  "(xcl:break-function 'dvt-break)",
                  '(defparameter *dvt-values* (multiple-value-list (dvt-break 7)))')
        self.line('VALUE')
        self.snapshot('debug-uncomputed')
        self.line('@')
        self.line('?=')
        self.snapshot('debug-frame-args')
        self.line('EVAL (+ *DVT-HITS* 100)')
        self.snapshot('debug-explicit-eval')
        self.assertEqual(self.export('debug-uncached.out', '(format s "~s~%" (list il::brkvalues *dvt-hits*))').strip(), '(NIL 0)')
        self.line('EVAL')
        self.assertEqual(self.export('debug-cached.out', '(format s "~s~%" (list il::brkvalues *dvt-hits*))').strip(), '((T 21 7) 1)')
        self.line('VALUE')
        self.snapshot('debug-cached-value')
        self.type('(defun dvt-pane () (let* ((tty (il:wfromds (il:ttydisplaystream)))',
                  ' (pane (find-if #\'(lambda (w) (il:windowprop w \'il:menu)) (il:attachedwindows tty)))',
                  ' (menu (first (il:windowprop pane \'il:menu))))',
                  ' (mapcar #\'first (il:fetch (il::menu il::items) il:of menu))))')
        self.line('DBT')
        self.snapshot('debug-filtered-pane')
        filtered = self.export('debug-filtered.out', '(let ((*print-pretty* nil)) (format s "~s~%" (dvt-pane)))')
        self.line('DBT!')
        self.snapshot('debug-all-pane')
        raw = self.export('debug-all.out', '(let ((*print-pretty* nil)) (format s "~s~%" (dvt-pane)))')
        self.assertNotIn('(:BROKEN DVT-BREAK)', filtered)
        self.assertIn('(:BROKEN DVT-BREAK)', raw)
        self.assertIn('DVT-BREAK 7.', filtered)
        self.assertGreater(raw.count('"'), filtered.count('"'))
        self.line('UB DVT-BREAK')
        self.line('OK')
        self.assertEqual(self.export('debug-resume.out', '(format s "~s~%" (list *dvt-values* *dvt-hits*',
                         '(multiple-value-list (dvt-break 8)) *dvt-hits*))').strip(), '((21 7) 1 (24 8) 2)')
        self.type("(xcl:break-function 'dvt-break)", '(defparameter *dvt-stopped* (dvt-break 9))')
        self.line('STOP')
        self.assertEqual(self.export('debug-stop.out', '(format s "~s~%" (list (boundp \'*dvt-stopped*) *dvt-hits*))').strip(), '(NIL 2)')
        self.logout()

    def test_restart_selection(self):
        self.type('(defun dvt-restart () (restart-case',
                  ' (restart-case (break "DVT restart probe") (dvt-pick () (identity :inner))',
                  ' (dvt-other () (identity :other))) (dvt-pick () (identity :outer))))',
                  '(defparameter *dvt-pr* (dvt-restart))')
        self.line('PR DVT-MISSING')
        self.line('PR 99')
        self.snapshot('restart-invalid')
        self.line('PR')
        self.snapshot('restart-shadowed')
        self.key('n')
        self.key('Return')
        self.line('PR DVT-PICK')
        self.type('(defparameter *dvt-pr-all* (dvt-restart))')
        self.line('PR!')
        self.snapshot('restart-all')
        self.key('4')
        self.key('Return')
        self.type('(defparameter *dvt-proceed* (dvt-restart))')
        self.line('PROCEED 3')
        self.type('(defparameter *dvt-continue* (progn (break "DVT continue") :continued))')
        self.line('OK')
        self.assertEqual(self.export('restart-results.out', '(format s "~s~%" (list *dvt-pr* *dvt-pr-all*',
                         ' *dvt-proceed* *dvt-continue*))').strip(), '(:INNER :OUTER :OTHER :CONTINUED)')
        self.type('(defun dvt-wide () (restart-case (break "DVT numeric prefix")',
                  *(f' (dvt-option-{n} () (identity {n}))' for n in range(2, 11)),
                  '))', '(defparameter *dvt-ten* (dvt-wide))')
        self.line('PROCEED 10')
        self.assertEqual(self.export('restart-wide.out', '(format s "~s~%" *dvt-ten*)').strip(), '10')
        self.logout()

    def test_step_device(self):
        literal = self.export('choices.out',
            '(disassemble (symbol-function (find-symbol "STEP-COMMAND" "LISP")) :radix 10 :output s)')
        choices = re.findall(r'GCONST[ \t]+\((IL:\\\s+IL:[^()]*)\)\s*$', literal, re.M)
        self.assertEqual([row.split() for row in choices], [['IL:\\', 'IL:N', 'IL:F', 'IL:D', 'IL:^']])
        self.type('(defparameter *dvt-step-log* nil)',
                  '(defun dvt-step-leaf (n) (push n *dvt-step-log*) n)',
                  '(defparameter *dvt-paced* (step (list (dvt-step-leaf 4) (dvt-step-leaf 5) (dvt-step-leaf 6))))')
        self.key('Return')
        self.key('Escape')
        self.key('z')
        self.key('question')
        self.snapshot('step-unmatched-help')
        self.key('space')
        self.key('N')
        self.key('F')
        self.assertEqual(self.export('step-device.out', '(format s "~s~%" (list *dvt-paced* *dvt-step-log*))').strip(),
                         '((4 5 6) (6 5 4))')
        self.type('(defparameter *dvt-d-return* (step (dvt-step-leaf 7)))')
        self.key('d')
        self.line('RETURN 99')
        self.assertEqual(self.export('step-return.out', '(format s "~s~%" (list *dvt-d-return* *dvt-step-log*))').strip(),
                         '(99 (6 5 4))')
        self.logout()

    def test_wrapper_order_and_unwind(self):
        self.type('(defparameter *dvt-log* nil)',
                  '(defun dvt-wrap (n) (push (list :body n) *dvt-log*)',
                  ' (when (minusp n) (throw \'dvt-cancel :cancelled)) (values n (+ n 1)))',
                  '(defun dvt-wrap-caller (n) (dvt-wrap n))')
        wrappers = self.export('wrappers.out', '(let ((*print-pretty* nil) (sink (make-string-output-stream)))',
            '(let ((*trace-output* sink)) (xcl:trace-function \'dvt-wrap :in \'dvt-wrap-caller)',
            '(format s "~s~%" (list (multiple-value-list (dvt-wrap 1)) (multiple-value-list (dvt-wrap-caller 2))',
            '(catch \'dvt-cancel (dvt-wrap-caller -3))))',
            '(xcl:unbreak-function \'dvt-wrap :in \'dvt-wrap-caller) (dvt-wrap-caller 4))',
            '(let ((log (get-output-stream-string sink))) (format s "~a~%" log)))')
        self.assertTrue(wrappers.startswith('((1 2) (2 3) :CANCELLED)\n'), wrappers)
        records = wrappers.splitlines()[1:]
        self.assertEqual([line.strip() for line in records if line.strip()], [
            '1 - Enter DVT-WRAP in DVT-WRAP-CALLER:', 'N = 2',
            '1 - Exit DVT-WRAP in DVT-WRAP-CALLER =>', '2', '3',
            '1 - Enter DVT-WRAP in DVT-WRAP-CALLER:', 'N = -3',
        ])
        self.type('(setq *dvt-log* nil)',
                  "(xcl:advise-function 'dvt-wrap '(push (list :before xcl:arglist) *dvt-log*) :when :before)",
                  "(xcl:advise-function 'dvt-wrap '(progn (push :around-in *dvt-log*)",
                  " (multiple-value-prog1 (xcl:inner) (push :around-out *dvt-log*))) :when :around)",
                  "(xcl:advise-function 'dvt-wrap '(push :after *dvt-log*) :when :after)")
        advice = self.export('advice-order.out', '(let ((*print-pretty* nil)) (format s "~s~%" (list',
            '(multiple-value-list (dvt-wrap 5)) (catch \'dvt-cancel (dvt-wrap -6))',
            '(xcl:unadvise-function \'dvt-wrap) (multiple-value-list (dvt-wrap 7)) (reverse *dvt-log*))))')
        self.assertEqual(advice.strip(), '((5 6) :CANCELLED (DVT-WRAP) (7 8) ((:BEFORE (5)) :AROUND-IN (:BODY 5) :AROUND-OUT :AFTER (:BEFORE (-6)) :AROUND-IN (:BODY -6) (:BODY 7)))')
        self.logout()


if __name__ == '__main__':
    unittest.main()
