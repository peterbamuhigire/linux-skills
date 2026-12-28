# Guided development workstation

Use for "set up my workspace", moving to a new disk or rebuilding a development machine. Start with discovery. Never run server bootstrap steps just because someone wants local development.

## Reusable prompt

> Inspect my workstation and existing repositories first. Set up a resumable development, AI engineering, research and publishing workspace. Confirm the account and target volume, offer the stack below, then let me select repositories by group. Reuse my answers. Show the proposed changes, estimated storage, privileges and exclusions. After I approve the scope, complete routine work autonomously. Preserve local changes and settings. Use isolated demo services, leave migrations to me, and verify each result. Record failures, continue independent work and give me a private report and safe rerun commands.

## Intake in two rounds

1. Inspect OS, architecture, identity, elevation, filesystems, free bytes, existing runtimes, package managers, services, listening addresses, cache overrides, project roots and Git remotes. Offer a writable development volume with headroom for archives, extraction and builds. Ask together for missing choices: root, GitHub owner and organizations, desired stack presets or overrides, domain suffix, permitted background services and storage ceiling. Honor choices already supplied.
2. Verify the connector separately from local Git. Check the login with `gh api user --jq .login`. If missing or wrong, ask the user to sign in to the intended account using `gh auth login --hostname github.com --web` or switch an existing account. Let them complete browser verification privately. Never copy codes, print tokens, embed secrets in URLs or reuse an assistant credential. Offer SSH if preferred. Verify read access to a selected private origin with noninteractive `git ls-remote`. Continue local inventory while blocked. Never infer an empty account from an access failure.

Retrieve all pages of accessible repositories with `gh api --paginate '/user/repos?per_page=100'`. Keep only owner/name, visibility, pushed_at, archived flag and default branch in a private inventory. Check organization scope. Inspect top-level manifests without running code. Present each group separately in one compact selection sheet with names, counts, last push, approximate sizes, existing paths and unknowns.

| Group | Choice per group |
| --- | --- |
| Skills and engines | All, selected names or none. Ask whether to exempt from age limits |
| SaaS and business apps | Names, demo mode, local host pattern |
| Mobile | Names and required devices |
| Websites and Astro | Explicit full names only |
| Research, books, documentation | Select independently for each |
| Libraries, utilities, unclassified | Select independently, resolve uncertain sites before cloning |

Offer all eligible, last N hours, named exceptions or none per non-site group. Ask what "touched" means. Offer last push in UTC and freeze the cutoff for this run. Explicit exclusions win, then the website allowlist, then selection and age. An age exception never expands the site list. Hold unknown dates unless explicitly exempt. Show the resulting list before fetching. No answer means pending. Preserve exact names and detect case and owner collisions.

## Default stack to offer

- Core: Git, LFS, GitHub CLI, terminal, PowerShell 7, VS Code, 7-Zip, ripgrep, jq, curl and mkcert.
- Web: individual Apache 2.4, PHP 8.4, Composer, Xdebug, MySQL 8.4 LTS, database GUI, managed Node LTS, npm, pnpm and TypeScript. Check bcmath, curl, fileinfo, gd, intl, mbstring, mysqli, openssl, pdo_mysql, sodium, zip and XML against Composer requirements.
- Android is mandatory on every development PC, including when no mobile repository is selected. Android Studio is optional. Read Gradle wrappers, version catalogs and framework manifests before adding more JDKs, Flutter, containers or virtualization.
- Research and publishing: Python 3.13, pip, uv, isolated JupyterLab, pandas, NumPy, matplotlib, SciPy, Pandoc, MiKTeX, LibreOffice and Blender.
- Assistants: Codex and Claude Code, one canonical checkout per engine. Check current vendor specifications, existing manifests and registrations. Review hooks, inline skill hooks, commands, executable references and MCP permissions before enabling anything. Avoid duplicate names. Test a harmless invocation in each runner with user-approved data.

## Mandatory Android baseline

Install and verify the Android SDK command-line tools, platform-tools (including adb), a supported JDK (start with 17), a stable SDK platform and matching build-tools on every development PC. This is independent of GitHub login, chosen groups and the repository age filter. Respect explicit user restrictions and report any missing requirement as blocked. Offer Android Studio separately, especially when existing editors or JAD tools cover the workflow. Never infer IDE consent from the Android baseline.

Use the SDK manager's actual package list, including minor platform versions. Keep the SDK and Gradle cache on the development volume. Set ANDROID_HOME and verify it resolves to the installed SDK. Add platform-tools and the active command-line tools bin to the user PATH once. Use the supported CLI for the host. Obtain any required license acceptance from the user. Do not automatically enable virtualization, USB debugging or remote adb.

With no checkout, verify java -version, adb version, installed packages, an android.jar platform file and a working aapt2 version. With projects, inspect the wrapper, version catalog, compile SDK, Kotlin or Kotlin Multiplatform plugins and Java toolchain before adding missing versions side by side. Review wrapper provenance and build logic before running a local debug build. Record CLI and build outcomes separately. Leave release signing and publishing untouched.

