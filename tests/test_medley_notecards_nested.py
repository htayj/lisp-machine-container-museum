"""Opt-in nested NoteCards filing and cold pointer traversal oracle.

RUN_MEDLEY_NOTECARDS_NESTED=1 python3 -m unittest discover -s tests \
    -p test_medley_notecards_nested.py
Requires the offline pinned Medley release and medley-computer-use tools.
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
NOTE = '"{DSK}<state>notefiles>nested.notefile"'
REGIONS = {"Root": (650, 390, 245, 190), "Middle": (930, 390, 245, 190),
           "Inner": (650, 115, 245, 190), "Leaf": (930, 115, 245, 190),
           "Browser": (500, 70, 610, 245)}

# The probe reports only synthetic fixture data. It never opens child editor
# windows. Pointer assertions separately check the live window's card identity.
PROBE = r'''(progn
(defun dn-title (card) (il:|NC.RetrieveTitle| card))
(defun dn-find (nf title)
  (or (find (concatenate 'string "DN " title) (il:|NCP.AllCards| nf)
            :key #'dn-title :test #'equal)
      (error "Missing scratch card ~A" title)))
(defun dn-card (w) (il:windowprop w 'il:|NoteCardObject|))
(defun dn-flag (value) (not (null value)))
(defun dn-chars (card)
  (unless (il::openwp (il::|NC.FetchWindow| card))
    (error "Probe would inspect an unopened editor: ~A" (dn-title card)))
  (let ((stream (il::|NC.FetchSubstance| card)))
    (loop for i from 1 to (il::tedit.nchars stream)
          collect (il::tedit.nthcharcode stream i))))
(defun dn-link (s label from link)
  (format s "~A ~A / ~A / ~A~%" label from
          (il:fetch (il::|Link| il::|Label|) il:of link)
          (dn-title (il:fetch (il::|Link| il::|DestinationCard|) il:of link))))
(defun dn-dump (phase nf bw inspect-editors)
  (with-open-file (s (format nil "{UNIX}/state/dn-~A.txt" phase)
                     :direction :output :if-exists :error)
    (format s "mode ~A ~A~%" (dn-flag (il::|NC.NoteFileOpenP| nf))
            (dn-flag (il::|NC.ReadOnlyNoteFileP| nf)))
    (loop for c in (il:|NCP.AllCards| nf) for title = (dn-title c)
          when (and (stringp title) (eql (search "DN " title) 0)) do
            (format s "card ~A ~A~%" (il:|NC.RetrieveType| c) title)
            (dolist (link (il::|NC.RetrieveToLinks| c)) (dn-link s "link" title link))
            (dolist (p (il::|NCP.CardParents| c))
              (let ((parent (dn-title p)))
                (when (and (stringp parent) (eql (search "DN " parent) 0))
                  (format s "parent ~A / ~A~%" title parent))))
            (when (eq (il:|NC.RetrieveType| c) 'il:|FileBox|)
              (dolist (child (il::|NCP.FileBoxChildren| c))
                (format s "child ~A / ~A~%" title (dn-title child)))
              (when inspect-editors
                (dolist (x (dn-chars c))
                  (when (il::|NC.LinkIconImageObjP| x)
                    (dn-link s "icon" title (il::|NC.FetchLinkFromLinkIcon| x)))))))
    (when inspect-editors
      (format s "body ~S~%" (coerce (mapcar #'code-char (dn-chars (dn-find nf "Leaf"))) 'string)))
    (format s "browser-window ~A ~A~%" (dn-flag (il::openwp bw))
            (eq (dn-card bw) (dn-find nf "Browser")))
    (dolist (c (il::|NC.FetchBrowserRoots| (dn-card bw)))
      (format s "root ~A~%" (dn-title c)))
    (let ((graph (il:windowprop bw 'il::graph)))
      (dolist (n (il:fetch (il:graph il::graphnodes) il:of graph))
        (let ((title (dn-title (il::|NC.CardFromBrowserNode| n))))
          (format s "node ~A~%" title)
          (dolist (to (il:fetch (il:graphnode il::tonodes) il:of n))
            (format s "edge ~A / ~A~%" title (dn-title (il::|NC.CardFromBrowserNode| to)))))))
    (format s "complete~%")))
(defun dn-windows (phase nf)
  (with-open-file (s (format nil "{UNIX}/state/dn-~A.txt" phase)
                     :direction :output :if-exists :error)
    (dolist (title '("Root" "Middle" "Inner" "Leaf" "Direct" "Related"))
      (let* ((c (dn-find nf title)) (w (il::|NC.FetchWindow| c)))
        (when (and w (il::openwp w))
          (format s "open ~A identity ~A file/editor readonly ~A/~A~%" title (eq (dn-card w) c)
                  (dn-flag (il::|NC.ReadOnlyCardP| c))
                  (dn-flag (il:textprop (il:textstream w) 'il::txtreadonly))))))
    (format s "complete~%")))
(defun dn-close (nf checkpoint)
  (when checkpoint (il:|NC.CheckpointNoteFile| nf))
  (il:|NC.CloseNoteFile| nf nil t)
  (with-open-file (s "{UNIX}/state/dn-closed.txt" :direction :output :if-exists :error)
    (format s "open ~S~%" (il::|NC.NoteFileOpenP| nf)))))
'''


def invoke(*args):
    result = subprocess.run([sys.executable, str(HARNESS), *map(str, args)], cwd=ROOT,
                            text=True, capture_output=True, timeout=45)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stderr}\n{result.stdout}")
    return json.loads(result.stdout)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def region(name):
    return f"(il:createregion {' '.join(map(str, REGIONS[name]))})"


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_NOTECARDS_NESTED") == "1", "private Xvfb oracle opt-in")
class NoteCardsNestedOracle(unittest.TestCase):
    @staticmethod
    def stop_boot(session):
        if (ROOT / "build/medley-computer-use" / session / "current").is_file():
            invoke("stop", session)

    def start_boot(self, role, original=None):
        self.session = f"deep-cards-{uuid.uuid4().hex[:12]}-{role}"
        self.addCleanup(self.stop_boot, self.session)
        start = invoke("start", self.session, "--sysout", "apps")
        print(f"\nNoteCards {role}: {self.session}/{start['generation']}", flush=True)
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], BASE_HASH)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET_HASH)
        self.guest = ROOT / "build/medley-computer-use" / self.session / start["generation"] / "guest"
        scratch = self.guest / "notefiles"
        scratch.mkdir()  # Prevent activation from copying shipped NoteFiles.
        self.note = scratch / "nested.notefile"
        if original is not None:
            with self.note.open("xb") as output:
                output.write(original)
            self.assertEqual(self.note.read_bytes(), original)
        (self.guest / "dn-probe.lisp").write_text(PROBE, encoding="ascii")
        self.press(1122, 589)  # ACTIVATE FEATURES, not the Documentation button.
        self.exec_focus()
        self.form('(with-open-file (s "{UNIX}/state/dn-probe.lisp") (eval (read s)))')
        self.form('(with-open-file (s "{UNIX}/state/dn-cold.txt" :direction :output) '
                  '(format s "~S~%" (mapcar (function boundp) (quote (nf bw dn-root dn-middle dn-inner dn-leaf)))))')
        self.assertEqual(self.await_output("cold", "\n"), "(NIL NIL NIL NIL NIL NIL)\n")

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
        invoke("screenshot", self.session, label)

    def await_output(self, phase, tail="complete\n"):
        name = f"dn-{phase}.txt"
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            path = self.guest / name
            if path.exists():
                data = path.read_text(encoding="ascii")
                if data.endswith(tail):
                    return data
            time.sleep(.2)
        self.capture(f"failed-{phase}")
        self.fail(f"Missing/partial guest output {name} in {self.session}")

    def make_card(self, name, kind, display=True):
        args = f"nil nil nil nil {region(name)}" if display else "t"
        self.form(f'(setq w (il:|NC.MakeNoteCard| (quote il:|{kind}|) nf "DN {name}" {args}))')
        if display:
            self.exec_focus()
        self.form(f'(setq dn-{name.lower()} {"(dn-card w)" if display else "w"})')

    def file_cards(self, box, *children):
        child_list = " ".join(f"dn-{name.lower()}" for name in children)
        self.form(f'(il::|NC.FileBoxCollectChildren| nil dn-{box.lower()} (list {child_list}) t)')

    def dump(self, phase, *, readonly, inspect_editors=True):
        self.capture(phase)
        self.exec_focus()
        self.form(f'(dn-dump "{phase}" nf bw {"t" if inspect_editors else "nil"})')
        rows = self.await_output(phase).splitlines()
        edges = [("Root", "SubBox", "Middle"), ("Root", "FiledCard", "Direct"),
                 ("Middle", "SubBox", "Inner"), ("Inner", "FiledCard", "Leaf"),
                 ("Leaf", "MuseumLink", "Related")]
        types = {"Root": "FileBox", "Middle": "FileBox", "Inner": "FileBox", "Leaf": "Text",
                 "Direct": "Text", "Related": "Text", "Browser": "Browser"}
        expected = [f"mode T {'T' if readonly else 'NIL'}", "browser-window T T", "root DN Root", "complete"]
        if inspect_editors:
            expected.append('body "Nested witness."')
        expected += [f"card {kind} DN {name}" for name, kind in types.items()]
        expected += [f"node DN {name}" for name in types if name != "Browser"]
        expected += [f"link DN Browser / BrowserContents / DN {name}" for name in types if name != "Browser"]
        for src, label, dest in edges:
            expected.extend((f"link DN {src} / {label} / DN {dest}", f"edge DN {src} / DN {dest}"))
            if label != "MuseumLink":
                expected.extend((f"child DN {src} / DN {dest}", f"parent DN {dest} / DN {src}"))
                if inspect_editors:
                    expected.append(f"icon DN {src} / {label} / DN {dest}")
        self.assertCountEqual(rows, expected)

    def windows(self, phase, *names):
        self.capture(phase)
        # On cold FileBox display the native dirty-card menu can take the
        # first click outside it as Revert; focus Exec after that transition.
        self.exec_focus()
        self.exec_focus()
        self.form(f'(dn-windows "{phase}" nf)')
        self.assertEqual(self.await_output(phase).splitlines(),
                         [*(f"open {name} identity T file/editor readonly T/T" for name in names), "complete"])

    def finish_boot(self, *, checkpoint):
        # Keep close and logout in one Exec form (focus may move on close).
        self.form(f'(progn (dn-close nf {"t" if checkpoint else "nil"}) (il:logout))')
        self.assertEqual(self.await_output("closed", "\n"), "open NIL\n")
        final = invoke("wait", self.session, "--timeout", 20)
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["termination"]["launcher"]["returncode"], 0)
        self.assertEqual(final["termination"]["xvfb"]["returncode"], 0)
        self.assertEqual(digest(BASE), BASE_HASH)

    def test_nested_fileboxes_traverse_after_readonly_cold_reopen(self):
        self.start_boot("author")
        self.form(f'(setq nf (il:|NC.CreateNoteFile| {NOTE} nil nil nil nil nil nil t nil t))')
        for name in ("Root", "Middle", "Inner"):
            self.make_card(name, "FileBox")
        self.make_card("Leaf", "Text")
        self.press(955, 527)
        invoke("type", self.session, "Nested witness.")
        self.exec_focus()
        self.make_card("Direct", "Text", display=False)
        self.make_card("Related", "Text", display=False)
        self.file_cards("Root", "Middle", "Direct")
        self.file_cards("Middle", "Inner")
        self.file_cards("Inner", "Leaf")
        self.form('(il::|NC.MakeGlobalLink| nil (quote il::|MuseumLink|) dn-related dn-leaf nil)')
        self.form('(setq dn-labels (list il::|NC.SubBoxLinkLabel| il::|NC.FiledCardLinkLabel| '
                  '(quote il::|MuseumLink|)))')
        self.form('(setq bw (il:|NC.MakeNoteCard| (quote il:|Browser|) nf "DN Browser" nil '
                  '(list (quote il:rootcards) (list dn-root) (quote il::linktypes) dn-labels '
                  f'(quote il:depth) 4) nil nil {region("Browser")}))')
        self.dump("created", readonly=False)
        self.finish_boot(checkpoint=True)
        author_note = self.note
        original = author_note.read_bytes()
        self.assertTrue(original)

        self.start_boot("reader", original)
        self.form(f'(setq nf (il:|NC.OpenNoteFile| {NOTE} nil t nil nil nil t nil nil nil nil nil t))')
        self.form(f'(setq bw (il:|NC.EditNoteCard| (dn-find nf "Browser") t {region("Browser")}))')
        self.dump("cold-browser", readonly=True, inspect_editors=False)
        # Use the native saved-window placement setting for icon-traversed cards.
        self.form('(setq il::|NC.BringUpCardAtOldPosFlg| t)')
        self.form(f'(il:|NC.EditNoteCard| (dn-find nf "Root") t {region("Root")})')
        self.windows("root-only", "Root")
        self.press(680, 380)  # Focus the TEdit body before activating the link icon.
        self.press(812, 309)
        self.windows("root-to-middle", "Root", "Middle")
        self.press(960, 380)
        self.press(1095, 309)
        self.windows("middle-to-inner", "Root", "Middle", "Inner")
        self.press(680, 655)
        self.press(712, 621)
        self.windows("inner-to-leaf", "Root", "Middle", "Inner", "Leaf")
        self.dump("traversed", readonly=True)
        self.finish_boot(checkpoint=False)
        self.assertEqual(self.note.read_bytes(), original)
        self.assertEqual(author_note.read_bytes(), original)
