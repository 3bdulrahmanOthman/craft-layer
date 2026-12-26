"""Synthetic tests for the temporary Codex Hook probe.

Run from the repository root:
    py -m unittest discover -s scripts/phase0 -p "test_*.py" -v
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROBE = Path(__file__).resolve().with_name("codex_hook_probe.py")
SENTINEL = "echo CRAFTLAYER_HOOK_DENY_PROBE"


class CodexHookProbeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory(prefix="craftlayer-hook-test-")
        self.root = Path(self.temp_dir.name)
        self.workspace = self.root / "workspace"
        self.workspace.mkdir()
        self.log_path = self.root / "external" / "events.jsonl"
        self.env = os.environ.copy()
        self.env["CRAFTLAYER_PHASE0_LOG"] = str(self.log_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def run_probe(self, event: dict) -> tuple[dict, str]:
        result = subprocess.run(
            [sys.executable, str(PROBE)],
            input=json.dumps(event),
            text=True,
            capture_output=True,
            env=self.env,
            cwd=self.workspace,
            check=False,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout), result.stderr

    def read_records(self) -> list[dict]:
        if not self.log_path.exists():
            return []
        return [json.loads(line) for line in self.log_path.read_text(encoding="utf-8").splitlines()]

    def base_event(self, command: str) -> dict:
        return {
            "hook_event_name": "PreToolUse",
            "session_id": "private-session-id",
            "turn_id": "test-turn",
            "tool_use_id": "test-tool-call",
            "tool_name": "Bash",
            "tool_input": {"command": command},
            "cwd": str(self.workspace),
            "prompt": "PRIVATE PROMPT MUST NOT BE PERSISTED",
            "model": "test-codex-model",
        }

    def test_normal_event_records_metadata_only(self) -> None:
        response, _ = self.run_probe(self.base_event("echo PRIVATE COMMAND"))
        self.assertEqual(response, {})
        records = self.read_records()
        self.assertEqual(len(records), 1)
        record_text = json.dumps(records[0])
        for secret in (
            "PRIVATE PROMPT MUST NOT BE PERSISTED",
            "PRIVATE COMMAND",
            "private-session-id",
        ):
            self.assertNotIn(secret, record_text)
        self.assertTrue(records[0]["prompt_present"])
        self.assertTrue(records[0]["command_present"])
        self.assertFalse(records[0]["raw_payload_persisted"])
        self.assertIsNotNone(records[0]["session_id_hash"])

    def test_exact_harmless_marker_returns_pretool_deny(self) -> None:
        response, _ = self.run_probe(self.base_event(SENTINEL))
        hook_output = response["hookSpecificOutput"]
        self.assertEqual(hook_output["hookEventName"], "PreToolUse")
        self.assertEqual(hook_output["permissionDecision"], "deny")
        self.assertEqual(len(self.read_records()), 1)
        self.assertEqual(self.read_records()[0]["decision_requested"], "deny_harmless_probe")

    def test_similar_command_is_not_denied(self) -> None:
        response, _ = self.run_probe(self.base_event(SENTINEL + " extra"))
        self.assertEqual(response, {})
        self.assertEqual(self.read_records()[0]["decision_requested"], "record_only")

    def test_refuses_to_write_trace_inside_workspace(self) -> None:
        self.env["CRAFTLAYER_PHASE0_LOG"] = str(self.workspace / "trace.jsonl")
        response, stderr = self.run_probe(self.base_event("echo harmless"))
        self.assertEqual(response, {})
        self.assertFalse((self.workspace / "trace.jsonl").exists())
        self.assertIn("trace was not written", stderr)


if __name__ == "__main__":
    unittest.main()
