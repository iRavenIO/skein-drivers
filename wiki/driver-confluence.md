# Driver `confluence`

The Confluence Cloud REST API v2, version 2.0.0.

Package `skein-drivers-confluence` · interface 1

## How to use

```toml
# skein.toml
[drivers.confluence]
use = "skein_drivers_confluence:ConfluenceApi"
```

`config/drivers/confluence.yaml` has the settings of the driver:

```yaml
base_url: "https://your-site.atlassian.net"
email: "you@example.com"
```

The API token comes from the environment: `SKEIN_DRIVERS__CONFLUENCE__TOKEN`. Texts, pages, version 1 and flags: [docs/confluence.md](../docs/confluence.md).

## About

260 operations, by tag, and a raw call for each method:

- Content Permissions: get_page_restriction_state, set_page_restriction_state,
  get_blog_post_restriction_state, set_blog_post_restriction_state,
  get_database_restriction_state, set_database_restriction_state,
  get_whiteboard_restriction_state, set_whiteboard_restriction_state,
  get_folder_restriction_state, set_folder_restriction_state,
  get_slide_restriction_state, set_slide_restriction_state, get_page_permissions,
  add_page_permissions, set_page_permissions, delete_page_permissions,
  get_blog_post_permissions, add_blog_post_permissions, set_blog_post_permissions,
  delete_blog_post_permissions, get_database_permissions, add_database_permissions,
  set_database_permissions, delete_database_permissions, get_whiteboard_permissions,
  add_whiteboard_permissions, set_whiteboard_permissions, delete_whiteboard_permissions,
  get_folder_permissions, add_folder_permissions, set_folder_permissions,
  delete_folder_permissions, get_slide_permissions, add_slide_permissions,
  set_slide_permissions, delete_slide_permissions
- Admin Key: get_admin_key, enable_admin_key, disable_admin_key
- Attachment: get_attachments, get_attachment_by_id, delete_attachment,
  get_blogpost_attachments, get_custom_content_attachments, get_label_attachments,
  get_page_attachments, get_attachment_thumbnail_by_id
- Label: get_attachment_labels, get_blog_post_labels, get_custom_content_labels,
  get_labels, get_page_labels, get_space_labels, get_space_content_labels
- Operation: get_attachment_operations, get_blog_post_operations,
  get_custom_content_operations, get_page_operations, get_whiteboard_operations,
  get_database_operations, get_smart_link_operations, get_folder_operations,
  get_space_operations, get_footer_comment_operations, get_inline_comment_operations
- Content Properties: get_attachment_content_properties, create_attachment_property,
  get_attachment_content_properties_by_id, update_attachment_property_by_id,
  delete_attachment_property_by_id, get_blogpost_content_properties,
  create_blogpost_property, get_blogpost_content_properties_by_id,
  update_blogpost_property_by_id, delete_blogpost_property_by_id,
  get_custom_content_content_properties, create_custom_content_property,
  get_custom_content_content_properties_by_id, update_custom_content_property_by_id,
  delete_custom_content_property_by_id, get_page_content_properties,
  create_page_property, get_page_content_properties_by_id, update_page_property_by_id,
  delete_page_property_by_id, get_whiteboard_content_properties,
  create_whiteboard_property, get_whiteboard_content_properties_by_id,
  update_whiteboard_property_by_id, delete_whiteboard_property_by_id,
  get_database_content_properties, create_database_property,
  get_database_content_properties_by_id, update_database_property_by_id,
  delete_database_property_by_id, get_smart_link_content_properties,
  create_smart_link_property, get_smart_link_content_properties_by_id,
  update_smart_link_property_by_id, delete_smart_link_property_by_id,
  get_folder_content_properties, create_folder_property,
  get_folder_content_properties_by_id, update_folder_property_by_id,
  delete_folder_property_by_id, get_comment_content_properties, create_comment_property,
  get_comment_content_properties_by_id, update_comment_property_by_id,
  delete_comment_property_by_id
- Version: get_attachment_versions, get_attachment_version_details,
  get_blog_post_versions, get_blog_post_version_details, get_page_versions,
  get_page_version_details, get_custom_content_versions,
  get_custom_content_version_details, get_footer_comment_versions,
  get_footer_comment_version_details, get_inline_comment_versions,
  get_inline_comment_version_details
- Comment: get_attachment_comments, get_custom_content_comments,
  get_page_footer_comments, get_page_inline_comments, get_blog_post_footer_comments,
  get_blog_post_inline_comments, get_footer_comments, create_footer_comment,
  get_footer_comment_by_id, update_footer_comment, delete_footer_comment,
  get_footer_comment_children, get_inline_comments, create_inline_comment,
  get_inline_comment_by_id, update_inline_comment, delete_inline_comment,
  get_inline_comment_children
- Blog Post: get_blog_posts, create_blog_post, get_blog_post_by_id, update_blog_post,
  delete_blog_post, get_label_blog_posts, get_blog_posts_in_space
- Custom Content: get_custom_content_by_type_in_blog_post, get_custom_content_by_type,
  create_custom_content, get_custom_content_by_id, update_custom_content,
  delete_custom_content, get_custom_content_by_type_in_page,
  get_custom_content_by_type_in_space
- Like: get_blog_post_like_count, get_blog_post_like_users, get_page_like_count,
  get_page_like_users, get_footer_like_count, get_footer_like_users,
  get_inline_like_count, get_inline_like_users
- Content: convert_content_ids_to_content_types
- Page: get_label_pages, get_pages, create_page, get_page_by_id, update_page,
  delete_page, update_page_title, get_pages_in_space
- Redactions: post_redact_page, post_redact_blog
- Whiteboard: create_whiteboard, get_whiteboard_by_id, delete_whiteboard
- Children: get_whiteboard_direct_children, get_database_direct_children,
  get_smart_link_direct_children, get_folder_direct_children, get_child_pages,
  get_child_custom_content, get_page_direct_children
- Descendants: get_whiteboard_descendants, get_database_descendants,
  get_smart_link_descendants, get_folder_descendants, get_page_descendants
- Ancestors: get_whiteboard_ancestors, get_database_ancestors, get_smart_link_ancestors,
  get_folder_ancestors, get_page_ancestors
- Database: create_database, get_database_by_id, delete_database, get_database_fields,
  get_database_views, get_database_entry_by_id, get_database_entries,
  create_database_entries, update_database_entries
- Smart Link: create_smart_link, get_smart_link_by_id, delete_smart_link
- Folder: create_folder, get_folder_by_id, delete_folder
- Space: get_spaces, create_space, get_space_by_id
- Space Properties: get_space_properties, create_space_property,
  get_space_property_by_id, update_space_property_by_id, delete_space_property_by_id
