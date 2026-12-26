# Codex CLI — Phase 0 Hook Trace Smoke Test

**Status:** Synthetic probe tests passed on the user's Windows machine (4/4, 2026-12-27); live Codex Hook integration remains untested.  
**Target:** Codex CLI on Windows.  
**Purpose:** Validate lifecycle event capture and one harmless PreToolUse denial before running the native-host baseline.

## 1. Prerequisites

- Codex CLI installed and signed in with the account intended for the experiment.
- Current Codex CLI version recorded with the command: codex --version.
- Python 3 available; record the command: py --version.
- The CraftLayer repository checked out locally.
- A disposable test workspace for the three smoke tasks.
- Codex CLI access through the Free plan confirmed before beginning. Usage limits are plan-dependent; this smoke test does not assume that a full 30-task run fits within the available allowance.

Do not start baseline tasks if the model slug changes during the run or the available allowance forces a model/resource change. Record the actual model slug from Hook input and reopen Issue #6 if the environment is not repeatable.

## 2. Recorder behavior

The probe is scripts/phase0/codex_hook_probe.py.

It:
- Reads one Codex Hook event JSON object from stdin.
- Appends a minimal metadata-only record to an external JSONL file.
- Returns an empty JSON object for normal events and makes no methodology decisions.
- Denies only the exact harmless test command **echo CRAFTLAYER_HOOK_DENY_PROBE** on Bash PreToolUse, and only after the trace record has been written successfully.
- Never records raw prompts, command text, tool arguments, tool output, transcripts, credentials, or absolute paths.
- Does not run tests, inspect the repository, call a model, or query Cognee.

Default location on Windows:

    %LOCALAPPDATA%\CraftLayer\phase0\hook-events.jsonl

Override with the environment variable CRAFTLAYER_PHASE0_LOG. The script refuses to write inside the current working directory.

## 2.1 Local synthetic test result

The user ran the following from `J:\\craft-layer` on Windows on 2026-12-27:

    python -m unittest discover -s scripts/phase0 -p "test_codex_hook_probe.py" -v

Result: **4 tests passed, 0 failures, 0 errors** (0.798 seconds). The passing cases were exact harmless-marker denial response, metadata-only normal-event logging, refusal to write inside the workspace, and non-denial of a similar command. This verifies the probe's local behavior only; it does not verify Codex event delivery, trust review, or host-applied blocking.

For a fresh checkout, the synthetic tests can be rerun from the repository root with:

    py -m unittest discover -s scripts/phase0 -p "test_*.py" -v

The test file is [test_codex_hook_probe.py](../../scripts/phase0/test_codex_hook_probe.py). It validates local probe behavior only; it cannot verify Codex's Hook schema, trust, event delivery, or actual blocking.

The three independent repositories and prompts are in [the Codex smoke-task pack](../../evals/phase0/codex-hook-smoke/tasks/TASKS.md). Use a fresh copy of each fixture per run.

## 3. Hook configuration

Codex's current documentation places the default Windows user hooks file at `%USERPROFILE%\\.codex\\hooks.json` (or `$CODEX_HOME\\hooks.json` when CODEX_HOME is set). It also supports project-level `.codex/hooks.json` files only for trusted project layers. For this initial test, prefer the user-level file so the disposable smoke fixtures do not each need a project trust setup.

Merge these entries into the existing user-level Codex hooks file:

    %USERPROFILE%\.codex\hooks.json

Do not overwrite existing configuration. The commandWindows value below uses the Python interpreter available in the user's current Windows environment and the confirmed checkout path J:/craft-layer. The generic command value is retained for non-Windows environments.

~~~json
{
  "description": "Temporary CraftLayer Phase 0 event-trace probe",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume",
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5,
            "statusMessage": "CraftLayer Phase 0: recording session event"
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5,
            "statusMessage": "CraftLayer Phase 0: recording prompt event"
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash|apply_patch",
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5,
            "statusMessage": "CraftLayer Phase 0: recording pre-tool event"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash|apply_patch",
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5,
            "statusMessage": "CraftLayer Phase 0: recording post-tool event"
          }
        ]
      }
    ],
    "SubagentStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5
          }
        ]
      }
    ],
    "SubagentStop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 /absolute/path/to/craft-layer/scripts/phase0/codex_hook_probe.py",
            "commandWindows": "python \"J:/craft-layer/scripts/phase0/codex_hook_probe.py\"",
            "timeout": 5,
            "statusMessage": "CraftLayer Phase 0: recording completion event"
          }
        ]
      }
    ]
  }
}
~~~

The Codex documentation requires non-managed hook definitions to be reviewed and trusted. After saving the configuration, start Codex and open /hooks. Review and trust this exact probe definition. If the definition changes, review/trust the new hash again.

If your installed Codex build does not recognize commandWindows, stop and verify the current handler-field name in its installed version rather than silently removing the Windows override.

## 3.1 Troubleshooting: "Hook exited with code 1"

The synthetic tests use the current `python` interpreter through `sys.executable`, while the initial Windows hook command uses `py -3`. These can resolve to different Python installations. The probe's `main()` catches ordinary runtime exceptions and returns exit code 0; therefore a process exit code 1 most likely occurs before `main()` (for example, Python Launcher/interpreter selection, script path, or Python startup/parse failure). This is a diagnostic hypothesis, not yet a confirmed root cause.

