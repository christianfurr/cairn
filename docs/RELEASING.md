# Release verification

Do not tag or publish automatically. Record a review of the actual checkout before a user
explicitly requests release publication. No release has been tagged by this implementation.

## Required local checks

```bash
python3 -m unittest discover -s tests -v
python3 ./cairn check
python3 ./cairn cycle
python3 ./cairn doctor --json
git diff --check
```

Optional browser tooling is a development dependency, never a CLI runtime requirement. With
Playwright 1.62.1 installed externally and its Chromium available:

```bash
node tests/dashboard-smoke.cjs
node tests/dashboard-workspace.cjs
# For a compatible installed Chromium:
CHROMIUM_PATH=/usr/bin/chromium node tests/dashboard-smoke.cjs
node tests/dashboard-workspace.cjs
```

The browser check uses a temporary repository, fake task data, and no model calls. It checks
ask/edits/all, persistence, document navigation, text safety, narrow viewport and page errors.

```bash
cd site
bun install --frozen-lockfile
bun run lint
bun x next typegen
bun x tsc --noEmit
NEXT_TELEMETRY_DISABLED=1 bun run build
bun run start --hostname 0.0.0.0 --port 3000
```

Internally request `/` and confirm HTTP 200 plus expected landing-page content. The website
build fetches fonts from fonts.googleapis.com and fonts.gstatic.com; keep TLS verification.
Record actual network failures rather than calling a mocked build production validation.

## Clean installation and support

Run `scripts/install.py` with a temporary user prefix and optional temporary skill destination,
repeat it, then check the installed executable and a fresh project workflow. Confirm unrelated
files and owner instructions are preserved. The unit suite covers these properties.

The implementation at 48b0f48 passed the Linux/macOS Python 3.12/3.13 matrix, browser checks
and website build in [GitHub Actions](https://github.com/christianfurr/cairn/actions/runs/47631303273). Future changes must retain that evidence.
Windows and network filesystems are unsupported. Supported Cairn writers coordinate through OS
locks. Independent clones, branches, raw external editors and unrelated agent launchers do not.

Real Claude authentication/permissions/cost behavior and second-agent integration require an
explicitly configured, authorized manual smoke test. Record them as unrun if unavailable. This
environment's fake-runner tests do not prove provider integration. A real user pilot remains a
separate gate for claims of usefulness. Keep real-provider and consenting-user gates open for outstanding evidence; do not infer live provider results from fake adapters.
