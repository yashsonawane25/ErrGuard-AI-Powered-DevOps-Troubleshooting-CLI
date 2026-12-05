# ErrGuard — AI-Powered DevOps Troubleshooting CLI

> **Status:** `Prototype CLI` — Lightweight Python 3 CLI wrapper (`errguard.py`) integrating standalone GitHub Copilot CLI; automated test suite not yet implemented (inspected commit `010df579ad`, `2026-02-06`).

ErrGuard is a lightweight Python 3 CLI wrapper (`errguard.py`) that executes a terminal command via `subprocess.run`, captures `stderr` when the command exits with a non-zero status code, and invokes the standalone GitHub Copilot CLI (`copilot -p <prompt> --allow-all --no-color`) to explain the error and suggest fixes directly in the terminal.

---

## Problem Statement

When working with DevOps tooling such as Docker, Git, or Kubernetes, cryptic command-line errors slow down debugging and force repeated context switching to search documentation. ErrGuard provides a single-command wrapper that intercepts failed command executions and forwards the command string and captured `stderr` to GitHub Copilot CLI with a structured DevOps mentor prompt.

---

## Implemented Features vs. Planned / Unverified

| Feature | Status in Repository | Notes |
| --- | --- | --- |
| **Command Execution Wrapper (`errguard.py`)** | Implemented | Uses Python standard library `subprocess.run(command, capture_output=True, text=True)` |
| **Zero-Exit Output Passthrough** | Implemented | Prints `result.stdout` when `returncode == 0` |
| **Non-Zero Error Capture & Copilot Invocation** | Implemented | Prints `result.stderr` and runs `copilot -p <prompt> --allow-all --no-color` |
| **Missing Binary / Exception Handling** | Implemented | Catches `FileNotFoundError` and generic exceptions when invoking `copilot` |
| **Error History & Logging** | Planned / Not implemented | Listed under Future Improvements |
| **Secret Redaction / Colored Output / Tool-Specific Hints** | Planned / Not implemented | Not present in `errguard.py` |
| **Automated Tests** | Not implemented | No test suite in repository |

---

## Architecture

The following diagram shows the exact execution flow implemented in `errguard.py`:

```mermaid
flowchart TD
  CLI["User Runs: errguard command"] --> CheckArgs{"Command args provided?"}
  CheckArgs -- "No" --> Usage["Print Usage and exit(1)"]
  CheckArgs -- "Yes" --> Exec["subprocess.run(command, capture_output=True, text=True)"]
  Exec --> ExitCheck{"returncode == 0?"}
  ExitCheck -- "Yes" --> PrintOut["Print result.stdout"]
  ExitCheck -- "No" --> PrintErr["Print result.stderr"]
  PrintErr --> Prompt["Build Mentor Prompt (command + stderr)"]
  Prompt --> Copilot["Run: copilot -p prompt --allow-all --no-color"]
```

---

## Technology Stack

- **Language:** Python 3 (standard library only: `subprocess`, `sys`)
- **AI CLI Dependency:** Standalone GitHub Copilot CLI (`copilot` binary in `PATH`)
- **Target OS:** Linux / macOS (or Windows with Python 3 and `copilot` CLI installed)

---

## Repository Structure

```text
ErrGuard-AI-Powered-DevOps-Troubleshooting-CLI/
├── errguard.py   # Single-file CLI entrypoint (74 lines)
└── README.md     # Project documentation
```

---

## Installation & Configuration

### Prerequisites

- Python 3
- Standalone GitHub Copilot CLI (`copilot`) installed, authenticated, and available on `PATH`
- GitHub account with active Copilot access

### Setup

```bash
git clone https://github.com/yashsonawane25/ErrGuard-AI-Powered-DevOps-Troubleshooting-CLI.git
cd ErrGuard-AI-Powered-DevOps-Troubleshooting-CLI
chmod +x errguard.py
```

Optional global installation:

