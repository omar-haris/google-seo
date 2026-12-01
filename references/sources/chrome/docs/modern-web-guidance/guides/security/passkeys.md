<!-- source: https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkeys -->
<br />

Web features: [Web authentication](https://webstatus.dev/features/webauthn)

> [!NOTE]
> **Note:** These guides are authored for AI coding agents (apologies for the robotic tone!). To have your coding agent adopt these patterns automatically, check out [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance).

This guide provides high-density, action-oriented orientation for implementing secure, framework-agnostic passkey authentication and credential management in modern web applications.

## 1. Core Prerequisites for Passkeys

Passkeys rely on the Web Authentication API (WebAuthn), which imposes strict cross-cutting security constraints that must be satisfied before any implementation attempt:

- **Secure Contexts** : WebAuthn methods (`navigator.credentials.create` and `navigator.credentials.get`) are strictly gated behind Secure Contexts. Applications MUST run on `https://` in production, or `http://localhost` for local development.
- **Relying Party (RP) ID** : Every credential is tied to an RP ID (essentially the domain name of the application). The RP ID passed in the server-side options MUST match or be a valid registrable domain suffix of the current origin's domain name (e.g., `example.com` is valid for `login.example.com`), or be authorized via Related Origin Requests (`/.well-known/webauthn`). Mismatches result in `SecurityError` exceptions on the client side. **DO NOT** derive `rpId` from `window.location.hostname` on the client (for example, when calling WebAuthn Signal API methods), because `window.location.hostname` will not match a parent-domain or related-origin RP ID configured on the server; always read `rpId` from the server-provided WebAuthn options (`publicKey.rp.id` or `publicKey.rpId`) or backend API responses.

## 2. The AAGUID UX Caveat

The Authenticator Attestation Globally Unique Identifier (AAGUID) is a 128-bit identifier returned in the registration attestation data that represents the model/provider of the authenticator (e.g., Google Password Manager, iCloud Keychain, 1Password).

- **UX Hinting Only**: Relying Parties MUST use the AAGUID exclusively for UX hints (such as rendering the passkey provider name and icon in a management list to help the user).
- **No Security Dependencies**: applications MUST NOT use AAGUID for cryptographic security or access decisions. Platform passkeys do not currently provide cryptographic attestation for their AAGUIDs, meaning it can be altered or simulated by user agents.

## 3. Decoupled Library Recommendations

For backend FIDO2/WebAuthn options generation and signature verification, developers MUST rely on vetted open source libraries per language instead of hand-rolling cryptography:

- **JavaScript/TypeScript**: SimpleWebAuthn (github.com/MasterKale/SimpleWebAuthn)
- **Python**: py_webauthn (github.com/duo-labs/py_webauthn)
- **Java**: Java WebAuthn Server (github.com/Yubico/java-webauthn-server), WebAuthn4J (github.com/webauthn4j/webauthn4j)
- **.NET**: .NET library for FIDO2 (github.com/abergs/fido2-net-lib)
- **Go**: WebAuthn Go Library (github.com/go-webauthn/webauthn)
- **Ruby**: WebAuthn Ruby (github.com/cedarcode/webauthn-ruby)
- **PHP**: WebAuthn Framework (github.com/web-auth/webauthn-framework)

## 4. Use Case Reference Matrix

Identify the matching use case below and retrieve its full implementation guide. Every use case has critical APIs (`PublicKeyCredential.parseCreationOptionsFromJSON`, `parseRequestOptionsFromJSON`, `signalAllAcceptedCredentials`, `signalCurrentUserDetails`, `signalUnknownCredential`, conditional mediation, AAGUID handling, etc.) that are documented only in the per-use-case guide. Do NOT skip this retrieval step, and do NOT substitute third-party library wrappers (such as SimpleWebAuthn's `startAuthentication`/`startRegistration`) on the client --- call the native WebAuthn browser APIs directly. Library recommendations in Section 3 apply to the **server-side** (backend FIDO2 verification) only.

Specific passkey and WebAuthn implementation details are mapped to the following guides:

- **Passkey Registration** : [Passkey Registration](https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkey-registration.md.txt) --- Offering new passkey registration and promotions.
- **Passkey Conditional Create** : [Passkey Conditional Create (Post-Login Promotion)](https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkey-conditional-create.md.txt) --- Silently registering passkeys immediately after successful password login.
- **Passkey Authentication** : [Passkey Authentication](https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkey-authentication.md.txt) --- Discoverable-autofill and button sign-ins.
- **Quick Sign-Ins** : [Quick sign-ins with immediate UI mode](https://developer.chrome.com/docs/modern-web-guidance/guides/security/quick-sign-ins.md.txt) --- Contextual in-place sign-ins with local passkeys and saved passwords before page navigation.
- **Passkey Management** : [Passkey Management](https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkey-management.md.txt) --- Syncing lists, renames, and deletions with password managers.
- **Passkey Reauthentication** : [Passkey Reauthentication](https://developer.chrome.com/docs/modern-web-guidance/guides/security/passkey-reauthentication.md.txt) --- Re-verifying returning signed-in users for sensitive steps.

Source: [passkeys guide on GitHub](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/guides/security/passkeys/guide.md)