- Space Permissions: get_space_permissions_assignments, get_available_space_permissions
- Space Permission Transition: list_space_permission_combinations,
  generate_space_permission_combinations, bulk_assign_space_permission_roles,
  bulk_remove_space_permission_access, get_space_permission_transition_task_status
- Space Roles: get_available_space_roles, create_space_role, get_space_roles_by_id,
  update_space_role, delete_space_role, get_space_role_mode, get_space_role_assignments,
  set_space_role_assignments
- Task: get_tasks, get_task_by_id, update_task
- User: create_bulk_user_lookup, check_access_by_email, invite_by_email
- Data Policies: get_data_policy_metadata, get_data_policy_spaces
- Classification Level: get_classification_levels,
  get_space_default_classification_level, put_space_default_classification_level,
  delete_space_default_classification_level, get_page_classification_level,
  put_page_classification_level, post_page_classification_level,
  get_blog_post_classification_level, put_blog_post_classification_level,
  post_blog_post_classification_level, get_whiteboard_classification_level,
  put_whiteboard_classification_level, post_whiteboard_classification_level,
  get_database_classification_level, put_database_classification_level,
  post_database_classification_level
- App Properties: get_forge_app_properties, get_forge_app_property,
  put_forge_app_property, delete_forge_app_property

## Capabilities

### `get_page_restriction_state(id: int) -> Any`

Get page restriction state.

`GET /pages/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_page_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set page restriction state.

`PUT /pages/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_blog_post_restriction_state(id: int) -> Any`

Get blog post restriction state.

`GET /blogposts/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_blog_post_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set blog post restriction state.

`PUT /blogposts/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_database_restriction_state(id: int) -> Any`

Get database restriction state.

`GET /databases/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_database_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set database restriction state.

`PUT /databases/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_whiteboard_restriction_state(id: int) -> Any`

Get whiteboard restriction state.

`GET /whiteboards/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_whiteboard_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set whiteboard restriction state.

`PUT /whiteboards/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_folder_restriction_state(id: int) -> Any`

Get folder restriction state.

