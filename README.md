# ErrGuard 🔥

ErrGuard is a DevOps-focused command-line tool that helps you understand **terminal errors instantly** using **GitHub Copilot CLI**.

Instead of searching the internet when a command fails, ErrGuard captures the error and asks Copilot to explain:

* What happened
* Why it happened
* What you did wrong
* How to fix it (step by step)
* How to avoid the error next time

---

## 🚀 Why ErrGuard?

When learning DevOps, errors from tools like Docker, Git, or Kubernetes can be confusing and slow down progress.

ErrGuard turns those errors into **learning moments**, directly inside the terminal.

---

## 🧩 How It Works

You run your commands through `errguard` instead of directly in the terminal.

```bash
errguard docker build .
```

If the command succeeds, output is shown normally.

If the command fails:

1. ErrGuard detects the failure
2. Captures the error output
3. Sends the error and context to **GitHub Copilot CLI**
4. Copilot explains the issue in simple language

---

## 🤖 GitHub Copilot CLI Integration

ErrGuard uses the **new standalone GitHub Copilot CLI** in agent mode.

Internally, it runs a command like:

```bash
copilot -p "Explain why docker build failed because Dockerfile is missing" --allow-all
```

Copilot analyzes:

* The command that was run
* The error output
* The current project directory

And then provides a clear explanation and fix.

---

## 🧪 Example

Command run:

```bash
errguard docker build .
```

Error:

* Dockerfile was missing

Copilot explanation included:

* Root cause of the failure
* Common beginner mistakes
* How to create a Dockerfile
* How to avoid the issue in future builds

---

## 🛠️ Requirements

* Linux
* Python 3
* GitHub Copilot CLI
* GitHub account with Copilot enabled

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/errguard.git
cd errguard
```

Make the script executable:

```bash
chmod +x errguard.py
```

(Optional) Make it available globally:

```bash
sudo mv errguard.py /usr/local/bin/errguard
```

---

## ▶️ Usage

Run any command through ErrGuard:

```bash
errguard git push origin wrong-branch
errguard kubectl get pods
errguard docker build .
```

When an error occurs, Copilot CLI will explain it interactively.

---

## 📚 What I Learned

* How to integrate GitHub Copilot CLI into real workflows
* How Copilot CLI works as an agent using prompts
* Handling CLI authentication and permissions
* Adapting to tooling changes (deprecated extensions → new Copilot CLI)

---

## 🚀 Future Improvements

* Error history and logging
* Tool-specific hints (Docker, Git, Kubernetes)
* Colored output for better readability
* Optional auto-suggested fixes

---

## 🏁 Conclusion

ErrGuard demonstrates how GitHub Copilot CLI can be used beyond code completion — as a **real-time DevOps mentor** inside the terminal.

This project was built as part of the **GitHub Copilot CLI Challenge**.

---

Happy debugging 🚀

