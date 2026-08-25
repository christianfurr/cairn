---
id: CN-010
title: Serve the ledger over stdlib HTTP on localhost
status: closed
priority: 0
type: feature
feature: 2026-08-24-v2-serve
blocked_by:
files: [cairn]
acceptance: cairn serve binds 127.0.0.1, prints a URL, and GET /api/issues returns the parsed ledger as JSON.
assignee:
created: 2026-08-24
closed: 2026-08-25
---

ThreadingHTTPServer, not HTTPServer. A streaming SSE response on a single-threaded server blocks every other request.

## Notes

- 2026-08-25 Touched by the live update test.
- 2026-08-25 Verified live: GET / serves the page, /api/issues returns 16 issues, unknown routes 404, SSE streams keepalives. ThreadingHTTPServer was required; a single-threaded server would let one stream block every request.
