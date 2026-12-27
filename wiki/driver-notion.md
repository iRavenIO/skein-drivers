# Driver `notion`

Notion API, version 1.0.0.

Package `skein-drivers-notion` · interface 1

## How to use

```toml
# skein.toml
[drivers.notion]
use = "skein_drivers_notion:NotionApi"
```

The token of an integration comes from the environment: `SKEIN_DRIVERS__NOTION__TOKEN`. Versions, pages and flags: [docs/notion.md](../docs/notion.md).

## About

67 operations, by tag, and a raw call for each method:

- Users: get_self, get_user, get_users
- Pages: post_page, retrieve_a_page, patch_page, move_page, retrieve_a_page_property,
  retrieve_page_markdown, update_page_markdown
- Async tasks: retrieve_async_task
- Blocks: retrieve_a_block, update_a_block, delete_a_block, get_block_children,
  patch_block_children
- Data sources: retrieve_a_data_source, update_a_data_source, post_database_query,
  create_a_database, list_data_source_templates
- Databases: retrieve_database, update_database, create_database
- Search: post_search
- Comments: create_a_comment, list_comments, retrieve_comment, update_a_comment,
  delete_a_comment
- File uploads: create_file, list_file_uploads, upload_file, complete_file_upload,
  retrieve_file_upload
- Custom emojis: list_custom_emojis
- Custom block definitions: get_custom_block_definition, update_custom_block_definition
- Views: list_views, create_view, retrieve_a_view, update_a_view, delete_view,
  create_view_query, get_view_query_results, delete_view_query
- Meeting notes: create_meeting_note, query_meeting_notes, create_meeting_note_page,
  update_meeting_note_page
- Agents: query_agents, get_agent, delete_agent, update_agent, get_agent_insights,
  update_agent_status, update_agent_credit_limit, agent_batch
- Agent Skills: list_skills_plugins, get_plugin_directory, get_skill_directory,
  upload_skill
- Sessions: update_session, retrieve_session, query_sessions, query_session_events,
  cancel_session

## Capabilities

### `get_self() -> Any`

Retrieve your token's bot user.

`GET /v1/users/me`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user(user_id: str) -> Any`

Retrieve a user.

`GET /v1/users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users(start_cursor: str | None = None, page_size: float | None = None) -> Any`

List all users.

`GET /v1/users`

- Flags: read-only
- A step that uses it is safe: yes

### `post_page(body: dict[str, typing.Any], filter_properties: list[str] | None = None) -> Any`

Create a page.

`POST /v1/pages`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_page(page_id: str, filter_properties: list[str] | None = None) -> Any`

Retrieve a page.

`GET /v1/pages/{page_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_page(page_id: str, body: dict[str, typing.Any], filter_properties: list[str] | None = None) -> Any`

Update page.

`PATCH /v1/pages/{page_id}`

- Flags: neither
- A step that uses it is safe: no

### `move_page(page_id: str, body: dict[str, typing.Any]) -> Any`

Move a page.

