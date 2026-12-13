"""Opt-in oracle for linked NoteCards across three isolated apps.sysout boots.

RUN_MEDLEY_NOTECARDS_LINKED=1 python3 -m unittest discover -s tests \
    -p test_medley_notecards_linked.py
Requires the offline pinned release and tools for medley-computer-use.py.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
BASE = ROOT / "build/research/medley-dist/medley-261130-635f9f8f_260319-9259716e/medley/loadups/apps.sysout"
BASE_HASH = "ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7"
GREET_HASH = "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933"
FILE = '"{DSK}<state>notefiles>linked.notefile"'

# Export only synthetic fixture observations. Source-level record access is an
# oracle for topology, not a claim of public ABI or screenshots-as-identity.
PROBE = r'''(progn
(defun nl-title (card) (il:|NC.RetrieveTitle| card))
(defun nl-find (nf title)
  (or (find title (il:|NCP.AllCards| nf) :test #'equal :key #'nl-title)
      (error "Missing scratch card: ~A" title)))
(defun nl-card (w) (il:windowprop w 'il:|NoteCardObject|))
(defun nl-chars (card)
  (let ((active (il::|NC.ActiveCardP| card)))
    (unless active (il::|NC.GetNoteCard| card))
    (unwind-protect
        (let ((stream (il::|NC.FetchSubstance| card)))
          (loop for i from 1 to (il::tedit.nchars stream)
                collect (il::tedit.nthcharcode stream i)))
      (unless active (il::|NC.DeactivateCard| card)))))
(defun nl-text (card)
  (coerce (mapcar #'code-char (nl-chars card)) 'string))
(defun nl-dump (phase nf bw)
  (with-open-file (s (format nil "{UNIX}/state/nl-~A.tsv" phase)
                     :direction :output :if-exists :error)
    (format s "mode ~A ~A~%" (not (null (il::|NC.NoteFileOpenP| nf)))
            (not (null (il::|NC.ReadOnlyNoteFileP| nf))))
    (loop for c in (il:|NCP.AllCards| nf) for title = (nl-title c)
          when (and (stringp title) (eql (search "NL " title) 0))
          do (format s "card ~A ~A~%" (symbol-name (il:|NC.RetrieveType| c)) title)
             (loop for link in (il::|NC.RetrieveToLinks| c)
                   do (format s "link ~A / ~A / ~A~%" title
                              (il:fetch (il::|Link| il::|Label|) il:of link)
                              (nl-title (il:fetch (il::|Link| il::|DestinationCard|) il:of link)))))
    (format s "body ~S~%" (nl-text (nl-find nf "NL Alpha")))
    (loop for x in (nl-chars (nl-find nf "NL Box"))
          when (il::|NC.LinkIconImageObjP| x)
          do (format s "filebox-icon ~A~%"
                     (nl-title (il:fetch (il::|Link| il::|DestinationCard|) il:of
                                        (il::|NC.FetchLinkFromLinkIcon| x)))))
    (let* ((graph (il:windowprop bw 'il::graph))
           (nodes (il:fetch (il::graph il::graphnodes) il:of graph)))
      (format s "browser-window ~A ~A~%" (not (null (il::openwp bw)))
              (eq (nl-card bw) (nl-find nf "NL Browser")))
      (dolist (root (il::|NC.FetchBrowserRoots| (nl-card bw)))
        (format s "root ~A~%" (nl-title root)))
      (format s "node-count ~D~%" (length nodes))
      (dolist (n nodes)
        (let ((title (nl-title (il::|NC.CardFromBrowserNode| n))))
          (format s "node ~A~%" title)
          (dolist (to (il:fetch (il::graphnode il::tonodes) il:of n))
            (format s "edge ~A / ~A~%" title (nl-title (il::|NC.CardFromBrowserNode| to)))))))
    (format s "complete ~A~%" phase)))
(defun nl-cold ()
  (with-open-file (s "{UNIX}/state/nl-cold.txt" :direction :output :if-exists :error)
    (format s "~S~%" (mapcar #'boundp '(nf fw aw bw alpha beta box gamma)))))
(defun nl-close (nf checkpoint)
  (when checkpoint (il:|NC.CheckpointNoteFile| nf))
  (il:|NC.CloseNoteFile| nf nil t)
  (with-open-file (s "{UNIX}/state/nl-closed.txt" :direction :output :if-exists :error)
    (format s "open ~S~%" (il::|NC.NoteFileOpenP| nf)))))
'''


def invoke(*args):
    p = subprocess.run([sys.executable, str(HARNESS), *map(str, args)], cwd=ROOT,
                       text=True, capture_output=True, timeout=45)
    if p.returncode:
        raise RuntimeError(f"{args}: {p.stderr}\n{p.stdout}")
    return json.loads(p.stdout)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_NOTECARDS_LINKED") == "1", "private Xvfb oracle opt-in")
class NoteCardsLinkedOracle(unittest.TestCase):
    def start_boot(self, role, prior=None):
        self.session = f"nl-{uuid.uuid4().hex[:12]}-{role}"
        self.addCleanup(self.stop_boot, self.session)
        record = invoke("start", self.session, "--sysout", "apps")
        self.assertEqual(record["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(record["launch_plan"]["source_sysout_sha256"], BASE_HASH)
        self.assertEqual(record["launch_plan"]["greet_sha256"], GREET_HASH)
        self.guest = ROOT / "build/medley-computer-use" / self.session / record["generation"] / "guest"
        print(f"\nNoteCards {role}: {self.session}/{record['generation']}", flush=True)
        scratch = self.guest / "notefiles"
        scratch.mkdir()
        self.note = scratch / "linked.notefile"
        if prior is not None:
            original = prior.read_bytes()
            with self.note.open("xb") as out:
                out.write(original)
            self.assertEqual(self.note.read_bytes(), original)
        (self.guest / "nl-probe.lisp").write_text(PROBE, encoding="ascii")
        self.press(1122, 589)
        self.exec_focus()
        self.form('(with-open-file (s "{UNIX}/state/nl-probe.lisp") (eval (read s)))')
        self.form('(nl-cold)')
        self.assertEqual(self.await_output("nl-cold.txt", "\n").strip(), "(NIL NIL NIL NIL NIL NIL NIL NIL)")

    @staticmethod
    def stop_boot(session):
        # Stop is idempotent for a completed generation; handles incomplete tests.
        if (ROOT / "build/medley-computer-use" / session / "current").is_file():
            invoke("stop", session)

    def press(self, x, y):
        invoke("mouse", self.session, x, y, "--button", 1, "--phase", "down")
        time.sleep(.25)
        invoke("mouse", self.session, x, y, "--button", 1, "--phase", "up")
        time.sleep(.35)

    def exec_focus(self):
        self.press(325, 420)

    def form(self, source):
        invoke("type", self.session, source)
        time.sleep(.4)

    def capture(self, label):
        return invoke("screenshot", self.session, label)

    def await_output(self, name, tail):
        path = self.guest / name
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if path.exists():
                data = path.read_text(encoding="ascii")
                if data.endswith(tail):
                    return data
            time.sleep(.2)
        self.capture(f"failed-{path.stem}")
        self.fail(f"Missing/partial guest output {name} in {self.session}")

    def dump(self, phase):
        self.capture(phase)
        self.exec_focus()
        self.form(f'(nl-dump "{phase}" nf bw)')
        return self.await_output(f"nl-{phase}.tsv", f"complete {phase}\n").splitlines()

    def open_existing(self, readonly):
        flag = "t" if readonly else "nil"
        self.form(f'(setq nf (il:|NC.OpenNoteFile| {FILE} nil t nil nil nil t nil nil nil nil nil {flag}))')
        self.form('(setq box (nl-find nf "NL Box"))')
        self.form('(setq alpha (nl-find nf "NL Alpha"))')
        self.form('(setq beta (nl-find nf "NL Beta"))')
        self.form(f'(setq bw (il:|NC.EditNoteCard| (nl-find nf "NL Browser") {flag} (il:createregion 650 90 470 260)))')

    def finish_boot(self, *, checkpoint):
        # One Exec form: closing Editor windows can transfer keyboard focus.
        self.form(f'(progn (nl-close nf {"t" if checkpoint else "nil"}) (il:logout))')
        self.assertEqual(self.await_output("nl-closed.txt", "\n"), "open NIL\n")
        final = invoke("wait", self.session, "--timeout", 20)
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["termination"]["launcher"]["returncode"], 0)
        self.assertEqual(final["termination"]["xvfb"]["returncode"], 0)
        self.assertEqual(digest(BASE), BASE_HASH)
        return self.note, digest(self.note)

    def test_linked_browser_filebox_writable_round_trip(self):
        self.start_boot("author")
        self.form(f'(setq nf (il:|NC.CreateNoteFile| {FILE} nil nil nil nil nil nil t nil t))')
        self.form('(setq fw (il:|NC.MakeNoteCard| (quote il:|FileBox|) nf "NL Box" nil nil nil nil (il:createregion 980 385 220 190)))')
        self.exec_focus()
        self.form('(setq box (nl-card fw))')
        self.form('(setq aw (il:|NC.MakeNoteCard| (quote il:|Text|) nf "NL Alpha" nil nil nil nil (il:createregion 650 385 280 190)))')
        self.press(675, 265)
        invoke("type", self.session, "Initial alpha.")
        self.exec_focus()
        self.form('(setq alpha (nl-card aw))')
        self.form('(setq beta (il:|NC.MakeNoteCard| (quote il:|Text|) nf "NL Beta" t))')
        self.form('(il::|NC.FileBoxCollectChildren| nil box (list alpha) t)')
        self.form('(il::|NC.MakeGlobalLink| nil (quote il::|MuseumLink|) beta alpha nil)')
        self.form('(setq bw (il:|NC.MakeNoteCard| (quote il:|Browser|) nf "NL Browser" nil (list (quote il:rootcards) (list box) (quote il::linktypes) (list il::|NC.FiledCardLinkLabel| (quote il::|MuseumLink|)) (quote il:depth) 3) nil nil (il:createregion 650 90 470 260)))')
        initial = self.dump("created")
        self.check_fixture(initial, "created", readonly=False, edited=False)
        authored, authored_hash = self.finish_boot(checkpoint=True)

        self.start_boot("writer", authored)
        self.open_existing(readonly=False)
        self.check_fixture(self.dump("writable-reopen"), "writable-reopen", readonly=False, edited=False)
        self.form('(setq aw (il:|NC.EditNoteCard| alpha nil (il:createregion 650 385 280 190)))')
        time.sleep(1)
        self.press(665, 249)
        invoke("type", self.session, "Edited ")
        self.exec_focus()
        self.form('(setq gamma (il:|NC.MakeNoteCard| (quote il:|Text|) nf "NL Gamma" t))')
        self.form('(il::|NC.FileBoxCollectChildren| nil box (list gamma) t)')
        self.form('(il::|NC.UpdateBrowserCard| bw)')
        self.capture("recompute-prompt")
        self.press(710, 358)  # No: keep existing roots.
        time.sleep(1)
        self.check_fixture(self.dump("edited"), "edited", readonly=False, edited=True)
        written, written_hash = self.finish_boot(checkpoint=True)
        self.assertNotEqual(written_hash, authored_hash)
        self.assertEqual(digest(authored), authored_hash)

        self.start_boot("reader", written)
        self.open_existing(readonly=True)
        self.check_fixture(self.dump("readonly-reopen"), "readonly-reopen", readonly=True, edited=True)
        _, reader_hash = self.finish_boot(checkpoint=False)
        self.assertEqual(reader_hash, written_hash)
        self.assertEqual(digest(written), written_hash)
        self.assertEqual(digest(authored), authored_hash)

    def check_fixture(self, rows, phase, *, readonly, edited):
        expected = [f"mode T {'T' if readonly else 'NIL'}", 'card Text NL Alpha',
                    'card Text NL Beta', 'card FileBox NL Box', 'card Browser NL Browser',
                    'link NL Box / FiledCard / NL Alpha', 'link NL Alpha / MuseumLink / NL Beta',
                    'filebox-icon NL Alpha', 'link NL Browser / BrowserContents / NL Box',
                    'link NL Browser / BrowserContents / NL Alpha', 'link NL Browser / BrowserContents / NL Beta',
                    f'body "{"Edited " if edited else ""}Initial alpha."',
                    'browser-window T T', 'root NL Box', f'node-count {4 if edited else 3}',
                    'node NL Box', 'node NL Alpha', 'node NL Beta',
                    'edge NL Box / NL Alpha', 'edge NL Alpha / NL Beta', f'complete {phase}']
        if edited:
            expected.extend(['card Text NL Gamma', 'link NL Box / FiledCard / NL Gamma',
                             'filebox-icon NL Gamma', 'link NL Browser / BrowserContents / NL Gamma',
                             'node NL Gamma', 'edge NL Box / NL Gamma'])
        self.assertCountEqual(rows, expected)
