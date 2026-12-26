"""Offline selection checks: never invoke Claude or create evaluation results."""
import contextlib
import importlib.util
import io
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("eval_run", Path(__file__).parents[1] / "evals" / "run.py")
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)

class SelectionTests(unittest.TestCase):
    def test_invalid_selections_stop_before_side_effects(self):
        for args, message in [(["--cases", "why-ne"], "why-ne"), (["--arms", "ful"], "ful")]:
            with self.subTest(args=args), patch("sys.argv", ["run.py", *args]), patch.object(run.tempfile, "mkdtemp") as temp, patch.object(run, "plugin_copy") as plugin, patch.object(run, "ask") as ask, patch.object(run.os, "makedirs") as mkdir, contextlib.redirect_stderr(io.StringIO()) as err:
                with self.assertRaises(SystemExit) as exit:
                    run.main()
                self.assertEqual(exit.exception.code, 2)
                self.assertIn(message, err.getvalue())
                for mocked in (temp, plugin, ask, mkdir):
                    mocked.assert_not_called()

    def test_known_and_explicit_only_cases(self):
        cases = [{"id": "normal"}, {"id": "named", "only_when_named": True}]
        self.assertEqual(run.select_cases(cases, "", "none")[0], cases[:1])
        self.assertEqual(run.select_cases(cases, "named, normal", "full,light-start")[0], cases)
        with self.assertRaisesRegex(ValueError, "typo"):
            run.select_cases(cases, "normal,typo", "none")

if __name__ == "__main__":
    unittest.main()