`POST /v1/pages/{page_id}/move`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_page_property(page_id: str, property_id: str, start_cursor: str | None = None, page_size: int | None = None) -> Any`

Retrieve a page property item.

`GET /v1/pages/{page_id}/properties/{property_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_page_markdown(page_id: str, include_transcript: bool | None = None, markdown_version: str | None = None) -> Any`

Retrieve a page as markdown.

`GET /v1/pages/{page_id}/markdown`

- Flags: read-only
- A step that uses it is safe: yes

### `update_page_markdown(page_id: str, body: dict[str, typing.Any]) -> Any`

Update a page's content as markdown.

`PATCH /v1/pages/{page_id}/markdown`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_async_task(task_id: str) -> Any`

Retrieve an async task.

`GET /v1/async_tasks/{task_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_a_block(block_id: str) -> Any`

Retrieve a block.

`GET /v1/blocks/{block_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_block(block_id: str, body: dict[str, typing.Any]) -> Any`

Update a block.

`PATCH /v1/blocks/{block_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_a_block(block_id: str) -> Any`

Delete a block.

`DELETE /v1/blocks/{block_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_block_children(block_id: str, start_cursor: str | None = None, page_size: float | None = None) -> Any`

Retrieve block children.

`GET /v1/blocks/{block_id}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_block_children(block_id: str, body: dict[str, typing.Any]) -> Any`

Append block children.

`PATCH /v1/blocks/{block_id}/children`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_data_source(data_source_id: str) -> Any`

Retrieve a data source.

`GET /v1/data_sources/{data_source_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_data_source(data_source_id: str, body: dict[str, typing.Any]) -> Any`

Update a data source.

`PATCH /v1/data_sources/{data_source_id}`

- Flags: neither
- A step that uses it is safe: no

### `post_database_query(data_source_id: str, body: dict[str, typing.Any], filter_properties: list[str] | None = None) -> Any`

Query a data source.

`POST /v1/data_sources/{data_source_id}/query`

- Flags: neither
- A step that uses it is safe: no

### `create_a_database(body: dict[str, typing.Any]) -> Any`

Create a data source.

`POST /v1/data_sources`

- Flags: neither
- A step that uses it is safe: no

### `list_data_source_templates(data_source_id: str, name: str | None = None, start_cursor: str | None = None, page_size: int | None = None) -> Any`

List templates in a data source.

`GET /v1/data_sources/{data_source_id}/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_database(database_id: str) -> Any`

Retrieve a database.

`GET /v1/databases/{database_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_database(database_id: str, body: dict[str, typing.Any]) -> Any`

Update a database.

`PATCH /v1/databases/{database_id}`

- Flags: neither
- A step that uses it is safe: no

### `create_database(body: dict[str, typing.Any]) -> Any`

Create a database.

`POST /v1/databases`

- Flags: neither
- A step that uses it is safe: no

### `post_search(body: dict[str, typing.Any], filter_properties: list[str] | None = None) -> Any`

Search by title.

`POST /v1/search`

- Flags: neither
- A step that uses it is safe: no

### `create_a_comment(body: dict[str, typing.Any]) -> Any`

Create a comment.

`POST /v1/comments`

- Flags: neither
- A step that uses it is safe: no

### `list_comments(block_id: str, start_cursor: str | None = None, page_size: int | None = None) -> Any`

List comments.

`GET /v1/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_comment(comment_id: str) -> Any`

Retrieve a comment.

`GET /v1/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_comment(comment_id: str, body: dict[str, typing.Any]) -> Any`

Update a comment.

`PATCH /v1/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_a_comment(comment_id: str) -> Any`

Delete a comment.

`DELETE /v1/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_file(body: dict[str, typing.Any]) -> Any`

Create a file upload.

`POST /v1/file_uploads`

- Flags: neither
- A step that uses it is safe: no

### `list_file_uploads(status: str | None = None, start_cursor: str | None = None, page_size: int | None = None) -> Any`

List file uploads.

`GET /v1/file_uploads`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_file(file_upload_id: str, body: dict[str, typing.Any]) -> Any`

Upload a file.

`POST /v1/file_uploads/{file_upload_id}/send`

- Flags: neither
- A step that uses it is safe: no

### `complete_file_upload(file_upload_id: str) -> Any`

Complete a multi-part file upload.

`POST /v1/file_uploads/{file_upload_id}/complete`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_file_upload(file_upload_id: str) -> Any`

Retrieve a file upload.

`GET /v1/file_uploads/{file_upload_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_custom_emojis(start_cursor: str | None = None, page_size: int | None = None, name: str | None = None) -> Any`

List custom emojis.

`GET /v1/custom_emojis`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_block_definition(id: str) -> Any`

Get custom block definition.

`GET /v1/custom_block_definitions/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_block_definition(id: str, body: dict[str, typing.Any]) -> Any`

Update custom block definition.

`PATCH /v1/custom_block_definitions/{id}`

- Flags: neither
- A step that uses it is safe: no

### `list_views(database_id: str | None = None, data_source_id: str | None = None, start_cursor: str | None = None, page_size: int | None = None) -> Any`

List views.

`GET /v1/views`

- Flags: read-only
- A step that uses it is safe: yes

### `create_view(body: dict[str, typing.Any]) -> Any`

Create a view.

`POST /v1/views`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_view(view_id: str) -> Any`

Retrieve a view.

`GET /v1/views/{view_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_view(view_id: str, body: dict[str, typing.Any]) -> Any`

Update a view.

`PATCH /v1/views/{view_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_view(view_id: str) -> Any`

Delete a view.

`DELETE /v1/views/{view_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_view_query(view_id: str, body: dict[str, typing.Any]) -> Any`

Create a view query.

`POST /v1/views/{view_id}/queries`

- Flags: neither
- A step that uses it is safe: no

### `get_view_query_results(view_id: str, query_id: str, start_cursor: str | None = None, page_size: int | None = None) -> Any`

Get view query results.

`GET /v1/views/{view_id}/queries/{query_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_view_query(view_id: str, query_id: str) -> Any`

Delete a view query.

`DELETE /v1/views/{view_id}/queries/{query_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_meeting_note(body: dict[str, typing.Any]) -> Any`

Create a meeting note.

`POST /v1/blocks/meeting_notes`

- Flags: neither
- A step that uses it is safe: no

### `query_meeting_notes(body: dict[str, typing.Any]) -> Any`

Query meeting notes.

`POST /v1/blocks/meeting_notes/query`

- Flags: neither
- A step that uses it is safe: no

### `create_meeting_note_page(body: dict[str, typing.Any]) -> Any`

Create a full-page meeting note.

`POST /v1/meeting_notes`

- Flags: neither
- A step that uses it is safe: no

### `update_meeting_note_page(meeting_note_id: str, body: dict[str, typing.Any]) -> Any`

Link a full-page meeting note to a calendar event.

`PATCH /v1/meeting_notes/{meeting_note_id}`

- Flags: neither
- A step that uses it is safe: no

### `query_agents(body: dict[str, typing.Any]) -> Any`

Query agents.

`POST /v1/agents/query`

- Flags: neither
- A step that uses it is safe: no

### `get_agent(agent_id: str, verbose: bool | None = None) -> Any`

Get agent.

`GET /v1/agents/{agent_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_agent(agent_id: str) -> Any`

Delete agent.

`DELETE /v1/agents/{agent_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_agent(agent_id: str, body: dict[str, typing.Any]) -> Any`

Update agent.

`PATCH /v1/agents/{agent_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_agent_insights(agent_id: str, start_time: int | None = None, end_time: int | None = None) -> Any`

Get agent insights.

`GET /v1/agents/{agent_id}/insights`

- Flags: read-only
- A step that uses it is safe: yes

### `update_agent_status(agent_id: str, body: dict[str, typing.Any]) -> Any`

Update agent status. Deprecated.

`PATCH /v1/agents/{agent_id}/status`

- Flags: neither
- A step that uses it is safe: no

### `update_agent_credit_limit(agent_id: str, body: dict[str, typing.Any]) -> Any`

Update agent credit limit.

`PATCH /v1/agents/{agent_id}/credit_limit`

- Flags: neither
- A step that uses it is safe: no

### `agent_batch(body: dict[str, typing.Any]) -> Any`

Apply many agent operations.

`POST /v1/agents/batch`

- Flags: neither
- A step that uses it is safe: no

### `list_skills_plugins(page_size: int | None = None, start_cursor: str | None = None) -> Any`

List skills plugins.

`GET /v1/ai/plugins`

- Flags: read-only
- A step that uses it is safe: yes

### `get_plugin_directory(id: str) -> Any`

Get a plugin directory.

`GET /v1/ai/plugins/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_skill_directory(id: str) -> Any`

Get a skill directory.

`GET /v1/ai/skills/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_session(body: dict[str, typing.Any]) -> Any`

Update a session.

`POST /v1/sessions`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_session(session_id: str) -> Any`

Retrieve a session.

`GET /v1/sessions/{session_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `query_sessions(body: dict[str, typing.Any]) -> Any`

Query sessions.

`POST /v1/sessions/query`

- Flags: neither
- A step that uses it is safe: no

### `query_session_events(session_id: str, body: dict[str, typing.Any]) -> Any`

Query session events.

`POST /v1/sessions/{session_id}/events/query`

- Flags: neither
- A step that uses it is safe: no

### `cancel_session(session_id: str, body: dict[str, typing.Any]) -> Any`

Cancel a session.

`POST /v1/sessions/{session_id}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `upload_skill(id: str, body: dict[str, typing.Any]) -> Any`

Upload a skill.

`POST /v1/ai/skills/{id}/upload`

- Flags: neither
- A step that uses it is safe: no

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `GET` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `HEAD` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PUT` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `DELETE` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `POST` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PATCH` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

### `NotionApi`

Calls Notion.

```toml
[drivers.notion]
use = "skein_drivers_notion.driver:NotionApi"
```

Install: `uv add "skein-drivers-notion @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/notion"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://api.notion.com" | no | The address of the API of Notion. | `base_url` | `SKEIN_DRIVERS__NOTION__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__NOTION__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__NOTION__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__NOTION__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__NOTION__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__NOTION__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__NOTION__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__NOTION__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-notion/0.1.0" | no | The name Notion sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__NOTION__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__NOTION__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__NOTION__MAX_PAGES` |
| `api_version` | str | "2026-12-01" | no | The version of the API, sent in the header Notion-Version. | `api_version` | `SKEIN_DRIVERS__NOTION__API_VERSION` |

### `ScriptedNotion`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.notion]
use = "skein_drivers_notion.driver:ScriptedNotion"
```

Install: `uv add "skein-drivers-notion @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/notion"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Notion.
# Real ones are in <capability>.json.
answers:
  get_self: {}
  get_user: {}
  get_users: {}
  post_page: {}
  retrieve_a_page: {}
  patch_page: {}
  move_page: {}
  retrieve_a_page_property: {}
  retrieve_page_markdown: {}
  update_page_markdown: {}
  retrieve_async_task: {}
  retrieve_a_block: {}
  update_a_block: {}
  delete_a_block: {}
  get_block_children: {}
  patch_block_children: {}
  retrieve_a_data_source: {}
  update_a_data_source: {}
  post_database_query: {}
  create_a_database: {}
  list_data_source_templates: {}
  retrieve_database: {}
  update_database: {}
  create_database: {}
  post_search: {}
  create_a_comment: {}
  list_comments: {}
  retrieve_comment: {}
  update_a_comment: {}
  delete_a_comment: {}
  create_file: {}
  list_file_uploads: {}
  upload_file: {}
  complete_file_upload: {}
  retrieve_file_upload: {}
  list_custom_emojis: {}
  get_custom_block_definition: {}
  update_custom_block_definition: {}
  list_views: {}
  create_view: {}
  retrieve_a_view: {}
  update_a_view: {}
  delete_view: {}
  create_view_query: {}
  get_view_query_results: {}
  delete_view_query: {}
  create_meeting_note: {}
  query_meeting_notes: {}
  create_meeting_note_page: {}
  update_meeting_note_page: {}
  query_agents: {}
  get_agent: {}
  delete_agent: {}
  update_agent: {}
  get_agent_insights: {}
  update_agent_status: {}
  update_agent_credit_limit: {}
  agent_batch: {}
  list_skills_plugins: {}
  get_plugin_directory: {}
  get_skill_directory: {}
  update_session: {}
  retrieve_session: {}
  query_sessions: {}
  query_session_events: {}
  cancel_session: {}
  upload_skill: {}
  api_get: null
  api_head:
    status: 200
    headers: {}
  api_put: null
  api_delete: null
  api_post: null
  api_patch: null
  api_download: null
```