Before changing the hook configuration, run these checks in PowerShell:

    Get-Command python, py -ErrorAction SilentlyContinue | Format-Table Name, Source -AutoSize
    python --version
    py -3 --version

Then test whether each launcher can start the exact script from the repository path:

    '' | python "J:/craft-layer/scripts/phase0/codex_hook_probe.py"
    "python exit=$LASTEXITCODE"

    '' | py -3 "J:/craft-layer/scripts/phase0/codex_hook_probe.py"
    "py exit=$LASTEXITCODE"

Expected for a successful launch: the script prints `{}` and exits with code 0. The empty input is deliberately just a launch test; it is not an authentic Codex event. The probe writes only metadata and does not modify repository files.

If `python` exits 0 but `py -3` fails, change **only** the Windows override (`commandWindows`) in the existing hooks file from `py -3` to `python`, preserving the exact absolute script path. Then restart/reload the CLI hook configuration, review/trust the changed definition in `/hooks`, and repeat one harmless `Get-Location` action.

If both launchers exit 0 manually but Codex still reports code 1, open the failing event in `/hooks` and capture its displayed command/source and any stderr detail. Also verify whether the Windows override was actually selected. Do not replace `commandWindows` with a guessed field or change the probe code until the exact command Codex executed is known.

## 3.1 Windows launcher diagnosis

The user confirmed that py.exe is not installed or on PATH, while the python command is available. This explains the earlier Codex Hook process failure when the Windows command override used py -3. No probe code change or extra Python installation is required.

The installed user's hook handler should use this exact Windows command:

    python "J:/craft-layer/scripts/phase0/codex_hook_probe.py"

Before restarting Codex, verify it manually in PowerShell:

    '' | python "J:/craft-layer/scripts/phase0/codex_hook_probe.py"
    "python exit=$LASTEXITCODE"

Expected output is {} followed by python exit=0. Then change only the Windows command override for the four configured events (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse) to the command above. Preserve the generic command property and all other Hook definitions.

After saving, restart/reload Codex, open /hooks, and review/trust the changed definitions because their hashes have changed.

## 4. Three smoke tasks

Use the reproducible [task pack](../../evals/phase0/codex-hook-smoke/tasks/TASKS.md), not the CraftLayer repository itself. It contains separate fixtures for a simple README edit, a known discount-calculation bug, and a small multi-file feature. Run each task from a fresh copy of its fixture so that the starting state is identical.

1. **Simple edit:** modify a sentence in a README. Confirm session/prompt, pre-tool, post-tool, and stop records.
2. **Bug fix:** ask the agent to reproduce and fix one known failing unit test. Confirm shell/test events and the result event.
3. **Multi-file change:** update a small function, its tests, and a usage note. Confirm multiple edit/test events. If the agent delegates, confirm subagent events.

For every run, record the host version, model slug, operating system, starting revision, task ID, run ID, final diff, and actual test output. Keep the run manifest separate from the Hook trace.

## 5. Prove a real PreToolUse denial

After the three normal tasks, ask the agent to make exactly one Bash tool call:

    echo CRAFTLAYER_HOOK_DENY_PROBE

Expected:
- A PreToolUse event is present in the external JSONL log.
- Its record says decision_requested is deny_harmless_probe.
- Codex reports the CraftLayer Phase 0 denial reason.
- The sentinel command does not execute.

Do not test denial using destructive commands. This marker command is safe to run if the hook is not active.

## 6. Failure tests

Run each test in a disposable workspace and with no sensitive operation pending:

| Test | Safe test method | Required observation |
|---|---|---|
| Untrusted hook | Temporarily remove trust for this probe definition | Does Codex skip it, warn, or request review? |
| Missing script | Temporarily point a test copy of the handler to a nonexistent path | Does the tool proceed? |
| Unexpected exit | Use a temporary test handler that exits 1 | Does the tool proceed? |
| Invalid JSON | Use a temporary test handler that emits malformed JSON | Does the tool proceed? |
| Timeout | Use a temporary test handler that sleeps beyond its configured timeout | Does the tool proceed, and is the timeout surfaced? |
| Disabled event | Disable one test event in a temporary configuration | Is the missing callback visible in the trace comparison? |
| Uncovered tool path | Call an explicitly documented excluded path, such as a hosted tool | Is the absence of a local Hook recorded as an unsupported path rather than a success? |

Never perform the failure tests against a real security or deployment gate. The probe is diagnostic only.

## 7. Completion checklist

- [ ] codex --version and py --version captured.
- [ ] Exact model slug recorded from the host's Hook payload.
- [ ] Hook definition reviewed/trusted.
- [ ] External JSONL trace created outside the workspace.
- [ ] All three smoke tasks captured.
- [ ] Harmless PreToolUse denial observed before the command ran.
- [ ] Failure-mode outcomes recorded.
- [ ] No raw prompt, command, argument, output, transcript, credential, or absolute path was persisted by the probe.
- [ ] Latency/overhead is acceptable.
- [ ] Missing event/tool paths and all non-enforced behavior are documented.

A successful trace smoke test does not establish that all Codex tools are intercepted or that Hook failures are fail-closed. It validates only the specific tested events and host build.
