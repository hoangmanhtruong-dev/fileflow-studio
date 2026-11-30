# Security Policy

FileFlow Studio renames, rewrites and deletes files, opens untrusted PDFs and Office documents, and installs a File Explorer extension. We take security reports seriously.

## Supported versions

| Version | Supported |
| :--- | :---: |
| 3.3.x (latest) | ✅ |
| < 3.3 | ❌ (please update) |

## Reporting a vulnerability

**Please do not open a public issue for security problems.**

Report them privately through [GitHub Security Advisories](https://github.com/hoangmanhtruong-dev/fileflow-studio/security/advisories/new). Please include:

- the affected version and how it was installed (Store, MSIX or portable)
- steps to reproduce, or a proof-of-concept file
- the impact you expect (data loss, code execution, privilege escalation, path traversal, and so on)

What to expect:

- an acknowledgement within **7 days**
- an assessment and a planned fix timeline within **30 days**
- credit in the release notes once a fix ships, unless you prefer to stay anonymous

## Especially in scope

- Data loss or corruption that bypasses the journal or undo
- Path traversal or writes outside the folders the user selected (e.g. from ZIP files or workflows)
- XXE, zip bombs or crashes from crafted PDF, Office or image files
- Issues in the COM shell extension, named-pipe IPC or the radial-menu mouse hook
- Any unexpected network traffic
