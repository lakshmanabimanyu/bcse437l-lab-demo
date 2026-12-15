# BCSE437L Security Awareness Demo (Offline & Localhost Sandbox)

A **Security Awareness Sandbox** featuring a modern split-screen dashboard (`index.html`) that can be opened directly in any browser or launched via an isolated localhost CLI (`launcher.py`).

## Usage

### Option 1: Standalone Offline File
Open `index.html` directly in any modern web browser.

### Option 2: Isolated Localhost CLI (`launcher.py`)
Run the Python Standard Library launcher (binds strictly to `127.0.0.1:8080`):

```powershell
python launcher.py
```

Select a scenario (`1`–`4`) from the terminal menu to open `http://127.0.0.1:8080/?scenario=<choice>` and stream dummy audit logs to both the browser console and the terminal.

## Features

- **Two-Column Split-Screen Dashboard:**
  - **Left Sidebar (`#0F172A`):** Institutional security crest, glowing amber `OFFLINE SANDBOX — DUMMY TEST DATA ONLY` status pill, and a live **Client-Side Request & Payload Inspector Console** with `dummy_audit_log.txt` export.
  - **Right Workspace (`#F1F5F9` / `#0D9488`):** Quick-switch navigation bar (`01 Exam Portal`, `02 Scholarship`, `03 Internship`, `04 Placement Check`, and `Exit Session`) above an asymmetric scenario card.
- **4 Interactive Scenarios + Exit Screen:**
  - `01` Examination Portal (Hall Ticket & Seating Verification)
  - `02` Scholarship Portal (Merit Scholarship & Disbursement Verification)
  - `03` Internship Drive (Campus & Corporate Internship Fast-Track)
  - `04` Placement Verification (Final-Round Identity Verification with a purely static HTML+CSS webcam permission mockup)
- **Dual Audit Logging & Awareness Breakdown:**
  - Submissions are intercepted locally via `event.preventDefault()`, logged in the browser's inspector console, and posted to `/log` when served via `launcher.py`.
  - Displays an interactive 3-clue Red-Flag Awareness Breakdown after each dummy submission.