```bash
sudo cp errguard.py /usr/local/bin/errguard
```

### Usage

Prefix any command with `errguard` (or `python3 errguard.py`):

```bash
errguard docker build .
errguard git push origin wrong-branch
errguard kubectl get pods
```

When a command fails, ErrGuard prints the raw `stderr` output and asks Copilot CLI to explain:
1. What happened
2. Why it happened
3. What the user did wrong
4. Step-by-step fix
5. How to avoid it next time

---

## Testing & Validation

No automated test suite exists in the repository. To manually validate basic CLI behavior in a safe local environment:

```bash
# 1. Verify syntax
python3 -m py_compile errguard.py

# 2. Verify argument validation (expected exit code 1)
python3 errguard.py

# 3. Verify success path
python3 errguard.py echo "hello errguard"

# 4. Verify failure path (requires authenticated copilot CLI)
python3 errguard.py ls /nonexistent-path-test
```

*(Runtime execution against `copilot` CLI was not verified in this documentation review.)*

---

## Existing Screenshots & Demos

No screenshots, terminal recordings, or demo assets are present in the inspected repository (`010df579ad`).

---

## Security Considerations

- **Least-Privilege Copilot Execution:** `errguard.py` invokes `copilot -p <prompt> --allow-all --no-color`. Review Copilot CLI permission flags before use in sensitive workspaces and restrict to read-only/interactive confirmation when only explanations are desired.
- **Sensitive Output Awareness:** Because the wrapped command string and captured `stderr` are passed to Copilot CLI, avoid wrapping commands whose arguments or error output contain API keys, tokens, passwords, or internal credentials.
- **Subprocess Invocation:** Passing `sys.argv[1:]` directly to `subprocess.run` avoids shell interpolation inside `errguard.py`.

---

## Troubleshooting

- **`Copilot CLI not found. Is it installed?`:** Verify `copilot` is installed and accessible on your `PATH` (`which copilot`) and that you have authenticated with GitHub Copilot CLI.
- **No explanation text shown after a failing command:** Some CLI tools write error messages to `stdout` instead of `stderr` (see [Known Limitations](#known-limitations)), resulting in an empty `Error:` block passed to Copilot.
- **Interactive commands appear to hang:** Because `subprocess.run(..., capture_output=True)` buffers output until completion, interactive commands or long-running `watch`/`logs -f` processes will not stream output in real time.

---

## Known Limitations

- **Captures `stderr` Only on Failure:** `explain_error(result.stderr, command_str)` ignores `result.stdout` when `result.returncode != 0`. Commands that emit diagnostics to `stdout` (such as certain linters, build tools, or Python tracebacks redirected to `stdout`) will not forward their error details to Copilot, nor is `stdout` printed to the user on failure.
- **No Streaming Output or Interactive TTY:** Output is buffered until the wrapped command exits, making ErrGuard unsuitable for interactive prompts or streaming logs.
- **No Automatic Secret Scrubbing:** Credentials appearing in CLI flags or error traces are forwarded verbatim.
- **No Packaging / `pyproject.toml`:** Installed manually via script copy rather than `pip install`.

---

## Future Improvements

- Forward both `stdout` and `stderr` (with truncation/tailing) when a command fails, and display `stdout` on failure.
- Add regex-based secret redaction (tokens, passwords, `Authorization` headers, URLs with credentials) before invoking Copilot CLI.
- Replace `--allow-all` with least-privilege / read-only Copilot CLI flags for pure error explanation.
- Add `pytest` unit tests mocking `subprocess.run` and verify exit code propagation (currently `errguard` exits `0` even when the wrapped command failed).

---

## Original Contributions & Upstream Attribution / License

- **Author:** Yash Sonawane (`yashsonawane25`), built for the GitHub Copilot CLI Challenge.
- **License:** No `LICENSE` file is currently present in the repository. Add an explicit open-source license (such as MIT) if intending external reuse.