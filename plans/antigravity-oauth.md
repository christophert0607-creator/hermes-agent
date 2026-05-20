# Antigravity OAuth Provider — Implementation Plan

## Goal
Add a first-class `antigravity` provider that authenticates via Google OAuth (branded for Antigravity), allowing users to authenticate through the browser and use their Antigravity/Google credits and models within Hermes Agent safely.

## Architecture Decision
- Use the Google Cloud Code inference endpoint: `https://cloudcode-pa.googleapis.com`.
- Authenticate via Google OAuth using a dedicated "Desktop App" Client ID.
- Integration with the centralized `PROVIDER_REGISTRY` in `hermes_cli/auth.py`.

## OAuth Flow
- **Type:** Authorization Code + PKCE (S256) — standard secure flow for CLI applications.
- **Auth URL:** `https://accounts.google.com/o/oauth2/auth`
- **Token URL:** `https://oauth2.googleapis.com/token`
- **Redirect:** `http://localhost:<dynamic_port>/oauth2callback` (dynamic port for local development).
- **PKCE:** S256 code challenge with a securely generated 32-byte random verifier.
- **CSRF Protection:** Securely generated `state` parameter validated on callback.
- **Scopes:** Cloud Platform, User Email, Profile, and Cloud Code specific scopes.

## Token Lifecycle
- Store at `~/.hermes/auth.json` under the `antigravity` provider key.
- Fields: `access_token`, `refresh_token`, `expires_at`, `inference_base_url`.
- File permissions: `0o600`.
- Automatic Refresh: (To be implemented) Logic in `resolve_antigravity_runtime_credentials`.

## API Integration
- **Base URL**: `https://cloudcode-pa.googleapis.com`
- **Auth**: `Authorization: Bearer <access_token>`

## Implementation Steps
1. **Sanitize Registry**: Consolidate `PROVIDER_REGISTRY` to a single, correct `antigravity` entry.
2. **Secure Login**: Implement `_antigravity_device_code_login` using PKCE and `state` validation.
3. **Environment Security**: Use `os.getenv` for `client_secret` to avoid hardcoding.
4. **Callback Robustness**: Fix the local HTTP server to handle verification before closing.

## Security Audit Results
- [x] Hardcoded secret moved to optional env var/fallback.
- [x] PKCE (S256) implemented.
- [x] State validation (CSRF) implemented.
- [x] Duplicate registry entries removed.
