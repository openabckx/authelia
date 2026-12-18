# abckx changelog

## [unreleased]

### Customization validation completed (#36)

- Record full merged-#34 Go/web regression, binary build and local runtime/template
  browser evidence. The Go gate accepts only the existing six upstream failures.
- Document short Go temporary paths and configured-origin browser probes to avoid
  false harness failures. No image rebuild, configuration or runtime change.
- Real inbox compatibility, spam placement and production rollout remain NOT MEASURED.

### Single customization guide and email molde (#34)

- Document the six deployed notification files at `abckx-v4.39.28-5`, their
  triggers, override loading, image/runtime split and first-login instructions.
  Explicitly distinguish that deployed ref from #31's newer SMTP subject hook.
- Add an opt-in neutral HTML/TXT base pair and offline brand-token expander.
  Generate a complete external template directory and mount/select it at runtime;
  no image rebuild, default-template change or core patch is required to use it
  with an existing branding-capable image. The current Dockerfile does not install
  the helper/bases automatically. The generator never overwrites an existing path.
- Rollback: restore the previous template directory/path and restart. Sent mail
  cannot be recalled. Real inbox rendering, spam placement, production rollout
  and rollback duration: NOT MEASURED.

### Complete PT-BR security email copy (#27)

- Rebuild to receive the six template overlays with translated runtime titles,
  event fragments, detail labels/categories, PT-BR buttons and a lighter 600px card.
  Unknown future values and user descriptions remain unchanged. Security URLs,
  one-time codes, IP context and runtime footer controls are preserved.
- Set `ABCKX_EMAIL_SUBJECT_PT_BR=true` and restart to translate SMTP `{title}`.
  Unset/false keeps upstream subjects; the configured subject prefix is unchanged.
  This isolated hook does not change filesystem notifier subjects or core events.
- Rollback: unset subject opt-in and restore the previous template directory/image
  digest. Sent mail cannot be recalled. Spam placement, real mail-client rendering
  and rollback duration: NOT MEASURED. Neo-dev/tester owns deployed inbox checks.

### Fork patch inventory (#22)

- Replace the agent guide with a short English entry point to fork-standard and current coder/reviewer identities.
- Inventory every changed path outside `abckx/`, including footer, accent, background, notification and asset routes.
- Reject unlisted paths in fork CI against the full upstream mirror history; document existing non-thin patches for follow-up.
- No image rebuild, runtime setting or product behavior change. Rollback: revert this docs/CI change.
- Production behavior, CI history-fetch overhead and rollback duration: NOT MEASURED.

### Image operator documentation (#25)

- Add a short fork README entry point and the neo-dev-owned operations manual,
  including Redis, file-backed secrets, UID 1000 permissions and local assets.
- Preserve the upstream README and LICENSE/NOTICE. Document release/SHA tags,
  current partial email localization, daily reviewed upstream sync and the
  pending #22 patch manifest. No image rebuild or runtime change is required.
- Correct the manual's SMTP startup-check exception, authenticator naming and
  SQLite backup advice against current source. Deployment, real inbox delivery
  and backup/rollback duration: NOT MEASURED. Rollback: revert these docs.

### Full fork PR unit coverage (#18)

- Run upstream's full Go unit command with atomic coverage/race detection and
  all fork packages, not just branding packages. Retain the full web unit suite,
  typecheck, contracts and source builds. Run in UTC and ratchet six exact known
  upstream timezone failures against JSON results per neo-dev's #18 decision:
  new failures and stale entries fail the job; no tests are skipped or core patched.
- Cache pnpm store alongside Go caches and report required validation scope and
  result in the workflow summary. The existing 25-minute job budget is unchanged.
- No image rebuild or runtime setting changes needed. Rollback: revert workflow
  changes. Live CI cache savings/runtime and rollback duration: NOT MEASURED.

### Reviewed upstream release sync (#17)

- Add daily/manual master-mirror and stable-release merge checks, with explicit
  read-only fork CI before a sync PR. No automated merge, image or deployment.
- Workflow changes stop all pushes and create a manual-sync issue; conflicts and
  failed CI report affected files. Retries reuse candidates/PRs/issues.
- Activation requires neo-dev's org admin to make `abckx` default and allow
  token-created PRs. No new secret. Image operators need no rebuild/config change.
- Rollback: disable/revert the sync workflow. Live schedule, token permissions
  and rollback duration: NOT MEASURED.

### Local portal background (#16)

- Rebuild to receive the opt-in local background feature. No default wallpaper
  is shipped; only official company artwork belongs in the runtime asset path.
- Mount the company's PNG at `/abckx/assets/background.png` and enable
  `AUTHELIA_BRANDING_BACKGROUND_IMAGE=true`; unset/false preserves upstream.
  Missing files keep the plain background. No remote URL or CSP relaxation.
- `AUTHELIA_BRANDING_BACKGROUND_OPACITY` (0..1, default 0.25) and
  `AUTHELIA_BRANDING_BACKGROUND_BLUR` (0..20 px, default 0) are runtime settings.
  Invalid values refuse startup. Login-stage cards keep an opaque theme surface.
- Image smoke exercises plain default/mounted fixture/override/missing/disabled and all
  themes. Rollback: disable the flag and restart or restore the previous digest.
  Production rendering and rollback duration: NOT MEASURED.

### Runtime portal accent (#15)

- Set `AUTHELIA_BRANDING_PRIMARY_COLOR` / `branding.primary_color` to a quoted
  `#RRGGBB` value. Invalid values refuse startup; empty/unset keeps upstream themes.