`GET /folders/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_folder_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set folder restriction state.

`PUT /folders/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_slide_restriction_state(id: int) -> Any`

Get slide restriction state.

`GET /slides/{id}/restriction-state`

- Flags: read-only
- A step that uses it is safe: yes

### `set_slide_restriction_state(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set slide restriction state.

`PUT /slides/{id}/restriction-state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_page_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get page permissions.

`GET /pages/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_page_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add page permissions.

`POST /pages/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_page_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set page permissions.

`PUT /pages/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_page_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete page permissions.

`DELETE /pages/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_blog_post_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get blog post permissions.

`GET /blogposts/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_blog_post_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add blog post permissions.

`POST /blogposts/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_blog_post_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set blog post permissions.

`PUT /blogposts/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_blog_post_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete blog post permissions.

`DELETE /blogposts/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_database_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get database permissions.

`GET /databases/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_database_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add database permissions.

`POST /databases/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_database_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set database permissions.

`PUT /databases/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_database_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete database permissions.

`DELETE /databases/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_whiteboard_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get whiteboard permissions.

`GET /whiteboards/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_whiteboard_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add whiteboard permissions.

`POST /whiteboards/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_whiteboard_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set whiteboard permissions.

`PUT /whiteboards/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_whiteboard_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete whiteboard permissions.

`DELETE /whiteboards/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_folder_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get folder permissions.

`GET /folders/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_folder_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add folder permissions.

`POST /folders/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_folder_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set folder permissions.

`PUT /folders/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_folder_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete folder permissions.

`DELETE /folders/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_slide_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get slide permissions.

`GET /slides/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `add_slide_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Add slide permissions.

`POST /slides/{id}/permissions`

- Flags: neither
- A step that uses it is safe: no

### `set_slide_permissions(id: int, body: dict[str, typing.Any], allow_self_lockout: bool | None = None) -> Any`

Set slide permissions.

`PUT /slides/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_slide_permissions(id: int, operation: str | None = None, principal_type: str | None = None, principal_id: str | None = None, allow_self_lockout: bool | None = None) -> Any`

Delete slide permissions.

`DELETE /slides/{id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_admin_key() -> Any`

Get Admin Key.

`GET /admin-key`

- Flags: read-only
- A step that uses it is safe: yes

### `enable_admin_key(body: dict[str, typing.Any] | None = None) -> Any`

Enable Admin Key.

`POST /admin-key`

- Flags: neither
- A step that uses it is safe: no

### `disable_admin_key() -> Any`

Disable Admin Key.

`DELETE /admin-key`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_attachments(sort: str | None = None, cursor: str | None = None, status: list[str] | None = None, media_type: str | None = None, filename: str | None = None, limit: int | None = None) -> Any`

Get attachments.

`GET /attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_by_id(id: str, version: int | None = None, include_labels: bool | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None, include_collaborators: bool | None = None) -> Any`

Get attachment by id.

`GET /attachments/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_attachment(id: int, purge: bool | None = None) -> Any`

Delete attachment.

`DELETE /attachments/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_attachment_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for attachment.

`GET /attachments/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_operations(id: str) -> Any`

Get permitted operations for attachment.

`GET /attachments/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_content_properties(attachment_id: str, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for attachment.

`GET /attachments/{attachment-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_attachment_property(attachment_id: str, body: dict[str, typing.Any]) -> Any`

Create content property for attachment.

`POST /attachments/{attachment-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_attachment_content_properties_by_id(attachment_id: str, property_id: int) -> Any`

Get content property for attachment by id.

`GET /attachments/{attachment-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_attachment_property_by_id(attachment_id: str, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for attachment by id.

`PUT /attachments/{attachment-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_attachment_property_by_id(attachment_id: str, property_id: int) -> Any`

Delete content property for attachment by id.

`DELETE /attachments/{attachment-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_attachment_versions(id: str, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get attachment versions.

`GET /attachments/{id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_version_details(attachment_id: str, version_number: int) -> Any`

Get version details for attachment version.

`GET /attachments/{attachment-id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_comments(id: str, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None, version: int | None = None) -> Any`

Get attachment comments.

`GET /attachments/{id}/footer-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_posts(id: list[int] | None = None, space_id: list[int] | None = None, sort: str | None = None, status: list[str] | None = None, title: str | None = None, body_format: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get blog posts.

`GET /blogposts`

- Flags: read-only
- A step that uses it is safe: yes

### `create_blog_post(body: dict[str, typing.Any], private: bool | None = None) -> Any`

Create blog post.

`POST /blogposts`

- Flags: neither
- A step that uses it is safe: no

### `get_blog_post_by_id(id: int, body_format: str | None = None, get_draft: bool | None = None, status: list[str] | None = None, version: int | None = None, include_labels: bool | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_likes: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None, include_favorited_by_current_user_status: bool | None = None, include_webresources: bool | None = None, include_collaborators: bool | None = None) -> Any`

Get blog post by id.

`GET /blogposts/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_blog_post(id: int, body: dict[str, typing.Any]) -> Any`

Update blog post.

`PUT /blogposts/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_blog_post(id: int, purge: bool | None = None, draft: bool | None = None) -> Any`

Delete blog post.

`DELETE /blogposts/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_blogpost_attachments(id: int, sort: str | None = None, cursor: str | None = None, status: list[str] | None = None, media_type: str | None = None, filename: str | None = None, limit: int | None = None) -> Any`

Get attachments for blog post.

`GET /blogposts/{id}/attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_by_type_in_blog_post(id: int, type: str, sort: str | None = None, cursor: str | None = None, limit: int | None = None, body_format: str | None = None) -> Any`

Get custom content by type in blog post.

`GET /blogposts/{id}/custom-content`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for blog post.

`GET /blogposts/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_like_count(id: int) -> Any`

Get like count for blog post.

`GET /blogposts/{id}/likes/count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_like_users(id: int, cursor: str | None = None, limit: int | None = None) -> Any`

Get account IDs of likes for blog post.

`GET /blogposts/{id}/likes/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blogpost_content_properties(blogpost_id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for blog post.

`GET /blogposts/{blogpost-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_blogpost_property(blogpost_id: int, body: dict[str, typing.Any]) -> Any`

Create content property for blog post.

`POST /blogposts/{blogpost-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_blogpost_content_properties_by_id(blogpost_id: int, property_id: int) -> Any`

Get content property for blog post by id.

`GET /blogposts/{blogpost-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_blogpost_property_by_id(blogpost_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for blog post by id.

`PUT /blogposts/{blogpost-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_blogpost_property_by_id(blogpost_id: int, property_id: int) -> Any`

Delete content property for blogpost by id.

`DELETE /blogposts/{blogpost-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_blog_post_operations(id: int) -> Any`

Get permitted operations for blog post.

`GET /blogposts/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_versions(id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get blog post versions.

`GET /blogposts/{id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_version_details(blogpost_id: int, version_number: int) -> Any`

Get version details for blog post version.

`GET /blogposts/{blogpost-id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `convert_content_ids_to_content_types(body: dict[str, typing.Any]) -> Any`

Convert content ids to content types.

`POST /content/convert-ids-to-types`

- Flags: neither
- A step that uses it is safe: no

### `get_custom_content_by_type(type: str, id: list[int] | None = None, space_id: list[int] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None, body_format: str | None = None) -> Any`

Get custom content by type.

`GET /custom-content`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_content(body: dict[str, typing.Any]) -> Any`

Create custom content.

`POST /custom-content`

- Flags: neither
- A step that uses it is safe: no

### `get_custom_content_by_id(id: int, body_format: str | None = None, version: int | None = None, include_labels: bool | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None, include_collaborators: bool | None = None) -> Any`

Get custom content by id.

`GET /custom-content/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_content(id: int, body: dict[str, typing.Any]) -> Any`

Update custom content.

`PUT /custom-content/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_custom_content(id: int, purge: bool | None = None) -> Any`

Delete custom content.

`DELETE /custom-content/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_custom_content_attachments(id: int, sort: str | None = None, cursor: str | None = None, status: list[str] | None = None, media_type: str | None = None, filename: str | None = None, limit: int | None = None) -> Any`

Get attachments for custom content.

`GET /custom-content/{id}/attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_comments(id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get custom content comments.

`GET /custom-content/{id}/footer-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for custom content.

`GET /custom-content/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_operations(id: int) -> Any`

Get permitted operations for custom content.

`GET /custom-content/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_content_properties(custom_content_id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for custom content.

`GET /custom-content/{custom-content-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_content_property(custom_content_id: int, body: dict[str, typing.Any]) -> Any`

Create content property for custom content.

`POST /custom-content/{custom-content-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_custom_content_content_properties_by_id(custom_content_id: int, property_id: int) -> Any`

Get content property for custom content by id.

`GET /custom-content/{custom-content-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_content_property_by_id(custom_content_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for custom content by id.

`PUT /custom-content/{custom-content-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_custom_content_property_by_id(custom_content_id: int, property_id: int) -> Any`

Delete content property for custom content by id.

`DELETE /custom-content/{custom-content-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_labels(label_id: list[int] | None = None, prefix: list[str] | None = None, cursor: str | None = None, sort: str | None = None, limit: int | None = None) -> Any`

Get labels.

`GET /labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_label_attachments(id: int, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get attachments for label.

`GET /labels/{id}/attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_label_blog_posts(id: int, space_id: list[int] | None = None, body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get blog posts for label.

`GET /labels/{id}/blogposts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_label_pages(id: int, space_id: list[int] | None = None, body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get pages for label.

`GET /labels/{id}/pages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_pages(id: list[int] | None = None, space_id: list[int] | None = None, sort: str | None = None, status: list[str] | None = None, title: str | None = None, body_format: str | None = None, subtype: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get pages.

`GET /pages`

- Flags: read-only
- A step that uses it is safe: yes

### `create_page(body: dict[str, typing.Any], embedded: bool | None = None, private: bool | None = None, root_level: bool | None = None) -> Any`

Create page.

`POST /pages`

- Flags: neither
- A step that uses it is safe: no

### `get_page_by_id(id: int, body_format: str | None = None, get_draft: bool | None = None, status: list[str] | None = None, version: int | None = None, include_labels: bool | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_likes: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None, include_favorited_by_current_user_status: bool | None = None, include_webresources: bool | None = None, include_collaborators: bool | None = None, include_direct_children: bool | None = None) -> Any`

Get page by id.

`GET /pages/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_page(id: int, body: dict[str, typing.Any]) -> Any`

Update page.

`PUT /pages/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_page(id: int, purge: bool | None = None, draft: bool | None = None) -> Any`

Delete page.

`DELETE /pages/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_page_attachments(id: int, sort: str | None = None, cursor: str | None = None, status: list[str] | None = None, media_type: str | None = None, filename: str | None = None, limit: int | None = None) -> Any`

Get attachments for page.

`GET /pages/{id}/attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_by_type_in_page(id: int, type: str, sort: str | None = None, cursor: str | None = None, limit: int | None = None, body_format: str | None = None) -> Any`

Get custom content by type in page.

`GET /pages/{id}/custom-content`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for page.

`GET /pages/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_like_count(id: int) -> Any`

Get like count for page.

`GET /pages/{id}/likes/count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_like_users(id: int, cursor: str | None = None, limit: int | None = None) -> Any`

Get account IDs of likes for page.

`GET /pages/{id}/likes/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_operations(id: int) -> Any`

Get permitted operations for page.

`GET /pages/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_content_properties(page_id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for page.

`GET /pages/{page-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_page_property(page_id: int, body: dict[str, typing.Any]) -> Any`

Create content property for page.

`POST /pages/{page-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_page_content_properties_by_id(page_id: int, property_id: int) -> Any`

Get content property for page by id.

`GET /pages/{page-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_page_property_by_id(page_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for page by id.

`PUT /pages/{page-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_page_property_by_id(page_id: int, property_id: int) -> Any`

Delete content property for page by id.

`DELETE /pages/{page-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_redact_page(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Redact Content in a Confluence Page.

`POST /pages/{id}/redact`

- Flags: neither
- A step that uses it is safe: no

### `post_redact_blog(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Redact Content in a Confluence Blog Post.

`POST /blogposts/{id}/redact`

- Flags: neither
- A step that uses it is safe: no

### `update_page_title(id: int, body: dict[str, typing.Any]) -> Any`

Update page title.

`PUT /pages/{id}/title`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_page_versions(id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get page versions.

`GET /pages/{id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `create_whiteboard(body: dict[str, typing.Any], private: bool | None = None) -> Any`

Create whiteboard.

`POST /whiteboards`

- Flags: neither
- A step that uses it is safe: no

### `get_whiteboard_by_id(id: int, include_collaborators: bool | None = None, include_direct_children: bool | None = None, include_operations: bool | None = None, include_properties: bool | None = None) -> Any`

Get whiteboard by id.

`GET /whiteboards/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_whiteboard(id: int) -> Any`

Delete whiteboard.

`DELETE /whiteboards/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_whiteboard_content_properties(id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for whiteboard.

`GET /whiteboards/{id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_whiteboard_property(id: int, body: dict[str, typing.Any]) -> Any`

Create content property for whiteboard.

`POST /whiteboards/{id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_whiteboard_content_properties_by_id(whiteboard_id: int, property_id: int) -> Any`

Get content property for whiteboard by id.

`GET /whiteboards/{whiteboard-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_whiteboard_property_by_id(whiteboard_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for whiteboard by id.

`PUT /whiteboards/{whiteboard-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_whiteboard_property_by_id(whiteboard_id: int, property_id: int) -> Any`

Delete content property for whiteboard by id.

`DELETE /whiteboards/{whiteboard-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_whiteboard_operations(id: int) -> Any`

Get permitted operations for a whiteboard.

`GET /whiteboards/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_whiteboard_direct_children(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get direct children of a whiteboard.

`GET /whiteboards/{id}/direct-children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_whiteboard_descendants(id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None) -> Any`

Get descendants of a whiteboard.

`GET /whiteboards/{id}/descendants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_whiteboard_ancestors(id: int, limit: int | None = None) -> Any`

Get all ancestors of whiteboard.

`GET /whiteboards/{id}/ancestors`

- Flags: read-only
- A step that uses it is safe: yes

### `create_database(body: dict[str, typing.Any], private: bool | None = None) -> Any`

Create database.

`POST /databases`

- Flags: neither
- A step that uses it is safe: no

### `get_database_by_id(id: int, include_collaborators: bool | None = None, include_direct_children: bool | None = None, include_operations: bool | None = None, include_properties: bool | None = None) -> Any`

Get database by id.

`GET /databases/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_database(id: int) -> Any`

Delete database.

`DELETE /databases/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_database_content_properties(id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for database.

`GET /databases/{id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_database_property(id: int, body: dict[str, typing.Any]) -> Any`

Create content property for database.

`POST /databases/{id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_database_content_properties_by_id(database_id: int, property_id: int) -> Any`

Get content property for database by id.

`GET /databases/{database-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_database_property_by_id(database_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for database by id.

`PUT /databases/{database-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_database_property_by_id(database_id: int, property_id: int) -> Any`

Delete content property for database by id.

`DELETE /databases/{database-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_database_operations(id: int) -> Any`

Get permitted operations for a database.

`GET /databases/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_direct_children(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get direct children of a database.

`GET /databases/{id}/direct-children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_descendants(id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None) -> Any`

Get descendants of a database.

`GET /databases/{id}/descendants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_ancestors(id: int, limit: int | None = None) -> Any`

Get all ancestors of database.

`GET /databases/{id}/ancestors`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_fields(id: str, limit: int | None = None, cursor: str | None = None, if_none_match: str | None = None) -> Any`

Get fields for database.

`GET /databases/{id}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_views(id: str, limit: int | None = None, cursor: str | None = None, if_none_match: str | None = None) -> Any`

Get views for database.

`GET /databases/{id}/views`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_entry_by_id(id: str, entry_id: str, if_none_match: str | None = None) -> Any`

Get entry by id.

`GET /databases/{id}/entries/{entryId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_database_entries(id: str, limit: int | None = None, cursor: str | None = None, if_none_match: str | None = None, sort: str | None = None, filter: dict[str, typing.Any] | None = None) -> Any`

Get entries for database.

`GET /databases/{id}/entries`

- Flags: read-only
- A step that uses it is safe: yes

### `create_database_entries(id: str, body: dict[str, typing.Any]) -> Any`

Create entries for database.

`POST /databases/{id}/entries`

- Flags: neither
- A step that uses it is safe: no

### `update_database_entries(id: str, body: dict[str, typing.Any]) -> Any`

Update entries for database.

`PATCH /databases/{id}/entries`

- Flags: neither
- A step that uses it is safe: no

### `create_smart_link(body: dict[str, typing.Any]) -> Any`

Create Smart Link in the content tree.

`POST /embeds`

- Flags: neither
- A step that uses it is safe: no

### `get_smart_link_by_id(id: int, include_collaborators: bool | None = None, include_direct_children: bool | None = None, include_operations: bool | None = None, include_properties: bool | None = None) -> Any`

Get Smart Link in the content tree by id.

`GET /embeds/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_smart_link(id: int) -> Any`

Delete Smart Link in the content tree.

`DELETE /embeds/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_smart_link_content_properties(id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for Smart Link in the content tree.

`GET /embeds/{id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_smart_link_property(id: int, body: dict[str, typing.Any]) -> Any`

Create content property for Smart Link in the content tree.

`POST /embeds/{id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_smart_link_content_properties_by_id(embed_id: int, property_id: int) -> Any`

Get content property for Smart Link in the content tree by id.

`GET /embeds/{embed-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_smart_link_property_by_id(embed_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for Smart Link in the content tree by id.

`PUT /embeds/{embed-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_smart_link_property_by_id(embed_id: int, property_id: int) -> Any`

Delete content property for Smart Link in the content tree by id.

`DELETE /embeds/{embed-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_smart_link_operations(id: int) -> Any`

Get permitted operations for a Smart Link in the content tree.

`GET /embeds/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_smart_link_direct_children(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get direct children of a Smart Link.

`GET /embeds/{id}/direct-children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_smart_link_descendants(id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None) -> Any`

Get descendants of a smart link.

`GET /embeds/{id}/descendants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_smart_link_ancestors(id: int, limit: int | None = None) -> Any`

Get all ancestors of Smart Link in content tree.

`GET /embeds/{id}/ancestors`

- Flags: read-only
- A step that uses it is safe: yes

### `create_folder(body: dict[str, typing.Any]) -> Any`

Create folder.

`POST /folders`

- Flags: neither
- A step that uses it is safe: no

### `get_folder_by_id(id: int, include_collaborators: bool | None = None, include_direct_children: bool | None = None, include_operations: bool | None = None, include_properties: bool | None = None) -> Any`

Get folder by id.

`GET /folders/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_folder(id: int) -> Any`

Delete folder.

`DELETE /folders/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_folder_content_properties(id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for folder.

`GET /folders/{id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_folder_property(id: int, body: dict[str, typing.Any]) -> Any`

Create content property for folder.

`POST /folders/{id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_folder_content_properties_by_id(folder_id: int, property_id: int) -> Any`

Get content property for folder by id.

`GET /folders/{folder-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_folder_property_by_id(folder_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for folder by id.

`PUT /folders/{folder-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_folder_property_by_id(folder_id: int, property_id: int) -> Any`

Delete content property for folder by id.

`DELETE /folders/{folder-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_folder_operations(id: int) -> Any`

Get permitted operations for a folder.

`GET /folders/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_folder_direct_children(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get direct children of a folder.

`GET /folders/{id}/direct-children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_folder_descendants(id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None) -> Any`

Get descendants of folder.

`GET /folders/{id}/descendants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_folder_ancestors(id: int, limit: int | None = None) -> Any`

Get all ancestors of folder.

`GET /folders/{id}/ancestors`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_version_details(page_id: int, version_number: int) -> Any`

Get version details for page version.

`GET /pages/{page-id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_versions(custom_content_id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get custom content versions.

`GET /custom-content/{custom-content-id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_version_details(custom_content_id: int, version_number: int) -> Any`

Get version details for custom content version.

`GET /custom-content/{custom-content-id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_spaces(ids: list[int] | None = None, keys: list[str] | None = None, type: str | None = None, status: str | None = None, labels: list[str] | None = None, favorited_by: str | None = None, not_favorited_by: str | None = None, sort: str | None = None, description_format: str | None = None, include_icon: bool | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get spaces.

`GET /spaces`

- Flags: read-only
- A step that uses it is safe: yes

### `create_space(body: dict[str, typing.Any]) -> Any`

Create space.

`POST /spaces`

- Flags: neither
- A step that uses it is safe: no

### `get_space_by_id(id: int, description_format: str | None = None, include_icon: bool | None = None, include_operations: bool | None = None, include_properties: bool | None = None, include_permissions: bool | None = None, include_role_assignments: bool | None = None, include_labels: bool | None = None) -> Any`

Get space by id.

`GET /spaces/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_posts_in_space(id: int, sort: str | None = None, status: list[str] | None = None, title: str | None = None, body_format: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get blog posts in space.

`GET /spaces/{id}/blogposts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for space.

`GET /spaces/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_content_labels(id: int, prefix: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get labels for space content.

`GET /spaces/{id}/content/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_content_by_type_in_space(id: int, type: str, cursor: str | None = None, limit: int | None = None, body_format: str | None = None) -> Any`

Get custom content by type in space.

`GET /spaces/{id}/custom-content`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_operations(id: int) -> Any`

Get permitted operations for space.

`GET /spaces/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_pages_in_space(id: int, depth: str | None = None, sort: str | None = None, status: list[str] | None = None, title: str | None = None, body_format: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get pages in space.

`GET /spaces/{id}/pages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_properties(space_id: int, key: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get space properties in space.

`GET /spaces/{space-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_space_property(space_id: int, body: dict[str, typing.Any]) -> Any`

Create space property in space.

`POST /spaces/{space-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_space_property_by_id(space_id: int, property_id: int) -> Any`

Get space property by id.

`GET /spaces/{space-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_space_property_by_id(space_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update space property by id.

`PUT /spaces/{space-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_space_property_by_id(space_id: int, property_id: int) -> Any`

Delete space property by id.

`DELETE /spaces/{space-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_space_permissions_assignments(id: int, cursor: str | None = None, limit: int | None = None) -> Any`

Get space permissions assignments.

`GET /spaces/{id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_available_space_permissions(cursor: str | None = None, limit: int | None = None) -> Any`

Get available space permissions.

`GET /space-permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `list_space_permission_combinations(cursor: str | None = None, limit: int | None = None) -> Any`

List unassigned space permission combinations.

`GET /space-permissions/transition/combinations`

- Flags: read-only
- A step that uses it is safe: yes

### `generate_space_permission_combinations() -> Any`

Generate space permission combinations.

`POST /space-permissions/transition/combinations`

- Flags: neither
- A step that uses it is safe: no

### `bulk_assign_space_permission_roles(body: dict[str, typing.Any]) -> Any`

Bulk assign space permission roles.

`POST /space-permissions/transition/role-assignments`

- Flags: neither
- A step that uses it is safe: no

### `bulk_remove_space_permission_access(body: dict[str, typing.Any]) -> Any`

Bulk remove space permission access.

`POST /space-permissions/transition/access-removals`

- Flags: neither
- A step that uses it is safe: no

### `get_space_permission_transition_task_status(task_id: str) -> Any`

Get space permission transition task status.

`GET /space-permissions/transition/tasks/{taskId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_available_space_roles(space_id: str | None = None, role_type: str | None = None, principal_id: str | None = None, principal_type: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get available space roles.

`GET /space-roles`

- Flags: read-only
- A step that uses it is safe: yes

### `create_space_role(body: dict[str, typing.Any]) -> Any`

Create a space role.

`POST /space-roles`

- Flags: neither
- A step that uses it is safe: no

### `get_space_roles_by_id(id: int) -> Any`

Get space role by ID.

`GET /space-roles/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_space_role(id: str, body: dict[str, typing.Any]) -> Any`

Update a space role.

`PUT /space-roles/{id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_space_role(id: str) -> Any`

Delete a space role.

`DELETE /space-roles/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_space_role_mode() -> Any`

Get space role mode.

`GET /space-role-mode`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_role_assignments(id: int, role_id: str | None = None, role_type: str | None = None, principal_id: str | None = None, principal_type: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get space role assignments.

`GET /spaces/{id}/role-assignments`

- Flags: read-only
- A step that uses it is safe: yes

### `set_space_role_assignments(id: int, body: list[dict[str, typing.Any]]) -> Any`

Set space role assignments.

`POST /spaces/{id}/role-assignments`

- Flags: neither
- A step that uses it is safe: no

### `get_page_footer_comments(id: int, body_format: str | None = None, status: list[str] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get footer comments for page.

`GET /pages/{id}/footer-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_inline_comments(id: int, body_format: str | None = None, status: list[str] | None = None, resolution_status: list[str] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get inline comments for page.

`GET /pages/{id}/inline-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_footer_comments(id: int, body_format: str | None = None, status: list[str] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get footer comments for blog post.

`GET /blogposts/{id}/footer-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_blog_post_inline_comments(id: int, body_format: str | None = None, status: list[str] | None = None, resolution_status: list[str] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get inline comments for blog post.

`GET /blogposts/{id}/inline-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_comments(body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get footer comments.

`GET /footer-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `create_footer_comment(body: dict[str, typing.Any]) -> Any`

Create footer comment.

`POST /footer-comments`

- Flags: neither
- A step that uses it is safe: no

### `get_footer_comment_by_id(comment_id: int, body_format: str | None = None, version: int | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_likes: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None) -> Any`

Get footer comment by id.

`GET /footer-comments/{comment-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_footer_comment(comment_id: int, body: dict[str, typing.Any]) -> Any`

Update footer comment.

`PUT /footer-comments/{comment-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_footer_comment(comment_id: int) -> Any`

Delete footer comment.

`DELETE /footer-comments/{comment-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_footer_comment_children(id: int, body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get children footer comments.

`GET /footer-comments/{id}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_like_count(id: int) -> Any`

Get like count for footer comment.

`GET /footer-comments/{id}/likes/count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_like_users(id: int, cursor: str | None = None, limit: int | None = None) -> Any`

Get account IDs of likes for footer comment.

`GET /footer-comments/{id}/likes/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_comment_operations(id: int) -> Any`

Get permitted operations for footer comment.

`GET /footer-comments/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_comment_versions(id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get footer comment versions.

`GET /footer-comments/{id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_footer_comment_version_details(id: int, version_number: int) -> Any`

Get version details for footer comment version.

`GET /footer-comments/{id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_comments(body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get inline comments.

`GET /inline-comments`

- Flags: read-only
- A step that uses it is safe: yes

### `create_inline_comment(body: dict[str, typing.Any]) -> Any`

Create inline comment.

`POST /inline-comments`

- Flags: neither
- A step that uses it is safe: no

### `get_inline_comment_by_id(comment_id: int, body_format: str | None = None, version: int | None = None, include_properties: bool | None = None, include_operations: bool | None = None, include_likes: bool | None = None, include_versions: bool | None = None, include_version: bool | None = None) -> Any`

Get inline comment by id.

`GET /inline-comments/{comment-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_inline_comment(comment_id: int, body: dict[str, typing.Any]) -> Any`

Update inline comment.

`PUT /inline-comments/{comment-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_inline_comment(comment_id: int) -> Any`

Delete inline comment.

`DELETE /inline-comments/{comment-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_inline_comment_children(id: int, body_format: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get children inline comments.

`GET /inline-comments/{id}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_like_count(id: int) -> Any`

Get like count for inline comment.

`GET /inline-comments/{id}/likes/count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_like_users(id: int, cursor: str | None = None, limit: int | None = None) -> Any`

Get account IDs of likes for inline comment.

`GET /inline-comments/{id}/likes/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_comment_operations(id: int) -> Any`

Get permitted operations for inline comment.

`GET /inline-comments/{id}/operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_comment_versions(id: int, body_format: str | None = None, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get inline comment versions.

`GET /inline-comments/{id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_inline_comment_version_details(id: int, version_number: int) -> Any`

Get version details for inline comment version.

`GET /inline-comments/{id}/versions/{version-number}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_comment_content_properties(comment_id: int, key: str | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get content properties for comment.

`GET /comments/{comment-id}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `create_comment_property(comment_id: int, body: dict[str, typing.Any]) -> Any`

Create content property for comment.

`POST /comments/{comment-id}/properties`

- Flags: neither
- A step that uses it is safe: no

### `get_comment_content_properties_by_id(comment_id: int, property_id: int) -> Any`

Get content property for comment by id.

`GET /comments/{comment-id}/properties/{property-id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_comment_property_by_id(comment_id: int, property_id: int, body: dict[str, typing.Any]) -> Any`

Update content property for comment by id.

`PUT /comments/{comment-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_comment_property_by_id(comment_id: int, property_id: int) -> Any`

Delete content property for comment by id.

`DELETE /comments/{comment-id}/properties/{property-id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_tasks(body_format: str | None = None, include_blank_tasks: bool | None = None, status: str | None = None, task_id: list[int] | None = None, space_id: list[int] | None = None, page_id: list[int] | None = None, blogpost_id: list[int] | None = None, created_by: list[str] | None = None, assigned_to: list[str] | None = None, completed_by: list[str] | None = None, created_at_from: int | None = None, created_at_to: int | None = None, due_at_from: int | None = None, due_at_to: int | None = None, completed_at_from: int | None = None, completed_at_to: int | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get tasks.

`GET /tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `get_task_by_id(id: int, body_format: str | None = None) -> Any`

Get task by id.

`GET /tasks/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_task(id: int, body: dict[str, typing.Any], body_format: str | None = None) -> Any`

Update task.

`PUT /tasks/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_child_pages(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get child pages. Deprecated.

`GET /pages/{id}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_child_custom_content(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get child custom content.

`GET /custom-content/{id}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_direct_children(id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None) -> Any`

Get direct children of a page.

`GET /pages/{id}/direct-children`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_ancestors(id: int, limit: int | None = None) -> Any`

Get all ancestors of page.

`GET /pages/{id}/ancestors`

- Flags: read-only
- A step that uses it is safe: yes

### `get_page_descendants(id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None) -> Any`

Get descendants of page.

`GET /pages/{id}/descendants`

- Flags: read-only
- A step that uses it is safe: yes

### `create_bulk_user_lookup(body: dict[str, typing.Any]) -> Any`

Create bulk user lookup using ids.

`POST /users-bulk`

- Flags: neither
- A step that uses it is safe: no

### `check_access_by_email(body: dict[str, typing.Any]) -> Any`

Check site access for a list of emails.

`POST /user/access/check-access-by-email`

- Flags: neither
- A step that uses it is safe: no

### `invite_by_email(body: dict[str, typing.Any]) -> Any`

Invite a list of emails to the site.

`POST /user/access/invite-by-email`

- Flags: neither
- A step that uses it is safe: no

### `get_data_policy_metadata() -> Any`

Get data policy metadata for the workspace.

`GET /data-policies/metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `get_data_policy_spaces(ids: list[int] | None = None, keys: list[str] | None = None, sort: str | None = None, cursor: str | None = None, limit: int | None = None) -> Any`

Get spaces with data policies.

`GET /data-policies/spaces`

- Flags: read-only
- A step that uses it is safe: yes

### `get_classification_levels() -> Any`

Get list of classification levels.

`GET /classification-levels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_space_default_classification_level(id: int) -> Any`

Get space default classification level.

`GET /spaces/{id}/classification-level/default`

- Flags: read-only
- A step that uses it is safe: yes

### `put_space_default_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Update space default classification level.

`PUT /spaces/{id}/classification-level/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_space_default_classification_level(id: int) -> Any`

Delete space default classification level.

`DELETE /spaces/{id}/classification-level/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_page_classification_level(id: int, status: str | None = None) -> Any`

Get page classification level.

`GET /pages/{id}/classification-level`

- Flags: read-only
- A step that uses it is safe: yes

### `put_page_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Update page classification level.

`PUT /pages/{id}/classification-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_page_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Reset page classification level.

`POST /pages/{id}/classification-level/reset`

- Flags: neither
- A step that uses it is safe: no

### `get_blog_post_classification_level(id: int, status: str | None = None) -> Any`

Get blog post classification level.

`GET /blogposts/{id}/classification-level`

- Flags: read-only
- A step that uses it is safe: yes

### `put_blog_post_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Update blog post classification level.

`PUT /blogposts/{id}/classification-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_blog_post_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Reset blog post classification level.

`POST /blogposts/{id}/classification-level/reset`

- Flags: neither
- A step that uses it is safe: no

### `get_whiteboard_classification_level(id: int) -> Any`

Get whiteboard classification level.

`GET /whiteboards/{id}/classification-level`

- Flags: read-only
- A step that uses it is safe: yes

### `put_whiteboard_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Update whiteboard classification level.

`PUT /whiteboards/{id}/classification-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_whiteboard_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Reset whiteboard classification level.

`POST /whiteboards/{id}/classification-level/reset`

- Flags: neither
- A step that uses it is safe: no

### `get_database_classification_level(id: int) -> Any`

Get database classification level.

`GET /databases/{id}/classification-level`

- Flags: read-only
- A step that uses it is safe: yes

### `put_database_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Update database classification level.

`PUT /databases/{id}/classification-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_database_classification_level(id: int, body: dict[str, typing.Any]) -> Any`

Reset database classification level.

`POST /databases/{id}/classification-level/reset`

- Flags: neither
- A step that uses it is safe: no

### `get_attachment_thumbnail_by_id(id: str, version: int | None = None, height: int | None = None, width: int | None = None) -> Any`

Download attachment thumbnail by id.

`GET /attachments/{id}/thumbnail/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_forge_app_properties(cursor: str | None = None, limit: int | None = None) -> Any`

Get Forge app properties.

`GET /app/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `get_forge_app_property(property_key: str) -> Any`

Get a Forge app property by key.

`GET /app/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_forge_app_property(property_key: str, body: dict[str, typing.Any]) -> Any`

Create or update a Forge app property.

`PUT /app/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_forge_app_property(property_key: str) -> Any`

Deletes a Forge app property.

`DELETE /app/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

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

### `ConfluenceApi`

Calls Confluence Cloud.

```toml
[drivers.confluence]
use = "skein_drivers_confluence.driver:ConfluenceApi"
```

Install: `uv add "skein-drivers-confluence @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/confluence"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the site: https://your-site.atlassian.net. With an OAuth token or a token with scopes: https://api.atlassian.com/ex/confluence/<cloud id>. | `base_url` | `SKEIN_DRIVERS__CONFLUENCE__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__CONFLUENCE__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__CONFLUENCE__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__CONFLUENCE__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__CONFLUENCE__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic (email and API token), bearer (an OAuth token) or none. | `auth` | `SKEIN_DRIVERS__CONFLUENCE__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__CONFLUENCE__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__CONFLUENCE__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-confluence/0.1.0" | no | The name Confluence sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__CONFLUENCE__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__CONFLUENCE__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__CONFLUENCE__MAX_PAGES` |
| `email` | str | "" | no | The account of the API token. Needed with auth basic. | `email` | `SKEIN_DRIVERS__CONFLUENCE__EMAIL` |

### `ScriptedConfluence`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.confluence]
use = "skein_drivers_confluence.driver:ScriptedConfluence"
```

Install: `uv add "skein-drivers-confluence @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/confluence"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Confluence.
# Real ones are in <capability>.json.
answers:
  get_page_restriction_state: {}
  set_page_restriction_state: {}
  get_blog_post_restriction_state: {}
  set_blog_post_restriction_state: {}
  get_database_restriction_state: {}
  set_database_restriction_state: {}
  get_whiteboard_restriction_state: {}
  set_whiteboard_restriction_state: {}
  get_folder_restriction_state: {}
  set_folder_restriction_state: {}
  get_slide_restriction_state: {}
  set_slide_restriction_state: {}
  get_page_permissions: {}
  add_page_permissions: {}
  set_page_permissions: {}
  delete_page_permissions: null
  get_blog_post_permissions: {}
  add_blog_post_permissions: {}
  set_blog_post_permissions: {}
  delete_blog_post_permissions: null
  get_database_permissions: {}
  add_database_permissions: {}
  set_database_permissions: {}
  delete_database_permissions: null
  get_whiteboard_permissions: {}
  add_whiteboard_permissions: {}
  set_whiteboard_permissions: {}
  delete_whiteboard_permissions: null
  get_folder_permissions: {}
  add_folder_permissions: {}
  set_folder_permissions: {}
  delete_folder_permissions: null
  get_slide_permissions: {}
  add_slide_permissions: {}
  set_slide_permissions: {}
  delete_slide_permissions: null
  get_admin_key: {}
  enable_admin_key: {}
  disable_admin_key: null
  get_attachments: {}
  get_attachment_by_id: {}
  delete_attachment: null
  get_attachment_labels: {}
  get_attachment_operations: {}
  get_attachment_content_properties: {}
  create_attachment_property: {}
  get_attachment_content_properties_by_id: {}
  update_attachment_property_by_id: {}
  delete_attachment_property_by_id: null
  get_attachment_versions: {}
  get_attachment_version_details: {}
  get_attachment_comments: {}
  get_blog_posts: {}
  create_blog_post: {}
  get_blog_post_by_id: {}
  update_blog_post: {}
  delete_blog_post: null
  get_blogpost_attachments: {}
  get_custom_content_by_type_in_blog_post: {}
  get_blog_post_labels: {}
  get_blog_post_like_count: {}
  get_blog_post_like_users: {}
  get_blogpost_content_properties: {}
  create_blogpost_property: {}
  get_blogpost_content_properties_by_id: {}
  update_blogpost_property_by_id: {}
  delete_blogpost_property_by_id: null
  get_blog_post_operations: {}
  get_blog_post_versions: {}
  get_blog_post_version_details: {}
  convert_content_ids_to_content_types: {}
  get_custom_content_by_type: {}
  create_custom_content: {}
  get_custom_content_by_id: {}
  update_custom_content: {}
  delete_custom_content: null
  get_custom_content_attachments: {}
  get_custom_content_comments: {}
  get_custom_content_labels: {}
  get_custom_content_operations: {}
  get_custom_content_content_properties: {}
  create_custom_content_property: {}
  get_custom_content_content_properties_by_id: {}
  update_custom_content_property_by_id: {}
  delete_custom_content_property_by_id: null
  get_labels: {}
  get_label_attachments: {}
  get_label_blog_posts: {}
  get_label_pages: {}
  get_pages: {}
  create_page: {}
  get_page_by_id: {}
  update_page: {}
  delete_page: null
  get_page_attachments: {}
  get_custom_content_by_type_in_page: {}
  get_page_labels: {}
  get_page_like_count: {}
  get_page_like_users: {}
  get_page_operations: {}
  get_page_content_properties: {}
  create_page_property: {}
  get_page_content_properties_by_id: {}
  update_page_property_by_id: {}
  delete_page_property_by_id: null
  post_redact_page: {}
  post_redact_blog: {}
  update_page_title: {}
  get_page_versions: {}
  create_whiteboard: {}
  get_whiteboard_by_id: {}
  delete_whiteboard: null
  get_whiteboard_content_properties: {}
  create_whiteboard_property: {}
  get_whiteboard_content_properties_by_id: {}
  update_whiteboard_property_by_id: {}
  delete_whiteboard_property_by_id: null
  get_whiteboard_operations: {}
  get_whiteboard_direct_children: {}
  get_whiteboard_descendants: {}
  get_whiteboard_ancestors: {}
  create_database: {}
  get_database_by_id: {}
  delete_database: null
  get_database_content_properties: {}
  create_database_property: {}
  get_database_content_properties_by_id: {}
  update_database_property_by_id: {}
  delete_database_property_by_id: null
  get_database_operations: {}
  get_database_direct_children: {}
  get_database_descendants: {}
  get_database_ancestors: {}
  get_database_fields: {}
  get_database_views: {}
  get_database_entry_by_id: {}
  get_database_entries: {}
  create_database_entries: {}
  update_database_entries: {}
  create_smart_link: {}
  get_smart_link_by_id: {}
  delete_smart_link: null
  get_smart_link_content_properties: {}
  create_smart_link_property: {}
  get_smart_link_content_properties_by_id: {}
  update_smart_link_property_by_id: {}
  delete_smart_link_property_by_id: null
  get_smart_link_operations: {}
  get_smart_link_direct_children: {}
  get_smart_link_descendants: {}
  get_smart_link_ancestors: {}
  create_folder: {}
  get_folder_by_id: {}
  delete_folder: null
  get_folder_content_properties: {}
  create_folder_property: {}
  get_folder_content_properties_by_id: {}
  update_folder_property_by_id: {}
  delete_folder_property_by_id: null
  get_folder_operations: {}
  get_folder_direct_children: {}
  get_folder_descendants: {}
  get_folder_ancestors: {}
  get_page_version_details: {}
  get_custom_content_versions: {}
  get_custom_content_version_details: {}
  get_spaces: {}
  create_space: {}
  get_space_by_id: {}
  get_blog_posts_in_space: {}
  get_space_labels: {}
  get_space_content_labels: {}
  get_custom_content_by_type_in_space: {}
  get_space_operations: {}
  get_pages_in_space: {}
  get_space_properties: {}
  create_space_property: {}
  get_space_property_by_id: {}
  update_space_property_by_id: {}
  delete_space_property_by_id: null
  get_space_permissions_assignments: {}
  get_available_space_permissions: {}
  list_space_permission_combinations: {}
  generate_space_permission_combinations: {}
  bulk_assign_space_permission_roles: {}
  bulk_remove_space_permission_access: {}
  get_space_permission_transition_task_status: {}
  get_available_space_roles: {}
  create_space_role: {}
  get_space_roles_by_id: {}
  update_space_role: {}
  delete_space_role: {}
  get_space_role_mode: {}
  get_space_role_assignments: {}
  set_space_role_assignments: {}
  get_page_footer_comments: {}
  get_page_inline_comments: {}
  get_blog_post_footer_comments: {}
  get_blog_post_inline_comments: {}
  get_footer_comments: {}
  create_footer_comment: {}
  get_footer_comment_by_id: {}
  update_footer_comment: {}
  delete_footer_comment: null
  get_footer_comment_children: {}
  get_footer_like_count: {}
  get_footer_like_users: {}
  get_footer_comment_operations: {}
  get_footer_comment_versions: {}
  get_footer_comment_version_details: {}
  get_inline_comments: {}
  create_inline_comment: {}
  get_inline_comment_by_id: {}
  update_inline_comment: {}
  delete_inline_comment: null
  get_inline_comment_children: {}
  get_inline_like_count: {}
  get_inline_like_users: {}
  get_inline_comment_operations: {}
  get_inline_comment_versions: {}
  get_inline_comment_version_details: {}
  get_comment_content_properties: {}
  create_comment_property: {}
  get_comment_content_properties_by_id: {}
  update_comment_property_by_id: {}
  delete_comment_property_by_id: null
  get_tasks: {}
  get_task_by_id: {}
  update_task: {}
  get_child_pages: {}
  get_child_custom_content: {}
  get_page_direct_children: {}
  get_page_ancestors: {}
  get_page_descendants: {}
  create_bulk_user_lookup: {}
  check_access_by_email: {}
  invite_by_email: null
  get_data_policy_metadata: {}
  get_data_policy_spaces: {}
  get_classification_levels: []
  get_space_default_classification_level: {}
  put_space_default_classification_level: null
  delete_space_default_classification_level: null
  get_page_classification_level: {}
  put_page_classification_level: null
  post_page_classification_level: null
  get_blog_post_classification_level: {}
  put_blog_post_classification_level: null
  post_blog_post_classification_level: null
  get_whiteboard_classification_level: {}
  put_whiteboard_classification_level: null
  post_whiteboard_classification_level: null
  get_database_classification_level: {}
  put_database_classification_level: null
  post_database_classification_level: null
  get_attachment_thumbnail_by_id: null
  get_forge_app_properties: {}
  get_forge_app_property: {}
  put_forge_app_property: null
  delete_forge_app_property: null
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
