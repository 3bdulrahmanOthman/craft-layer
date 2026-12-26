#!/usr/bin/env python3
"""Temporary, privacy-minimizing Codex Hook probe for CraftLayer Phase 0.

The probe records event metadata outside the repository. It never persists prompt
text, command text, tool arguments, tool output, transcripts, or absolute paths.

The only blocking behavior is a harmless, exact-match test command:
    echo CRAFTLAYER_HOOK_DENY_PROBE

This is instrumentation for a smoke test, not a CraftLayer policy engine.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROBE_VERSION = "0.1.0"
MAX_INPUT_BYTES = 4 * 1024 * 1024
DENY_TEST_COMMAND = "echo CRAFTLAYER_HOOK_DENY_PROBE"
SAFE_TOKEN = re.compile(r"^[A-Za-z0-9_.:@/-]{1,100}$")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _hash_identifier(value: Any) -> str | None:
    if not isinstance(value, str) or not value:
        return None
    return hashlib.sha256(value.encode("utf-8", errors="replace")).hexdigest()[:16]


def _safe_label(value: Any, default: str = "unknown") -> str:
    if not isinstance(value, str):
        return default
    candidate = value.strip()
    return candidate if SAFE_TOKEN.fullmatch(candidate) else default


def _default_log_path() -> Path:
    override = os.environ.get("CRAFTLAYER_PHASE0_LOG")
    if override:
        return Path(override).expanduser().resolve()

    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA")
        root = Path(base) if base else Path.home() / "AppData" / "Local"
        return (root / "CraftLayer" / "phase0" / "hook-events.jsonl").resolve()

    state_home = os.environ.get("XDG_STATE_HOME")
    root = Path(state_home).expanduser() if state_home else Path.home() / ".local" / "state"
    return (root / "craftlayer" / "phase0" / "hook-events.jsonl").resolve()


def _is_within(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except (OSError, ValueError):
        return False


def _workspace_fingerprint(log_dir: Path, cwd: Any) -> str | None:
    if not isinstance(cwd, str) or not cwd:
        return None

    try:
        normalized = str(Path(cwd).expanduser().resolve()).casefold()
        salt_path = log_dir / ".workspace-salt"
        if salt_path.exists():
            salt = salt_path.read_bytes()
        else:
            salt = secrets.token_bytes(32)
            try:
                with salt_path.open("xb") as handle:
                    handle.write(salt)
                try:
                    salt_path.chmod(0o600)
                except OSError:
                    pass
            except FileExistsError:
                salt = salt_path.read_bytes()
        return hmac.new(salt, normalized.encode("utf-8", errors="replace"), hashlib.sha256).hexdigest()[:16]
    except OSError:
        return None


def _append_record(record: dict[str, Any], cwd: Any) -> bool:
    log_path = _default_log_path()
    if isinstance(cwd, str) and cwd and _is_within(log_path, Path(cwd)):
        return False

    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            log_path.parent.chmod(0o700)
        except OSError:
            pass

        record["workspace_fingerprint"] = _workspace_fingerprint(log_path.parent, cwd)
        encoded = (json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
        flags = os.O_CREAT | os.O_APPEND | os.O_WRONLY | getattr(os, "O_BINARY", 0)
        descriptor = os.open(str(log_path), flags, 0o600)
        try:
            os.write(descriptor, encoded)
        finally:
            os.close(descriptor)
        return True
    except (OSError, ValueError):
        return False


def _read_event() -> tuple[dict[str, Any], bool]:
    raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        return {}, True
    try:
        value = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}, False
    return (value if isinstance(value, dict) else {}), False


def _build_record(event: dict[str, Any], input_too_large: bool) -> dict[str, Any]:
    tool_input = event.get("tool_input")
    has_tool_input = isinstance(tool_input, (dict, list, str, int, float, bool))
    command = tool_input.get("command") if isinstance(tool_input, dict) else None

    return {
        "schema_version": 1,
        "probe_version": PROBE_VERSION,
        "timestamp_utc": _utc_now(),
        "host": "codex",
        "event_name": _safe_label(event.get("hook_event_name")),
        "session_id_hash": _hash_identifier(event.get("session_id")),
        "turn_id_hash": _hash_identifier(event.get("turn_id")),
        "tool_use_id_hash": _hash_identifier(event.get("tool_use_id")),
        "tool_name": _safe_label(event.get("tool_name")),
        "agent_type": _safe_label(event.get("agent_type")),
        "model": _safe_label(event.get("model")),
        "permission_mode": _safe_label(event.get("permission_mode")),
        "workspace_present": isinstance(event.get("cwd"), str) and bool(event.get("cwd")),
        "prompt_present": "prompt" in event,
        "tool_input_present": has_tool_input,
        "command_present": isinstance(command, str),
        "tool_output_present": any(key in event for key in ("tool_output", "tool_response", "tool_result")),
        "error_present": any(key in event for key in ("error", "tool_error")),
        "input_too_large": input_too_large,
        "raw_payload_persisted": False,
        "decision_requested": "record_only",
    }


def main() -> int:
    try:
        event, input_too_large = _read_event()
        record = _build_record(event, input_too_large)
        tool_input = event.get("tool_input")
        command = tool_input.get("command") if isinstance(tool_input, dict) else None
        is_deny_probe = (
            record["event_name"] == "PreToolUse"
            and record["tool_name"] == "Bash"
            and isinstance(command, str)
            and command.strip() == DENY_TEST_COMMAND
        )

        if is_deny_probe:
            record["decision_requested"] = "deny_harmless_probe"

        written = _append_record(record, event.get("cwd"))

        if is_deny_probe and written:
            response = {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": "CraftLayer Phase 0 harmless Hook-denial probe."
                }
            }
        else:
            response = {}

        sys.stdout.write(json.dumps(response, separators=(",", ":")) + "\n")
        sys.stdout.flush()

        if not written:
            print(
                "CraftLayer Phase 0 probe: trace was not written; no blocking decision was issued.",
                file=sys.stderr,
            )
        return 0
    except Exception:
        # A diagnostic probe must not destabilize the host if instrumentation fails.
        sys.stdout.write("{}\n")
        sys.stdout.flush()
        print("CraftLayer Phase 0 probe: unexpected instrumentation error.", file=sys.stderr)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
