"""Opt-in Medley MasterScope public synonym registration oracle.

Set MEDLEY_MS_EXTENSIONS_LIVE=1 and run unittest discovery with the private
Xvfb harness tools on PATH. All guest input is sent through that harness.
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


@unittest.skipUnless(os.environ.get('MEDLEY_MS_EXTENSIONS_LIVE') == '1',
                     'set MEDLEY_MS_EXTENSIONS_LIVE=1 for the private Xvfb oracle')
class MasterScopeExtensionsOracle(unittest.TestCase):
    def harness(self, command, *args):
        result = subprocess.run([sys.executable, str(HARNESS), command, self.session,
                                 *map(str, args)], cwd=ROOT, text=True, capture_output=True,
                                timeout=60, check=False)
        self.assertEqual(result.returncode, 0, f'{self.session}: {result.stderr or result.stdout}')
        return json.loads(result.stdout)

    def setUp(self):
        self.session = 'bind-ms-extensions-' + uuid.uuid4().hex[:12]
        self.addCleanup(self.harness, 'stop')
        run = self.harness('start', '--sysout', 'full')
        self.assertEqual({k: run['launch_plan'][k] for k in PROFILE_HASHES}, PROFILE_HASHES)
        self.assertEqual(run['sysout_evidence'], 'verified-launch-plan')
        self.guest = ROOT / 'build/medley-computer-use' / self.session / run['generation'] / 'guest'
        self.assertEqual(self.harness('mouse', 156, 300)['result'], 'dispatched')

    def forms(self, *pieces):
        for piece in pieces:
            self.assertEqual(self.harness('type', piece)['result'], 'dispatched')
            time.sleep(.2)

    def command(self, text):
        self.forms(text)
        self.assertEqual(self.harness('key', 'Return')['result'], 'dispatched')
        time.sleep(.4)

    def capture(self, label):
        shot = self.harness('screenshot', label)
        self.assertEqual(shot['session'], self.session)
        self.assertEqual((shot['width'], shot['height']), (1222, 822))

    def read(self, stem):
        path = self.guest / f'{stem}.out'
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            if path.is_file():
                data = path.read_text(encoding='ascii')
                if data.endswith('\n'):
                    return data
            time.sleep(.05)
        self.capture(stem + '-failed')
        self.fail(f'{stem}.out missing or incomplete in {self.session}')

    def export(self, stem, *body):
        self.forms(f'(with-open-file (s "{{UNIX}}/state/{stem}.out" :direction :output :if-exists :error)',
                   '(let ((*print-pretty* nil)) (format s "~s~%"', *body, ')))')
        return self.read(stem).strip()

    def test_user_synonym_lifecycle(self):
        self.forms('(defun msx-a (x) (list x))', '(defun msx-b (x) (cons x nil))',
                   '(defun msx-left (x) (msx-a x))', '(defun msx-right (x) (msx-b x))',
                   '(defun msx-q (query) (sort (copy-list (il::masterscope query t)) #\'string<))',
                   '(defun msx-try (query) (il:errorset (list \'msx-q (list \'quote query)) nil nil))')
        self.command('. ANALYZE (MSX-A MSX-B MSX-LEFT MSX-RIGHT)')
        self.assertEqual(self.export('before', '(list (msx-try \'(who calls msx-a))',
                         ' (msx-try \'(who calls msx-left)) (msx-try \'(msx-scan msx-a)))'),
                         '(((MSX-LEFT)) (NIL) NIL)')

        # The manual documents SETSYNONYM and the callable MasterScope query entry;
        # no parser tables or private compiler/image data are accessed here.
        self.forms('(il::setsynonym \'(msx-scan il::&) \'(who calls 1))',
                   '(il::setsynonym \'(msx-scan from il::&) \'(who does 1 call))')
        self.command('. MSX-SCAN MSX-A OUTPUT "{UNIX}/state/line.out"')
        line = self.read('line')
        self.assertRegex(line, r'(?im)^\. MSX-SCAN MSX-A OUTPUT .*\n\(MSX-LEFT\)$')
        installed = self.export('installed', '(list (msx-q \'(msx-scan msx-a))',
                                ' (msx-q \'(msx-scan from msx-left))',
                                ' (msx-q \'(msx-scan (msx-a msx-b)))',
                                ' (msx-q \'(who calls (msx-a msx-b))))')
        self.assertEqual(installed, '((MSX-LEFT) (MSX-A) (MSX-LEFT MSX-RIGHT) (MSX-LEFT MSX-RIGHT))')
        self.command('. MSX-SCAN FROM MSX-LEFT')
        self.capture('synonym-forward')

        self.forms('(il::setsynonym \'(msx-scan il::&) \'(who does 1 call))')
        self.assertEqual(self.export('replaced', '(list (msx-q \'(msx-scan msx-left))',
                         ' (msx-q \'(msx-scan from msx-left))',
                         ' (msx-q \'(who calls msx-a)))'), '((MSX-A) (MSX-A) (MSX-LEFT))')
        self.forms('(il::setsynonym \'(msx-scan il::&) nil)')
        self.assertEqual(self.export('removed', '(list (msx-try \'(msx-scan msx-left))',
                         ' (msx-q \'(msx-scan from msx-left))',
                         ' (msx-q \'(who calls msx-a)))'), '(NIL (MSX-A) (MSX-LEFT))')
        self.forms('(il:logout)')
        end = self.harness('wait')
        self.assertEqual(end['termination_reason'], 'launcher_exited')
        self.assertIs(end['forced_stop'], False)
        self.assertIs(end['state_may_be_incomplete'], False)
        self.assertEqual(end['termination']['launcher']['returncode'], 0)
        self.assertEqual(end['base_sysout_after']['sha256'], PROFILE_HASHES['source_sysout_sha256'])
