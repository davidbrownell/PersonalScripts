---
type: Change
title: Add CreateTriliumContainer script
description: New Scripts/CreateTriliumContainer.py creates a named, per-port Trilium Docker container with its own data directory and configures it to restart automatically.
resource: Scripts/CreateTriliumContainer.py
tags:
  - CreateTriliumContainer
  - Trilium
  - Docker
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-02T10:19:48-05:00 }
status: stable
---

# Summary

- `Scripts/CreateTriliumContainer.py` takes an instance name, a root data directory, and a port, then:
  - Displays the settings and prompts for confirmation (skipped with `--yes`).
  - Removes any existing `trilium-<name>` container, pulls `triliumnext/trilium:<version>` (`--trilium-version`, default `latest`), and creates the container with `<data dir>/<name>` mounted at `/home/node/trilium-data` and the port published on `127.0.0.1` only.
  - Starts the container so Trilium generates `config.ini`, stops it, sets `[Network] port` to the requested port, and restarts it.
  - Sets the container's restart policy to `unless-stopped`.
- The instance name is validated so it is usable as both a directory name and part of a Docker container name.
- `pyproject.toml` adds `configupdater`, `plumbum`, and `rich` as dependencies, adds `pytest` and `pytest-cov` as dev dependencies, and adds `Scripts` to the pytest `pythonpath`.

# Motivation

Running several independent Trilium instances (e.g. general, work, school) side by side requires each to have its own container, data directory, and port. The container maps the host port to the same port inside the container, so Trilium's own `config.ini` must listen on that port; Trilium only creates that file on first startup, which forces the start/stop/edit/start sequence. `configupdater` is used so the edit preserves the rest of the file's formatting and comments.

# Compatibility

No breaking changes; this is a new script. Re-running it for an existing name replaces the container but keeps the data directory.
