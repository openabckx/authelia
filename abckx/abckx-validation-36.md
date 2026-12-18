# Customization validation: #36

## Result and revision

Validated `7e800a29958d9ba4afa9e9e72a35252f3dec3189` (merged #37/#34).
`git diff 593354bccea675ed95cab09dbe7e6a859cc13fba HEAD --exit-code`
returned 0 before report changes. This delivery changes documentation/evidence only.
No application code, tests, allowlist, authentication or deployment changed.

Environment: Go 1.27.3, Node v22.23.5, pnpm 12.28.0, UTC, synthetic loopback TLS.
Raw logs and exact argv/UTC metadata remain at
`~/evidence/36/repaired-run/` in the authelia profile. Sanitized results and eight
inspected screenshots are committed in [evidence/36](evidence/36/).

| Guarantee | Actual result |
|---|---|
| Full canonical Go units, race/atomic coverage | 37/37 packages completed; 36 pass, model fails only approved cases |
| Go result gate | Exit 0: exact six existing upstream leaf failures; no stale entries |
| Go test/subtest terminal actions | 12124 pass, 8 fail (six leaves plus two parents), 11 skip |
| Frozen script-free pnpm install | Exit 0 |
| `pnpm exec tsc --noEmit` | Exit 0 |
| `CI=true pnpm test` | Exit 0; 166 files, 1593 tests pass |
| `python3 -m unittest discover -s abckx -v` | Exit 0; 50 tests pass |
| `pnpm build --outDir <scratch>/portal` | Exit 0 |
| `go test ./abckx -run TestCustomization -count=1 -v` | Exit 0; real typed template previews generated |
| Go binary build | Exit 0; 19:23:12–19:28:29 UTC |
| Runtime health / portal / reset identity start | HTTP 200 / 200 / 200 |
| Filesystem notification | Six brand/warning/footer/URL/token/default-name assertions pass |
| Notification browser previews | Event/JWT/OTC at measured 390/1024 widths; no horizontal overflow |
| Configured-origin runtime browser | Both widths pass; no console errors, failed requests or HTTP errors |

Go skips are inherited suite behavior, not new filtering. Only upstream's Docker/browser
`suites` package corpus is excluded, matching its canonical unit runner. This is not
an all-green raw Go result: the unchanged ratchet accepts six previously approved
upstream timezone failures in `internal/model`. Neo-dev owns their existing upstream
routing under #18/PR #26. No additional failure was accepted.

## Exact commands

Run Go before building portal assets into tracked test placeholders. Port 9091 must be free.
The actual final command ran 2026-12-18 19:30:21–19:33:11 UTC and returned 1;
the following result gate returned 0:

```sh
E=/opt/data/profiles/authelia/home/evidence/36/repaired-run
T=/opt/data/profiles/authelia/cache/scratch
packages=$(go list ./... | grep -v suites)
TZ=UTC GOMAXPROCS=2 BUILDKITE_PIPELINE_SLUG=wt-36 TMPDIR="$T" GOTMPDIR="$T" \
  go test -p 2 -timeout 1800s -coverprofile="$E/short-path-coverage.txt" \
  -covermode=atomic -race -json -count=1 $packages \
  > "$E/go-short-path.jsonl" 2> "$E/go-short-path.stderr"
status=$?
python3 abckx/check_go_results.py "$E/go-short-path.jsonl" \
  abckx/known-upstream-failures.txt "$status"
python3 -m unittest discover -s abckx -v
ABCKX_MOLDE_PREVIEW_DIR="$E/molde" go test ./abckx -run TestCustomization -count=1 -v
cd web
pnpm install --frozen-lockfile --ignore-scripts
pnpm exec tsc --noEmit
CI=true pnpm test
pnpm build --outDir "$T/issue36-repaired-9336a3qt/portal"
```

The driver copied source into an isolated scratch build tree, overlaid the compiled
portal, and copied real API files in place of symlinks. It then ran:

```sh
go build -p 2 -trimpath -o "$E/authelia" ./cmd/authelia
"$E/authelia" --config "$HOME/authelia-test/configuration.yml"
```

Binary SHA256: `785dc9608c0452a19191c6c92d0582b793e6a2064e6c9ba17c0532e10a1a8173`.
Runtime used scratch SQLite, filesystem notifications, six generated molde overrides,
and a local self-signed certificate through environment overrides. Secrets and the
real reset notification were not published. Runtime window: 19:33:16–19:33:56 UTC;
process termination verified. This checks portal/template packaging, not Swagger UI packaging.

Playwright routed `https://auth.example.com/**` to the actual loopback TLS server,
forwarding the configured host/protocol and returning real responses. No API response
was fabricated. Fixture preview logo requests used the repository's real logo asset.

## Harness failures resolved, without core changes

1. The first full run completed but its nested temporary path made Unix sockets too long.
   A real socket negative/positive control measured 121 bytes failing versus 95 bytes passing.
   Shortening only `TMPDIR` did not fix Go subprocesses; shortening both it and `GOTMPDIR` did.
2. A module download notice on stderr corrupted the original merged JSON stream.
   The strict gate correctly rejected it. The final run separated stdout/stderr and passed
   the unchanged gate; no diagnostic was silently discarded.
3. Direct `https://127.0.0.1:9091` browser probes returned 403 from `/api/state` and remained
   on `Loading...`. The same binary rendered normally through its configured cookie origin.
   This explains the previous selector timeout as a host/session harness mismatch, not a
   missing selector or proven fork regression. Direct-IP negative controls remain in local logs.
4. PyYAML was unavailable to the local harness. The probe read only the single HTTPS
   `authelia_url` scalar with a fail-closed assertion; no runtime configuration was changed.

Scratch continuity survived the original long command/build: device 8,1, inode 1884506,
birth 19:09:49 UTC at both ends. No disappearing source/work files were observed.
This validates this execution; it does not establish the platform's cleanup root cause.

## Visual evidence

Inspected all six notification previews and both configured-origin login screenshots.
White cards, dark headings, bold security warnings and configured footer links are readable;
OTC sample `123456` is fully visible. No clipping was visible at either width. Literal
`<script>user</script>` renders as escaped fixture text. Dynamic English titles/actions
remain visible as fixture values; this is not a claim of full notification localization.
Runtime login shows username/password, remember-me, sign-in and reset-password controls.
It uses the documented local test configuration, not deployed image branding.

- [Event mobile](evidence/36/Event-390.png), [desktop](evidence/36/Event-1024.png)
- [JWT mobile](evidence/36/IdentityVerificationJWT-390.png), [desktop](evidence/36/IdentityVerificationJWT-1024.png)
- [OTC mobile](evidence/36/IdentityVerificationOTC-390.png), [desktop](evidence/36/IdentityVerificationOTC-1024.png)
- [Runtime login mobile](evidence/36/runtime-login-configured-origin-390.png), [desktop](evidence/36/runtime-login-configured-origin-1024.png)

## GMUD and limits

L1 report diff; L2 synthetic validation execution. Rollback: revert this report and
stop the local process (already stopped). No rebuild, operator setting or rollout required.
Graphify query/affected/explain found reset/session-handler and filesystem/SMTP notifier
consumers of the template provider. None change.

Upstream checked: [runtime templates PR #10686](https://github.com/authelia/authelia/pull/10686)
remains open; [email design discussion #9565](https://github.com/authelia/authelia/discussions/9565);
latest release [v4.39.28](https://github.com/authelia/authelia/releases/tag/v4.39.28).
Existing override facilities are reused; no new feature is duplicated.

Real inbox compatibility, spam placement, production rollout, full authenticated browser
journey, a new accessibility audit, Docker execution, costs and rollback duration:
**NOT MEASURED**. Neo-dev/tester owns deployed inbox and production checks.
