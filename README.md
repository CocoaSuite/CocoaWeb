# CocoaWeb 0.9 — public beta candidate

CocoaWeb is a visual website editor from CocoaSuite. One shared editor supports browser, Windows standalone and touch-optimized iPad PWA workflows. The official logo and DarkCocoa UI are retained.

## Getting started

- **Web:** serve `web/` over HTTPS. No account is needed for local editing and export.
- **iPad:** open the hosted editor in Safari and choose Share → Add to Home Screen. The tablet workspace uses floating panels and a compact animation timeline. This is a PWA, not an App Store app.
- **Windows:** install supported Node.js/npm, run `cd windows`, `npm install`, `npm start`. Run `npm run make:win` on Windows to generate an x64 Squirrel installer. The source is synchronized from `web/index.html`; the generated `windows/index.html` is ignored. No prebuilt or signed executable is included.

## Editor

Use the project menu to open a project or create a blank one. Select layers in the hierarchy or the viewport; use the inspector to modify styles and layout. Device controls edit responsive overrides. Components and variants, visual actions, motion and static CMS collections are available. Save an editable `.cocoaweb` backup and export a website ZIP for hosting. The project format remains version 2.

### Free placement (0.9.1)

Select **Free** (four-way arrow, next to the Select and Hand tools), then drag an element anywhere on the page. Dropping converts the element from its stack/grid into a page-relative absolute layer; no grid snapping is applied. **Design → Layout → Flow / Free on page** switches placement explicitly. Top and Left edit page coordinates, and desktop, tablet and mobile coordinates can be adjusted independently. Returning to Flow restores the previous container and placement styles when it still exists. Linked component internals and repeated CMS items must remain in their template; detach the component or move the collection container instead.

### 0.9 improvements

Ctrl/Cmd+K or **Quick actions** in the project/More menu searches commands, pages and layers. **Page settings / SEO** sets a title, description, language and noindex directive; exports include Open Graph title and description. **Website check** reviews generated pages for empty pages, H1 count, missing descriptions, unresolved internal links and image alt text. It is a diagnostic aid, not a complete accessibility/security/SEO audit. On iPad, these dialogs use large controls and do not permanently consume canvas space.

### GitHub publishing and synchronization

The existing Publish & Sync workspace is optional. Create a fine-grained personal access token scoped to only the intended repositories (Contents read/write, Pages read for deployment status). Use a private initialized repository for editable projects and a separate clean initialized repository for published sites. Set up GitHub Pages on the target branch/folder. Review each push/publish before applying; conflict checks reject stale projects and externally modified output. The token is session-only. No OAuth backend, automatic repository creation, collaborative merge or live database is included. **Never enter a broadly scoped token or open an untrusted project in this beta.**

## Release preparation

- `web/index.html` is the authoritative editor. `web/` is a static PWA package.
- `.github/workflows/ci.yml` runs browser smoke tests on push and PR.
- `.github/workflows/pages.yml` can be manually dispatched after configuring the repository's Pages source to GitHub Actions. No automatic public deployment is enabled.
- `.github/workflows/windows.yml` can be manually dispatched to build an unsigned installer artifact on Windows. It does not publish a release.
- See `RELEASE-CHECKLIST.md` and `SECURITY.md` before promoting a public release.

## Known limitations

The editor is a beta candidate. Browser DOM tests ran with Chromium via injected HTML; actual persistent storage, service-worker installation, live GitHub authentication/deployment, real iPad/Apple Pencil input, and Windows packaging/runtime remain unverified. Some complex responsive layouts, nested components, live CMS services, and forms require additional work. Local browser storage may be cleared or run out of space; export backups. The license is not yet selected by the owner; public source visibility is not a grant of an open-source license.
