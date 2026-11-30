<div align="center">

<img src="packaging/msix/Assets/AppIcon_512x512.png" alt="FileFlow Studio logo" width="112" />

# FileFlow Studio

**An offline file and document toolkit for Windows: batch rename, PDF, Office, OCR and images, with undo for every action.**

[![CI](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/ci.yml)
[![CodeQL](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/codeql.yml/badge.svg)](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/codeql.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![.NET 8](https://img.shields.io/badge/.NET-8.0-512BD4?logo=dotnet&logoColor=white)](https://dotnet.microsoft.com/download/dotnet/8.0)
[![Windows 10 | 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows&logoColor=white)](#requirements)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Download](#install) · [Features](#features) · [Build from source](#build-from-source) · [Contributing](CONTRIBUTING.md) · [Tiếng Việt](README.vi.md)

<img src="docs/store-assets/v3.2/01-rename-dark.png" alt="Batch rename with live preview" width="820" />

</div>

---

FileFlow Studio (formerly **BFR – Batch File Renamer**) started as a safe batch renamer and grew into a set of everyday file tools. Everything runs on your PC. Files are never uploaded, and every write is journaled so you can undo it, even if the app crashes or the power goes out halfway through.

## Why FileFlow Studio?

- **Offline.** No account, no telemetry, no server. Contracts, bank statements and ID scans stay on your disk.
- **Undo for everything.** A write-ahead journal records each step before it touches the disk. Interrupted runs are recovered on the next launch.
- **Fast.** Live preview of 100,000 files in about 0.3 s, checked by a performance gate in CI.
- **One app for the small jobs.** Rename, merge PDFs, OCR a scan, strip metadata, resize images, zip a folder.

## Features

| Area | What you get |
| :--- | :--- |
| **Batch rename** | Live preview with diff highlighting, drag-and-drop rule chain (find/replace, regex, numbering, insert, trim, case, Vietnamese/Unicode normalisation, extension, template), tokens such as `{exif.year}`, `{parent}`, `{n:3}` and hashes, conflict detection (duplicates, reserved names, `MAX_PATH`), and safe handling of swap chains like `A → B → A`. |
| **PDF Studio** | Merge, split, reorder, rotate, delete and extract pages on a thumbnail grid that handles 1,000+ pages. Compress, convert images ↔ PDF, render Markdown/TXT/CSV to PDF, password-protect (AES), watermark and add page numbers. Built on PDFsharp and PdfPig. |
| **Docs & OCR** | Offline OCR in English, Vietnamese, French and Simplified Chinese using the OCR engine built into Windows, exported as text, Markdown, DOCX or searchable PDF. DOCX/XLSX/PPTX → PDF, Office metadata cleaner, XLSX ↔ CSV/JSON. |
| **Files & images** | Organise into folders by template, duplicate finder (with quarantine), flatten folders, remove empty folders, change timestamps, strip GPS from JPEGs, convert and resize images, zip and unzip, checksums, treemap disk analysis. |
| **Automation** | Watch folders, multi-step workflows, "Continue with ▸" tool chaining, and the `bfr` command-line tool. |
| **Windows integration** | File Explorer right-click menu (out-of-process COM server), a context-aware radial menu (hold the middle mouse button or press a hotkey), banner notifications, light, dark and high-contrast themes. |
| **Languages** | English, Tiếng Việt, Français, 简体中文. |

<details>
<summary><b>More screenshots</b></summary>

| | |
| :---: | :---: |
| <img src="docs/store-assets/v3.2/02-pdf-studio-dark.png" alt="PDF Studio" /> | <img src="docs/store-assets/v3.2/03-home-dark.png" alt="Start page" /> |
| PDF Studio | Start page |
| <img src="docs/store-assets/v3.2/04-tools-dark.png" alt="All tools" /> | <img src="docs/store-assets/v3.2/06-pdf-stamp-light.png" alt="PDF watermark" /> |
| All tools | Watermarks and page numbers |

</details>

## Install

- **Microsoft Store:** [FileFlow Studio](https://apps.microsoft.com/detail/MTDStudio.BFR-BatchFileRenamer). This is the easiest way to get signed builds and automatic updates.
- **Portable / MSIX:** download from [Releases](https://github.com/hoangmanhtruong-dev/fileflow-studio/releases).
- **From source:** see [Build from source](#build-from-source).

> **About Pro.** The Store build has an optional one-time **Pro** add-on that funds development. It unlocks unlimited batch sizes, PDF security and watermarking, Office conversion, workflows, watch folders and the full CLI. All of the source code, including the Pro features, is in this repository under Apache-2.0. Single-file operations, rename, undo and the Explorer menu are free.

## Command line

The `bfr` CLI ships with the app and covers most tools. Every command that writes supports `--dry-run`, `--yes`, `--format json` and can be reverted with `bfr undo`.

```powershell
# Preview a rename without touching anything
bfr rename "D:\Photos" --preset "Photos by date" --dry-run

# Sort photos into Year\Month folders using EXIF dates
bfr organize "D:\Camera" --template "{exif.year}\{exif.month:00}" --to "D:\Sorted"

# Merge PDFs and convert an Office document
bfr pdf merge a.pdf b.pdf --out merged.pdf
bfr doc to-pdf report.docx

# Undo the last operation
bfr undo --last
```

Run `bfr --help` for the full list. Exit codes: `0` success, `1` bad arguments, `2` conflict/invalid name, `3` partial failure, `4` system error.

## Build from source

### Requirements

- Windows 10 (build 19041) or later, x64
- [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0). Test projects also run on newer SDKs.
- Optional: Visual Studio 2022 with the *.NET desktop development* workload

### Build, run, test

```powershell
git clone https://github.com/hoangmanhtruong-dev/fileflow-studio.git
cd fileflow-studio

dotnet build BatchFileRenamer.sln -c Release
dotnet run --project src/BFR.App -c Release

# Fast feedback loop: core logic and view models
dotnet test tests/BFR.Core.Tests
dotnet test tests/BFR.Presentation.Tests

# Everything (the shell tests need x64)
dotnet test BatchFileRenamer.sln -c Release -p:Platform=x64
```

### Package (MSIX + portable zip)

```powershell
pwsh -File packaging/msix/build-msix.ps1 -Configuration Release
```

Output goes to `artifacts/`. To sideload a local MSIX, create a development certificate with `packaging/dev-cert.ps1`. Never commit `.pfx` files; `.gitignore` already blocks them.

## Architecture

```mermaid
graph TD
    App["BFR.App<br/>WPF UI"] --> Pres["BFR.Presentation<br/>ViewModels"]
    Pres --> Core
    Cli["BFR.Cli<br/>bfr.exe"] --> Core
    Cli --> Docs
    Shell["BFR.Shell<br/>Explorer COM server"] -.->|named pipe| App
    App --> Docs["BFR.Documents<br/>PDF · Office · OCR"]
    App --> Media["BFR.Media<br/>images · audio · ONNX"]
    App --> Store["BFR.Store<br/>Store licensing"]
    Docs --> Core
    Media --> Core
    Core["BFR.Core<br/>rules · tokens · planner · journal · watcher"]
```

| Project | Role |
| :--- | :--- |
| `src/BFR.Core` | Platform-neutral logic: rename rules, token engine, conflict detection, topological rename planner, write-ahead journal and recovery, watch folders. Targets plain `net8.0`. |
| `src/BFR.Documents` | PDF (PDFsharp, PdfPig), Office (OpenXML, ClosedXML), Markdown and OCR pipelines. |
| `src/BFR.Media` | Image processing (WIC), on-device models (ONNX Runtime, Whisper.net). |
| `src/BFR.Presentation` | MVVM view models, independent of WPF so they can be unit tested. |
| `src/BFR.App` | The WPF desktop app. |
| `src/BFR.Cli` | The `bfr` command-line tool. |
| `src/BFR.Shell` | Out-of-process COM server for the File Explorer context menu. |
| `src/BFR.Store` | Microsoft Store licensing and in-app rating. |
| `tests/` | 1,100+ xUnit and FsCheck tests, UI tests, a performance gate (`BFR.PerfGate`), benchmarks and stability scripts (soak, chaos, kill-during-apply). |

More background is in [`docs/`](docs/): the [original spec](docs/batch_file_renamer_spec_v1.0.md), the [test guide](docs/TEST_GUIDE.md) and the release notes.

## Performance

These limits are enforced by `tests/BFR.PerfGate` on every CI run (reference machine: 12 threads, NVMe SSD).

| Scenario | Gate | Measured |
| :--- | ---: | ---: |
| Preview 10,000 files | < 300 ms | ~54 ms |
| Preview 100,000 files | < 3 s | ~292 ms |
| Memory, preview of 100,000 files | < 250 MB | ~73 MB |
| Rename 1,000 real files on SSD | < 30 s | ~1.1 s |

## Contributing

Contributions of any size are welcome: bug reports, translations, docs, tests and code.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).
2. Look for issues labelled [`good first issue`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/good%20first%20issue) or [`help wanted`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/help%20wanted).
3. For anything larger than a bug fix, open an issue to discuss it before you start.

Found a security problem? Do **not** open a public issue. See [SECURITY.md](SECURITY.md).

## Privacy

FileFlow Studio has no servers, accounts, ads or analytics. The only network requests are an optional update check and model downloads that you start yourself. Details: [PRIVACY_POLICY.md](PRIVACY_POLICY.md).

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) and [third-party notices](docs/THIRD_PARTY_NOTICES.md) for bundled components.

The name "FileFlow Studio" and its logo are not covered by the license. If you publish a fork, please give it a different name and icon.

<div align="center">
<sub>Made in Vietnam by MTD Studio and <a href="https://github.com/hoangmanhtruong-dev/fileflow-studio/graphs/contributors">contributors</a>.</sub>
</div>
