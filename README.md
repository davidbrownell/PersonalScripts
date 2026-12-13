**Project:**
[![License](https://img.shields.io/github/license/davidbrownell/PersonalScripts?color=dark-green)](https://github.com/davidbrownell/PersonalScripts/blob/master/LICENSE)

**Development:**
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![GitHub commit activity](https://img.shields.io/github/commit-activity/y/davidbrownell/PersonalScripts?color=dark-green)](https://github.com/davidbrownell/PersonalScripts/commits/main/)

<!-- Content above this delimiter will be copied to the generated README.md file. DO NOT REMOVE THIS COMMENT, as it will cause regeneration to fail. -->

## Contents
- [Overview](#overview)
- [Installation](#installation)
- [Development](#development)
- [Additional Information](#additional-information)
- [License](#license)

## Overview
| Script | Description |
| --- | --- |
| `BackupOneDrive.py` | Archives pictures and videos from [OneDrive](https://https://onedrive.live.com/) to your local machine. |
| `CreateSelfSignedCert.py` | Creates a self-signed SSL certificate. |
| `CreateTriliumContainer.py` | Creates a [Trilium](https://github.com/TriliumNext/Trilium) docker container for a named instance. |
| `DeduplicateFiles.py` | Finds (and optionally removes) duplicate files within a directory. |
| `FindAgentVersions.py` | Finds `AGENTS.md` files within a directory and displays their versions. |
| `FindCopierTargets.py` | Finds [copier](https://copier.readthedocs.io/) targets within a directory and displays their template origin and version. |
| `FindPythonDependencyVersions.py` | Displays the version of a Python package in all `uv.lock` files found within repositories under a directory. |
| `ProcessRippedCDs.py` | Archives and encodes `.wav` files produced when ripping CDs to `.7z` and `.flac` files. See [ProcessRippedCDs.md](docs/ProcessRippedCDs.md). |
| `SubmitChanges.py` | Commits changes to files within one or more repositories and shepherds them to mainline via pull requests. |
| `UvAudit.py` | Upgrades Python dependencies with security vulnerabilities reported by `uv audit` and shepherds the change to mainline via a pull request. |

### How to use PersonalScripts
Run `uv sync`, run the scripts.

<!-- Content below this delimiter will be copied to the generated README.md file. DO NOT REMOVE THIS COMMENT, as it will cause regeneration to fail. -->

## Installation
No installation is required.

## Development
Please visit [Contributing](https://github.com/davidbrownell/PersonalScripts/blob/main/CONTRIBUTING.md) and [Development](https://github.com/davidbrownell/PersonalScripts/blob/main/DEVELOPMENT.md) for information on contributing to this project.

## Additional Information
Additional information can be found at these locations.

| Title | Document | Description |
| --- | --- | --- |
| Code of Conduct | [CODE_OF_CONDUCT.md](https://github.com/davidbrownell/PersonalScripts/blob/main/CODE_OF_CONDUCT.md) | Information about the norms, rules, and responsibilities we adhere to when participating in this open source community. |
| Contributing | [CONTRIBUTING.md](https://github.com/davidbrownell/PersonalScripts/blob/main/CONTRIBUTING.md) | Information about contributing to this project. |
| Development | [DEVELOPMENT.md](https://github.com/davidbrownell/PersonalScripts/blob/main/DEVELOPMENT.md) | Information about development activities involved in making changes to this project. |
| Governance | [GOVERNANCE.md](https://github.com/davidbrownell/PersonalScripts/blob/main/GOVERNANCE.md) | Information about how this project is governed. |
| Maintainers | [MAINTAINERS.md](https://github.com/davidbrownell/PersonalScripts/blob/main/MAINTAINERS.md) | Information about individuals who maintain this project. |
| Security | [SECURITY.md](https://github.com/davidbrownell/PersonalScripts/blob/main/SECURITY.md) | Information about how to privately report security issues associated with this project. |

## License
PersonalScripts is licensed under the <a href="https://choosealicense.com/licenses/MIT/" target="_blank">MIT</a> license.
