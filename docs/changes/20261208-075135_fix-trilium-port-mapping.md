---
type: Change
title: Map Trilium host port to the container's default port
description: CreateTriliumContainer.py now publishes the requested host port to Trilium's default container port 8080 instead of rewriting config.ini to listen on the requested port.
resource: Scripts/CreateTriliumContainer.py
tags:
  - CreateTriliumContainer
  - Trilium
  - Docker
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-08T07:51:35-05:00 }
status: stable
---

# Summary

- `Scripts/CreateTriliumContainer.py` publishes the container with `-p 127.0.0.1:<port>:8080`, mapping the requested host port to the port Trilium listens on by default inside the container.
- Removes the start/stop/edit/start sequence that waited for Trilium to generate `config.ini` and set `[Network] port` to the requested port.
- Removes the now-unused `time` and `configupdater` imports, and the `configupdater` dependency from `pyproject.toml` and `uv.lock`.

# Motivation

Each container has its own network namespace, so every instance can listen on 8080 internally; only the host side needs a distinct port. Docker's port mapping provides that directly, which eliminates the dependency on Trilium's first-start file generation, the 60-second polling wait, an extra stop/start cycle, and the `configupdater` dependency.

# Compatibility

Containers created by the previous version of the script have `config.ini` set to listen on the requested port, which no longer matches the `8080` container-side mapping. Remove the `[Network] port` setting from `<data dir>/<name>/config.ini` (or set it to `8080`) before re-running the script for an existing instance.
