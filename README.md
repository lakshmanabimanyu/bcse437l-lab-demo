# BCSE437L Security Awareness Demo (Offline Single-File Sandbox)

A self-contained, offline-capable **Security Awareness Sandbox** built into a single `index.html` file with embedded CSS and JavaScript—no Python server or external dependencies required.

## Usage

Open `index.html` directly in any modern web browser.

## Features

- **Two-Column Split-Screen Dashboard:**
  - **Left Sidebar (`#0F172A`):** Institutional security crest, glowing amber `OFFLINE SANDBOX — DUMMY TEST DATA ONLY` status pill, and a live **Client-Side Request & Payload Inspector Console** with `dummy_audit_log.txt` export.
  - **Right Workspace (`#F1F5F9` / `#0D9488`):** Quick-switch navigation bar (`01 Exam Portal`, `02 Scholarship`, `03 Internship`, `04 Placement Check`, and `Exit Session`) above an asymmetric scenario card.
- **4 Interactive Scenarios + Exit Screen:**
  - `01` Examination Portal (Hall Ticket & Seating Verification)
  - `02` Scholarship Portal (Merit Scholarship & Disbursement Verification)
  - `03` Internship Drive (Campus & Corporate Internship Fast-Track)
  - `04` Placement Verification (Final-Round Identity Verification with a purely static HTML+CSS webcam permission mockup)
- **Client-Side Inspection & Awareness Breakdown:**
  - Submissions are intercepted locally via `event.preventDefault()`—no network requests are made.
  - Displays an interactive 3-clue Red-Flag Awareness Breakdown after each dummy submission.