## Execution and acceptance

Create Repos/{Skills,Engines,SaaS,Mobile,Websites/Astro,Research,Books,Libraries,Documentation,Utilities} plus Tools, SDKs, Databases, Python, Caches, Backups, Certificates, Logs, Scripts and Temp. Use the platform notes below. Keep a private checklist with planned, blocked, failed, installed and verified states. Record source, checksum, previous setting and rollback for each change. Prefer supported per-user installs and verified vendor releases. Check exact series before installing aliases. Never relocate system folders.

Check for matching origins across known roots. Skip existing clones and occupied paths. Stage incomplete downloads separately. For updates require a clean worktree, expected origin and tracked branch, then fast-forward only. Inspect README, AGENTS, CLAUDE, SKILL, plugin manifests, package scripts and CI before trusting installers. Never auto-run deployment or database scripts. Use lockfiles and project runtime constraints. Use npm ci for matching npm locks after reviewing lifecycle scripts. Keep Astro versions unchanged. Test builds and loopback development servers separately, then stop only processes started here.

Keep services on loopback. Use a unique local database and least-privilege identity per app, protected secrets outside Git and no production fallback. Check effective connections, queues, mail, payments, telemetry and webhook targets before boot. Discover the actual demo switch. Never invent one. Disable external effects and automatic migrations. No migrations, seeds or imports without separate permission. Serve only verified public roots, reject unknown hosts, check collisions, back up host mappings and ask before trust-store changes. Test resolution, TLS, HTTP, application identity and database readiness separately. A login page or placeholder does not prove demo functionality.

Generate reusable health, installation, clone, update, plugin sync/check, disk and service start/stop scripts. Verify versions by absolute path, imports with the intended interpreter, offline document conversions, build output and clean Git status. Record paths, URLs, test results, blockers and next checks in a private README, agent guides, installation report, inventory and plugin registry. Redact secrets and private source. Rerun discovery and require zero duplicate installs, registrations, hosts or clones. Roll back only changes recorded as yours. Never publish, push or deploy as part of setup.

## Regression scenarios

- Empty repository selection still requires the Android baseline. Declining Android Studio must not remove adb or SDK packages.

- Connector works but local login fails. Request interactive login once and continue independent work.
- A 72-hour filter includes the exact boundary. An older selected engine with an exemption passes. An unnamed website always fails.
- Two owners share a repository name. Keep both on hold until destinations are resolved.
- A dirty checkout, pre-existing host entry or occupied port survives a second run.
- A package script migrates on startup. Block launch and report the script privately.
- A disk runs low during extraction. Pause large transfers and preserve existing files.

## Platform procedure

Check /etc/os-release, uname -m, id, lsblk, findmnt, df -h and df -i. Confirm a persistent writable mount with executable files, working symlinks, correct UID ownership and sufficient inodes. Default to ~/Dev. Use this engine's distribution detection, package and service helpers for Debian/Ubuntu and RHEL-family hosts. Avoid replacing system Python, distro PHP or a live database. Use project environments and a user-managed Node runtime. Offer a native terminal, database GUI and TeX Live when desktop tools or MiKTeX are unsuitable. Skip desktop packages on headless hosts unless selected. Check KVM only when an emulator is needed. Never install Windows virtualization products on Linux.

Use user-scope cache variables for npm, pnpm store, Composer, pip, uv, Gradle, Android and optional NuGet. Respect XDG directories and existing shell startup files. Use a private service data directory, socket and port. Keep SELinux or AppArmor enforcing. Check access labels and systemd sandbox restrictions before moving data. Use a user service where available. Check getent hosts and resolver conflicts before changing /etc/hosts. Prefer .test for local names. Use mode 0600 for secret files and a user keyring where available. Never change SSH, firewall, sudoers or mandatory access controls to complete a local workstation setup.

## Evidence and review

Reviewed 2026-12-27. Recheck live CLI help and vendor support at each setup. [GitHub authentication](https://cli.github.com/manual/gh_auth_login), [pagination](https://cli.github.com/manual/gh_api), [repository metadata](https://docs.github.com/en/rest/repos/repos), [Codex skills](https://developers.openai.com/codex/skills/) and [Claude Code skills](https://code.claude.com/docs/en/skills) are rolling references. Publication dates and compatibility on the target host remain unverified until checked. The stack is a preference, not a certification.

## Optional offline selection check

From the engine root, run `python scripts/check_workspace_plan.py` for synthetic tests. Pipe a private JSON object into `python scripts/workspace_plan.py` for a read-only candidate list. Use Python 3.11 or newer. Review the output before cloning. No GitHub connection is used. Reconcile the classification with project evidence first. Keep input and output outside the engine.

```json
{
  "as_of": "2026-01-04T00:00:00Z",
  "hours": 72,
  "selected": {"Skills": ["demo/tool"]},
  "age_exempt": ["demo/tool"],
  "exclude": [],
  "sites": [],
  "repositories": [
    {"full_name": "demo/tool", "group": "Skills", "website": false, "pushed_at": null}
  ]
}
```
