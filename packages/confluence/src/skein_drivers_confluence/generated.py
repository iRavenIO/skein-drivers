"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Confluence(Driver):
    """The Confluence Cloud REST API v2, version 2.0.0.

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
    """

    server: ClassVar[str] = "https://no-default/wiki/api/v2"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "get_page_restriction_state": {
            "method": "GET",
            "path": "/pages/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_page_restriction_state": {
            "method": "PUT",
            "path": "/pages/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_blog_post_restriction_state": {
            "method": "GET",
            "path": "/blogposts/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_blog_post_restriction_state": {
            "method": "PUT",
            "path": "/blogposts/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_database_restriction_state": {
            "method": "GET",
            "path": "/databases/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_database_restriction_state": {
            "method": "PUT",
            "path": "/databases/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_whiteboard_restriction_state": {
            "method": "GET",
            "path": "/whiteboards/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_whiteboard_restriction_state": {
            "method": "PUT",
            "path": "/whiteboards/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_folder_restriction_state": {
            "method": "GET",
            "path": "/folders/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_folder_restriction_state": {
            "method": "PUT",
            "path": "/folders/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_slide_restriction_state": {
            "method": "GET",
            "path": "/slides/{id}/restriction-state",
            "params": {"id": "path id"},
        },
        "set_slide_restriction_state": {
            "method": "PUT",
            "path": "/slides/{id}/restriction-state",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "get_page_permissions": {
            "method": "GET",
            "path": "/pages/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_page_permissions": {
            "method": "POST",
            "path": "/pages/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_page_permissions": {
            "method": "PUT",
            "path": "/pages/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_page_permissions": {
            "method": "DELETE",
            "path": "/pages/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_blog_post_permissions": {
            "method": "GET",
            "path": "/blogposts/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_blog_post_permissions": {
            "method": "POST",
            "path": "/blogposts/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_blog_post_permissions": {
            "method": "PUT",
            "path": "/blogposts/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_blog_post_permissions": {
            "method": "DELETE",
            "path": "/blogposts/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_database_permissions": {
            "method": "GET",
            "path": "/databases/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_database_permissions": {
            "method": "POST",
            "path": "/databases/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_database_permissions": {
            "method": "PUT",
            "path": "/databases/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_database_permissions": {
            "method": "DELETE",
            "path": "/databases/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_whiteboard_permissions": {
            "method": "GET",
            "path": "/whiteboards/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_whiteboard_permissions": {
            "method": "POST",
            "path": "/whiteboards/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_whiteboard_permissions": {
            "method": "PUT",
            "path": "/whiteboards/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_whiteboard_permissions": {
            "method": "DELETE",
            "path": "/whiteboards/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_folder_permissions": {
            "method": "GET",
            "path": "/folders/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_folder_permissions": {
            "method": "POST",
            "path": "/folders/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_folder_permissions": {
            "method": "PUT",
            "path": "/folders/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_folder_permissions": {
            "method": "DELETE",
            "path": "/folders/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_slide_permissions": {
            "method": "GET",
            "path": "/slides/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "add_slide_permissions": {
            "method": "POST",
            "path": "/slides/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "set_slide_permissions": {
            "method": "PUT",
            "path": "/slides/{id}/permissions",
            "params": {"id": "path id", "allow_self_lockout": "query allow-self-lockout"},
            "body": "application/json",
        },
        "delete_slide_permissions": {
            "method": "DELETE",
            "path": "/slides/{id}/permissions",
            "params": {
                "id": "path id",
                "operation": "query operation",
                "principal_type": "query principal-type",
                "principal_id": "query principal-id",
                "allow_self_lockout": "query allow-self-lockout",
            },
        },
        "get_admin_key": {"method": "GET", "path": "/admin-key"},
        "enable_admin_key": {"method": "POST", "path": "/admin-key", "body": "application/json"},
        "disable_admin_key": {"method": "DELETE", "path": "/admin-key"},
        "get_attachments": {
            "method": "GET",
            "path": "/attachments",
            "params": {
                "sort": "query sort",
                "cursor": "query cursor",
                "status": "query status",
                "media_type": "query mediaType",
                "filename": "query filename",
                "limit": "query limit",
            },
        },
        "get_attachment_by_id": {
            "method": "GET",
            "path": "/attachments/{id}",
            "params": {
                "id": "path id",
                "version": "query version",
                "include_labels": "query include-labels",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
                "include_collaborators": "query include-collaborators",
            },
        },
        "delete_attachment": {
            "method": "DELETE",
            "path": "/attachments/{id}",
            "params": {"id": "path id", "purge": "query purge"},
        },
        "get_attachment_labels": {
            "method": "GET",
            "path": "/attachments/{id}/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_attachment_operations": {
            "method": "GET",
            "path": "/attachments/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_attachment_content_properties": {
            "method": "GET",
            "path": "/attachments/{attachment-id}/properties",
            "params": {
                "attachment_id": "path attachment-id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_attachment_property": {
            "method": "POST",
            "path": "/attachments/{attachment-id}/properties",
            "params": {"attachment_id": "path attachment-id"},
            "body": "application/json",
        },
        "get_attachment_content_properties_by_id": {
            "method": "GET",
            "path": "/attachments/{attachment-id}/properties/{property-id}",
            "params": {"attachment_id": "path attachment-id", "property_id": "path property-id"},
        },
        "update_attachment_property_by_id": {
            "method": "PUT",
            "path": "/attachments/{attachment-id}/properties/{property-id}",
            "params": {"attachment_id": "path attachment-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_attachment_property_by_id": {
            "method": "DELETE",
            "path": "/attachments/{attachment-id}/properties/{property-id}",
            "params": {"attachment_id": "path attachment-id", "property_id": "path property-id"},
        },
        "get_attachment_versions": {
            "method": "GET",
            "path": "/attachments/{id}/versions",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_attachment_version_details": {
            "method": "GET",
            "path": "/attachments/{attachment-id}/versions/{version-number}",
            "params": {
                "attachment_id": "path attachment-id",
                "version_number": "path version-number",
            },
        },
        "get_attachment_comments": {
            "method": "GET",
            "path": "/attachments/{id}/footer-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
                "version": "query version",
            },
        },
        "get_blog_posts": {
            "method": "GET",
            "path": "/blogposts",
            "params": {
                "id": "query id",
                "space_id": "query space-id",
                "sort": "query sort",
                "status": "query status",
                "title": "query title",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_blog_post": {
            "method": "POST",
            "path": "/blogposts",
            "params": {"private": "query private"},
            "body": "application/json",
        },
        "get_blog_post_by_id": {
            "method": "GET",
            "path": "/blogposts/{id}",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "get_draft": "query get-draft",
                "status": "query status",
                "version": "query version",
                "include_labels": "query include-labels",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_likes": "query include-likes",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
                "include_favorited_by_current_user_status": "query include-favorited-by-current-user-status",
                "include_webresources": "query include-webresources",
                "include_collaborators": "query include-collaborators",
            },
        },
        "update_blog_post": {
            "method": "PUT",
            "path": "/blogposts/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_blog_post": {
            "method": "DELETE",
            "path": "/blogposts/{id}",
            "params": {"id": "path id", "purge": "query purge", "draft": "query draft"},
        },
        "get_blogpost_attachments": {
            "method": "GET",
            "path": "/blogposts/{id}/attachments",
            "params": {
                "id": "path id",
                "sort": "query sort",
                "cursor": "query cursor",
                "status": "query status",
                "media_type": "query mediaType",
                "filename": "query filename",
                "limit": "query limit",
            },
        },
        "get_custom_content_by_type_in_blog_post": {
            "method": "GET",
            "path": "/blogposts/{id}/custom-content",
            "params": {
                "id": "path id",
                "type": "query type",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
                "body_format": "query body-format",
            },
        },
        "get_blog_post_labels": {
            "method": "GET",
            "path": "/blogposts/{id}/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_blog_post_like_count": {
            "method": "GET",
            "path": "/blogposts/{id}/likes/count",
            "params": {"id": "path id"},
        },
        "get_blog_post_like_users": {
            "method": "GET",
            "path": "/blogposts/{id}/likes/users",
            "params": {"id": "path id", "cursor": "query cursor", "limit": "query limit"},
        },
        "get_blogpost_content_properties": {
            "method": "GET",
            "path": "/blogposts/{blogpost-id}/properties",
            "params": {
                "blogpost_id": "path blogpost-id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_blogpost_property": {
            "method": "POST",
            "path": "/blogposts/{blogpost-id}/properties",
            "params": {"blogpost_id": "path blogpost-id"},
            "body": "application/json",
        },
        "get_blogpost_content_properties_by_id": {
            "method": "GET",
            "path": "/blogposts/{blogpost-id}/properties/{property-id}",
            "params": {"blogpost_id": "path blogpost-id", "property_id": "path property-id"},
        },
        "update_blogpost_property_by_id": {
            "method": "PUT",
            "path": "/blogposts/{blogpost-id}/properties/{property-id}",
            "params": {"blogpost_id": "path blogpost-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_blogpost_property_by_id": {
            "method": "DELETE",
            "path": "/blogposts/{blogpost-id}/properties/{property-id}",
            "params": {"blogpost_id": "path blogpost-id", "property_id": "path property-id"},
        },
        "get_blog_post_operations": {
            "method": "GET",
            "path": "/blogposts/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_blog_post_versions": {
            "method": "GET",
            "path": "/blogposts/{id}/versions",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_blog_post_version_details": {
            "method": "GET",
            "path": "/blogposts/{blogpost-id}/versions/{version-number}",
            "params": {"blogpost_id": "path blogpost-id", "version_number": "path version-number"},
        },
        "convert_content_ids_to_content_types": {
            "method": "POST",
            "path": "/content/convert-ids-to-types",
            "body": "application/json",
        },
        "get_custom_content_by_type": {
            "method": "GET",
            "path": "/custom-content",
            "params": {
                "type": "query type",
                "id": "query id",
                "space_id": "query space-id",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
                "body_format": "query body-format",
            },
        },
        "create_custom_content": {
            "method": "POST",
            "path": "/custom-content",
            "body": "application/json",
        },
        "get_custom_content_by_id": {
            "method": "GET",
            "path": "/custom-content/{id}",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "version": "query version",
                "include_labels": "query include-labels",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
                "include_collaborators": "query include-collaborators",
            },
        },
        "update_custom_content": {
            "method": "PUT",
            "path": "/custom-content/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_custom_content": {
            "method": "DELETE",
            "path": "/custom-content/{id}",
            "params": {"id": "path id", "purge": "query purge"},
        },
        "get_custom_content_attachments": {
            "method": "GET",
            "path": "/custom-content/{id}/attachments",
            "params": {
                "id": "path id",
                "sort": "query sort",
                "cursor": "query cursor",
                "status": "query status",
                "media_type": "query mediaType",
                "filename": "query filename",
                "limit": "query limit",
            },
        },
        "get_custom_content_comments": {
            "method": "GET",
            "path": "/custom-content/{id}/footer-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_custom_content_labels": {
            "method": "GET",
            "path": "/custom-content/{id}/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_custom_content_operations": {
            "method": "GET",
            "path": "/custom-content/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_custom_content_content_properties": {
            "method": "GET",
            "path": "/custom-content/{custom-content-id}/properties",
            "params": {
                "custom_content_id": "path custom-content-id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_custom_content_property": {
            "method": "POST",
            "path": "/custom-content/{custom-content-id}/properties",
            "params": {"custom_content_id": "path custom-content-id"},
            "body": "application/json",
        },
        "get_custom_content_content_properties_by_id": {
            "method": "GET",
            "path": "/custom-content/{custom-content-id}/properties/{property-id}",
            "params": {
                "custom_content_id": "path custom-content-id",
                "property_id": "path property-id",
            },
        },
        "update_custom_content_property_by_id": {
            "method": "PUT",
            "path": "/custom-content/{custom-content-id}/properties/{property-id}",
            "params": {
                "custom_content_id": "path custom-content-id",
                "property_id": "path property-id",
            },
            "body": "application/json",
        },
        "delete_custom_content_property_by_id": {
            "method": "DELETE",
            "path": "/custom-content/{custom-content-id}/properties/{property-id}",
            "params": {
                "custom_content_id": "path custom-content-id",
                "property_id": "path property-id",
            },
        },
        "get_labels": {
            "method": "GET",
            "path": "/labels",
            "params": {
                "label_id": "query label-id",
                "prefix": "query prefix",
                "cursor": "query cursor",
                "sort": "query sort",
                "limit": "query limit",
            },
        },
        "get_label_attachments": {
            "method": "GET",
            "path": "/labels/{id}/attachments",
            "params": {
                "id": "path id",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_label_blog_posts": {
            "method": "GET",
            "path": "/labels/{id}/blogposts",
            "params": {
                "id": "path id",
                "space_id": "query space-id",
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_label_pages": {
            "method": "GET",
            "path": "/labels/{id}/pages",
            "params": {
                "id": "path id",
                "space_id": "query space-id",
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_pages": {
            "method": "GET",
            "path": "/pages",
            "params": {
                "id": "query id",
                "space_id": "query space-id",
                "sort": "query sort",
                "status": "query status",
                "title": "query title",
                "body_format": "query body-format",
                "subtype": "query subtype",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_page": {
            "method": "POST",
            "path": "/pages",
            "params": {
                "embedded": "query embedded",
                "private": "query private",
                "root_level": "query root-level",
            },
            "body": "application/json",
        },
        "get_page_by_id": {
            "method": "GET",
            "path": "/pages/{id}",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "get_draft": "query get-draft",
                "status": "query status",
                "version": "query version",
                "include_labels": "query include-labels",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_likes": "query include-likes",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
                "include_favorited_by_current_user_status": "query include-favorited-by-current-user-status",
                "include_webresources": "query include-webresources",
                "include_collaborators": "query include-collaborators",
                "include_direct_children": "query include-direct-children",
            },
        },
        "update_page": {
            "method": "PUT",
            "path": "/pages/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_page": {
            "method": "DELETE",
            "path": "/pages/{id}",
            "params": {"id": "path id", "purge": "query purge", "draft": "query draft"},
        },
        "get_page_attachments": {
            "method": "GET",
            "path": "/pages/{id}/attachments",
            "params": {
                "id": "path id",
                "sort": "query sort",
                "cursor": "query cursor",
                "status": "query status",
                "media_type": "query mediaType",
                "filename": "query filename",
                "limit": "query limit",
            },
        },
        "get_custom_content_by_type_in_page": {
            "method": "GET",
            "path": "/pages/{id}/custom-content",
            "params": {
                "id": "path id",
                "type": "query type",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
                "body_format": "query body-format",
            },
        },
        "get_page_labels": {
            "method": "GET",
            "path": "/pages/{id}/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_page_like_count": {
            "method": "GET",
            "path": "/pages/{id}/likes/count",
            "params": {"id": "path id"},
        },
        "get_page_like_users": {
            "method": "GET",
            "path": "/pages/{id}/likes/users",
            "params": {"id": "path id", "cursor": "query cursor", "limit": "query limit"},
        },
        "get_page_operations": {
            "method": "GET",
            "path": "/pages/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_page_content_properties": {
            "method": "GET",
            "path": "/pages/{page-id}/properties",
            "params": {
                "page_id": "path page-id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_page_property": {
            "method": "POST",
            "path": "/pages/{page-id}/properties",
            "params": {"page_id": "path page-id"},
            "body": "application/json",
        },
        "get_page_content_properties_by_id": {
            "method": "GET",
            "path": "/pages/{page-id}/properties/{property-id}",
            "params": {"page_id": "path page-id", "property_id": "path property-id"},
        },
        "update_page_property_by_id": {
            "method": "PUT",
            "path": "/pages/{page-id}/properties/{property-id}",
            "params": {"page_id": "path page-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_page_property_by_id": {
            "method": "DELETE",
            "path": "/pages/{page-id}/properties/{property-id}",
            "params": {"page_id": "path page-id", "property_id": "path property-id"},
        },
        "post_redact_page": {
            "method": "POST",
            "path": "/pages/{id}/redact",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "post_redact_blog": {
            "method": "POST",
            "path": "/blogposts/{id}/redact",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "update_page_title": {
            "method": "PUT",
            "path": "/pages/{id}/title",
            "params": {"id": "path id"},
            "body": "application/json",
            "unsafe": True,
        },
        "get_page_versions": {
            "method": "GET",
            "path": "/pages/{id}/versions",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "create_whiteboard": {
            "method": "POST",
            "path": "/whiteboards",
            "params": {"private": "query private"},
            "body": "application/json",
        },
        "get_whiteboard_by_id": {
            "method": "GET",
            "path": "/whiteboards/{id}",
            "params": {
                "id": "path id",
                "include_collaborators": "query include-collaborators",
                "include_direct_children": "query include-direct-children",
                "include_operations": "query include-operations",
                "include_properties": "query include-properties",
            },
        },
        "delete_whiteboard": {
            "method": "DELETE",
            "path": "/whiteboards/{id}",
            "params": {"id": "path id"},
        },
        "get_whiteboard_content_properties": {
            "method": "GET",
            "path": "/whiteboards/{id}/properties",
            "params": {
                "id": "path id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_whiteboard_property": {
            "method": "POST",
            "path": "/whiteboards/{id}/properties",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_whiteboard_content_properties_by_id": {
            "method": "GET",
            "path": "/whiteboards/{whiteboard-id}/properties/{property-id}",
            "params": {"whiteboard_id": "path whiteboard-id", "property_id": "path property-id"},
        },
        "update_whiteboard_property_by_id": {
            "method": "PUT",
            "path": "/whiteboards/{whiteboard-id}/properties/{property-id}",
            "params": {"whiteboard_id": "path whiteboard-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_whiteboard_property_by_id": {
            "method": "DELETE",
            "path": "/whiteboards/{whiteboard-id}/properties/{property-id}",
            "params": {"whiteboard_id": "path whiteboard-id", "property_id": "path property-id"},
        },
        "get_whiteboard_operations": {
            "method": "GET",
            "path": "/whiteboards/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_whiteboard_direct_children": {
            "method": "GET",
            "path": "/whiteboards/{id}/direct-children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_whiteboard_descendants": {
            "method": "GET",
            "path": "/whiteboards/{id}/descendants",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "depth": "query depth",
                "cursor": "query cursor",
            },
        },
        "get_whiteboard_ancestors": {
            "method": "GET",
            "path": "/whiteboards/{id}/ancestors",
            "params": {"id": "path id", "limit": "query limit"},
        },
        "create_database": {
            "method": "POST",
            "path": "/databases",
            "params": {"private": "query private"},
            "body": "application/json",
        },
        "get_database_by_id": {
            "method": "GET",
            "path": "/databases/{id}",
            "params": {
                "id": "path id",
                "include_collaborators": "query include-collaborators",
                "include_direct_children": "query include-direct-children",
                "include_operations": "query include-operations",
                "include_properties": "query include-properties",
            },
        },
        "delete_database": {
            "method": "DELETE",
            "path": "/databases/{id}",
            "params": {"id": "path id"},
        },
        "get_database_content_properties": {
            "method": "GET",
            "path": "/databases/{id}/properties",
            "params": {
                "id": "path id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_database_property": {
            "method": "POST",
            "path": "/databases/{id}/properties",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_database_content_properties_by_id": {
            "method": "GET",
            "path": "/databases/{database-id}/properties/{property-id}",
            "params": {"database_id": "path database-id", "property_id": "path property-id"},
        },
        "update_database_property_by_id": {
            "method": "PUT",
            "path": "/databases/{database-id}/properties/{property-id}",
            "params": {"database_id": "path database-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_database_property_by_id": {
            "method": "DELETE",
            "path": "/databases/{database-id}/properties/{property-id}",
            "params": {"database_id": "path database-id", "property_id": "path property-id"},
        },
        "get_database_operations": {
            "method": "GET",
            "path": "/databases/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_database_direct_children": {
            "method": "GET",
            "path": "/databases/{id}/direct-children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_database_descendants": {
            "method": "GET",
            "path": "/databases/{id}/descendants",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "depth": "query depth",
                "cursor": "query cursor",
            },
        },
        "get_database_ancestors": {
            "method": "GET",
            "path": "/databases/{id}/ancestors",
            "params": {"id": "path id", "limit": "query limit"},
        },
        "get_database_fields": {
            "method": "GET",
            "path": "/databases/{id}/fields",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "cursor": "query cursor",
                "if_none_match": "header If-None-Match",
            },
        },
        "get_database_views": {
            "method": "GET",
            "path": "/databases/{id}/views",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "cursor": "query cursor",
                "if_none_match": "header If-None-Match",
            },
        },
        "get_database_entry_by_id": {
            "method": "GET",
            "path": "/databases/{id}/entries/{entryId}",
            "params": {
                "id": "path id",
                "entry_id": "path entryId",
                "if_none_match": "header If-None-Match",
            },
        },
        "get_database_entries": {
            "method": "GET",
            "path": "/databases/{id}/entries",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "cursor": "query cursor",
                "if_none_match": "header If-None-Match",
                "sort": "query sort",
                "filter": "query.deep filter",
            },
        },
        "create_database_entries": {
            "method": "POST",
            "path": "/databases/{id}/entries",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "update_database_entries": {
            "method": "PATCH",
            "path": "/databases/{id}/entries",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "create_smart_link": {"method": "POST", "path": "/embeds", "body": "application/json"},
        "get_smart_link_by_id": {
            "method": "GET",
            "path": "/embeds/{id}",
            "params": {
                "id": "path id",
                "include_collaborators": "query include-collaborators",
                "include_direct_children": "query include-direct-children",
                "include_operations": "query include-operations",
                "include_properties": "query include-properties",
            },
        },
        "delete_smart_link": {
            "method": "DELETE",
            "path": "/embeds/{id}",
            "params": {"id": "path id"},
        },
        "get_smart_link_content_properties": {
            "method": "GET",
            "path": "/embeds/{id}/properties",
            "params": {
                "id": "path id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_smart_link_property": {
            "method": "POST",
            "path": "/embeds/{id}/properties",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_smart_link_content_properties_by_id": {
            "method": "GET",
            "path": "/embeds/{embed-id}/properties/{property-id}",
            "params": {"embed_id": "path embed-id", "property_id": "path property-id"},
        },
        "update_smart_link_property_by_id": {
            "method": "PUT",
            "path": "/embeds/{embed-id}/properties/{property-id}",
            "params": {"embed_id": "path embed-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_smart_link_property_by_id": {
            "method": "DELETE",
            "path": "/embeds/{embed-id}/properties/{property-id}",
            "params": {"embed_id": "path embed-id", "property_id": "path property-id"},
        },
        "get_smart_link_operations": {
            "method": "GET",
            "path": "/embeds/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_smart_link_direct_children": {
            "method": "GET",
            "path": "/embeds/{id}/direct-children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_smart_link_descendants": {
            "method": "GET",
            "path": "/embeds/{id}/descendants",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "depth": "query depth",
                "cursor": "query cursor",
            },
        },
        "get_smart_link_ancestors": {
            "method": "GET",
            "path": "/embeds/{id}/ancestors",
            "params": {"id": "path id", "limit": "query limit"},
        },
        "create_folder": {"method": "POST", "path": "/folders", "body": "application/json"},
        "get_folder_by_id": {
            "method": "GET",
            "path": "/folders/{id}",
            "params": {
                "id": "path id",
                "include_collaborators": "query include-collaborators",
                "include_direct_children": "query include-direct-children",
                "include_operations": "query include-operations",
                "include_properties": "query include-properties",
            },
        },
        "delete_folder": {"method": "DELETE", "path": "/folders/{id}", "params": {"id": "path id"}},
        "get_folder_content_properties": {
            "method": "GET",
            "path": "/folders/{id}/properties",
            "params": {
                "id": "path id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_folder_property": {
            "method": "POST",
            "path": "/folders/{id}/properties",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_folder_content_properties_by_id": {
            "method": "GET",
            "path": "/folders/{folder-id}/properties/{property-id}",
            "params": {"folder_id": "path folder-id", "property_id": "path property-id"},
        },
        "update_folder_property_by_id": {
            "method": "PUT",
            "path": "/folders/{folder-id}/properties/{property-id}",
            "params": {"folder_id": "path folder-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_folder_property_by_id": {
            "method": "DELETE",
            "path": "/folders/{folder-id}/properties/{property-id}",
            "params": {"folder_id": "path folder-id", "property_id": "path property-id"},
        },
        "get_folder_operations": {
            "method": "GET",
            "path": "/folders/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_folder_direct_children": {
            "method": "GET",
            "path": "/folders/{id}/direct-children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_folder_descendants": {
            "method": "GET",
            "path": "/folders/{id}/descendants",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "depth": "query depth",
                "cursor": "query cursor",
            },
        },
        "get_folder_ancestors": {
            "method": "GET",
            "path": "/folders/{id}/ancestors",
            "params": {"id": "path id", "limit": "query limit"},
        },
        "get_page_version_details": {
            "method": "GET",
            "path": "/pages/{page-id}/versions/{version-number}",
            "params": {"page_id": "path page-id", "version_number": "path version-number"},
        },
        "get_custom_content_versions": {
            "method": "GET",
            "path": "/custom-content/{custom-content-id}/versions",
            "params": {
                "custom_content_id": "path custom-content-id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_custom_content_version_details": {
            "method": "GET",
            "path": "/custom-content/{custom-content-id}/versions/{version-number}",
            "params": {
                "custom_content_id": "path custom-content-id",
                "version_number": "path version-number",
            },
        },
        "get_spaces": {
            "method": "GET",
            "path": "/spaces",
            "params": {
                "ids": "query ids",
                "keys": "query keys",
                "type": "query type",
                "status": "query status",
                "labels": "query labels",
                "favorited_by": "query favorited-by",
                "not_favorited_by": "query not-favorited-by",
                "sort": "query sort",
                "description_format": "query description-format",
                "include_icon": "query include-icon",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_space": {"method": "POST", "path": "/spaces", "body": "application/json"},
        "get_space_by_id": {
            "method": "GET",
            "path": "/spaces/{id}",
            "params": {
                "id": "path id",
                "description_format": "query description-format",
                "include_icon": "query include-icon",
                "include_operations": "query include-operations",
                "include_properties": "query include-properties",
                "include_permissions": "query include-permissions",
                "include_role_assignments": "query include-role-assignments",
                "include_labels": "query include-labels",
            },
        },
        "get_blog_posts_in_space": {
            "method": "GET",
            "path": "/spaces/{id}/blogposts",
            "params": {
                "id": "path id",
                "sort": "query sort",
                "status": "query status",
                "title": "query title",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_space_labels": {
            "method": "GET",
            "path": "/spaces/{id}/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_space_content_labels": {
            "method": "GET",
            "path": "/spaces/{id}/content/labels",
            "params": {
                "id": "path id",
                "prefix": "query prefix",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_custom_content_by_type_in_space": {
            "method": "GET",
            "path": "/spaces/{id}/custom-content",
            "params": {
                "id": "path id",
                "type": "query type",
                "cursor": "query cursor",
                "limit": "query limit",
                "body_format": "query body-format",
            },
        },
        "get_space_operations": {
            "method": "GET",
            "path": "/spaces/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_pages_in_space": {
            "method": "GET",
            "path": "/spaces/{id}/pages",
            "params": {
                "id": "path id",
                "depth": "query depth",
                "sort": "query sort",
                "status": "query status",
                "title": "query title",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_space_properties": {
            "method": "GET",
            "path": "/spaces/{space-id}/properties",
            "params": {
                "space_id": "path space-id",
                "key": "query key",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_space_property": {
            "method": "POST",
            "path": "/spaces/{space-id}/properties",
            "params": {"space_id": "path space-id"},
            "body": "application/json",
        },
        "get_space_property_by_id": {
            "method": "GET",
            "path": "/spaces/{space-id}/properties/{property-id}",
            "params": {"space_id": "path space-id", "property_id": "path property-id"},
        },
        "update_space_property_by_id": {
            "method": "PUT",
            "path": "/spaces/{space-id}/properties/{property-id}",
            "params": {"space_id": "path space-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_space_property_by_id": {
            "method": "DELETE",
            "path": "/spaces/{space-id}/properties/{property-id}",
            "params": {"space_id": "path space-id", "property_id": "path property-id"},
        },
        "get_space_permissions_assignments": {
            "method": "GET",
            "path": "/spaces/{id}/permissions",
            "params": {"id": "path id", "cursor": "query cursor", "limit": "query limit"},
        },
        "get_available_space_permissions": {
            "method": "GET",
            "path": "/space-permissions",
            "params": {"cursor": "query cursor", "limit": "query limit"},
        },
        "list_space_permission_combinations": {
            "method": "GET",
            "path": "/space-permissions/transition/combinations",
            "params": {"cursor": "query cursor", "limit": "query limit"},
        },
        "generate_space_permission_combinations": {
            "method": "POST",
            "path": "/space-permissions/transition/combinations",
        },
        "bulk_assign_space_permission_roles": {
            "method": "POST",
            "path": "/space-permissions/transition/role-assignments",
            "body": "application/json",
        },
        "bulk_remove_space_permission_access": {
            "method": "POST",
            "path": "/space-permissions/transition/access-removals",
            "body": "application/json",
        },
        "get_space_permission_transition_task_status": {
            "method": "GET",
            "path": "/space-permissions/transition/tasks/{taskId}",
            "params": {"task_id": "path taskId"},
        },
        "get_available_space_roles": {
            "method": "GET",
            "path": "/space-roles",
            "params": {
                "space_id": "query space-id",
                "role_type": "query role-type",
                "principal_id": "query principal-id",
                "principal_type": "query principal-type",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_space_role": {"method": "POST", "path": "/space-roles", "body": "application/json"},
        "get_space_roles_by_id": {
            "method": "GET",
            "path": "/space-roles/{id}",
            "params": {"id": "path id"},
        },
        "update_space_role": {
            "method": "PUT",
            "path": "/space-roles/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
            "unsafe": True,
        },
        "delete_space_role": {
            "method": "DELETE",
            "path": "/space-roles/{id}",
            "params": {"id": "path id"},
        },
        "get_space_role_mode": {"method": "GET", "path": "/space-role-mode"},
        "get_space_role_assignments": {
            "method": "GET",
            "path": "/spaces/{id}/role-assignments",
            "params": {
                "id": "path id",
                "role_id": "query role-id",
                "role_type": "query role-type",
                "principal_id": "query principal-id",
                "principal_type": "query principal-type",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "set_space_role_assignments": {
            "method": "POST",
            "path": "/spaces/{id}/role-assignments",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_page_footer_comments": {
            "method": "GET",
            "path": "/pages/{id}/footer-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "status": "query status",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_page_inline_comments": {
            "method": "GET",
            "path": "/pages/{id}/inline-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "status": "query status",
                "resolution_status": "query resolution-status",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_blog_post_footer_comments": {
            "method": "GET",
            "path": "/blogposts/{id}/footer-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "status": "query status",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_blog_post_inline_comments": {
            "method": "GET",
            "path": "/blogposts/{id}/inline-comments",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "status": "query status",
                "resolution_status": "query resolution-status",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_footer_comments": {
            "method": "GET",
            "path": "/footer-comments",
            "params": {
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_footer_comment": {
            "method": "POST",
            "path": "/footer-comments",
            "body": "application/json",
        },
        "get_footer_comment_by_id": {
            "method": "GET",
            "path": "/footer-comments/{comment-id}",
            "params": {
                "comment_id": "path comment-id",
                "body_format": "query body-format",
                "version": "query version",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_likes": "query include-likes",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
            },
        },
        "update_footer_comment": {
            "method": "PUT",
            "path": "/footer-comments/{comment-id}",
            "params": {"comment_id": "path comment-id"},
            "body": "application/json",
        },
        "delete_footer_comment": {
            "method": "DELETE",
            "path": "/footer-comments/{comment-id}",
            "params": {"comment_id": "path comment-id"},
        },
        "get_footer_comment_children": {
            "method": "GET",
            "path": "/footer-comments/{id}/children",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_footer_like_count": {
            "method": "GET",
            "path": "/footer-comments/{id}/likes/count",
            "params": {"id": "path id"},
        },
        "get_footer_like_users": {
            "method": "GET",
            "path": "/footer-comments/{id}/likes/users",
            "params": {"id": "path id", "cursor": "query cursor", "limit": "query limit"},
        },
        "get_footer_comment_operations": {
            "method": "GET",
            "path": "/footer-comments/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_footer_comment_versions": {
            "method": "GET",
            "path": "/footer-comments/{id}/versions",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_footer_comment_version_details": {
            "method": "GET",
            "path": "/footer-comments/{id}/versions/{version-number}",
            "params": {"id": "path id", "version_number": "path version-number"},
        },
        "get_inline_comments": {
            "method": "GET",
            "path": "/inline-comments",
            "params": {
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_inline_comment": {
            "method": "POST",
            "path": "/inline-comments",
            "body": "application/json",
        },
        "get_inline_comment_by_id": {
            "method": "GET",
            "path": "/inline-comments/{comment-id}",
            "params": {
                "comment_id": "path comment-id",
                "body_format": "query body-format",
                "version": "query version",
                "include_properties": "query include-properties",
                "include_operations": "query include-operations",
                "include_likes": "query include-likes",
                "include_versions": "query include-versions",
                "include_version": "query include-version",
            },
        },
        "update_inline_comment": {
            "method": "PUT",
            "path": "/inline-comments/{comment-id}",
            "params": {"comment_id": "path comment-id"},
            "body": "application/json",
        },
        "delete_inline_comment": {
            "method": "DELETE",
            "path": "/inline-comments/{comment-id}",
            "params": {"comment_id": "path comment-id"},
        },
        "get_inline_comment_children": {
            "method": "GET",
            "path": "/inline-comments/{id}/children",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_inline_like_count": {
            "method": "GET",
            "path": "/inline-comments/{id}/likes/count",
            "params": {"id": "path id"},
        },
        "get_inline_like_users": {
            "method": "GET",
            "path": "/inline-comments/{id}/likes/users",
            "params": {"id": "path id", "cursor": "query cursor", "limit": "query limit"},
        },
        "get_inline_comment_operations": {
            "method": "GET",
            "path": "/inline-comments/{id}/operations",
            "params": {"id": "path id"},
        },
        "get_inline_comment_versions": {
            "method": "GET",
            "path": "/inline-comments/{id}/versions",
            "params": {
                "id": "path id",
                "body_format": "query body-format",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_inline_comment_version_details": {
            "method": "GET",
            "path": "/inline-comments/{id}/versions/{version-number}",
            "params": {"id": "path id", "version_number": "path version-number"},
        },
        "get_comment_content_properties": {
            "method": "GET",
            "path": "/comments/{comment-id}/properties",
            "params": {
                "comment_id": "path comment-id",
                "key": "query key",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "create_comment_property": {
            "method": "POST",
            "path": "/comments/{comment-id}/properties",
            "params": {"comment_id": "path comment-id"},
            "body": "application/json",
        },
        "get_comment_content_properties_by_id": {
            "method": "GET",
            "path": "/comments/{comment-id}/properties/{property-id}",
            "params": {"comment_id": "path comment-id", "property_id": "path property-id"},
        },
        "update_comment_property_by_id": {
            "method": "PUT",
            "path": "/comments/{comment-id}/properties/{property-id}",
            "params": {"comment_id": "path comment-id", "property_id": "path property-id"},
            "body": "application/json",
        },
        "delete_comment_property_by_id": {
            "method": "DELETE",
            "path": "/comments/{comment-id}/properties/{property-id}",
            "params": {"comment_id": "path comment-id", "property_id": "path property-id"},
        },
        "get_tasks": {
            "method": "GET",
            "path": "/tasks",
            "params": {
                "body_format": "query body-format",
                "include_blank_tasks": "query include-blank-tasks",
                "status": "query status",
                "task_id": "query task-id",
                "space_id": "query space-id",
                "page_id": "query page-id",
                "blogpost_id": "query blogpost-id",
                "created_by": "query created-by",
                "assigned_to": "query assigned-to",
                "completed_by": "query completed-by",
                "created_at_from": "query created-at-from",
                "created_at_to": "query created-at-to",
                "due_at_from": "query due-at-from",
                "due_at_to": "query due-at-to",
                "completed_at_from": "query completed-at-from",
                "completed_at_to": "query completed-at-to",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_task_by_id": {
            "method": "GET",
            "path": "/tasks/{id}",
            "params": {"id": "path id", "body_format": "query body-format"},
        },
        "update_task": {
            "method": "PUT",
            "path": "/tasks/{id}",
            "params": {"id": "path id", "body_format": "query body-format"},
            "body": "application/json",
        },
        "get_child_pages": {
            "method": "GET",
            "path": "/pages/{id}/children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_child_custom_content": {
            "method": "GET",
            "path": "/custom-content/{id}/children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_page_direct_children": {
            "method": "GET",
            "path": "/pages/{id}/direct-children",
            "params": {
                "id": "path id",
                "cursor": "query cursor",
                "limit": "query limit",
                "sort": "query sort",
            },
        },
        "get_page_ancestors": {
            "method": "GET",
            "path": "/pages/{id}/ancestors",
            "params": {"id": "path id", "limit": "query limit"},
        },
        "get_page_descendants": {
            "method": "GET",
            "path": "/pages/{id}/descendants",
            "params": {
                "id": "path id",
                "limit": "query limit",
                "depth": "query depth",
                "cursor": "query cursor",
            },
        },
        "create_bulk_user_lookup": {
            "method": "POST",
            "path": "/users-bulk",
            "body": "application/json",
        },
        "check_access_by_email": {
            "method": "POST",
            "path": "/user/access/check-access-by-email",
            "body": "application/json",
        },
        "invite_by_email": {
            "method": "POST",
            "path": "/user/access/invite-by-email",
            "body": "application/json",
        },
        "get_data_policy_metadata": {"method": "GET", "path": "/data-policies/metadata"},
        "get_data_policy_spaces": {
            "method": "GET",
            "path": "/data-policies/spaces",
            "params": {
                "ids": "query ids",
                "keys": "query keys",
                "sort": "query sort",
                "cursor": "query cursor",
                "limit": "query limit",
            },
        },
        "get_classification_levels": {"method": "GET", "path": "/classification-levels"},
        "get_space_default_classification_level": {
            "method": "GET",
            "path": "/spaces/{id}/classification-level/default",
            "params": {"id": "path id"},
        },
        "put_space_default_classification_level": {
            "method": "PUT",
            "path": "/spaces/{id}/classification-level/default",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_space_default_classification_level": {
            "method": "DELETE",
            "path": "/spaces/{id}/classification-level/default",
            "params": {"id": "path id"},
        },
        "get_page_classification_level": {
            "method": "GET",
            "path": "/pages/{id}/classification-level",
            "params": {"id": "path id", "status": "query status"},
        },
        "put_page_classification_level": {
            "method": "PUT",
            "path": "/pages/{id}/classification-level",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "post_page_classification_level": {
            "method": "POST",
            "path": "/pages/{id}/classification-level/reset",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_blog_post_classification_level": {
            "method": "GET",
            "path": "/blogposts/{id}/classification-level",
            "params": {"id": "path id", "status": "query status"},
        },
        "put_blog_post_classification_level": {
            "method": "PUT",
            "path": "/blogposts/{id}/classification-level",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "post_blog_post_classification_level": {
            "method": "POST",
            "path": "/blogposts/{id}/classification-level/reset",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_whiteboard_classification_level": {
            "method": "GET",
            "path": "/whiteboards/{id}/classification-level",
            "params": {"id": "path id"},
        },
        "put_whiteboard_classification_level": {
            "method": "PUT",
            "path": "/whiteboards/{id}/classification-level",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "post_whiteboard_classification_level": {
            "method": "POST",
            "path": "/whiteboards/{id}/classification-level/reset",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_database_classification_level": {
            "method": "GET",
            "path": "/databases/{id}/classification-level",
            "params": {"id": "path id"},
        },
        "put_database_classification_level": {
            "method": "PUT",
            "path": "/databases/{id}/classification-level",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "post_database_classification_level": {
            "method": "POST",
            "path": "/databases/{id}/classification-level/reset",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_attachment_thumbnail_by_id": {
            "method": "GET",
            "path": "/attachments/{id}/thumbnail/download",
            "params": {
                "id": "path id",
                "version": "query version",
                "height": "query height",
                "width": "query width",
            },
        },
        "get_forge_app_properties": {
            "method": "GET",
            "path": "/app/properties",
            "params": {"cursor": "query cursor", "limit": "query limit"},
        },
        "get_forge_app_property": {
            "method": "GET",
            "path": "/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
        },
        "put_forge_app_property": {
            "method": "PUT",
            "path": "/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
            "body": "application/json",
        },
        "delete_forge_app_property": {
            "method": "DELETE",
            "path": "/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
        },
    }

    path_prefix: ClassVar[str] = "/wiki/api/v2"

    @capability(read_only=True)
    def get_page_restriction_state(self, id: int) -> Any:
        """Get page restriction state.

        `GET /pages/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_page_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set page restriction state.

        `PUT /pages/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_restriction_state(self, id: int) -> Any:
        """Get blog post restriction state.

        `GET /blogposts/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_blog_post_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set blog post restriction state.

        `PUT /blogposts/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_restriction_state(self, id: int) -> Any:
        """Get database restriction state.

        `GET /databases/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_database_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set database restriction state.

        `PUT /databases/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_restriction_state(self, id: int) -> Any:
        """Get whiteboard restriction state.

        `GET /whiteboards/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_whiteboard_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set whiteboard restriction state.

        `PUT /whiteboards/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_restriction_state(self, id: int) -> Any:
        """Get folder restriction state.

        `GET /folders/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_folder_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set folder restriction state.

        `PUT /folders/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_slide_restriction_state(self, id: int) -> Any:
        """Get slide restriction state.

        `GET /slides/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_slide_restriction_state(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set slide restriction state.

        `PUT /slides/{id}/restriction-state`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get page permissions.

        `GET /pages/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_page_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add page permissions.

        `POST /pages/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_page_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set page permissions.

        `PUT /pages/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_page_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete page permissions.

        `DELETE /pages/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get blog post permissions.

        `GET /blogposts/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_blog_post_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add blog post permissions.

        `POST /blogposts/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_blog_post_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set blog post permissions.

        `PUT /blogposts/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_blog_post_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete blog post permissions.

        `DELETE /blogposts/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get database permissions.

        `GET /databases/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_database_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add database permissions.

        `POST /databases/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_database_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set database permissions.

        `PUT /databases/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_database_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete database permissions.

        `DELETE /databases/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get whiteboard permissions.

        `GET /whiteboards/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_whiteboard_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add whiteboard permissions.

        `POST /whiteboards/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_whiteboard_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set whiteboard permissions.

        `PUT /whiteboards/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_whiteboard_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete whiteboard permissions.

        `DELETE /whiteboards/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get folder permissions.

        `GET /folders/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_folder_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add folder permissions.

        `POST /folders/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_folder_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set folder permissions.

        `PUT /folders/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_folder_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete folder permissions.

        `DELETE /folders/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_slide_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get slide permissions.

        `GET /slides/{id}/permissions`
        """
        raise NotImplementedError

    @capability()
    def add_slide_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Add slide permissions.

        `POST /slides/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_slide_permissions(
        self, id: int, body: dict[str, Any], allow_self_lockout: bool | None = None
    ) -> Any:
        """Set slide permissions.

        `PUT /slides/{id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_slide_permissions(
        self,
        id: int,
        operation: str | None = None,
        principal_type: str | None = None,
        principal_id: str | None = None,
        allow_self_lockout: bool | None = None,
    ) -> Any:
        """Delete slide permissions.

        `DELETE /slides/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_admin_key(self) -> Any:
        """Get Admin Key.

        `GET /admin-key`
        """
        raise NotImplementedError

    @capability()
    def enable_admin_key(self, body: dict[str, Any] | None = None) -> Any:
        """Enable Admin Key.

        `POST /admin-key`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def disable_admin_key(self) -> Any:
        """Disable Admin Key.

        `DELETE /admin-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachments(
        self,
        sort: str | None = None,
        cursor: str | None = None,
        status: list[str] | None = None,
        media_type: str | None = None,
        filename: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get attachments.

        `GET /attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_by_id(
        self,
        id: str,
        version: int | None = None,
        include_labels: bool | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
        include_collaborators: bool | None = None,
    ) -> Any:
        """Get attachment by id.

        `GET /attachments/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_attachment(self, id: int, purge: bool | None = None) -> Any:
        """Delete attachment.

        `DELETE /attachments/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for attachment.

        `GET /attachments/{id}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_operations(self, id: str) -> Any:
        """Get permitted operations for attachment.

        `GET /attachments/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_content_properties(
        self,
        attachment_id: str,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for attachment.

        `GET /attachments/{attachment-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_attachment_property(self, attachment_id: str, body: dict[str, Any]) -> Any:
        """Create content property for attachment.

        `POST /attachments/{attachment-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_content_properties_by_id(self, attachment_id: str, property_id: int) -> Any:
        """Get content property for attachment by id.

        `GET /attachments/{attachment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_attachment_property_by_id(
        self, attachment_id: str, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for attachment by id.

        `PUT /attachments/{attachment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_attachment_property_by_id(self, attachment_id: str, property_id: int) -> Any:
        """Delete content property for attachment by id.

        `DELETE /attachments/{attachment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_versions(
        self, id: str, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get attachment versions.

        `GET /attachments/{id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_version_details(self, attachment_id: str, version_number: int) -> Any:
        """Get version details for attachment version.

        `GET /attachments/{attachment-id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_comments(
        self,
        id: str,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
        version: int | None = None,
    ) -> Any:
        """Get attachment comments.

        `GET /attachments/{id}/footer-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_posts(
        self,
        id: list[int] | None = None,
        space_id: list[int] | None = None,
        sort: str | None = None,
        status: list[str] | None = None,
        title: str | None = None,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get blog posts.

        `GET /blogposts`
        """
        raise NotImplementedError

    @capability()
    def create_blog_post(self, body: dict[str, Any], private: bool | None = None) -> Any:
        """Create blog post.

        `POST /blogposts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_by_id(
        self,
        id: int,
        body_format: str | None = None,
        get_draft: bool | None = None,
        status: list[str] | None = None,
        version: int | None = None,
        include_labels: bool | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_likes: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
        include_favorited_by_current_user_status: bool | None = None,
        include_webresources: bool | None = None,
        include_collaborators: bool | None = None,
    ) -> Any:
        """Get blog post by id.

        `GET /blogposts/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_blog_post(self, id: int, body: dict[str, Any]) -> Any:
        """Update blog post.

        `PUT /blogposts/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_blog_post(
        self, id: int, purge: bool | None = None, draft: bool | None = None
    ) -> Any:
        """Delete blog post.

        `DELETE /blogposts/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blogpost_attachments(
        self,
        id: int,
        sort: str | None = None,
        cursor: str | None = None,
        status: list[str] | None = None,
        media_type: str | None = None,
        filename: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get attachments for blog post.

        `GET /blogposts/{id}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_by_type_in_blog_post(
        self,
        id: int,
        type: str,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        body_format: str | None = None,
    ) -> Any:
        """Get custom content by type in blog post.

        `GET /blogposts/{id}/custom-content`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for blog post.

        `GET /blogposts/{id}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_like_count(self, id: int) -> Any:
        """Get like count for blog post.

        `GET /blogposts/{id}/likes/count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_like_users(
        self, id: int, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get account IDs of likes for blog post.

        `GET /blogposts/{id}/likes/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blogpost_content_properties(
        self,
        blogpost_id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for blog post.

        `GET /blogposts/{blogpost-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_blogpost_property(self, blogpost_id: int, body: dict[str, Any]) -> Any:
        """Create content property for blog post.

        `POST /blogposts/{blogpost-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blogpost_content_properties_by_id(self, blogpost_id: int, property_id: int) -> Any:
        """Get content property for blog post by id.

        `GET /blogposts/{blogpost-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_blogpost_property_by_id(
        self, blogpost_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for blog post by id.

        `PUT /blogposts/{blogpost-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_blogpost_property_by_id(self, blogpost_id: int, property_id: int) -> Any:
        """Delete content property for blogpost by id.

        `DELETE /blogposts/{blogpost-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_operations(self, id: int) -> Any:
        """Get permitted operations for blog post.

        `GET /blogposts/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_versions(
        self,
        id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get blog post versions.

        `GET /blogposts/{id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_version_details(self, blogpost_id: int, version_number: int) -> Any:
        """Get version details for blog post version.

        `GET /blogposts/{blogpost-id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability()
    def convert_content_ids_to_content_types(self, body: dict[str, Any]) -> Any:
        """Convert content ids to content types.

        `POST /content/convert-ids-to-types`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_by_type(
        self,
        type: str,
        id: list[int] | None = None,
        space_id: list[int] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        body_format: str | None = None,
    ) -> Any:
        """Get custom content by type.

        `GET /custom-content`
        """
        raise NotImplementedError

    @capability()
    def create_custom_content(self, body: dict[str, Any]) -> Any:
        """Create custom content.

        `POST /custom-content`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_by_id(
        self,
        id: int,
        body_format: str | None = None,
        version: int | None = None,
        include_labels: bool | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
        include_collaborators: bool | None = None,
    ) -> Any:
        """Get custom content by id.

        `GET /custom-content/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_content(self, id: int, body: dict[str, Any]) -> Any:
        """Update custom content.

        `PUT /custom-content/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_content(self, id: int, purge: bool | None = None) -> Any:
        """Delete custom content.

        `DELETE /custom-content/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_attachments(
        self,
        id: int,
        sort: str | None = None,
        cursor: str | None = None,
        status: list[str] | None = None,
        media_type: str | None = None,
        filename: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get attachments for custom content.

        `GET /custom-content/{id}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_comments(
        self,
        id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get custom content comments.

        `GET /custom-content/{id}/footer-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for custom content.

        `GET /custom-content/{id}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_operations(self, id: int) -> Any:
        """Get permitted operations for custom content.

        `GET /custom-content/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_content_properties(
        self,
        custom_content_id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for custom content.

        `GET /custom-content/{custom-content-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_custom_content_property(self, custom_content_id: int, body: dict[str, Any]) -> Any:
        """Create content property for custom content.

        `POST /custom-content/{custom-content-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_content_properties_by_id(
        self, custom_content_id: int, property_id: int
    ) -> Any:
        """Get content property for custom content by id.

        `GET /custom-content/{custom-content-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_content_property_by_id(
        self, custom_content_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for custom content by id.

        `PUT /custom-content/{custom-content-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_content_property_by_id(self, custom_content_id: int, property_id: int) -> Any:
        """Delete content property for custom content by id.

        `DELETE /custom-content/{custom-content-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_labels(
        self,
        label_id: list[int] | None = None,
        prefix: list[str] | None = None,
        cursor: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels.

        `GET /labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_label_attachments(
        self, id: int, sort: str | None = None, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get attachments for label.

        `GET /labels/{id}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_label_blog_posts(
        self,
        id: int,
        space_id: list[int] | None = None,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get blog posts for label.

        `GET /labels/{id}/blogposts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_label_pages(
        self,
        id: int,
        space_id: list[int] | None = None,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get pages for label.

        `GET /labels/{id}/pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_pages(
        self,
        id: list[int] | None = None,
        space_id: list[int] | None = None,
        sort: str | None = None,
        status: list[str] | None = None,
        title: str | None = None,
        body_format: str | None = None,
        subtype: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get pages.

        `GET /pages`
        """
        raise NotImplementedError

    @capability()
    def create_page(
        self,
        body: dict[str, Any],
        embedded: bool | None = None,
        private: bool | None = None,
        root_level: bool | None = None,
    ) -> Any:
        """Create page.

        `POST /pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_by_id(
        self,
        id: int,
        body_format: str | None = None,
        get_draft: bool | None = None,
        status: list[str] | None = None,
        version: int | None = None,
        include_labels: bool | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_likes: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
        include_favorited_by_current_user_status: bool | None = None,
        include_webresources: bool | None = None,
        include_collaborators: bool | None = None,
        include_direct_children: bool | None = None,
    ) -> Any:
        """Get page by id.

        `GET /pages/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_page(self, id: int, body: dict[str, Any]) -> Any:
        """Update page.

        `PUT /pages/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_page(self, id: int, purge: bool | None = None, draft: bool | None = None) -> Any:
        """Delete page.

        `DELETE /pages/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_attachments(
        self,
        id: int,
        sort: str | None = None,
        cursor: str | None = None,
        status: list[str] | None = None,
        media_type: str | None = None,
        filename: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get attachments for page.

        `GET /pages/{id}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_by_type_in_page(
        self,
        id: int,
        type: str,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        body_format: str | None = None,
    ) -> Any:
        """Get custom content by type in page.

        `GET /pages/{id}/custom-content`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for page.

        `GET /pages/{id}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_like_count(self, id: int) -> Any:
        """Get like count for page.

        `GET /pages/{id}/likes/count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_like_users(
        self, id: int, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get account IDs of likes for page.

        `GET /pages/{id}/likes/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_operations(self, id: int) -> Any:
        """Get permitted operations for page.

        `GET /pages/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_content_properties(
        self,
        page_id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for page.

        `GET /pages/{page-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_page_property(self, page_id: int, body: dict[str, Any]) -> Any:
        """Create content property for page.

        `POST /pages/{page-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_content_properties_by_id(self, page_id: int, property_id: int) -> Any:
        """Get content property for page by id.

        `GET /pages/{page-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_page_property_by_id(
        self, page_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for page by id.

        `PUT /pages/{page-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_page_property_by_id(self, page_id: int, property_id: int) -> Any:
        """Delete content property for page by id.

        `DELETE /pages/{page-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability()
    def post_redact_page(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Redact Content in a Confluence Page.

        `POST /pages/{id}/redact`
        """
        raise NotImplementedError

    @capability()
    def post_redact_blog(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Redact Content in a Confluence Blog Post.

        `POST /blogposts/{id}/redact`
        """
        raise NotImplementedError

    @capability()
    def update_page_title(self, id: int, body: dict[str, Any]) -> Any:
        """Update page title.

        `PUT /pages/{id}/title`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_versions(
        self,
        id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get page versions.

        `GET /pages/{id}/versions`
        """
        raise NotImplementedError

    @capability()
    def create_whiteboard(self, body: dict[str, Any], private: bool | None = None) -> Any:
        """Create whiteboard.

        `POST /whiteboards`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_by_id(
        self,
        id: int,
        include_collaborators: bool | None = None,
        include_direct_children: bool | None = None,
        include_operations: bool | None = None,
        include_properties: bool | None = None,
    ) -> Any:
        """Get whiteboard by id.

        `GET /whiteboards/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_whiteboard(self, id: int) -> Any:
        """Delete whiteboard.

        `DELETE /whiteboards/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_content_properties(
        self,
        id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for whiteboard.

        `GET /whiteboards/{id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_whiteboard_property(self, id: int, body: dict[str, Any]) -> Any:
        """Create content property for whiteboard.

        `POST /whiteboards/{id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_content_properties_by_id(self, whiteboard_id: int, property_id: int) -> Any:
        """Get content property for whiteboard by id.

        `GET /whiteboards/{whiteboard-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_whiteboard_property_by_id(
        self, whiteboard_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for whiteboard by id.

        `PUT /whiteboards/{whiteboard-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_whiteboard_property_by_id(self, whiteboard_id: int, property_id: int) -> Any:
        """Delete content property for whiteboard by id.

        `DELETE /whiteboards/{whiteboard-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_operations(self, id: int) -> Any:
        """Get permitted operations for a whiteboard.

        `GET /whiteboards/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_direct_children(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get direct children of a whiteboard.

        `GET /whiteboards/{id}/direct-children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_descendants(
        self, id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get descendants of a whiteboard.

        `GET /whiteboards/{id}/descendants`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_ancestors(self, id: int, limit: int | None = None) -> Any:
        """Get all ancestors of whiteboard.

        `GET /whiteboards/{id}/ancestors`
        """
        raise NotImplementedError

    @capability()
    def create_database(self, body: dict[str, Any], private: bool | None = None) -> Any:
        """Create database.

        `POST /databases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_by_id(
        self,
        id: int,
        include_collaborators: bool | None = None,
        include_direct_children: bool | None = None,
        include_operations: bool | None = None,
        include_properties: bool | None = None,
    ) -> Any:
        """Get database by id.

        `GET /databases/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_database(self, id: int) -> Any:
        """Delete database.

        `DELETE /databases/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_content_properties(
        self,
        id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for database.

        `GET /databases/{id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_database_property(self, id: int, body: dict[str, Any]) -> Any:
        """Create content property for database.

        `POST /databases/{id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_content_properties_by_id(self, database_id: int, property_id: int) -> Any:
        """Get content property for database by id.

        `GET /databases/{database-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_database_property_by_id(
        self, database_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for database by id.

        `PUT /databases/{database-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_database_property_by_id(self, database_id: int, property_id: int) -> Any:
        """Delete content property for database by id.

        `DELETE /databases/{database-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_operations(self, id: int) -> Any:
        """Get permitted operations for a database.

        `GET /databases/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_direct_children(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get direct children of a database.

        `GET /databases/{id}/direct-children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_descendants(
        self, id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get descendants of a database.

        `GET /databases/{id}/descendants`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_ancestors(self, id: int, limit: int | None = None) -> Any:
        """Get all ancestors of database.

        `GET /databases/{id}/ancestors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_fields(
        self,
        id: str,
        limit: int | None = None,
        cursor: str | None = None,
        if_none_match: str | None = None,
    ) -> Any:
        """Get fields for database.

        `GET /databases/{id}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_views(
        self,
        id: str,
        limit: int | None = None,
        cursor: str | None = None,
        if_none_match: str | None = None,
    ) -> Any:
        """Get views for database.

        `GET /databases/{id}/views`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_entry_by_id(
        self, id: str, entry_id: str, if_none_match: str | None = None
    ) -> Any:
        """Get entry by id.

        `GET /databases/{id}/entries/{entryId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_entries(
        self,
        id: str,
        limit: int | None = None,
        cursor: str | None = None,
        if_none_match: str | None = None,
        sort: str | None = None,
        filter: dict[str, Any] | None = None,
    ) -> Any:
        """Get entries for database.

        `GET /databases/{id}/entries`
        """
        raise NotImplementedError

    @capability()
    def create_database_entries(self, id: str, body: dict[str, Any]) -> Any:
        """Create entries for database.

        `POST /databases/{id}/entries`
        """
        raise NotImplementedError

    @capability()
    def update_database_entries(self, id: str, body: dict[str, Any]) -> Any:
        """Update entries for database.

        `PATCH /databases/{id}/entries`
        """
        raise NotImplementedError

    @capability()
    def create_smart_link(self, body: dict[str, Any]) -> Any:
        """Create Smart Link in the content tree.

        `POST /embeds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_by_id(
        self,
        id: int,
        include_collaborators: bool | None = None,
        include_direct_children: bool | None = None,
        include_operations: bool | None = None,
        include_properties: bool | None = None,
    ) -> Any:
        """Get Smart Link in the content tree by id.

        `GET /embeds/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_smart_link(self, id: int) -> Any:
        """Delete Smart Link in the content tree.

        `DELETE /embeds/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_content_properties(
        self,
        id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for Smart Link in the content tree.

        `GET /embeds/{id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_smart_link_property(self, id: int, body: dict[str, Any]) -> Any:
        """Create content property for Smart Link in the content tree.

        `POST /embeds/{id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_content_properties_by_id(self, embed_id: int, property_id: int) -> Any:
        """Get content property for Smart Link in the content tree by id.

        `GET /embeds/{embed-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_smart_link_property_by_id(
        self, embed_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for Smart Link in the content tree by id.

        `PUT /embeds/{embed-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_smart_link_property_by_id(self, embed_id: int, property_id: int) -> Any:
        """Delete content property for Smart Link in the content tree by id.

        `DELETE /embeds/{embed-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_operations(self, id: int) -> Any:
        """Get permitted operations for a Smart Link in the content tree.

        `GET /embeds/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_direct_children(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get direct children of a Smart Link.

        `GET /embeds/{id}/direct-children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_descendants(
        self, id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get descendants of a smart link.

        `GET /embeds/{id}/descendants`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_smart_link_ancestors(self, id: int, limit: int | None = None) -> Any:
        """Get all ancestors of Smart Link in content tree.

        `GET /embeds/{id}/ancestors`
        """
        raise NotImplementedError

    @capability()
    def create_folder(self, body: dict[str, Any]) -> Any:
        """Create folder.

        `POST /folders`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_by_id(
        self,
        id: int,
        include_collaborators: bool | None = None,
        include_direct_children: bool | None = None,
        include_operations: bool | None = None,
        include_properties: bool | None = None,
    ) -> Any:
        """Get folder by id.

        `GET /folders/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_folder(self, id: int) -> Any:
        """Delete folder.

        `DELETE /folders/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_content_properties(
        self,
        id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for folder.

        `GET /folders/{id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_folder_property(self, id: int, body: dict[str, Any]) -> Any:
        """Create content property for folder.

        `POST /folders/{id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_content_properties_by_id(self, folder_id: int, property_id: int) -> Any:
        """Get content property for folder by id.

        `GET /folders/{folder-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_folder_property_by_id(
        self, folder_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for folder by id.

        `PUT /folders/{folder-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_folder_property_by_id(self, folder_id: int, property_id: int) -> Any:
        """Delete content property for folder by id.

        `DELETE /folders/{folder-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_operations(self, id: int) -> Any:
        """Get permitted operations for a folder.

        `GET /folders/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_direct_children(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get direct children of a folder.

        `GET /folders/{id}/direct-children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_descendants(
        self, id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get descendants of folder.

        `GET /folders/{id}/descendants`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_folder_ancestors(self, id: int, limit: int | None = None) -> Any:
        """Get all ancestors of folder.

        `GET /folders/{id}/ancestors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_version_details(self, page_id: int, version_number: int) -> Any:
        """Get version details for page version.

        `GET /pages/{page-id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_versions(
        self,
        custom_content_id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get custom content versions.

        `GET /custom-content/{custom-content-id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_version_details(
        self, custom_content_id: int, version_number: int
    ) -> Any:
        """Get version details for custom content version.

        `GET /custom-content/{custom-content-id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_spaces(
        self,
        ids: list[int] | None = None,
        keys: list[str] | None = None,
        type: str | None = None,
        status: str | None = None,
        labels: list[str] | None = None,
        favorited_by: str | None = None,
        not_favorited_by: str | None = None,
        sort: str | None = None,
        description_format: str | None = None,
        include_icon: bool | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get spaces.

        `GET /spaces`
        """
        raise NotImplementedError

    @capability()
    def create_space(self, body: dict[str, Any]) -> Any:
        """Create space.

        `POST /spaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_by_id(
        self,
        id: int,
        description_format: str | None = None,
        include_icon: bool | None = None,
        include_operations: bool | None = None,
        include_properties: bool | None = None,
        include_permissions: bool | None = None,
        include_role_assignments: bool | None = None,
        include_labels: bool | None = None,
    ) -> Any:
        """Get space by id.

        `GET /spaces/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_posts_in_space(
        self,
        id: int,
        sort: str | None = None,
        status: list[str] | None = None,
        title: str | None = None,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get blog posts in space.

        `GET /spaces/{id}/blogposts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for space.

        `GET /spaces/{id}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_content_labels(
        self,
        id: int,
        prefix: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get labels for space content.

        `GET /spaces/{id}/content/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_content_by_type_in_space(
        self,
        id: int,
        type: str,
        cursor: str | None = None,
        limit: int | None = None,
        body_format: str | None = None,
    ) -> Any:
        """Get custom content by type in space.

        `GET /spaces/{id}/custom-content`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_operations(self, id: int) -> Any:
        """Get permitted operations for space.

        `GET /spaces/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_pages_in_space(
        self,
        id: int,
        depth: str | None = None,
        sort: str | None = None,
        status: list[str] | None = None,
        title: str | None = None,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get pages in space.

        `GET /spaces/{id}/pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_properties(
        self,
        space_id: int,
        key: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get space properties in space.

        `GET /spaces/{space-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_space_property(self, space_id: int, body: dict[str, Any]) -> Any:
        """Create space property in space.

        `POST /spaces/{space-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_property_by_id(self, space_id: int, property_id: int) -> Any:
        """Get space property by id.

        `GET /spaces/{space-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_space_property_by_id(
        self, space_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update space property by id.

        `PUT /spaces/{space-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_space_property_by_id(self, space_id: int, property_id: int) -> Any:
        """Delete space property by id.

        `DELETE /spaces/{space-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_permissions_assignments(
        self, id: int, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get space permissions assignments.

        `GET /spaces/{id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_space_permissions(
        self, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get available space permissions.

        `GET /space-permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_space_permission_combinations(
        self, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """List unassigned space permission combinations.

        `GET /space-permissions/transition/combinations`
        """
        raise NotImplementedError

    @capability()
    def generate_space_permission_combinations(self) -> Any:
        """Generate space permission combinations.

        `POST /space-permissions/transition/combinations`
        """
        raise NotImplementedError

    @capability()
    def bulk_assign_space_permission_roles(self, body: dict[str, Any]) -> Any:
        """Bulk assign space permission roles.

        `POST /space-permissions/transition/role-assignments`
        """
        raise NotImplementedError

    @capability()
    def bulk_remove_space_permission_access(self, body: dict[str, Any]) -> Any:
        """Bulk remove space permission access.

        `POST /space-permissions/transition/access-removals`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_permission_transition_task_status(self, task_id: str) -> Any:
        """Get space permission transition task status.

        `GET /space-permissions/transition/tasks/{taskId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_space_roles(
        self,
        space_id: str | None = None,
        role_type: str | None = None,
        principal_id: str | None = None,
        principal_type: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get available space roles.

        `GET /space-roles`
        """
        raise NotImplementedError

    @capability()
    def create_space_role(self, body: dict[str, Any]) -> Any:
        """Create a space role.

        `POST /space-roles`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_roles_by_id(self, id: int) -> Any:
        """Get space role by ID.

        `GET /space-roles/{id}`
        """
        raise NotImplementedError

    @capability()
    def update_space_role(self, id: str, body: dict[str, Any]) -> Any:
        """Update a space role.

        `PUT /space-roles/{id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_space_role(self, id: str) -> Any:
        """Delete a space role.

        `DELETE /space-roles/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_role_mode(self) -> Any:
        """Get space role mode.

        `GET /space-role-mode`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_role_assignments(
        self,
        id: int,
        role_id: str | None = None,
        role_type: str | None = None,
        principal_id: str | None = None,
        principal_type: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get space role assignments.

        `GET /spaces/{id}/role-assignments`
        """
        raise NotImplementedError

    @capability()
    def set_space_role_assignments(self, id: int, body: list[dict[str, Any]]) -> Any:
        """Set space role assignments.

        `POST /spaces/{id}/role-assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_footer_comments(
        self,
        id: int,
        body_format: str | None = None,
        status: list[str] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get footer comments for page.

        `GET /pages/{id}/footer-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_inline_comments(
        self,
        id: int,
        body_format: str | None = None,
        status: list[str] | None = None,
        resolution_status: list[str] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get inline comments for page.

        `GET /pages/{id}/inline-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_footer_comments(
        self,
        id: int,
        body_format: str | None = None,
        status: list[str] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get footer comments for blog post.

        `GET /blogposts/{id}/footer-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_inline_comments(
        self,
        id: int,
        body_format: str | None = None,
        status: list[str] | None = None,
        resolution_status: list[str] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get inline comments for blog post.

        `GET /blogposts/{id}/inline-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comments(
        self,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get footer comments.

        `GET /footer-comments`
        """
        raise NotImplementedError

    @capability()
    def create_footer_comment(self, body: dict[str, Any]) -> Any:
        """Create footer comment.

        `POST /footer-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comment_by_id(
        self,
        comment_id: int,
        body_format: str | None = None,
        version: int | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_likes: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
    ) -> Any:
        """Get footer comment by id.

        `GET /footer-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_footer_comment(self, comment_id: int, body: dict[str, Any]) -> Any:
        """Update footer comment.

        `PUT /footer-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_footer_comment(self, comment_id: int) -> Any:
        """Delete footer comment.

        `DELETE /footer-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comment_children(
        self,
        id: int,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get children footer comments.

        `GET /footer-comments/{id}/children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_like_count(self, id: int) -> Any:
        """Get like count for footer comment.

        `GET /footer-comments/{id}/likes/count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_like_users(
        self, id: int, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get account IDs of likes for footer comment.

        `GET /footer-comments/{id}/likes/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comment_operations(self, id: int) -> Any:
        """Get permitted operations for footer comment.

        `GET /footer-comments/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comment_versions(
        self,
        id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get footer comment versions.

        `GET /footer-comments/{id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_footer_comment_version_details(self, id: int, version_number: int) -> Any:
        """Get version details for footer comment version.

        `GET /footer-comments/{id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comments(
        self,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get inline comments.

        `GET /inline-comments`
        """
        raise NotImplementedError

    @capability()
    def create_inline_comment(self, body: dict[str, Any]) -> Any:
        """Create inline comment.

        `POST /inline-comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comment_by_id(
        self,
        comment_id: int,
        body_format: str | None = None,
        version: int | None = None,
        include_properties: bool | None = None,
        include_operations: bool | None = None,
        include_likes: bool | None = None,
        include_versions: bool | None = None,
        include_version: bool | None = None,
    ) -> Any:
        """Get inline comment by id.

        `GET /inline-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_inline_comment(self, comment_id: int, body: dict[str, Any]) -> Any:
        """Update inline comment.

        `PUT /inline-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_inline_comment(self, comment_id: int) -> Any:
        """Delete inline comment.

        `DELETE /inline-comments/{comment-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comment_children(
        self,
        id: int,
        body_format: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get children inline comments.

        `GET /inline-comments/{id}/children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_like_count(self, id: int) -> Any:
        """Get like count for inline comment.

        `GET /inline-comments/{id}/likes/count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_like_users(
        self, id: int, cursor: str | None = None, limit: int | None = None
    ) -> Any:
        """Get account IDs of likes for inline comment.

        `GET /inline-comments/{id}/likes/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comment_operations(self, id: int) -> Any:
        """Get permitted operations for inline comment.

        `GET /inline-comments/{id}/operations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comment_versions(
        self,
        id: int,
        body_format: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """Get inline comment versions.

        `GET /inline-comments/{id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_inline_comment_version_details(self, id: int, version_number: int) -> Any:
        """Get version details for inline comment version.

        `GET /inline-comments/{id}/versions/{version-number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comment_content_properties(
        self,
        comment_id: int,
        key: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get content properties for comment.

        `GET /comments/{comment-id}/properties`
        """
        raise NotImplementedError

    @capability()
    def create_comment_property(self, comment_id: int, body: dict[str, Any]) -> Any:
        """Create content property for comment.

        `POST /comments/{comment-id}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comment_content_properties_by_id(self, comment_id: int, property_id: int) -> Any:
        """Get content property for comment by id.

        `GET /comments/{comment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_comment_property_by_id(
        self, comment_id: int, property_id: int, body: dict[str, Any]
    ) -> Any:
        """Update content property for comment by id.

        `PUT /comments/{comment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_comment_property_by_id(self, comment_id: int, property_id: int) -> Any:
        """Delete content property for comment by id.

        `DELETE /comments/{comment-id}/properties/{property-id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_tasks(
        self,
        body_format: str | None = None,
        include_blank_tasks: bool | None = None,
        status: str | None = None,
        task_id: list[int] | None = None,
        space_id: list[int] | None = None,
        page_id: list[int] | None = None,
        blogpost_id: list[int] | None = None,
        created_by: list[str] | None = None,
        assigned_to: list[str] | None = None,
        completed_by: list[str] | None = None,
        created_at_from: int | None = None,
        created_at_to: int | None = None,
        due_at_from: int | None = None,
        due_at_to: int | None = None,
        completed_at_from: int | None = None,
        completed_at_to: int | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get tasks.

        `GET /tasks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_task_by_id(self, id: int, body_format: str | None = None) -> Any:
        """Get task by id.

        `GET /tasks/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_task(self, id: int, body: dict[str, Any], body_format: str | None = None) -> Any:
        """Update task.

        `PUT /tasks/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_child_pages(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get child pages. Deprecated.

        `GET /pages/{id}/children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_child_custom_content(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get child custom content.

        `GET /custom-content/{id}/children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_direct_children(
        self, id: int, cursor: str | None = None, limit: int | None = None, sort: str | None = None
    ) -> Any:
        """Get direct children of a page.

        `GET /pages/{id}/direct-children`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_ancestors(self, id: int, limit: int | None = None) -> Any:
        """Get all ancestors of page.

        `GET /pages/{id}/ancestors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_descendants(
        self, id: int, limit: int | None = None, depth: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get descendants of page.

        `GET /pages/{id}/descendants`
        """
        raise NotImplementedError

    @capability()
    def create_bulk_user_lookup(self, body: dict[str, Any]) -> Any:
        """Create bulk user lookup using ids.

        `POST /users-bulk`
        """
        raise NotImplementedError

    @capability()
    def check_access_by_email(self, body: dict[str, Any]) -> Any:
        """Check site access for a list of emails.

        `POST /user/access/check-access-by-email`
        """
        raise NotImplementedError

    @capability()
    def invite_by_email(self, body: dict[str, Any]) -> Any:
        """Invite a list of emails to the site.

        `POST /user/access/invite-by-email`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_data_policy_metadata(self) -> Any:
        """Get data policy metadata for the workspace.

        `GET /data-policies/metadata`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_data_policy_spaces(
        self,
        ids: list[int] | None = None,
        keys: list[str] | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get spaces with data policies.

        `GET /data-policies/spaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_classification_levels(self) -> Any:
        """Get list of classification levels.

        `GET /classification-levels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_space_default_classification_level(self, id: int) -> Any:
        """Get space default classification level.

        `GET /spaces/{id}/classification-level/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_space_default_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Update space default classification level.

        `PUT /spaces/{id}/classification-level/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_space_default_classification_level(self, id: int) -> Any:
        """Delete space default classification level.

        `DELETE /spaces/{id}/classification-level/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_page_classification_level(self, id: int, status: str | None = None) -> Any:
        """Get page classification level.

        `GET /pages/{id}/classification-level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_page_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Update page classification level.

        `PUT /pages/{id}/classification-level`
        """
        raise NotImplementedError

    @capability()
    def post_page_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Reset page classification level.

        `POST /pages/{id}/classification-level/reset`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blog_post_classification_level(self, id: int, status: str | None = None) -> Any:
        """Get blog post classification level.

        `GET /blogposts/{id}/classification-level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_blog_post_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Update blog post classification level.

        `PUT /blogposts/{id}/classification-level`
        """
        raise NotImplementedError

    @capability()
    def post_blog_post_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Reset blog post classification level.

        `POST /blogposts/{id}/classification-level/reset`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_whiteboard_classification_level(self, id: int) -> Any:
        """Get whiteboard classification level.

        `GET /whiteboards/{id}/classification-level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_whiteboard_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Update whiteboard classification level.

        `PUT /whiteboards/{id}/classification-level`
        """
        raise NotImplementedError

    @capability()
    def post_whiteboard_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Reset whiteboard classification level.

        `POST /whiteboards/{id}/classification-level/reset`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_database_classification_level(self, id: int) -> Any:
        """Get database classification level.

        `GET /databases/{id}/classification-level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_database_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Update database classification level.

        `PUT /databases/{id}/classification-level`
        """
        raise NotImplementedError

    @capability()
    def post_database_classification_level(self, id: int, body: dict[str, Any]) -> Any:
        """Reset database classification level.

        `POST /databases/{id}/classification-level/reset`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_thumbnail_by_id(
        self,
        id: str,
        version: int | None = None,
        height: int | None = None,
        width: int | None = None,
    ) -> Any:
        """Download attachment thumbnail by id.

        `GET /attachments/{id}/thumbnail/download`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_forge_app_properties(self, cursor: str | None = None, limit: int | None = None) -> Any:
        """Get Forge app properties.

        `GET /app/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_forge_app_property(self, property_key: str) -> Any:
        """Get a Forge app property by key.

        `GET /app/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_forge_app_property(self, property_key: str, body: dict[str, Any]) -> Any:
        """Create or update a Forge app property.

        `PUT /app/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_forge_app_property(self, property_key: str) -> Any:
        """Deletes a Forge app property.

        `DELETE /app/properties/{propertyKey}`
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
