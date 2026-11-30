# Contributing to FileFlow Studio

Thanks for your interest in FileFlow Studio! Bug reports, translations, docs, tests and code are all welcome. Issues and pull requests can be written in **English or Vietnamese**.

By taking part you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Ways to help

- **Report a bug.** Open an issue with the *Bug report* template. Include your Windows version, the app version (Settings → About), steps to reproduce, and the log if there is one (`%LocalAppData%\BatchFileRenamer\logs`). Remove anything private before you post it.
- **Suggest a feature.** Use the *Feature request* template and describe the problem before the solution.
- **Translate.** UI strings are in `src/BFR.App/Resources/Strings.<lang>.xaml` (`en`, `vi`, `fr`, `zh-Hans`). Fixes to existing languages and new languages are both welcome.
- **Write code or tests.** Look for [`good first issue`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/good%20first%20issue) and [`help wanted`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/help%20wanted).

For anything larger than a small fix, please **open an issue first** so we can agree on the approach before you put time into it.

## Development setup

Requirements: Windows 10 (19041+) x64 and the [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0).

```powershell
git clone https://github.com/<you>/fileflow-studio.git
cd fileflow-studio
dotnet build BatchFileRenamer.sln
dotnet run --project src/BFR.App
```

Run the tests that cover your change before opening a PR:

```powershell
dotnet test tests/BFR.Core.Tests            # rules, planner, journal
dotnet test tests/BFR.Presentation.Tests    # view models
dotnet test tests/BFR.Documents.Tests       # PDF / Office
dotnet test tests/BFR.Cli.Tests             # bfr CLI
dotnet test tests/BFR.Shell.Tests -p:Platform=x64
```

CI runs the full suite plus the performance gate (`tests/BFR.PerfGate`) and UI smoke tests.

## Ground rules for code

- **Never lose user data.** Any change that writes to disk must go through the journal (`BFR.Core`) so it can be undone and recovered after a crash. Add a test for the undo path.
- **Stay offline.** Don't add network calls, telemetry or third-party SDKs that phone home.
- **Check licenses.** New dependencies must be MIT, BSD, Apache-2.0 or similar, and must be added to [`docs/THIRD_PARTY_NOTICES.md`](docs/THIRD_PARTY_NOTICES.md). No AGPL or GPL dependencies. For example, PDFsharp is pinned to 6.2.x because 6.5+ is AGPL.
- **Keep `BFR.Core` platform-neutral.** No WPF or WinRT references there; UI logic belongs in `BFR.Presentation` view models, which should stay testable without WPF.
- **Keep the version in sync.** If you bump the version, update both `Directory.Build.props` and `BFR.Core.AppVersion.Current`. `VersionConsistencyTests` will fail otherwise.
- Follow the existing style of the file you're editing. Code comments may be in English or Vietnamese.
- Don't commit build output, certificates (`*.pfx`) or personal settings.

## Pull requests

1. Fork the repo and create a branch from `main` (`fix/…`, `feat/…`, `docs/…`).
2. Keep each PR focused on one change. Small PRs get reviewed faster.
3. Use [Conventional Commits](https://www.conventionalcommits.org/) for commit messages, e.g. `fix(pdf): keep bookmarks when merging`.
4. Fill in the PR template, link the issue, and add screenshots for UI changes (light and dark).
5. Make sure CI is green.

## License of contributions

FileFlow Studio is licensed under the [Apache License 2.0](LICENSE). By submitting a contribution you agree that it is licensed under the same terms (section 5 of the License), and that you have the right to submit it.
