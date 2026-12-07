// SPDX-FileCopyrightText: 2026 Authelia
//
// SPDX-License-Identifier: Apache-2.0

package abckx

import (
	"bytes"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"

	"github.com/authelia/authelia/v4/internal/configuration/schema"
	"github.com/authelia/authelia/v4/internal/templates"
	"github.com/stretchr/testify/require"
)

func TestCustomizationMolde(t *testing.T) {
	dir := filepath.Join(t.TempDir(), "templates")
	cmd := exec.Command("python3", "email-molde/render.py", "--brand", "email-molde/brand.example.json", "--output", dir)
	out, err := cmd.CombinedOutput()
	require.NoError(t, err, "%s", out)
	files, err := os.ReadDir(dir)
	require.NoError(t, err)
	require.Len(t, files, 6)

	for _, footer := range []*string{nil, new(string), new("Runtime footer")} {
		provider, err := templates.New(templates.Config{EmailTemplatesPath: dir, Branding: schema.Branding{Text: footer, URL: "https://footer.example.com"}})
		require.NoError(t, err)
		for _, tc := range []struct {
			name string
			tpl  *templates.EmailTemplate
			data any
			want []string
		}{
			{"Event", provider.GetEventEmailTemplate(), templates.EmailEventValues{Title: "Account event", DisplayName: "<script>user</script>", RemoteIP: "192.0.2.1", BodyPrefix: "A", BodyEvent: "password", BodySuffix: "changed", Details: map[string]any{"Action": "Reset"}}, []string{"password", "changed", "Action", "Reset"}},
			{"IdentityVerificationJWT", provider.GetIdentityVerificationJWTEmailTemplate(), templates.EmailIdentityVerificationJWTValues{Title: "Reset your password", DisplayName: "<script>user</script>", Domain: "example.com", RemoteIP: "192.0.2.1", LinkURL: "https://login.example.com/verify", LinkText: "Verify", RevocationLinkURL: "https://login.example.com/revoke", RevocationLinkText: "Revoke"}, []string{"example.com", "https://login.example.com/verify", "Verify", "https://login.example.com/revoke", "Revoke"}},
			{"IdentityVerificationOTC", provider.GetIdentityVerificationOTCEmailTemplate(), templates.EmailIdentityVerificationOTCValues{Title: "Confirm your identity", DisplayName: "<script>user</script>", Domain: "example.com", RemoteIP: "192.0.2.1", OneTimeCode: "123456", RevocationLinkURL: "https://login.example.com/revoke", RevocationLinkText: "Revoke"}, []string{"example.com", "123456", "https://login.example.com/revoke", "Revoke"}},
		} {
			var html, plain bytes.Buffer
			require.NoError(t, tc.tpl.HTML.Execute(&html, tc.data))
			require.NoError(t, tc.tpl.Text.Execute(&plain, tc.data))
			for _, value := range append(tc.want, "Example SSO", "192.0.2.1", "Não compartilhe") {
				require.Contains(t, html.String(), value)
				require.Contains(t, plain.String(), value)
			}
			require.Contains(t, html.String(), "&lt;script&gt;user&lt;/script&gt;")
			for _, bad := range []string{"<script>", "#ZgotmplZ", "@@", "iAvançada"} {
				require.NotContains(t, html.String(), bad)
			}
			require.Contains(t, html.String(), "#234567")
			if footer == nil {
				require.Contains(t, plain.String(), "https://example.com")
			} else if *footer == "" {
				require.NotContains(t, plain.String(), "https://example.com")
			} else {
				require.Contains(t, html.String(), *footer)
				require.Contains(t, plain.String(), *footer)
			}
			if preview := os.Getenv("ABCKX_MOLDE_PREVIEW_DIR"); preview != "" && footer == nil {
				require.NoError(t, os.MkdirAll(preview, 0755))
				require.NoError(t, os.WriteFile(filepath.Join(preview, tc.name+".html"), html.Bytes(), 0644))
			}
		}
	}
}

func TestCustomizationGuideInventory(t *testing.T) {
	data, err := os.ReadFile("abckx-customization.md")
	require.NoError(t, err)
	guide := string(data)
	require.Contains(t, guide, "c6b758e742e4db56de69bdf802464dcda753c458")
	require.Contains(t, guide, "https://github.com/inteligenciaavancada/intranet/issues/151")
	require.Contains(t, guide, "No primeiro login, depois de escanear o QR code e confirmar o código, a tela pode ficar parada em Settings. É normal: procure o botão Fechar (ou X) no canto, ou simplesmente abra de novo o link do sistema que você queria acessar. Ele vai pedir o código do app autenticador mais uma vez, só essa segunda vez, e depois entra direto.")
	out, err := exec.Command("git", "ls-tree", "-r", "--name-only", "c6b758e742e4db56de69bdf802464dcda753c458", "--", "internal/templates/embed/notification", "abckx/templates", "examples/templates/notifications", "internal/templates/src/emails", "abckx/previews").Output()
	require.NoError(t, err)
	for _, path := range strings.Fields(string(out)) {
		if strings.HasSuffix(path, ".html") || strings.HasSuffix(path, ".txt") || strings.HasSuffix(path, ".tsx") {
			require.Contains(t, guide, path)
		}
	}
}
