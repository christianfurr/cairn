---
id: CN-008
title: Deploy the landing page to Vercel
status: closed
priority: 2
type: chore
feature: 2026-08-24-v1
blocked_by: [CN-005]
files: [site/]
acceptance: A reachable URL serves the built page, and the owner knows the URL is public even though the repo is private.
assignee: 
created: 2026-08-24
closed: 2026-08-24
---

Authorized explicitly. Worth restating that a Vercel URL is guessable and indexable unless SSO-gated, so a private repo gains a public front door.

## Notes

- 2026-08-24 Live at https://cairn-makashi2021s-projects.vercel.app. Vercel Authentication was on by default and gated the URL behind a login wall; disabled it so the page is actually reachable.
