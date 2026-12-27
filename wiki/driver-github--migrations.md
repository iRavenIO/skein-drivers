# Driver `github`: migrations

[All groups](driver-github.md)

## Capabilities

### `migrations_list_for_org(org: str, per_page: int | None = None, page: int | None = None, exclude: list[str] | None = None) -> Any`

List organization migrations.

`GET /orgs/{org}/migrations`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_start_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Start an organization migration.

`POST /orgs/{org}/migrations`

- Flags: neither
- A step that uses it is safe: no

### `migrations_get_status_for_org(org: str, migration_id: int, exclude: list[str] | None = None) -> Any`

Get an organization migration status.

`GET /orgs/{org}/migrations/{migration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_download_archive_for_org(org: str, migration_id: int) -> Any`

Download an organization migration archive.

`GET /orgs/{org}/migrations/{migration_id}/archive`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_delete_archive_for_org(org: str, migration_id: int) -> Any`

Delete an organization migration archive.

`DELETE /orgs/{org}/migrations/{migration_id}/archive`

- Flags: idempotent
- A step that uses it is safe: yes

### `migrations_unlock_repo_for_org(org: str, migration_id: int, repo_name: str) -> Any`

Unlock an organization repository.

`DELETE /orgs/{org}/migrations/{migration_id}/repos/{repo_name}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `migrations_list_repos_for_org(org: str, migration_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List repositories in an organization migration.

`GET /orgs/{org}/migrations/{migration_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_get_import_status(owner: str, repo: str) -> Any`

Get an import status. Deprecated.

`GET /repos/{owner}/{repo}/import`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_start_import(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Start an import. Deprecated.

`PUT /repos/{owner}/{repo}/import`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `migrations_update_import(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an import. Deprecated.

`PATCH /repos/{owner}/{repo}/import`

- Flags: neither
- A step that uses it is safe: no

### `migrations_cancel_import(owner: str, repo: str) -> Any`

Cancel an import. Deprecated.

`DELETE /repos/{owner}/{repo}/import`

- Flags: idempotent
- A step that uses it is safe: yes

### `migrations_get_commit_authors(owner: str, repo: str, since: int | None = None) -> Any`

Get commit authors. Deprecated.

`GET /repos/{owner}/{repo}/import/authors`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_map_commit_author(owner: str, repo: str, author_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Map a commit author. Deprecated.

`PATCH /repos/{owner}/{repo}/import/authors/{author_id}`

- Flags: neither
- A step that uses it is safe: no

### `migrations_get_large_files(owner: str, repo: str) -> Any`

Get large files. Deprecated.

`GET /repos/{owner}/{repo}/import/large_files`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_set_lfs_preference(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update Git LFS preference. Deprecated.

`PATCH /repos/{owner}/{repo}/import/lfs`

- Flags: neither
- A step that uses it is safe: no

### `migrations_list_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List user migrations.

`GET /user/migrations`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_start_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Start a user migration.

`POST /user/migrations`

- Flags: neither
- A step that uses it is safe: no

### `migrations_get_status_for_authenticated_user(migration_id: int, exclude: list[str] | None = None) -> Any`

Get a user migration status.

`GET /user/migrations/{migration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_get_archive_for_authenticated_user(migration_id: int) -> Any`

Download a user migration archive.

`GET /user/migrations/{migration_id}/archive`

- Flags: read-only
- A step that uses it is safe: yes

### `migrations_delete_archive_for_authenticated_user(migration_id: int) -> Any`

Delete a user migration archive.

`DELETE /user/migrations/{migration_id}/archive`

- Flags: idempotent
- A step that uses it is safe: yes

### `migrations_unlock_repo_for_authenticated_user(migration_id: int, repo_name: str) -> Any`

Unlock a user repository.

`DELETE /user/migrations/{migration_id}/repos/{repo_name}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `migrations_list_repos_for_authenticated_user(migration_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List repositories for a user migration.

`GET /user/migrations/{migration_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes
