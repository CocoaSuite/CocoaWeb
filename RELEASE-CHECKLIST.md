# Release gates

Candidate 0.9.0 — do not label production-ready until these gates pass.

- [x] Chromium smoke checks for quick actions, SEO and website diagnostics, and simulated tablet dialog.
- [ ] Run repository CI and resolve any failures.
- [ ] Browser HTTPS, offline service worker/update, storage persistence, project recovery and migration tests.
- [ ] Real iPad Safari / installed PWA in landscape and portrait, Pencil and keyboard, Files open/save, safe areas.
- [ ] Windows installer and packaged app on clean Windows 11; native open/save, GitHub networking, uninstall, signing/SmartScreen and update strategy.
- [ ] Security audit of project imports, DOM/CSS rendering, export runtime, IPC and credential handling; test malformed files and resource limits.
- [ ] Live GitHub integration with narrowly scoped test token and dedicated repositories; confirm project privacy, conflict recovery and Pages deployment.
- [ ] Accessibility review, performance and large-project tests; Safari and Firefox regression tests.
- [ ] Choose license, support contact, privacy notice and public beta messaging.
- [ ] Enable Pages, run manual deployment and validate the live URL. Build Windows installer, verify hashes, sign if available, and only then attach to a beta release.
