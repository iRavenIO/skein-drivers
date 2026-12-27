# Driver `gitlab`: GitLab Duo

[All groups](driver-gitlab.md)

## Capabilities

### `post_duo_code_review_evaluations(body: dict[str, typing.Any]) -> Any`

Evaluate code review.

`POST /api/v4/duo_code_review/evaluations`

- Flags: neither
- A step that uses it is safe: no

### `post_chat_completions(body: dict[str, typing.Any]) -> Any`

Generate a Chat response.

`POST /api/v4/chat/completions`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_third_party_agents_direct_access() -> Any`

Get connection details for third party agents.

`POST /api/v4/ai/third_party_agents/direct_access`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_llm_git_command(body: dict[str, typing.Any]) -> Any`

Generate Git commands from natural text.

`POST /api/v4/ai/llm/git_command`

- Flags: neither
- A step that uses it is safe: no
