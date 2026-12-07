# Customize a new fork instance

Use this guide for portal branding and notification overrides. For secure deployment,
SMTP, Redis, secrets and backups, use [OPERATIONS.md](OPERATIONS.md). No authentication
behavior changes are required to change a brand.

## Version boundary: image contents versus runtime settings

The inventory below is pinned to deployed `sso_authelia_ref`
`c6b758e742e4db56de69bdf802464dcda753c458`, tag `abckx-v4.39.28-5`.
It is a source-tree audit, not a claim that a newer image is deployed.
The branch also contains [PR #31](https://github.com/openabckx/authelia/pull/31),
which is **not in that deployed ref**. Inspect the selected image's source SHA before configuring new features.

| Baked into a built image | What the deployer sets at runtime |
|---|---|
| Compiled footer branding support, including the `branding` Go-template function | `branding.text` / `AUTHELIA_BRANDING_TEXT`; `branding.url` / `AUTHELIA_BRANDING_URL` |
| Compiled portal accent support | `branding.primary_color` / `AUTHELIA_BRANDING_PRIMARY_COLOR`, quoted opaque `#RRGGBB`; unset/empty retains upstream colors |
| Compiled local-background support, but no wallpaper | `branding.background_image` / `AUTHELIA_BRANDING_BACKGROUND_IMAGE` is a **boolean**, not a URL. Mount `background.png` in the asset directory. Opacity: `branding.background_opacity` / `AUTHELIA_BRANDING_BACKGROUND_OPACITY` (0..1, default 0.25). Blur: `branding.background_blur` / `AUTHELIA_BRANDING_BACKGROUND_BLUR` (0..20 px, default 0) |
| Official logo/favicon in `/abckx/assets/`, Dockerfile's default asset path | Mount company `logo.png` / `favicon.ico`; optionally select a complete asset directory with `server.asset_path` / `AUTHELIA_SERVER_ASSET_PATH` |
| Six PT-BR body overrides copied from `abckx/templates/` into `/abckx/templates/`; Dockerfile sets that default template path | `notifier.template_path` / `AUTHELIA_NOTIFIER_TEMPLATE_PATH` selects a mounted flat directory. `ABCKX_EMAIL_LOGO_URL` sets an absolute HTTPS logo URL; `ABCKX_EMAIL_ENV_BANNER` adds optional environment text |
| #31's newer body translations and thin `internal/notification/smtp_notifier.go` hook calling `subject_abckx.go` require a rebuilt/newer image | On an image **containing #31**, exact `ABCKX_EMAIL_SUBJECT_PT_BR=true` translates SMTP `{title}`. Unset/false preserves upstream subjects. This flag does nothing on deployed `c6b758e…` |
| SMTP subject-format support exists at both refs | `notifier.smtp.subject` / `AUTHELIA_NOTIFIER_SMTP_SUBJECT`, e.g. `[Example SSO] {title}`; sender: `notifier.smtp.sender` / `AUTHELIA_NOTIFIER_SMTP_SENDER` |

After installing an image with a feature, later runtime setting/mount changes need a
restart, not a frontend rebuild. Never edit generated portal bundles inside a container.
A new source template/image default requires rebuilding; an external override mount does not.

**Footer semantics:** unset `branding.text` uses the selected template's default.
Explicit empty text hides the footer. Nonempty text without a URL is plain text;
with an absolute HTTPS URL it is a link. Set text when setting a URL.
This applies to the portal and the provided email templates.

**Separate surfaces:** portal `primary_color` does not recolor existing emails.
Existing fork email product name/palette are template literals, not configuration keys.
Portal wallpaper is local; the email logo URL is fetched by the recipient's mail client.
Use an official asset hosted on your own HTTPS domain, without tracking query strings.
Blocked images must leave the product text readable.

**Language:** at the deployed ref, static email prose is PT-BR, but core titles,
event fragments/details and subjects can remain English. #31 maps known body
strings to PT-BR and optionally translates SMTP subjects. Unknown strings and
user descriptions remain unchanged. The subject hook does not change filesystem
notifier subjects, event payloads, or the configured prefix.

Final intranet colors and background artwork belong to
[intranet rebrand epic #151](https://github.com/inteligenciaavancada/intranet/issues/151),
owned by vscoder. Obtain approved values there; this guide deliberately supplies none.
The scoped Authelia App cannot read that private epic (API 404 during this audit).
All `example.com` values below are neutral placeholders, not intranet brand decisions.

## Notification inventory at the deployed ref

Only **three runtime types / six files** are loaded. Preserve exact case and suffix.
The provider explicitly loads these names in
[`internal/templates/provider.go`](../internal/templates/provider.go).

| Runtime type | Trigger and payload | Override files, relative to `notifier.template_path` |
|---|---|---|
| Event | Successful password reset or password change; TOTP method added/removed; WebAuthn credential added/removed. Shared `.Title`, `.DisplayName`, `.RemoteIP`, plus `.BodyPrefix`, `.BodyEvent`, `.BodySuffix`, `.Details` | `Event.html`, `Event.txt` |
| IdentityVerificationJWT | Password-reset initiation, including an invite implemented through that same reset endpoint. `.LinkURL`/`.LinkText` are the validation action; `.RevocationLinkURL`/`.RevocationLinkText` revoke it. Also title, display name, domain and originating IP | `IdentityVerificationJWT.html`, `IdentityVerificationJWT.txt` |
| IdentityVerificationOTC | Identity confirmation/session elevation before protected account-security operations, including TOTP/WebAuthn registration. Contains `.OneTimeCode`, domain, IP and revocation fields, not a validation link. An already elevated/skipped session may need no new email | `IdentityVerificationOTC.html`, `IdentityVerificationOTC.txt` |

**Register-device uses a one-time code, not a JWT link.** Password-reset confirmation
uses JWT. There is no separate runtime `RegisterDevice`, `PasswordChanged`, invitation,
or TOTP-added template. Event settings can disable individual event notifications.

Trace the actual triggers in `internal/handlers/handler_reset_password.go`,
`handler_change_password.go`, `handler_session_elevation.go`, `handler_register_totp.go`,
`handler_register_webauthn.go`, `handler_webauthn_credentials.go`, and
`internal/middlewares/identity_verification.go`. Payload structs live in
[`internal/templates/types.go`](../internal/templates/types.go).

The following is the complete template-file inventory in the relevant deployed
source directories. Each copy has the trigger of its runtime type above.

| Role | Exact source paths | How to use/override |
|---|---|---|
| Embedded defaults: Event | `internal/templates/embed/notification/Event.html`, `internal/templates/embed/notification/Event.txt` | Copy to the selected directory as `Event.html`/`.txt`; no binary patch needed |
| Embedded defaults: reset JWT | `internal/templates/embed/notification/IdentityVerificationJWT.html`, `internal/templates/embed/notification/IdentityVerificationJWT.txt` | Copy as `IdentityVerificationJWT.html`/`.txt` |
| Embedded defaults: elevation OTC | `internal/templates/embed/notification/IdentityVerificationOTC.html`, `internal/templates/embed/notification/IdentityVerificationOTC.txt` | Copy as `IdentityVerificationOTC.html`/`.txt` |
| Shipped fork overrides: Event | `abckx/templates/Event.html`, `abckx/templates/Event.txt` | Image copies these; replace with your complete mounted directory |
| Shipped fork overrides: reset JWT | `abckx/templates/IdentityVerificationJWT.html`, `abckx/templates/IdentityVerificationJWT.txt` | Same path selection; retain validation and revocation URLs |
| Shipped fork overrides: elevation OTC | `abckx/templates/IdentityVerificationOTC.html`, `abckx/templates/IdentityVerificationOTC.txt` | Same path selection; retain code and revocation URL |
| React-email generation sources | `internal/templates/src/emails/Event.tsx`, `internal/templates/src/emails/IdentityVerificationJWT.tsx`, `internal/templates/src/emails/IdentityVerificationOTC.tsx` | Source-build inputs, not runtime files. Prefer flat HTML/TXT overrides over editing these |
| No-preview generated examples | `examples/templates/notifications/no-preview/Event.html`, `examples/templates/notifications/no-preview/IdentityVerificationJWT.html`, `examples/templates/notifications/no-preview/IdentityVerificationOTC.html` | Optional HTML starting points; copy to the matching runtime name. Supply TXT too; no TXT examples here |
| Alternative example | `examples/templates/notifications/html_email_with_button_and_link.html` | Demonstrates JWT/link rendering, not an automatically loaded name. Adapt as `IdentityVerificationJWT.html`, never OTC |
| Rendered previews | `abckx/previews/Event.html`, `abckx/previews/IdentityVerificationJWT.html`, `abckx/previews/IdentityVerificationOTC.html` | Synthetic output for viewing only. Never install previews: their codes/URLs are fixtures |

The embedded pairs also have `.license` sidecars; they are metadata, not templates.
The shared React footer source is `internal/templates/src/components/Brand.tsx`.
The generator is `internal/templates/src/index.tsx`. No tracked
`internal/suites/templates/notification/` directory exists at this ref.
Suite PNG snapshots (`internal/suites/testdata/templates_event_snapshot.png`,
`templates_identity_verification_jwt_snapshot.png`, `templates_identity_verification_otc_snapshot.png`)
are test artifacts, not override templates.
At newer HEAD, `abckx/previews/PasswordChanged.html` is another Event preview,
not an additional loaded notification type.

Reproduce the inventory from this repository, not current upstream docs:

```sh
git ls-tree -r --name-only c6b758e742e4db56de69bdf802464dcda753c458 -- \
  internal/templates/embed/notification abckx/templates \
  internal/templates/src/emails examples/templates/notifications abckx/previews
```

### Override loading rules

- Use a flat directory containing the exact six runtime filenames, not subdirectories.
- Each missing file independently falls back to the **embedded default**. A partial
  new directory does **not** inherit missing files from `/abckx/templates/`.
- An existing unreadable or invalid template produces a load error. Restart to reload edits.
- HTML uses Go `html/template` with contextual escaping; TXT uses `text/template`.
- Files are parsed independently. Dropping `Base.html` alongside them does not create
  a shared include. Arbitrary filenames are not discovered.
- Keep code, validation/revocation URLs, IP and secrecy warnings. Do not turn typed
  OTC payloads into JWT payloads or insert real login tokens in previews.

## Reusable branded email molde

[`email-molde/base.html`](email-molde/base.html) and
[`email-molde/base.txt`](email-molde/base.txt) are the **one reusable base pair**.
The offline helper expands them into the six standalone files required by the
existing loader. It does not add a core template API or send mail.
Neither the helper nor bases are automatically installed by the current Dockerfile.

1. Copy [`brand.example.json`](email-molde/brand.example.json) outside the repository.
2. Fill its four tokens. Use only public brand information, never secrets.
3. Run the helper from the repository root, with a **new** output directory:

```sh
python3 abckx/email-molde/render.py --brand ./brand.json --output ./company-templates
```

| JSON token | Meaning |
|---|---|
| `product_name` | Header, logo alt text and default footer. Nonempty single-line text |
| `primary_color` | Opaque `#RRGGBB` heading and outlined-button border; not a portal setting |
| `logo_url` | Absolute HTTPS official logo URL, without credentials; empty string omits the image |
| `footer_url` | Absolute HTTPS default-footer link, without credentials |

These are **offline substitution tokens**, not new `AUTHELIA_*` environment variables.
`@@KIND@@` and `@@LOGO@@` are helper-owned expansion slots, not deployer inputs.
The helper rejects control characters, Go-template injection and malformed brand values;
it escapes HTML tokens and refuses to overwrite an existing output path.
Generated files are UTF-8/CRLF. The primary color must contrast with white for headings;
button text stays dark on white, independently of the chosen accent. Test your actual values.

The base selects only fields belonging to each typed payload. It keeps generic
PT-BR instructions but intentionally passes `.Title`, event details and link labels
through unchanged. It does **not** reuse #31's fork-specific PT-BR lookup maps or
`ABCKX_EMAIL_ENV_BANNER`/`ABCKX_EMAIL_LOGO_URL`. Change JSON tokens and regenerate;
add any desired copy/localization in the bases, not generated duplicates.
The existing `branding.text`/`branding.url` footer controls still override/hide
its default product/footer tokens. SMTP subject settings remain separate.

Mount the complete generated output, then set the runtime path and restart:

```yaml
# Add to your existing, securely configured Authelia service.
environment:
  AUTHELIA_NOTIFIER_TEMPLATE_PATH: /company-templates
  AUTHELIA_NOTIFIER_SMTP_SUBJECT: '[Example SSO] {title}'
  # Optional only on an image containing #31:
  ABCKX_EMAIL_SUBJECT_PT_BR: 'true'
volumes:
  - ./company-templates:/company-templates:ro
```

Check readability by the container UID (normally 1000), without broad write permissions.
Keep the previous template directory/path and image digest for rollback. Restore them
and restart if startup or rendering fails. Sent emails cannot be recalled.

### Validate before a real recipient

```sh
python3 -m unittest discover -s abckx -p test_email_molde.py -v
ABCKX_MOLDE_PREVIEW_DIR="$HOME/evidence/34/molde" \
  go test ./abckx -run 'TestCustomization' -count=1
```

These tests generate all six files and render through the real provider with typed
Event/JWT/OTC payloads, escaped display names and footer states. The guide contract
checks the pinned inventory and first-login note. Preview URLs/codes are synthetic.
Open all three generated HTML previews at mobile and desktop widths, with the actual
approved brand tokens in a separate test. Do not send these fixtures as real notifications.
Then neo-dev/tester validates a disposable account's reset, elevation code and event
notifications in an authorized test inbox. Browser rendering is not Outlook/Gmail proof;
mail-client behavior, deliverability and spam placement are **NOT MEASURED** by these tests.

## First-login note for users

No primeiro login, depois de escanear o QR code e confirmar o código, a tela pode ficar parada em Settings. É normal: procure o botão Fechar (ou X) no canto, ou simplesmente abra de novo o link do sistema que você queria acessar. Ele vai pedir o código do app autenticador mais uma vez, só essa segunda vez, e depois entra direto.

## Upstream references

Use supported overrides rather than another backend customization.
[PR #2828](https://github.com/authelia/authelia/pull/2828), shipped in
[v4.35.0](https://github.com/authelia/authelia/releases/tag/v4.35.0), introduced
notification customization. [Email design discussion #9565](https://github.com/authelia/authelia/discussions/9565)
is design discussion, not a shared-base loader API.
[Subject localization #10235](https://github.com/authelia/authelia/issues/10235)
is separate from body overrides. Current upstream documentation is useful for
syntax, but this fork's pinned provider and payload structs define the inventory above.
