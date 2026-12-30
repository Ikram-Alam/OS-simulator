from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import TERMINALS


class StartupWithoutWinptyTests(unittest.TestCase):
    def test_backend_starts_when_winpty_is_unavailable(self):
        session = TERMINALS.get("windows")
        self.assertIsNotNone(session)
        if session is None:
            self.fail("Windows terminal session was not initialized")

        with patch.dict(sys.modules, {"winpty": None}), patch.object(
            session, "_command", return_value=["powershell.exe"]
        ):
            session.ensure_started()

        self.assertIsNone(session.pty)
        self.assertIn("[terminal unavailable]", session.buffer)


if __name__ == "__main__":
    unittest.main()
