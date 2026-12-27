# Driver `gitlab`: Authn

[All groups](driver-gitlab.md)

## Capabilities

### `get_iam_userinfo() -> Any`

Return the OIDC ID-token claims for the caller identified by an IAM OAuth token.

`GET /api/v4/iam/userinfo`

- Flags: read-only
- A step that uses it is safe: yes