- One nonce-authorized runtime style sets primary, focus ring and automatic AA
  foreground for buttons/links/Settings in light/dark/grey/oled. No core behavior
  or dependencies change. Operators still check accent-text/background contrast.
- Rebuild the image once to install the feature; later color changes need only a
  restart. Rollback: unset the variable/YAML value and restart (NOT MEASURED).
- Image Playwright smoke verifies computed colors and real Settings login at
  390×844 with unchanged CSP and a clean browser console.

### Branded security notifications (#14)

- Ship six PT-BR notification overrides with the upstream table/Outlook layout,
  security warnings, revocation links and runtime footer controls. No core change.
- The image defaults `AUTHELIA_NOTIFIER_TEMPLATE_PATH` to `/abckx/templates/`.
  Rebuild the image. Operators can override that path for their own templates.
- Set `ABCKX_EMAIL_LOGO_URL` to an absolute HTTPS logo URL. Unset/empty shows a
  text header only. Set `ABCKX_EMAIL_ENV_BANNER` for a visible environment band
  and first plain-text line; unset/empty omits it. Neither has a hardcoded host.
- Runtime titles/subjects, event fragments and detail keys remain in the core's
  language. Static prose is Brazilian Portuguese. Sent mail cannot be recalled.
- Rollback: restore the previous image digest, or use an upstream/custom template
  directory. Mail-client compatibility and rollback duration: NOT MEASURED.

### Official portal logo and favicon (#6)

- Ship the official iAvançada PNG and multi-resolution favicon through the
  existing `abckx/assets/` overlay. Rebuild the image to receive these defaults;
  operator-provided `AUTHELIA_SERVER_ASSET_PATH` directories still take precedence.
- Preserve upstream portal themes and all core/authentication behavior. Custom
  colors are excluded by the scope decision and tracked upstream in #11862/#8839.
- Pin the official source digests in offline regression tests and document
  source provenance and rollback in `abckx/assets/README.md`.

## [nao lancado]

### Image frontend regression (#7)

- Include only the public `web/.env.production` template after the environment
  exclusions. Keep local and deployment `.env` files outside the build context.
- Reject generated portal output containing `%VITE_BASEPATH%` during image build.
- Run pinned Playwright/Chromium against the actual image before publication.
  Require visible username/password fields, no browser errors or Router basename
  warnings, and no unresolved basename placeholder in served bundles.
- Operators must rebuild the image; no runtime configuration change is required.
  Image publication remains conditional on the complete smoke passing.

### Fork CI and source-built image (#3)

- Build the portal and Go binary from the fork source with upstream build stages
  and hardening flags. Keep the pinned upstream runtime base and asset overlay.
- Run as UID/GID 1000 by default. Bind-mounted storage must be writable by that
  identity; startup does not change host ownership.
- Derive the GHCR owner from the repository owner. Pin workflow actions by SHA.
  Build and smoke-test PR images without publication. Publish the tested image
  only for `abckx` pushes and `abckx-v*` tags, with the build version in the binary.
- Add fork PR typecheck, complete portal tests, Go branding-package tests and
  source builds. Add build-contract regression tests and a real-runtime HTML
  smoke with temporary local configuration.
- Guard upstream-only CodeQL, contributors, commentary, labels and scorecard
  jobs. Keep both SLSA files unchanged per the PO scope decision. No core changes.
- Tag, release and shared-dev validation remain resident-owned. Image smoke is
  configured in Actions because the local workstation has no Docker daemon.


### Runtime footer branding (#1)

- Add `branding.text` / `AUTHELIA_BRANDING_TEXT` and `branding.url` /
  `AUTHELIA_BRANDING_URL` to the normal runtime configuration pipeline.
- Unset text preserves the upstream footer and its translated portal wording.
  Explicitly empty text hides the branding. Custom nonempty text without a URL
  is plain text. A URL must be absolute HTTPS, with a hostname and no credentials;
  invalid configuration prevents startup. Set text when overriding the URL.
- Portal layouts share `Brand`; server-rendered HTML carries escaped configuration
  attributes. All three built-in notification types support custom branding in
  both HTML and plain text. Custom notification templates remain operator-owned;
  they can access the `branding` template function.
- Privacy policy links remain visible when branding is hidden. Product names in
  page titles, manifest metadata and privacy consent wording are not footer
  branding and are unchanged. `LICENSE` and `NOTICE` are unchanged.

Example Compose environment (requires a binary/image built from this branch;
changing these values afterwards needs only a restart, not a frontend rebuild):

```yaml
environment:
  AUTHELIA_BRANDING_TEXT: 'Desenvolvido por abckx'
  AUTHELIA_BRANDING_URL: 'https://abckx.com.br'
```

To hide the footer, set `AUTHELIA_BRANDING_TEXT: ''`. To restore upstream
behavior, remove both variables and any `branding` YAML overrides, then restart.
Already delivered notification emails cannot be changed by a rollback.

Validation: targeted config/env, URL validation, server escaping and notification
tests pass; portal Brand tests pass (9/9). Full web units pass on baseline
(1588 tests) and feature (1593 tests). All 36 canonical Go unit packages complete
on both revisions with identical failures in `TestNewOAuth2DeviceCodeSessionFromRequest`
and `TestWebAuthnCredential`, pre-existing and unrelated; no new failure appears.
Builds, typecheck and local HTML/notification smoke pass. Docker/browser integration
suites and production deployment are not part of this local validation.
