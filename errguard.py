#!/usr/bin/env python3

import subprocess
import sys

def explain_error(error_text, command):
    print("\n🧠 Asking GitHub Copilot CLI for help...\n")

    prompt = f"""
You are a senior DevOps mentor.

Explain this terminal error in simple language.

Include:
1. What happened
2. Why it happened
3. What the user did wrong
4. Step-by-step fix
5. How to avoid it next time

Command:
{command}

Error:
{error_text}
"""

    try:
        subprocess.run(
            [
                "copilot",
                "-p",
                prompt,
                "--allow-all",
                "--no-color"
            ],
            check=False
        )
    except FileNotFoundError:
        print("❌ Copilot CLI not found. Is it installed?")
    except Exception as e:
        print("❌ Failed to run Copilot CLI")
        print(e)


def main():
    if len(sys.argv) < 2:
        print("Usage: errguard <command>")
        sys.exit(1)

    command = sys.argv[1:]
    command_str = " ".join(command)

    print(f"▶ Running command: {command_str}\n")

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print(result.stdout)
    else:
        print("❌ Error detected!\n")
        print("🔴 Raw error output:\n")
        print(result.stderr)

        explain_error(result.stderr, command_str)


if __name__ == "__main__":
    main()

