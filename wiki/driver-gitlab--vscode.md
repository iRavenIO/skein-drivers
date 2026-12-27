# Driver `gitlab`: VSCode

[All groups](driver-gitlab.md)

## Capabilities

### `get_vscode_settings_sync_v1_manifest() -> Any`

Retrieve the settings manifest for Settings Sync.

`GET /api/v4/vscode/settings_sync/v1/manifest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_vscode_settings_sync_by_settings_context_hash_v1_manifest(settings_context_hash: str) -> Any`

Retrieve the settings manifest for Settings Sync.

`GET /api/v4/vscode/settings_sync/{settings_context_hash}/v1/manifest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_vscode_settings_sync_v1_resource_by_resource_name_by_id(resource_name: str, id: str) -> Any`

Retrieve a specific setting resource.

`GET /api/v4/vscode/settings_sync/v1/resource/{resource_name}/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_vscode_settings_sync_by_settings_context_hash_v1_resource_by_resource_name_by_id(settings_context_hash: str, resource_name: str, id: str) -> Any`

Retrieve a specific setting resource.

`GET /api/v4/vscode/settings_sync/{settings_context_hash}/v1/resource/{resource_name}/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_vscode_settings_sync_v1_resource_by_resource_name(resource_name: str) -> Any`

List all references to a VS Code setting resource.

`GET /api/v4/vscode/settings_sync/v1/resource/{resource_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_vscode_settings_sync_v1_resource_by_resource_name(resource_name: str) -> Any`

Create or update a specific setting.

`POST /api/v4/vscode/settings_sync/v1/resource/{resource_name}`

- Flags: neither
- A step that uses it is safe: no

### `get_vscode_settings_sync_by_settings_context_hash_v1_resource_by_resource_name(settings_context_hash: str, resource_name: str) -> Any`

List all references to a VS Code setting resource.

`GET /api/v4/vscode/settings_sync/{settings_context_hash}/v1/resource/{resource_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_vscode_settings_sync_by_settings_context_hash_v1_resource_by_resource_name(settings_context_hash: str, resource_name: str) -> Any`

Create or update a specific setting.

`POST /api/v4/vscode/settings_sync/{settings_context_hash}/v1/resource/{resource_name}`

- Flags: neither
- A step that uses it is safe: no

### `delete_vscode_settings_sync_v1_collection() -> Any`

Delete all VS Code setting resources for a user.

`DELETE /api/v4/vscode/settings_sync/v1/collection`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_vscode_settings_sync_by_settings_context_hash_v1_collection(settings_context_hash: str) -> Any`

Delete all VS Code setting resources for a user.

`DELETE /api/v4/vscode/settings_sync/{settings_context_hash}/v1/collection`

- Flags: idempotent
- A step that uses it is safe: yes
