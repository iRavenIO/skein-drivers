"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Notion(Driver):
    """Notion API, version 1.0.0.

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
    """

    server: ClassVar[str] = "https://api.notion.com"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "get_self": {"method": "GET", "path": "/v1/users/me"},
        "get_user": {
            "method": "GET",
            "path": "/v1/users/{user_id}",
            "params": {"user_id": "path user_id"},
        },
        "get_users": {
            "method": "GET",
            "path": "/v1/users",
            "params": {"start_cursor": "query start_cursor", "page_size": "query page_size"},
        },
        "post_page": {
            "method": "POST",
            "path": "/v1/pages",
            "params": {"filter_properties": "query filter_properties"},
            "body": "application/json",
        },
        "retrieve_a_page": {
            "method": "GET",
            "path": "/v1/pages/{page_id}",
            "params": {"page_id": "path page_id", "filter_properties": "query filter_properties"},
        },
        "patch_page": {
            "method": "PATCH",
            "path": "/v1/pages/{page_id}",
            "params": {"page_id": "path page_id", "filter_properties": "query filter_properties"},
            "body": "application/json",
        },
        "move_page": {
            "method": "POST",
            "path": "/v1/pages/{page_id}/move",
            "params": {"page_id": "path page_id"},
            "body": "application/json",
        },
        "retrieve_a_page_property": {
            "method": "GET",
            "path": "/v1/pages/{page_id}/properties/{property_id}",
            "params": {
                "page_id": "path page_id",
                "property_id": "path property_id",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "retrieve_page_markdown": {
            "method": "GET",
            "path": "/v1/pages/{page_id}/markdown",
            "params": {
                "page_id": "path page_id",
                "include_transcript": "query include_transcript",
                "markdown_version": "query markdown_version",
            },
        },
        "update_page_markdown": {
            "method": "PATCH",
            "path": "/v1/pages/{page_id}/markdown",
            "params": {"page_id": "path page_id"},
            "body": "application/json",
        },
        "retrieve_async_task": {
            "method": "GET",
            "path": "/v1/async_tasks/{task_id}",
            "params": {"task_id": "path task_id"},
        },
        "retrieve_a_block": {
            "method": "GET",
            "path": "/v1/blocks/{block_id}",
            "params": {"block_id": "path block_id"},
        },
        "update_a_block": {
            "method": "PATCH",
            "path": "/v1/blocks/{block_id}",
            "params": {"block_id": "path block_id"},
            "body": "application/json",
        },
        "delete_a_block": {
            "method": "DELETE",
            "path": "/v1/blocks/{block_id}",
            "params": {"block_id": "path block_id"},
        },
        "get_block_children": {
            "method": "GET",
            "path": "/v1/blocks/{block_id}/children",
            "params": {
                "block_id": "path block_id",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "patch_block_children": {
            "method": "PATCH",
            "path": "/v1/blocks/{block_id}/children",
            "params": {"block_id": "path block_id"},
            "body": "application/json",
        },
        "retrieve_a_data_source": {
            "method": "GET",
            "path": "/v1/data_sources/{data_source_id}",
            "params": {"data_source_id": "path data_source_id"},
        },
        "update_a_data_source": {
            "method": "PATCH",
            "path": "/v1/data_sources/{data_source_id}",
            "params": {"data_source_id": "path data_source_id"},
            "body": "application/json",
        },
        "post_database_query": {
            "method": "POST",
            "path": "/v1/data_sources/{data_source_id}/query",
            "params": {
                "data_source_id": "path data_source_id",
                "filter_properties": "query filter_properties",
            },
            "body": "application/json",
        },
        "create_a_database": {
            "method": "POST",
            "path": "/v1/data_sources",
            "body": "application/json",
        },
        "list_data_source_templates": {
            "method": "GET",
            "path": "/v1/data_sources/{data_source_id}/templates",
            "params": {
                "data_source_id": "path data_source_id",
                "name": "query name",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "retrieve_database": {
            "method": "GET",
            "path": "/v1/databases/{database_id}",
            "params": {"database_id": "path database_id"},
        },
        "update_database": {
            "method": "PATCH",
            "path": "/v1/databases/{database_id}",
            "params": {"database_id": "path database_id"},
            "body": "application/json",
        },
        "create_database": {"method": "POST", "path": "/v1/databases", "body": "application/json"},
        "post_search": {
            "method": "POST",
            "path": "/v1/search",
            "params": {"filter_properties": "query filter_properties"},
            "body": "application/json",
        },
        "create_a_comment": {"method": "POST", "path": "/v1/comments", "body": "application/json"},
        "list_comments": {
            "method": "GET",
            "path": "/v1/comments",
            "params": {
                "block_id": "query block_id",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "retrieve_comment": {
            "method": "GET",
            "path": "/v1/comments/{comment_id}",
            "params": {"comment_id": "path comment_id"},
        },
        "update_a_comment": {
            "method": "PATCH",
            "path": "/v1/comments/{comment_id}",
            "params": {"comment_id": "path comment_id"},
            "body": "application/json",
        },
        "delete_a_comment": {
            "method": "DELETE",
            "path": "/v1/comments/{comment_id}",
            "params": {"comment_id": "path comment_id"},
        },
        "create_file": {"method": "POST", "path": "/v1/file_uploads", "body": "application/json"},
        "list_file_uploads": {
            "method": "GET",
            "path": "/v1/file_uploads",
            "params": {
                "status": "query status",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "upload_file": {
            "method": "POST",
            "path": "/v1/file_uploads/{file_upload_id}/send",
            "params": {"file_upload_id": "path file_upload_id"},
            "body": "multipart/form-data",
        },
        "complete_file_upload": {
            "method": "POST",
            "path": "/v1/file_uploads/{file_upload_id}/complete",
            "params": {"file_upload_id": "path file_upload_id"},
        },
        "retrieve_file_upload": {
            "method": "GET",
            "path": "/v1/file_uploads/{file_upload_id}",
            "params": {"file_upload_id": "path file_upload_id"},
        },
        "list_custom_emojis": {
            "method": "GET",
            "path": "/v1/custom_emojis",
            "params": {
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
                "name": "query name",
            },
        },
        "get_custom_block_definition": {
            "method": "GET",
            "path": "/v1/custom_block_definitions/{id}",
            "params": {"id": "path id"},
        },
        "update_custom_block_definition": {
            "method": "PATCH",
            "path": "/v1/custom_block_definitions/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "list_views": {
            "method": "GET",
            "path": "/v1/views",
            "params": {
                "database_id": "query database_id",
                "data_source_id": "query data_source_id",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "create_view": {"method": "POST", "path": "/v1/views", "body": "application/json"},
        "retrieve_a_view": {
            "method": "GET",
            "path": "/v1/views/{view_id}",
            "params": {"view_id": "path view_id"},
        },
        "update_a_view": {
            "method": "PATCH",
            "path": "/v1/views/{view_id}",
            "params": {"view_id": "path view_id"},
            "body": "application/json",
        },
        "delete_view": {
            "method": "DELETE",
            "path": "/v1/views/{view_id}",
            "params": {"view_id": "path view_id"},
        },
        "create_view_query": {
            "method": "POST",
            "path": "/v1/views/{view_id}/queries",
            "params": {"view_id": "path view_id"},
            "body": "application/json",
        },
        "get_view_query_results": {
            "method": "GET",
            "path": "/v1/views/{view_id}/queries/{query_id}",
            "params": {
                "view_id": "path view_id",
                "query_id": "path query_id",
                "start_cursor": "query start_cursor",
                "page_size": "query page_size",
            },
        },
        "delete_view_query": {
            "method": "DELETE",
            "path": "/v1/views/{view_id}/queries/{query_id}",
            "params": {"view_id": "path view_id", "query_id": "path query_id"},
        },
        "create_meeting_note": {
            "method": "POST",
            "path": "/v1/blocks/meeting_notes",
            "body": "application/json",
        },
        "query_meeting_notes": {
            "method": "POST",
            "path": "/v1/blocks/meeting_notes/query",
            "body": "application/json",
        },
        "create_meeting_note_page": {
            "method": "POST",
            "path": "/v1/meeting_notes",
            "body": "application/json",
        },
        "update_meeting_note_page": {
            "method": "PATCH",
            "path": "/v1/meeting_notes/{meeting_note_id}",
            "params": {"meeting_note_id": "path meeting_note_id"},
            "body": "application/json",
        },
        "query_agents": {"method": "POST", "path": "/v1/agents/query", "body": "application/json"},
        "get_agent": {
            "method": "GET",
            "path": "/v1/agents/{agent_id}",
            "params": {"agent_id": "path agent_id", "verbose": "query verbose"},
        },
        "delete_agent": {
            "method": "DELETE",
            "path": "/v1/agents/{agent_id}",
            "params": {"agent_id": "path agent_id"},
        },
        "update_agent": {
            "method": "PATCH",
            "path": "/v1/agents/{agent_id}",
            "params": {"agent_id": "path agent_id"},
            "body": "application/json",
        },
        "get_agent_insights": {
            "method": "GET",
            "path": "/v1/agents/{agent_id}/insights",
            "params": {
                "agent_id": "path agent_id",
                "start_time": "query start_time",
                "end_time": "query end_time",
            },
        },
        "update_agent_status": {
            "method": "PATCH",
            "path": "/v1/agents/{agent_id}/status",
            "params": {"agent_id": "path agent_id"},
            "body": "application/json",
        },
        "update_agent_credit_limit": {
            "method": "PATCH",
            "path": "/v1/agents/{agent_id}/credit_limit",
            "params": {"agent_id": "path agent_id"},
            "body": "application/json",
        },
        "agent_batch": {"method": "POST", "path": "/v1/agents/batch", "body": "application/json"},
        "list_skills_plugins": {
            "method": "GET",
            "path": "/v1/ai/plugins",
            "params": {"page_size": "query page_size", "start_cursor": "query start_cursor"},
        },
        "get_plugin_directory": {
            "method": "GET",
            "path": "/v1/ai/plugins/{id}",
            "params": {"id": "path id"},
        },
        "get_skill_directory": {
            "method": "GET",
            "path": "/v1/ai/skills/{id}",
            "params": {"id": "path id"},
        },
        "update_session": {"method": "POST", "path": "/v1/sessions", "body": "application/json"},
        "retrieve_session": {
            "method": "GET",
            "path": "/v1/sessions/{session_id}",
            "params": {"session_id": "path session_id"},
        },
        "query_sessions": {
            "method": "POST",
            "path": "/v1/sessions/query",
            "body": "application/json",
        },
        "query_session_events": {
            "method": "POST",
            "path": "/v1/sessions/{session_id}/events/query",
            "params": {"session_id": "path session_id"},
            "body": "application/json",
        },
        "cancel_session": {
            "method": "POST",
            "path": "/v1/sessions/{session_id}/cancel",
            "params": {"session_id": "path session_id"},
            "body": "application/json",
        },
        "upload_skill": {
            "method": "POST",
            "path": "/v1/ai/skills/{id}/upload",
            "params": {"id": "path id"},
            "body": "multipart/form-data",
        },
    }

    @capability(read_only=True)
    def get_self(self) -> Any:
        """Retrieve your token's bot user.

        `GET /v1/users/me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user(self, user_id: str) -> Any:
        """Retrieve a user.

        `GET /v1/users/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users(self, start_cursor: str | None = None, page_size: float | None = None) -> Any:
        """List all users.

        `GET /v1/users`
        """
        raise NotImplementedError

    @capability()
    def post_page(self, body: dict[str, Any], filter_properties: list[str] | None = None) -> Any:
        """Create a page.

        `POST /v1/pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_page(self, page_id: str, filter_properties: list[str] | None = None) -> Any:
        """Retrieve a page.

        `GET /v1/pages/{page_id}`
        """
        raise NotImplementedError

    @capability()
    def patch_page(
        self, page_id: str, body: dict[str, Any], filter_properties: list[str] | None = None
    ) -> Any:
        """Update page.

        `PATCH /v1/pages/{page_id}`
        """
        raise NotImplementedError

    @capability()
    def move_page(self, page_id: str, body: dict[str, Any]) -> Any:
        """Move a page.

        `POST /v1/pages/{page_id}/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_page_property(
        self,
        page_id: str,
        property_id: str,
        start_cursor: str | None = None,
        page_size: int | None = None,
    ) -> Any:
        """Retrieve a page property item.

        `GET /v1/pages/{page_id}/properties/{property_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_page_markdown(
        self,
        page_id: str,
        include_transcript: bool | None = None,
        markdown_version: str | None = None,
    ) -> Any:
        """Retrieve a page as markdown.

        `GET /v1/pages/{page_id}/markdown`
        """
        raise NotImplementedError

    @capability()
    def update_page_markdown(self, page_id: str, body: dict[str, Any]) -> Any:
        """Update a page's content as markdown.

        `PATCH /v1/pages/{page_id}/markdown`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_async_task(self, task_id: str) -> Any:
        """Retrieve an async task.

        `GET /v1/async_tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_block(self, block_id: str) -> Any:
        """Retrieve a block.

        `GET /v1/blocks/{block_id}`
        """
        raise NotImplementedError

    @capability()
    def update_a_block(self, block_id: str, body: dict[str, Any]) -> Any:
        """Update a block.

        `PATCH /v1/blocks/{block_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_a_block(self, block_id: str) -> Any:
        """Delete a block.

        `DELETE /v1/blocks/{block_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_block_children(
        self, block_id: str, start_cursor: str | None = None, page_size: float | None = None
    ) -> Any:
        """Retrieve block children.

        `GET /v1/blocks/{block_id}/children`
        """
        raise NotImplementedError

    @capability()
    def patch_block_children(self, block_id: str, body: dict[str, Any]) -> Any:
        """Append block children.

        `PATCH /v1/blocks/{block_id}/children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_data_source(self, data_source_id: str) -> Any:
        """Retrieve a data source.

        `GET /v1/data_sources/{data_source_id}`
        """
        raise NotImplementedError

    @capability()
    def update_a_data_source(self, data_source_id: str, body: dict[str, Any]) -> Any:
        """Update a data source.

        `PATCH /v1/data_sources/{data_source_id}`
        """
        raise NotImplementedError

    @capability()
    def post_database_query(
        self, data_source_id: str, body: dict[str, Any], filter_properties: list[str] | None = None
    ) -> Any:
        """Query a data source.

        `POST /v1/data_sources/{data_source_id}/query`
        """
        raise NotImplementedError

    @capability()
    def create_a_database(self, body: dict[str, Any]) -> Any:
        """Create a data source.

        `POST /v1/data_sources`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_data_source_templates(
        self,
        data_source_id: str,
        name: str | None = None,
        start_cursor: str | None = None,
        page_size: int | None = None,
    ) -> Any:
        """List templates in a data source.

        `GET /v1/data_sources/{data_source_id}/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_database(self, database_id: str) -> Any:
        """Retrieve a database.

        `GET /v1/databases/{database_id}`
        """
        raise NotImplementedError

    @capability()
    def update_database(self, database_id: str, body: dict[str, Any]) -> Any:
        """Update a database.

        `PATCH /v1/databases/{database_id}`
        """
        raise NotImplementedError

    @capability()
    def create_database(self, body: dict[str, Any]) -> Any:
        """Create a database.

        `POST /v1/databases`
        """
        raise NotImplementedError

    @capability()
    def post_search(self, body: dict[str, Any], filter_properties: list[str] | None = None) -> Any:
        """Search by title.

        `POST /v1/search`
        """
        raise NotImplementedError

    @capability()
    def create_a_comment(self, body: dict[str, Any]) -> Any:
        """Create a comment.

        `POST /v1/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_comments(
        self, block_id: str, start_cursor: str | None = None, page_size: int | None = None
    ) -> Any:
        """List comments.

        `GET /v1/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_comment(self, comment_id: str) -> Any:
        """Retrieve a comment.

        `GET /v1/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def update_a_comment(self, comment_id: str, body: dict[str, Any]) -> Any:
        """Update a comment.

        `PATCH /v1/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_a_comment(self, comment_id: str) -> Any:
        """Delete a comment.

        `DELETE /v1/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def create_file(self, body: dict[str, Any]) -> Any:
        """Create a file upload.

        `POST /v1/file_uploads`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_file_uploads(
        self,
        status: str | None = None,
        start_cursor: str | None = None,
        page_size: int | None = None,
    ) -> Any:
        """List file uploads.

        `GET /v1/file_uploads`
        """
        raise NotImplementedError

    @capability()
    def upload_file(self, file_upload_id: str, body: dict[str, Any]) -> Any:
        """Upload a file.

        `POST /v1/file_uploads/{file_upload_id}/send`
        """
        raise NotImplementedError

    @capability()
    def complete_file_upload(self, file_upload_id: str) -> Any:
        """Complete a multi-part file upload.

        `POST /v1/file_uploads/{file_upload_id}/complete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_file_upload(self, file_upload_id: str) -> Any:
        """Retrieve a file upload.

        `GET /v1/file_uploads/{file_upload_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_custom_emojis(
        self, start_cursor: str | None = None, page_size: int | None = None, name: str | None = None
    ) -> Any:
        """List custom emojis.

        `GET /v1/custom_emojis`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_block_definition(self, id: str) -> Any:
        """Get custom block definition.

        `GET /v1/custom_block_definitions/{id}`
        """
        raise NotImplementedError

    @capability()
    def update_custom_block_definition(self, id: str, body: dict[str, Any]) -> Any:
        """Update custom block definition.

        `PATCH /v1/custom_block_definitions/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_views(
        self,
        database_id: str | None = None,
        data_source_id: str | None = None,
        start_cursor: str | None = None,
        page_size: int | None = None,
    ) -> Any:
        """List views.

        `GET /v1/views`
        """
        raise NotImplementedError

    @capability()
    def create_view(self, body: dict[str, Any]) -> Any:
        """Create a view.

        `POST /v1/views`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_view(self, view_id: str) -> Any:
        """Retrieve a view.

        `GET /v1/views/{view_id}`
        """
        raise NotImplementedError

    @capability()
    def update_a_view(self, view_id: str, body: dict[str, Any]) -> Any:
        """Update a view.

        `PATCH /v1/views/{view_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_view(self, view_id: str) -> Any:
        """Delete a view.

        `DELETE /v1/views/{view_id}`
        """
        raise NotImplementedError

    @capability()
    def create_view_query(self, view_id: str, body: dict[str, Any]) -> Any:
        """Create a view query.

        `POST /v1/views/{view_id}/queries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_view_query_results(
        self,
        view_id: str,
        query_id: str,
        start_cursor: str | None = None,
        page_size: int | None = None,
    ) -> Any:
        """Get view query results.

        `GET /v1/views/{view_id}/queries/{query_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_view_query(self, view_id: str, query_id: str) -> Any:
        """Delete a view query.

        `DELETE /v1/views/{view_id}/queries/{query_id}`
        """
        raise NotImplementedError

    @capability()
    def create_meeting_note(self, body: dict[str, Any]) -> Any:
        """Create a meeting note.

        `POST /v1/blocks/meeting_notes`
        """
        raise NotImplementedError

    @capability()
    def query_meeting_notes(self, body: dict[str, Any]) -> Any:
        """Query meeting notes.

        `POST /v1/blocks/meeting_notes/query`
        """
        raise NotImplementedError

    @capability()
    def create_meeting_note_page(self, body: dict[str, Any]) -> Any:
        """Create a full-page meeting note.

        `POST /v1/meeting_notes`
        """
        raise NotImplementedError

    @capability()
    def update_meeting_note_page(self, meeting_note_id: str, body: dict[str, Any]) -> Any:
        """Link a full-page meeting note to a calendar event.

        `PATCH /v1/meeting_notes/{meeting_note_id}`
        """
        raise NotImplementedError

    @capability()
    def query_agents(self, body: dict[str, Any]) -> Any:
        """Query agents.

        `POST /v1/agents/query`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_agent(self, agent_id: str, verbose: bool | None = None) -> Any:
        """Get agent.

        `GET /v1/agents/{agent_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_agent(self, agent_id: str) -> Any:
        """Delete agent.

        `DELETE /v1/agents/{agent_id}`
        """
        raise NotImplementedError

    @capability()
    def update_agent(self, agent_id: str, body: dict[str, Any]) -> Any:
        """Update agent.

        `PATCH /v1/agents/{agent_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_agent_insights(
        self, agent_id: str, start_time: int | None = None, end_time: int | None = None
    ) -> Any:
        """Get agent insights.

        `GET /v1/agents/{agent_id}/insights`
        """
        raise NotImplementedError

    @capability()
    def update_agent_status(self, agent_id: str, body: dict[str, Any]) -> Any:
        """Update agent status. Deprecated.

        `PATCH /v1/agents/{agent_id}/status`
        """
        raise NotImplementedError

    @capability()
    def update_agent_credit_limit(self, agent_id: str, body: dict[str, Any]) -> Any:
        """Update agent credit limit.

        `PATCH /v1/agents/{agent_id}/credit_limit`
        """
        raise NotImplementedError

    @capability()
    def agent_batch(self, body: dict[str, Any]) -> Any:
        """Apply many agent operations.

        `POST /v1/agents/batch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_skills_plugins(
        self, page_size: int | None = None, start_cursor: str | None = None
    ) -> Any:
        """List skills plugins.

        `GET /v1/ai/plugins`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_plugin_directory(self, id: str) -> Any:
        """Get a plugin directory.

        `GET /v1/ai/plugins/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_skill_directory(self, id: str) -> Any:
        """Get a skill directory.

        `GET /v1/ai/skills/{id}`
        """
        raise NotImplementedError

    @capability()
    def update_session(self, body: dict[str, Any]) -> Any:
        """Update a session.

        `POST /v1/sessions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_session(self, session_id: str) -> Any:
        """Retrieve a session.

        `GET /v1/sessions/{session_id}`
        """
        raise NotImplementedError

    @capability()
    def query_sessions(self, body: dict[str, Any]) -> Any:
        """Query sessions.

        `POST /v1/sessions/query`
        """
        raise NotImplementedError

    @capability()
    def query_session_events(self, session_id: str, body: dict[str, Any]) -> Any:
        """Query session events.

        `POST /v1/sessions/{session_id}/events/query`
        """
        raise NotImplementedError

    @capability()
    def cancel_session(self, session_id: str, body: dict[str, Any]) -> Any:
        """Cancel a session.

        `POST /v1/sessions/{session_id}/cancel`
        """
        raise NotImplementedError

    @capability()
    def upload_skill(self, id: str, body: dict[str, Any]) -> Any:
        """Upload a skill.

        `POST /v1/ai/skills/{id}/upload`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `GET` request to any path."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `HEAD` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PUT` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `DELETE` request to any path."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `POST` request to any path."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PATCH` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder.
        """
        raise NotImplementedError
