---
type: Change
title: Document all scripts in the README and add ProcessRippedCDs instructions
description: The README overview table now lists every script in Scripts/, and docs/ProcessRippedCDs.md describes the end-to-end workflow for ripping, encoding, and archiving CDs with ProcessRippedCDs.py.
resource: README.md
tags:
  - Documentation
  - README
  - ProcessRippedCDs
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-13T15:25:28-05:00 }
status: stable
---

# Summary

- `README.md` adds overview table rows for `CreateTriliumContainer.py`, `DeduplicateFiles.py`, `FindAgentVersions.py`, `FindCopierTargets.py`, `FindPythonDependencyVersions.py`, `ProcessRippedCDs.py`, `SubmitChanges.py`, and `UvAudit.py`.
- Adds `docs/ProcessRippedCDs.md`, covering extraction with Exact Audio Copy, running `ProcessRippedCDs.py`, copying `.flac` output to the server and archives to S3, and the expected directory and file naming conventions.
- The `ProcessRippedCDs.py` README row links to the new document.

# Motivation

The README overview listed only `BackupOneDrive.py` and `CreateSelfSignedCert.py`, so most scripts were undiscoverable without reading `Scripts/`. `ProcessRippedCDs.py` depends on a manual ripping workflow and file naming conventions that the script itself does not explain; capturing those steps keeps the process repeatable.
