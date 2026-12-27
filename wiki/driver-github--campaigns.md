# Driver `github`: campaigns

[All groups](driver-github.md)

## Capabilities

### `campaigns_list_org_campaigns(org: str, page: int | None = None, per_page: int | None = None, direction: str | None = None, state: str | None = None, sort: str | None = None) -> Any`

List campaigns for an organization.

`GET /orgs/{org}/campaigns`

- Flags: read-only
- A step that uses it is safe: yes

### `campaigns_create_campaign(org: str, body: dict[str, typing.Any]) -> Any`

Create a campaign for an organization.

`POST /orgs/{org}/campaigns`

- Flags: neither
- A step that uses it is safe: no

### `campaigns_get_campaign_summary(org: str, campaign_number: int) -> Any`

Get a campaign for an organization.

`GET /orgs/{org}/campaigns/{campaign_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `campaigns_update_campaign(org: str, campaign_number: int, body: dict[str, typing.Any]) -> Any`

Update a campaign.

`PATCH /orgs/{org}/campaigns/{campaign_number}`

- Flags: neither
- A step that uses it is safe: no

### `campaigns_delete_campaign(org: str, campaign_number: int) -> Any`

Delete a campaign for an organization.

`DELETE /orgs/{org}/campaigns/{campaign_number}`

- Flags: idempotent
- A step that uses it is safe: yes
