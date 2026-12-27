"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Discord(Driver):
    """Discord HTTP API (Preview), version 10.

    249 operations, by tag, and a raw call for each method:

    - other: get_my_application, update_my_application, get_application, update_application,
      applications_get_activity_instance, upload_application_attachment,
      list_application_commands, bulk_set_application_commands, create_application_command,
      get_application_command, delete_application_command, update_application_command,
      list_application_emojis, create_application_emoji, get_application_emoji,
      delete_application_emoji, update_application_emoji, get_entitlements,
      create_entitlement, get_entitlement, delete_entitlement, consume_entitlement,
      list_guild_application_commands, bulk_set_guild_application_commands,
      create_guild_application_command, list_guild_application_command_permissions,
      get_guild_application_command, delete_guild_application_command,
      update_guild_application_command, get_guild_application_command_permissions,
      set_guild_application_command_permissions, get_application_role_connections_metadata,
      update_application_role_connections_metadata, get_channel, delete_channel,
      update_channel, follow_channel, list_channel_invites, create_channel_invite,
      list_messages, create_message, bulk_delete_messages, list_pins, create_pin,
      delete_pin, get_message, delete_message, update_message, crosspost_message,
      delete_all_message_reactions, list_message_reactions_by_emoji,
      delete_all_message_reactions_by_emoji, add_my_message_reaction,
      delete_my_message_reaction, delete_user_message_reaction, create_thread_from_message,
      get_channel_member_permissions, get_channel_role_permissions,
      set_channel_permission_overwrite, delete_channel_permission_overwrite,
      deprecated_list_pins, deprecated_create_pin, deprecated_delete_pin, get_answer_voters,
      poll_expire, add_group_dm_user, delete_group_dm_user, send_soundboard_sound,
      list_thread_members, join_thread, leave_thread, get_thread_member, add_thread_member,
      delete_thread_member, create_thread, list_private_archived_threads,
      list_public_archived_threads, thread_search, trigger_typing_indicator,
      list_my_private_archived_threads, update_voice_channel_status, list_channel_webhooks,
      create_webhook, get_gateway, get_bot_gateway, get_guild_template, get_guild,
      update_guild, list_guild_audit_log_entries, list_auto_moderation_rules,
      create_auto_moderation_rule, get_auto_moderation_rule, delete_auto_moderation_rule,
      update_auto_moderation_rule, list_guild_bans, get_guild_ban, ban_user_from_guild,
      unban_user_from_guild, bulk_ban_users_from_guild, list_guild_channels,
      create_guild_channel, bulk_update_guild_channels, list_guild_emojis,
      create_guild_emoji, get_guild_emoji, delete_guild_emoji, update_guild_emoji,
      update_guild_incident_actions, list_guild_integrations, delete_guild_integration,
      list_guild_invites, list_guild_members, update_my_guild_member, search_guild_members,
      get_guild_member, add_guild_member, delete_guild_member, update_guild_member,
      add_guild_member_role, delete_guild_member_role, guild_search,
      get_guild_new_member_welcome, get_guilds_onboarding, put_guilds_onboarding,
      get_guild_member_permissions, get_guild_role_permissions, get_guild_preview,
      preview_prune_guild, prune_guild, list_guild_voice_regions, get_guild_join_requests,
      action_guild_join_request, list_guild_roles, create_guild_role,
      bulk_update_guild_roles, guild_role_member_counts, get_guild_role, delete_guild_role,
      update_guild_role, list_guild_scheduled_events, create_guild_scheduled_event,
      get_guild_scheduled_event, delete_guild_scheduled_event, update_guild_scheduled_event,
      create_guild_scheduled_event_exception, delete_guild_scheduled_event_exception,
      update_guild_scheduled_event_exception, list_guild_scheduled_event_users,
      count_guild_scheduled_event_users, list_guild_scheduled_event_exception_users,
      list_guild_soundboard_sounds, create_guild_soundboard_sound,
      get_guild_soundboard_sound, delete_guild_soundboard_sound,
      update_guild_soundboard_sound, list_guild_stickers, create_guild_sticker,
      get_guild_sticker, delete_guild_sticker, update_guild_sticker, list_guild_templates,
      create_guild_template, sync_guild_template, delete_guild_template,
      update_guild_template, get_active_guild_threads, get_guild_vanity_url,
      get_self_voice_state, update_self_voice_state, get_voice_state, update_voice_state,
      get_guild_webhooks, get_guild_welcome_screen, update_guild_welcome_screen,
      get_guild_widget_settings, update_guild_widget_settings, get_guild_widget,
      get_guild_widget_png, create_interaction_response, invite_resolve, invite_revoke,
      get_invite_target_users, update_invite_target_users, bulk_add_invite_target_users,
      bulk_remove_invite_target_users, get_invite_target_users_job_status,
      add_invite_target_user, remove_invite_target_user, create_or_join_lobby, create_lobby,
      get_lobby, delete_lobby, edit_lobby, edit_lobby_channel_link, leave_lobby,
      create_linked_lobby_guild_invite_for_self, bulk_update_lobby_members,
      add_lobby_member, delete_lobby_member, create_linked_lobby_guild_invite_for_user,
      get_lobby_messages, create_lobby_message,
      update_lobby_message_external_moderation_metadata, get_my_oauth2_authorization,
      get_my_oauth2_application, get_public_keys, get_openid_connect_userinfo,
      update_user_message_external_moderation_metadata,
      partner_sdk_unmerge_provisional_account, bot_partner_sdk_unmerge_provisional_account,
      partner_sdk_token, bot_partner_sdk_token, get_sku_subscriptions, get_sku_subscription,
      get_soundboard_default_sounds, create_stage_instance, get_stage_instance,
      delete_stage_instance, update_stage_instance, list_sticker_packs, get_sticker_pack,
      get_sticker, get_my_user, update_my_user, get_current_user_application_entitlements,
      get_application_user_role_connection, update_application_user_role_connection,
      delete_application_user_role_connection, create_dm, list_my_connections,
      list_my_guilds, leave_guild, get_my_guild_member, get_user, list_voice_regions,
      get_webhook, delete_webhook, update_webhook, get_webhook_by_token, execute_webhook,
      delete_webhook_by_token, update_webhook_by_token, execute_github_compatible_webhook,
      get_original_webhook_message, delete_original_webhook_message,
      update_original_webhook_message, get_webhook_message, delete_webhook_message,
      update_webhook_message
    """

    server: ClassVar[str] = "https://discord.com/api/v10"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "get_my_application": {"method": "GET", "path": "/applications/@me"},
        "update_my_application": {
            "method": "PATCH",
            "path": "/applications/@me",
            "body": "application/json",
        },
        "get_application": {
            "method": "GET",
            "path": "/applications/{application_id}",
            "params": {"application_id": "path application_id"},
        },
        "update_application": {
            "method": "PATCH",
            "path": "/applications/{application_id}",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "applications_get_activity_instance": {
            "method": "GET",
            "path": "/applications/{application_id}/activity-instances/{instance_id}",
            "params": {"application_id": "path application_id", "instance_id": "path instance_id"},
        },
        "upload_application_attachment": {
            "method": "POST",
            "path": "/applications/{application_id}/attachment",
            "params": {"application_id": "path application_id"},
            "body": "multipart/form-data",
        },
        "list_application_commands": {
            "method": "GET",
            "path": "/applications/{application_id}/commands",
            "params": {
                "application_id": "path application_id",
                "with_localizations": "query with_localizations",
            },
        },
        "bulk_set_application_commands": {
            "method": "PUT",
            "path": "/applications/{application_id}/commands",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "create_application_command": {
            "method": "POST",
            "path": "/applications/{application_id}/commands",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "get_application_command": {
            "method": "GET",
            "path": "/applications/{application_id}/commands/{command_id}",
            "params": {"application_id": "path application_id", "command_id": "path command_id"},
        },
        "delete_application_command": {
            "method": "DELETE",
            "path": "/applications/{application_id}/commands/{command_id}",
            "params": {"application_id": "path application_id", "command_id": "path command_id"},
        },
        "update_application_command": {
            "method": "PATCH",
            "path": "/applications/{application_id}/commands/{command_id}",
            "params": {"application_id": "path application_id", "command_id": "path command_id"},
            "body": "application/json",
        },
        "list_application_emojis": {
            "method": "GET",
            "path": "/applications/{application_id}/emojis",
            "params": {"application_id": "path application_id"},
        },
        "create_application_emoji": {
            "method": "POST",
            "path": "/applications/{application_id}/emojis",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "get_application_emoji": {
            "method": "GET",
            "path": "/applications/{application_id}/emojis/{emoji_id}",
            "params": {"application_id": "path application_id", "emoji_id": "path emoji_id"},
        },
        "delete_application_emoji": {
            "method": "DELETE",
            "path": "/applications/{application_id}/emojis/{emoji_id}",
            "params": {"application_id": "path application_id", "emoji_id": "path emoji_id"},
        },
        "update_application_emoji": {
            "method": "PATCH",
            "path": "/applications/{application_id}/emojis/{emoji_id}",
            "params": {"application_id": "path application_id", "emoji_id": "path emoji_id"},
            "body": "application/json",
        },
        "get_entitlements": {
            "method": "GET",
            "path": "/applications/{application_id}/entitlements",
            "params": {
                "application_id": "path application_id",
                "user_id": "query user_id",
                "sku_ids": "query sku_ids",
                "guild_id": "query guild_id",
                "before": "query before",
                "after": "query after",
                "limit": "query limit",
                "exclude_ended": "query exclude_ended",
                "exclude_deleted": "query exclude_deleted",
                "only_active": "query only_active",
            },
        },
        "create_entitlement": {
            "method": "POST",
            "path": "/applications/{application_id}/entitlements",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "get_entitlement": {
            "method": "GET",
            "path": "/applications/{application_id}/entitlements/{entitlement_id}",
            "params": {
                "application_id": "path application_id",
                "entitlement_id": "path entitlement_id",
            },
        },
        "delete_entitlement": {
            "method": "DELETE",
            "path": "/applications/{application_id}/entitlements/{entitlement_id}",
            "params": {
                "application_id": "path application_id",
                "entitlement_id": "path entitlement_id",
            },
        },
        "consume_entitlement": {
            "method": "POST",
            "path": "/applications/{application_id}/entitlements/{entitlement_id}/consume",
            "params": {
                "application_id": "path application_id",
                "entitlement_id": "path entitlement_id",
            },
        },
        "list_guild_application_commands": {
            "method": "GET",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "with_localizations": "query with_localizations",
            },
        },
        "bulk_set_guild_application_commands": {
            "method": "PUT",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands",
            "params": {"application_id": "path application_id", "guild_id": "path guild_id"},
            "body": "application/json",
        },
        "create_guild_application_command": {
            "method": "POST",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands",
            "params": {"application_id": "path application_id", "guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_application_command_permissions": {
            "method": "GET",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/permissions",
            "params": {"application_id": "path application_id", "guild_id": "path guild_id"},
        },
        "get_guild_application_command": {
            "method": "GET",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/{command_id}",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "command_id": "path command_id",
            },
        },
        "delete_guild_application_command": {
            "method": "DELETE",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/{command_id}",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "command_id": "path command_id",
            },
        },
        "update_guild_application_command": {
            "method": "PATCH",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/{command_id}",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "command_id": "path command_id",
            },
            "body": "application/json",
        },
        "get_guild_application_command_permissions": {
            "method": "GET",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "command_id": "path command_id",
            },
        },
        "set_guild_application_command_permissions": {
            "method": "PUT",
            "path": "/applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions",
            "params": {
                "application_id": "path application_id",
                "guild_id": "path guild_id",
                "command_id": "path command_id",
            },
            "body": "application/json",
        },
        "get_application_role_connections_metadata": {
            "method": "GET",
            "path": "/applications/{application_id}/role-connections/metadata",
            "params": {"application_id": "path application_id"},
        },
        "update_application_role_connections_metadata": {
            "method": "PUT",
            "path": "/applications/{application_id}/role-connections/metadata",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "get_channel": {
            "method": "GET",
            "path": "/channels/{channel_id}",
            "params": {"channel_id": "path channel_id"},
        },
        "delete_channel": {
            "method": "DELETE",
            "path": "/channels/{channel_id}",
            "params": {"channel_id": "path channel_id"},
        },
        "update_channel": {
            "method": "PATCH",
            "path": "/channels/{channel_id}",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "follow_channel": {
            "method": "POST",
            "path": "/channels/{channel_id}/followers",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_channel_invites": {
            "method": "GET",
            "path": "/channels/{channel_id}/invites",
            "params": {"channel_id": "path channel_id"},
        },
        "create_channel_invite": {
            "method": "POST",
            "path": "/channels/{channel_id}/invites",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_messages": {
            "method": "GET",
            "path": "/channels/{channel_id}/messages",
            "params": {
                "channel_id": "path channel_id",
                "around": "query around",
                "before": "query before",
                "after": "query after",
                "limit": "query limit",
            },
        },
        "create_message": {
            "method": "POST",
            "path": "/channels/{channel_id}/messages",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "bulk_delete_messages": {
            "method": "POST",
            "path": "/channels/{channel_id}/messages/bulk-delete",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_pins": {
            "method": "GET",
            "path": "/channels/{channel_id}/messages/pins",
            "params": {
                "channel_id": "path channel_id",
                "before": "query before",
                "limit": "query limit",
            },
        },
        "create_pin": {
            "method": "PUT",
            "path": "/channels/{channel_id}/messages/pins/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
            "unsafe": True,
        },
        "delete_pin": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/pins/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "get_message": {
            "method": "GET",
            "path": "/channels/{channel_id}/messages/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "delete_message": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "update_message": {
            "method": "PATCH",
            "path": "/channels/{channel_id}/messages/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
            "body": "application/json",
        },
        "crosspost_message": {
            "method": "POST",
            "path": "/channels/{channel_id}/messages/{message_id}/crosspost",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "delete_all_message_reactions": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "list_message_reactions_by_emoji": {
            "method": "GET",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "emoji_name": "path emoji_name",
                "after": "query after",
                "limit": "query limit",
                "type": "query type",
            },
        },
        "delete_all_message_reactions_by_emoji": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "emoji_name": "path emoji_name",
            },
        },
        "add_my_message_reaction": {
            "method": "PUT",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "emoji_name": "path emoji_name",
            },
        },
        "delete_my_message_reaction": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "emoji_name": "path emoji_name",
            },
        },
        "delete_user_message_reaction": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/{user_id}",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "emoji_name": "path emoji_name",
                "user_id": "path user_id",
            },
        },
        "create_thread_from_message": {
            "method": "POST",
            "path": "/channels/{channel_id}/messages/{message_id}/threads",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
            "body": "application/json",
        },
        "get_channel_member_permissions": {
            "method": "GET",
            "path": "/channels/{channel_id}/permissions/member/{user_id}",
            "params": {
                "channel_id": "path channel_id",
                "user_id": "path user_id",
                "implicit": "query implicit",
            },
        },
        "get_channel_role_permissions": {
            "method": "GET",
            "path": "/channels/{channel_id}/permissions/role/{role_id}",
            "params": {
                "channel_id": "path channel_id",
                "role_id": "path role_id",
                "implicit": "query implicit",
            },
        },
        "set_channel_permission_overwrite": {
            "method": "PUT",
            "path": "/channels/{channel_id}/permissions/{overwrite_id}",
            "params": {"channel_id": "path channel_id", "overwrite_id": "path overwrite_id"},
            "body": "application/json",
        },
        "delete_channel_permission_overwrite": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/permissions/{overwrite_id}",
            "params": {"channel_id": "path channel_id", "overwrite_id": "path overwrite_id"},
        },
        "deprecated_list_pins": {
            "method": "GET",
            "path": "/channels/{channel_id}/pins",
            "params": {"channel_id": "path channel_id"},
        },
        "deprecated_create_pin": {
            "method": "PUT",
            "path": "/channels/{channel_id}/pins/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
            "unsafe": True,
        },
        "deprecated_delete_pin": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/pins/{message_id}",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "get_answer_voters": {
            "method": "GET",
            "path": "/channels/{channel_id}/polls/{message_id}/answers/{answer_id}",
            "params": {
                "channel_id": "path channel_id",
                "message_id": "path message_id",
                "answer_id": "path answer_id",
                "after": "query after",
                "limit": "query limit",
            },
        },
        "poll_expire": {
            "method": "POST",
            "path": "/channels/{channel_id}/polls/{message_id}/expire",
            "params": {"channel_id": "path channel_id", "message_id": "path message_id"},
        },
        "add_group_dm_user": {
            "method": "PUT",
            "path": "/channels/{channel_id}/recipients/{user_id}",
            "params": {"channel_id": "path channel_id", "user_id": "path user_id"},
            "body": "application/json",
            "unsafe": True,
        },
        "delete_group_dm_user": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/recipients/{user_id}",
            "params": {"channel_id": "path channel_id", "user_id": "path user_id"},
        },
        "send_soundboard_sound": {
            "method": "POST",
            "path": "/channels/{channel_id}/send-soundboard-sound",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_thread_members": {
            "method": "GET",
            "path": "/channels/{channel_id}/thread-members",
            "params": {
                "channel_id": "path channel_id",
                "with_member": "query with_member",
                "limit": "query limit",
                "after": "query after",
            },
        },
        "join_thread": {
            "method": "PUT",
            "path": "/channels/{channel_id}/thread-members/@me",
            "params": {"channel_id": "path channel_id"},
            "unsafe": True,
        },
        "leave_thread": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/thread-members/@me",
            "params": {"channel_id": "path channel_id"},
        },
        "get_thread_member": {
            "method": "GET",
            "path": "/channels/{channel_id}/thread-members/{user_id}",
            "params": {
                "channel_id": "path channel_id",
                "user_id": "path user_id",
                "with_member": "query with_member",
            },
        },
        "add_thread_member": {
            "method": "PUT",
            "path": "/channels/{channel_id}/thread-members/{user_id}",
            "params": {"channel_id": "path channel_id", "user_id": "path user_id"},
            "unsafe": True,
        },
        "delete_thread_member": {
            "method": "DELETE",
            "path": "/channels/{channel_id}/thread-members/{user_id}",
            "params": {"channel_id": "path channel_id", "user_id": "path user_id"},
        },
        "create_thread": {
            "method": "POST",
            "path": "/channels/{channel_id}/threads",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_private_archived_threads": {
            "method": "GET",
            "path": "/channels/{channel_id}/threads/archived/private",
            "params": {
                "channel_id": "path channel_id",
                "before": "query before",
                "limit": "query limit",
            },
        },
        "list_public_archived_threads": {
            "method": "GET",
            "path": "/channels/{channel_id}/threads/archived/public",
            "params": {
                "channel_id": "path channel_id",
                "before": "query before",
                "limit": "query limit",
            },
        },
        "thread_search": {
            "method": "GET",
            "path": "/channels/{channel_id}/threads/search",
            "params": {
                "channel_id": "path channel_id",
                "name": "query name",
                "slop": "query slop",
                "min_id": "query min_id",
                "max_id": "query max_id",
                "tag": "query tag",
                "tag_setting": "query tag_setting",
                "archived": "query archived",
                "sort_by": "query sort_by",
                "sort_order": "query sort_order",
                "limit": "query limit",
                "offset": "query offset",
            },
        },
        "trigger_typing_indicator": {
            "method": "POST",
            "path": "/channels/{channel_id}/typing",
            "params": {"channel_id": "path channel_id"},
        },
        "list_my_private_archived_threads": {
            "method": "GET",
            "path": "/channels/{channel_id}/users/@me/threads/archived/private",
            "params": {
                "channel_id": "path channel_id",
                "before": "query before",
                "limit": "query limit",
            },
        },
        "update_voice_channel_status": {
            "method": "PUT",
            "path": "/channels/{channel_id}/voice-status",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_channel_webhooks": {
            "method": "GET",
            "path": "/channels/{channel_id}/webhooks",
            "params": {"channel_id": "path channel_id"},
        },
        "create_webhook": {
            "method": "POST",
            "path": "/channels/{channel_id}/webhooks",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "get_gateway": {"method": "GET", "path": "/gateway"},
        "get_bot_gateway": {"method": "GET", "path": "/gateway/bot"},
        "get_guild_template": {
            "method": "GET",
            "path": "/guilds/templates/{code}",
            "params": {"code": "path code"},
        },
        "get_guild": {
            "method": "GET",
            "path": "/guilds/{guild_id}",
            "params": {"guild_id": "path guild_id", "with_counts": "query with_counts"},
        },
        "update_guild": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_audit_log_entries": {
            "method": "GET",
            "path": "/guilds/{guild_id}/audit-logs",
            "params": {
                "guild_id": "path guild_id",
                "user_id": "query user_id",
                "target_id": "query target_id",
                "action_type": "query action_type",
                "before": "query before",
                "after": "query after",
                "limit": "query limit",
            },
        },
        "list_auto_moderation_rules": {
            "method": "GET",
            "path": "/guilds/{guild_id}/auto-moderation/rules",
            "params": {"guild_id": "path guild_id"},
        },
        "create_auto_moderation_rule": {
            "method": "POST",
            "path": "/guilds/{guild_id}/auto-moderation/rules",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_auto_moderation_rule": {
            "method": "GET",
            "path": "/guilds/{guild_id}/auto-moderation/rules/{rule_id}",
            "params": {"guild_id": "path guild_id", "rule_id": "path rule_id"},
        },
        "delete_auto_moderation_rule": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/auto-moderation/rules/{rule_id}",
            "params": {"guild_id": "path guild_id", "rule_id": "path rule_id"},
        },
        "update_auto_moderation_rule": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/auto-moderation/rules/{rule_id}",
            "params": {"guild_id": "path guild_id", "rule_id": "path rule_id"},
            "body": "application/json",
        },
        "list_guild_bans": {
            "method": "GET",
            "path": "/guilds/{guild_id}/bans",
            "params": {
                "guild_id": "path guild_id",
                "limit": "query limit",
                "before": "query before",
                "after": "query after",
            },
        },
        "get_guild_ban": {
            "method": "GET",
            "path": "/guilds/{guild_id}/bans/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
        },
        "ban_user_from_guild": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/bans/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "unban_user_from_guild": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/bans/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "bulk_ban_users_from_guild": {
            "method": "POST",
            "path": "/guilds/{guild_id}/bulk-ban",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_channels": {
            "method": "GET",
            "path": "/guilds/{guild_id}/channels",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_channel": {
            "method": "POST",
            "path": "/guilds/{guild_id}/channels",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "bulk_update_guild_channels": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/channels",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_emojis": {
            "method": "GET",
            "path": "/guilds/{guild_id}/emojis",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_emoji": {
            "method": "POST",
            "path": "/guilds/{guild_id}/emojis",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_emoji": {
            "method": "GET",
            "path": "/guilds/{guild_id}/emojis/{emoji_id}",
            "params": {"guild_id": "path guild_id", "emoji_id": "path emoji_id"},
        },
        "delete_guild_emoji": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/emojis/{emoji_id}",
            "params": {"guild_id": "path guild_id", "emoji_id": "path emoji_id"},
        },
        "update_guild_emoji": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/emojis/{emoji_id}",
            "params": {"guild_id": "path guild_id", "emoji_id": "path emoji_id"},
            "body": "application/json",
        },
        "update_guild_incident_actions": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/incident-actions",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_integrations": {
            "method": "GET",
            "path": "/guilds/{guild_id}/integrations",
            "params": {"guild_id": "path guild_id"},
        },
        "delete_guild_integration": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/integrations/{integration_id}",
            "params": {"guild_id": "path guild_id", "integration_id": "path integration_id"},
        },
        "list_guild_invites": {
            "method": "GET",
            "path": "/guilds/{guild_id}/invites",
            "params": {"guild_id": "path guild_id"},
        },
        "list_guild_members": {
            "method": "GET",
            "path": "/guilds/{guild_id}/members",
            "params": {"guild_id": "path guild_id", "limit": "query limit", "after": "query after"},
        },
        "update_my_guild_member": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/members/@me",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "search_guild_members": {
            "method": "GET",
            "path": "/guilds/{guild_id}/members/search",
            "params": {"guild_id": "path guild_id", "query": "query query", "limit": "query limit"},
        },
        "get_guild_member": {
            "method": "GET",
            "path": "/guilds/{guild_id}/members/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
        },
        "add_guild_member": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/members/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "delete_guild_member": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/members/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
        },
        "update_guild_member": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/members/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "add_guild_member_role": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/members/{user_id}/roles/{role_id}",
            "params": {
                "guild_id": "path guild_id",
                "user_id": "path user_id",
                "role_id": "path role_id",
            },
        },
        "delete_guild_member_role": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/members/{user_id}/roles/{role_id}",
            "params": {
                "guild_id": "path guild_id",
                "user_id": "path user_id",
                "role_id": "path role_id",
            },
        },
        "guild_search": {
            "method": "GET",
            "path": "/guilds/{guild_id}/messages/search",
            "params": {
                "guild_id": "path guild_id",
                "sort_by": "query sort_by",
                "sort_order": "query sort_order",
                "content": "query content",
                "slop": "query slop",
                "author_id": "query author_id",
                "author_type": "query author_type",
                "mentions": "query mentions",
                "mentions_role_id": "query mentions_role_id",
                "replied_to_user_id": "query replied_to_user_id",
                "replied_to_message_id": "query replied_to_message_id",
                "mention_everyone": "query mention_everyone",
                "min_id": "query min_id",
                "max_id": "query max_id",
                "limit": "query limit",
                "offset": "query offset",
                "has": "query has",
                "link_hostname": "query link_hostname",
                "embed_provider": "query embed_provider",
                "embed_type": "query embed_type",
                "attachment_extension": "query attachment_extension",
                "attachment_filename": "query attachment_filename",
                "pinned": "query pinned",
                "include_nsfw": "query include_nsfw",
                "channel_id": "query channel_id",
            },
        },
        "get_guild_new_member_welcome": {
            "method": "GET",
            "path": "/guilds/{guild_id}/new-member-welcome",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guilds_onboarding": {
            "method": "GET",
            "path": "/guilds/{guild_id}/onboarding",
            "params": {"guild_id": "path guild_id"},
        },
        "put_guilds_onboarding": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/onboarding",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_member_permissions": {
            "method": "GET",
            "path": "/guilds/{guild_id}/permissions/member/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
        },
        "get_guild_role_permissions": {
            "method": "GET",
            "path": "/guilds/{guild_id}/permissions/role/{role_id}",
            "params": {"guild_id": "path guild_id", "role_id": "path role_id"},
        },
        "get_guild_preview": {
            "method": "GET",
            "path": "/guilds/{guild_id}/preview",
            "params": {"guild_id": "path guild_id"},
        },
        "preview_prune_guild": {
            "method": "GET",
            "path": "/guilds/{guild_id}/prune",
            "params": {
                "guild_id": "path guild_id",
                "days": "query days",
                "include_roles": "query include_roles",
            },
        },
        "prune_guild": {
            "method": "POST",
            "path": "/guilds/{guild_id}/prune",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "list_guild_voice_regions": {
            "method": "GET",
            "path": "/guilds/{guild_id}/regions",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guild_join_requests": {
            "method": "GET",
            "path": "/guilds/{guild_id}/requests",
            "params": {
                "guild_id": "path guild_id",
                "status": "query status",
                "limit": "query limit",
                "before": "query before",
                "after": "query after",
            },
        },
        "action_guild_join_request": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/requests/{request_id}",
            "params": {"guild_id": "path guild_id", "request_id": "path request_id"},
            "body": "application/json",
        },
        "list_guild_roles": {
            "method": "GET",
            "path": "/guilds/{guild_id}/roles",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_role": {
            "method": "POST",
            "path": "/guilds/{guild_id}/roles",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "bulk_update_guild_roles": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/roles",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "guild_role_member_counts": {
            "method": "GET",
            "path": "/guilds/{guild_id}/roles/member-counts",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guild_role": {
            "method": "GET",
            "path": "/guilds/{guild_id}/roles/{role_id}",
            "params": {"guild_id": "path guild_id", "role_id": "path role_id"},
        },
        "delete_guild_role": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/roles/{role_id}",
            "params": {"guild_id": "path guild_id", "role_id": "path role_id"},
        },
        "update_guild_role": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/roles/{role_id}",
            "params": {"guild_id": "path guild_id", "role_id": "path role_id"},
            "body": "application/json",
        },
        "list_guild_scheduled_events": {
            "method": "GET",
            "path": "/guilds/{guild_id}/scheduled-events",
            "params": {"guild_id": "path guild_id", "with_user_count": "query with_user_count"},
        },
        "create_guild_scheduled_event": {
            "method": "POST",
            "path": "/guilds/{guild_id}/scheduled-events",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_scheduled_event": {
            "method": "GET",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "with_user_count": "query with_user_count",
            },
        },
        "delete_guild_scheduled_event": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
            },
        },
        "update_guild_scheduled_event": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
            },
            "body": "application/json",
        },
        "create_guild_scheduled_event_exception": {
            "method": "POST",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
            },
            "body": "application/json",
        },
        "delete_guild_scheduled_event_exception": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "exception_id": "path exception_id",
            },
        },
        "update_guild_scheduled_event_exception": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "exception_id": "path exception_id",
            },
            "body": "application/json",
        },
        "list_guild_scheduled_event_users": {
            "method": "GET",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "with_member": "query with_member",
                "limit": "query limit",
                "before": "query before",
                "after": "query after",
            },
        },
        "count_guild_scheduled_event_users": {
            "method": "GET",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users/counts",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "guild_scheduled_event_exception_ids": "query guild_scheduled_event_exception_ids",
            },
        },
        "list_guild_scheduled_event_exception_users": {
            "method": "GET",
            "path": "/guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/{guild_scheduled_event_exception_id}/users",
            "params": {
                "guild_id": "path guild_id",
                "guild_scheduled_event_id": "path guild_scheduled_event_id",
                "guild_scheduled_event_exception_id": "path guild_scheduled_event_exception_id",
                "with_member": "query with_member",
                "limit": "query limit",
                "before": "query before",
                "after": "query after",
            },
        },
        "list_guild_soundboard_sounds": {
            "method": "GET",
            "path": "/guilds/{guild_id}/soundboard-sounds",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_soundboard_sound": {
            "method": "POST",
            "path": "/guilds/{guild_id}/soundboard-sounds",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_soundboard_sound": {
            "method": "GET",
            "path": "/guilds/{guild_id}/soundboard-sounds/{sound_id}",
            "params": {"guild_id": "path guild_id", "sound_id": "path sound_id"},
        },
        "delete_guild_soundboard_sound": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/soundboard-sounds/{sound_id}",
            "params": {"guild_id": "path guild_id", "sound_id": "path sound_id"},
        },
        "update_guild_soundboard_sound": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/soundboard-sounds/{sound_id}",
            "params": {"guild_id": "path guild_id", "sound_id": "path sound_id"},
            "body": "application/json",
        },
        "list_guild_stickers": {
            "method": "GET",
            "path": "/guilds/{guild_id}/stickers",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_sticker": {
            "method": "POST",
            "path": "/guilds/{guild_id}/stickers",
            "params": {"guild_id": "path guild_id"},
            "body": "multipart/form-data",
        },
        "get_guild_sticker": {
            "method": "GET",
            "path": "/guilds/{guild_id}/stickers/{sticker_id}",
            "params": {"guild_id": "path guild_id", "sticker_id": "path sticker_id"},
        },
        "delete_guild_sticker": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/stickers/{sticker_id}",
            "params": {"guild_id": "path guild_id", "sticker_id": "path sticker_id"},
        },
        "update_guild_sticker": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/stickers/{sticker_id}",
            "params": {"guild_id": "path guild_id", "sticker_id": "path sticker_id"},
            "body": "application/json",
        },
        "list_guild_templates": {
            "method": "GET",
            "path": "/guilds/{guild_id}/templates",
            "params": {"guild_id": "path guild_id"},
        },
        "create_guild_template": {
            "method": "POST",
            "path": "/guilds/{guild_id}/templates",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "sync_guild_template": {
            "method": "PUT",
            "path": "/guilds/{guild_id}/templates/{code}",
            "params": {"guild_id": "path guild_id", "code": "path code"},
            "unsafe": True,
        },
        "delete_guild_template": {
            "method": "DELETE",
            "path": "/guilds/{guild_id}/templates/{code}",
            "params": {"guild_id": "path guild_id", "code": "path code"},
        },
        "update_guild_template": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/templates/{code}",
            "params": {"guild_id": "path guild_id", "code": "path code"},
            "body": "application/json",
        },
        "get_active_guild_threads": {
            "method": "GET",
            "path": "/guilds/{guild_id}/threads/active",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guild_vanity_url": {
            "method": "GET",
            "path": "/guilds/{guild_id}/vanity-url",
            "params": {"guild_id": "path guild_id"},
        },
        "get_self_voice_state": {
            "method": "GET",
            "path": "/guilds/{guild_id}/voice-states/@me",
            "params": {"guild_id": "path guild_id"},
        },
        "update_self_voice_state": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/voice-states/@me",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_voice_state": {
            "method": "GET",
            "path": "/guilds/{guild_id}/voice-states/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
        },
        "update_voice_state": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/voice-states/{user_id}",
            "params": {"guild_id": "path guild_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "get_guild_webhooks": {
            "method": "GET",
            "path": "/guilds/{guild_id}/webhooks",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guild_welcome_screen": {
            "method": "GET",
            "path": "/guilds/{guild_id}/welcome-screen",
            "params": {"guild_id": "path guild_id"},
        },
        "update_guild_welcome_screen": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/welcome-screen",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_widget_settings": {
            "method": "GET",
            "path": "/guilds/{guild_id}/widget",
            "params": {"guild_id": "path guild_id"},
        },
        "update_guild_widget_settings": {
            "method": "PATCH",
            "path": "/guilds/{guild_id}/widget",
            "params": {"guild_id": "path guild_id"},
            "body": "application/json",
        },
        "get_guild_widget": {
            "method": "GET",
            "path": "/guilds/{guild_id}/widget.json",
            "params": {"guild_id": "path guild_id"},
        },
        "get_guild_widget_png": {
            "method": "GET",
            "path": "/guilds/{guild_id}/widget.png",
            "params": {"guild_id": "path guild_id", "style": "query style"},
        },
        "create_interaction_response": {
            "method": "POST",
            "path": "/interactions/{interaction_id}/{interaction_token}/callback",
            "params": {
                "interaction_id": "path interaction_id",
                "interaction_token": "path interaction_token",
                "with_response": "query with_response",
            },
            "body": "application/json",
        },
        "invite_resolve": {
            "method": "GET",
            "path": "/invites/{code}",
            "params": {
                "code": "path code",
                "with_counts": "query with_counts",
                "guild_scheduled_event_id": "query guild_scheduled_event_id",
                "target_channel_id": "query target_channel_id",
                "target_message_id": "query target_message_id",
            },
        },
        "invite_revoke": {
            "method": "DELETE",
            "path": "/invites/{code}",
            "params": {"code": "path code"},
        },
        "get_invite_target_users": {
            "method": "GET",
            "path": "/invites/{code}/target-users",
            "params": {"code": "path code"},
        },
        "update_invite_target_users": {
            "method": "PUT",
            "path": "/invites/{code}/target-users",
            "params": {"code": "path code"},
            "body": "multipart/form-data",
        },
        "bulk_add_invite_target_users": {
            "method": "POST",
            "path": "/invites/{code}/target-users/bulk-add",
            "params": {"code": "path code"},
            "body": "application/json",
        },
        "bulk_remove_invite_target_users": {
            "method": "POST",
            "path": "/invites/{code}/target-users/bulk-delete",
            "params": {"code": "path code"},
            "body": "application/json",
        },
        "get_invite_target_users_job_status": {
            "method": "GET",
            "path": "/invites/{code}/target-users/job-status",
            "params": {"code": "path code"},
        },
        "add_invite_target_user": {
            "method": "PUT",
            "path": "/invites/{code}/target-users/{user_id}",
            "params": {"code": "path code", "user_id": "path user_id"},
        },
        "remove_invite_target_user": {
            "method": "DELETE",
            "path": "/invites/{code}/target-users/{user_id}",
            "params": {"code": "path code", "user_id": "path user_id"},
        },
        "create_or_join_lobby": {
            "method": "PUT",
            "path": "/lobbies",
            "body": "application/json",
            "unsafe": True,
        },
        "create_lobby": {"method": "POST", "path": "/lobbies", "body": "application/json"},
        "get_lobby": {
            "method": "GET",
            "path": "/lobbies/{lobby_id}",
            "params": {"lobby_id": "path lobby_id"},
        },
        "delete_lobby": {
            "method": "DELETE",
            "path": "/lobbies/{lobby_id}",
            "params": {"lobby_id": "path lobby_id"},
        },
        "edit_lobby": {
            "method": "PATCH",
            "path": "/lobbies/{lobby_id}",
            "params": {"lobby_id": "path lobby_id"},
            "body": "application/json",
        },
        "edit_lobby_channel_link": {
            "method": "PATCH",
            "path": "/lobbies/{lobby_id}/channel-linking",
            "params": {"lobby_id": "path lobby_id"},
            "body": "application/json",
        },
        "leave_lobby": {
            "method": "DELETE",
            "path": "/lobbies/{lobby_id}/members/@me",
            "params": {"lobby_id": "path lobby_id"},
        },
        "create_linked_lobby_guild_invite_for_self": {
            "method": "POST",
            "path": "/lobbies/{lobby_id}/members/@me/invites",
            "params": {"lobby_id": "path lobby_id"},
        },
        "bulk_update_lobby_members": {
            "method": "POST",
            "path": "/lobbies/{lobby_id}/members/bulk",
            "params": {"lobby_id": "path lobby_id"},
            "body": "application/json",
        },
        "add_lobby_member": {
            "method": "PUT",
            "path": "/lobbies/{lobby_id}/members/{user_id}",
            "params": {"lobby_id": "path lobby_id", "user_id": "path user_id"},
            "body": "application/json",
        },
        "delete_lobby_member": {
            "method": "DELETE",
            "path": "/lobbies/{lobby_id}/members/{user_id}",
            "params": {"lobby_id": "path lobby_id", "user_id": "path user_id"},
        },
        "create_linked_lobby_guild_invite_for_user": {
            "method": "POST",
            "path": "/lobbies/{lobby_id}/members/{user_id}/invites",
            "params": {"lobby_id": "path lobby_id", "user_id": "path user_id"},
        },
        "get_lobby_messages": {
            "method": "GET",
            "path": "/lobbies/{lobby_id}/messages",
            "params": {"lobby_id": "path lobby_id", "limit": "query limit"},
        },
        "create_lobby_message": {
            "method": "POST",
            "path": "/lobbies/{lobby_id}/messages",
            "params": {"lobby_id": "path lobby_id"},
            "body": "application/json",
        },
        "update_lobby_message_external_moderation_metadata": {
            "method": "PUT",
            "path": "/lobbies/{lobby_id}/messages/{message_id}/moderation-metadata",
            "params": {"lobby_id": "path lobby_id", "message_id": "path message_id"},
            "body": "application/json",
        },
        "get_my_oauth2_authorization": {"method": "GET", "path": "/oauth2/@me"},
        "get_my_oauth2_application": {"method": "GET", "path": "/oauth2/applications/@me"},
        "get_public_keys": {"method": "GET", "path": "/oauth2/keys"},
        "get_openid_connect_userinfo": {"method": "GET", "path": "/oauth2/userinfo"},
        "update_user_message_external_moderation_metadata": {
            "method": "PUT",
            "path": "/partner-sdk/dms/{user_id_1}/{user_id_2}/messages/{message_id}/moderation-metadata",
            "params": {
                "user_id_1": "path user_id_1",
                "user_id_2": "path user_id_2",
                "message_id": "path message_id",
            },
            "body": "application/json",
        },
        "partner_sdk_unmerge_provisional_account": {
            "method": "POST",
            "path": "/partner-sdk/provisional-accounts/unmerge",
            "body": "application/json",
        },
        "bot_partner_sdk_unmerge_provisional_account": {
            "method": "POST",
            "path": "/partner-sdk/provisional-accounts/unmerge/bot",
            "body": "application/json",
        },
        "partner_sdk_token": {
            "method": "POST",
            "path": "/partner-sdk/token",
            "body": "application/json",
        },
        "bot_partner_sdk_token": {
            "method": "POST",
            "path": "/partner-sdk/token/bot",
            "body": "application/json",
        },
        "get_sku_subscriptions": {
            "method": "GET",
            "path": "/skus/{sku_id}/subscriptions",
            "params": {
                "sku_id": "path sku_id",
                "before": "query before",
                "after": "query after",
                "limit": "query limit",
                "user_id": "query user_id",
            },
        },
        "get_sku_subscription": {
            "method": "GET",
            "path": "/skus/{sku_id}/subscriptions/{subscription_id}",
            "params": {
                "sku_id": "path sku_id",
                "subscription_id": "path subscription_id",
                "user_id": "query user_id",
            },
        },
        "get_soundboard_default_sounds": {"method": "GET", "path": "/soundboard-default-sounds"},
        "create_stage_instance": {
            "method": "POST",
            "path": "/stage-instances",
            "body": "application/json",
        },
        "get_stage_instance": {
            "method": "GET",
            "path": "/stage-instances/{channel_id}",
            "params": {"channel_id": "path channel_id"},
        },
        "delete_stage_instance": {
            "method": "DELETE",
            "path": "/stage-instances/{channel_id}",
            "params": {"channel_id": "path channel_id"},
        },
        "update_stage_instance": {
            "method": "PATCH",
            "path": "/stage-instances/{channel_id}",
            "params": {"channel_id": "path channel_id"},
            "body": "application/json",
        },
        "list_sticker_packs": {"method": "GET", "path": "/sticker-packs"},
        "get_sticker_pack": {
            "method": "GET",
            "path": "/sticker-packs/{pack_id}",
            "params": {"pack_id": "path pack_id"},
        },
        "get_sticker": {
            "method": "GET",
            "path": "/stickers/{sticker_id}",
            "params": {"sticker_id": "path sticker_id"},
        },
        "get_my_user": {"method": "GET", "path": "/users/@me"},
        "update_my_user": {"method": "PATCH", "path": "/users/@me", "body": "application/json"},
        "get_current_user_application_entitlements": {
            "method": "GET",
            "path": "/users/@me/applications/{application_id}/entitlements",
            "params": {
                "application_id": "path application_id",
                "sku_ids": "query sku_ids",
                "exclude_consumed": "query exclude_consumed",
            },
        },
        "get_application_user_role_connection": {
            "method": "GET",
            "path": "/users/@me/applications/{application_id}/role-connection",
            "params": {"application_id": "path application_id"},
        },
        "update_application_user_role_connection": {
            "method": "PUT",
            "path": "/users/@me/applications/{application_id}/role-connection",
            "params": {"application_id": "path application_id"},
            "body": "application/json",
        },
        "delete_application_user_role_connection": {
            "method": "DELETE",
            "path": "/users/@me/applications/{application_id}/role-connection",
            "params": {"application_id": "path application_id"},
        },
        "create_dm": {"method": "POST", "path": "/users/@me/channels", "body": "application/json"},
        "list_my_connections": {"method": "GET", "path": "/users/@me/connections"},
        "list_my_guilds": {
            "method": "GET",
            "path": "/users/@me/guilds",
            "params": {
                "before": "query before",
                "after": "query after",
                "limit": "query limit",
                "shard": "query shard",
                "with_counts": "query with_counts",
            },
        },
        "leave_guild": {
            "method": "DELETE",
            "path": "/users/@me/guilds/{guild_id}",
            "params": {"guild_id": "path guild_id"},
        },
        "get_my_guild_member": {
            "method": "GET",
            "path": "/users/@me/guilds/{guild_id}/member",
            "params": {"guild_id": "path guild_id"},
        },
        "get_user": {
            "method": "GET",
            "path": "/users/{user_id}",
            "params": {"user_id": "path user_id"},
        },
        "list_voice_regions": {"method": "GET", "path": "/voice/regions"},
        "get_webhook": {
            "method": "GET",
            "path": "/webhooks/{webhook_id}",
            "params": {"webhook_id": "path webhook_id"},
        },
        "delete_webhook": {
            "method": "DELETE",
            "path": "/webhooks/{webhook_id}",
            "params": {"webhook_id": "path webhook_id"},
        },
        "update_webhook": {
            "method": "PATCH",
            "path": "/webhooks/{webhook_id}",
            "params": {"webhook_id": "path webhook_id"},
            "body": "application/json",
        },
        "get_webhook_by_token": {
            "method": "GET",
            "path": "/webhooks/{webhook_id}/{webhook_token}",
            "params": {"webhook_id": "path webhook_id", "webhook_token": "path webhook_token"},
        },
        "execute_webhook": {
            "method": "POST",
            "path": "/webhooks/{webhook_id}/{webhook_token}",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "wait": "query wait",
                "thread_id": "query thread_id",
                "with_components": "query with_components",
            },
            "body": "application/json",
        },
        "delete_webhook_by_token": {
            "method": "DELETE",
            "path": "/webhooks/{webhook_id}/{webhook_token}",
            "params": {"webhook_id": "path webhook_id", "webhook_token": "path webhook_token"},
        },
        "update_webhook_by_token": {
            "method": "PATCH",
            "path": "/webhooks/{webhook_id}/{webhook_token}",
            "params": {"webhook_id": "path webhook_id", "webhook_token": "path webhook_token"},
            "body": "application/json",
        },
        "execute_github_compatible_webhook": {
            "method": "POST",
            "path": "/webhooks/{webhook_id}/{webhook_token}/github",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "wait": "query wait",
                "thread_id": "query thread_id",
            },
            "body": "application/json",
        },
        "get_original_webhook_message": {
            "method": "GET",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/@original",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "thread_id": "query thread_id",
            },
        },
        "delete_original_webhook_message": {
            "method": "DELETE",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/@original",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "thread_id": "query thread_id",
            },
        },
        "update_original_webhook_message": {
            "method": "PATCH",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/@original",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "thread_id": "query thread_id",
                "with_components": "query with_components",
            },
            "body": "application/json",
        },
        "get_webhook_message": {
            "method": "GET",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/{message_id}",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "message_id": "path message_id",
                "thread_id": "query thread_id",
            },
        },
        "delete_webhook_message": {
            "method": "DELETE",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/{message_id}",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "message_id": "path message_id",
                "thread_id": "query thread_id",
            },
        },
        "update_webhook_message": {
            "method": "PATCH",
            "path": "/webhooks/{webhook_id}/{webhook_token}/messages/{message_id}",
            "params": {
                "webhook_id": "path webhook_id",
                "webhook_token": "path webhook_token",
                "message_id": "path message_id",
                "thread_id": "query thread_id",
                "with_components": "query with_components",
            },
            "body": "application/json",
        },
    }

    @capability(read_only=True)
    def get_my_application(self) -> Any:
        """Get my application.

        `GET /applications/@me`
        """
        raise NotImplementedError

    @capability()
    def update_my_application(self, body: dict[str, Any]) -> Any:
        """Update my application.

        `PATCH /applications/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application(self, application_id: str) -> Any:
        """Get application.

        `GET /applications/{application_id}`
        """
        raise NotImplementedError

    @capability()
    def update_application(self, application_id: str, body: dict[str, Any]) -> Any:
        """Update application.

        `PATCH /applications/{application_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def applications_get_activity_instance(self, application_id: str, instance_id: str) -> Any:
        """Applications get activity instance.

        `GET /applications/{application_id}/activity-instances/{instance_id}`
        """
        raise NotImplementedError

    @capability()
    def upload_application_attachment(self, application_id: str, body: dict[str, Any]) -> Any:
        """Upload application attachment.

        `POST /applications/{application_id}/attachment`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_application_commands(
        self, application_id: str, with_localizations: bool | None = None
    ) -> Any:
        """List application commands.

        `GET /applications/{application_id}/commands`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_set_application_commands(self, application_id: str, body: list[dict[str, Any]]) -> Any:
        """Bulk set application commands.

        `PUT /applications/{application_id}/commands`
        """
        raise NotImplementedError

    @capability()
    def create_application_command(self, application_id: str, body: dict[str, Any]) -> Any:
        """Create application command.

        `POST /applications/{application_id}/commands`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_command(self, application_id: str, command_id: str) -> Any:
        """Get application command.

        `GET /applications/{application_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_application_command(self, application_id: str, command_id: str) -> Any:
        """Delete application command.

        `DELETE /applications/{application_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability()
    def update_application_command(
        self, application_id: str, command_id: str, body: dict[str, Any]
    ) -> Any:
        """Update application command.

        `PATCH /applications/{application_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_application_emojis(self, application_id: str) -> Any:
        """List application emojis.

        `GET /applications/{application_id}/emojis`
        """
        raise NotImplementedError

    @capability()
    def create_application_emoji(self, application_id: str, body: dict[str, Any]) -> Any:
        """Create application emoji.

        `POST /applications/{application_id}/emojis`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_emoji(self, application_id: str, emoji_id: str) -> Any:
        """Get application emoji.

        `GET /applications/{application_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_application_emoji(self, application_id: str, emoji_id: str) -> Any:
        """Delete application emoji.

        `DELETE /applications/{application_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability()
    def update_application_emoji(
        self, application_id: str, emoji_id: str, body: dict[str, Any]
    ) -> Any:
        """Update application emoji.

        `PATCH /applications/{application_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_entitlements(
        self,
        application_id: str,
        user_id: str | None = None,
        sku_ids: str | list[str] | None = None,
        guild_id: str | None = None,
        before: str | None = None,
        after: str | None = None,
        limit: int | None = None,
        exclude_ended: bool | None = None,
        exclude_deleted: bool | None = None,
        only_active: bool | None = None,
    ) -> Any:
        """Get entitlements.

        `GET /applications/{application_id}/entitlements`
        """
        raise NotImplementedError

    @capability()
    def create_entitlement(self, application_id: str, body: dict[str, Any]) -> Any:
        """Create entitlement.

        `POST /applications/{application_id}/entitlements`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_entitlement(self, application_id: str, entitlement_id: str) -> Any:
        """Get entitlement.

        `GET /applications/{application_id}/entitlements/{entitlement_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_entitlement(self, application_id: str, entitlement_id: str) -> Any:
        """Delete entitlement.

        `DELETE /applications/{application_id}/entitlements/{entitlement_id}`
        """
        raise NotImplementedError

    @capability()
    def consume_entitlement(self, application_id: str, entitlement_id: str) -> Any:
        """Consume entitlement.

        `POST /applications/{application_id}/entitlements/{entitlement_id}/consume`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_application_commands(
        self, application_id: str, guild_id: str, with_localizations: bool | None = None
    ) -> Any:
        """List guild application commands.

        `GET /applications/{application_id}/guilds/{guild_id}/commands`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_set_guild_application_commands(
        self, application_id: str, guild_id: str, body: list[dict[str, Any]]
    ) -> Any:
        """Bulk set guild application commands.

        `PUT /applications/{application_id}/guilds/{guild_id}/commands`
        """
        raise NotImplementedError

    @capability()
    def create_guild_application_command(
        self, application_id: str, guild_id: str, body: dict[str, Any]
    ) -> Any:
        """Create guild application command.

        `POST /applications/{application_id}/guilds/{guild_id}/commands`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_application_command_permissions(self, application_id: str, guild_id: str) -> Any:
        """List guild application command permissions.

        `GET /applications/{application_id}/guilds/{guild_id}/commands/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_application_command(
        self, application_id: str, guild_id: str, command_id: str
    ) -> Any:
        """Get guild application command.

        `GET /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_application_command(
        self, application_id: str, guild_id: str, command_id: str
    ) -> Any:
        """Delete guild application command.

        `DELETE /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_application_command(
        self, application_id: str, guild_id: str, command_id: str, body: dict[str, Any]
    ) -> Any:
        """Update guild application command.

        `PATCH /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_application_command_permissions(
        self, application_id: str, guild_id: str, command_id: str
    ) -> Any:
        """Get guild application command permissions.

        `GET /applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_guild_application_command_permissions(
        self, application_id: str, guild_id: str, command_id: str, body: dict[str, Any]
    ) -> Any:
        """Set guild application command permissions.

        `PUT /applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_role_connections_metadata(self, application_id: str) -> Any:
        """Get application role connections metadata.

        `GET /applications/{application_id}/role-connections/metadata`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_application_role_connections_metadata(
        self, application_id: str, body: list[dict[str, Any]]
    ) -> Any:
        """Update application role connections metadata.

        `PUT /applications/{application_id}/role-connections/metadata`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_channel(self, channel_id: str) -> Any:
        """Get channel.

        `GET /channels/{channel_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_channel(self, channel_id: str) -> Any:
        """Delete channel.

        `DELETE /channels/{channel_id}`
        """
        raise NotImplementedError

    @capability()
    def update_channel(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Update channel.

        `PATCH /channels/{channel_id}`
        """
        raise NotImplementedError

    @capability()
    def follow_channel(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Follow channel.

        `POST /channels/{channel_id}/followers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_channel_invites(self, channel_id: str) -> Any:
        """List channel invites.

        `GET /channels/{channel_id}/invites`
        """
        raise NotImplementedError

    @capability()
    def create_channel_invite(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Create channel invite.

        `POST /channels/{channel_id}/invites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_messages(
        self,
        channel_id: str,
        around: str | None = None,
        before: str | None = None,
        after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List messages.

        `GET /channels/{channel_id}/messages`
        """
        raise NotImplementedError

    @capability()
    def create_message(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Create message.

        `POST /channels/{channel_id}/messages`
        """
        raise NotImplementedError

    @capability()
    def bulk_delete_messages(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Bulk delete messages.

        `POST /channels/{channel_id}/messages/bulk-delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_pins(
        self, channel_id: str, before: str | None = None, limit: int | None = None
    ) -> Any:
        """List pins.

        `GET /channels/{channel_id}/messages/pins`
        """
        raise NotImplementedError

    @capability()
    def create_pin(self, channel_id: str, message_id: str) -> Any:
        """Create pin.

        `PUT /channels/{channel_id}/messages/pins/{message_id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_pin(self, channel_id: str, message_id: str) -> Any:
        """Delete pin.

        `DELETE /channels/{channel_id}/messages/pins/{message_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_message(self, channel_id: str, message_id: str) -> Any:
        """Get message.

        `GET /channels/{channel_id}/messages/{message_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_message(self, channel_id: str, message_id: str) -> Any:
        """Delete message.

        `DELETE /channels/{channel_id}/messages/{message_id}`
        """
        raise NotImplementedError

    @capability()
    def update_message(self, channel_id: str, message_id: str, body: dict[str, Any]) -> Any:
        """Update message.

        `PATCH /channels/{channel_id}/messages/{message_id}`
        """
        raise NotImplementedError

    @capability()
    def crosspost_message(self, channel_id: str, message_id: str) -> Any:
        """Crosspost message.

        `POST /channels/{channel_id}/messages/{message_id}/crosspost`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_all_message_reactions(self, channel_id: str, message_id: str) -> Any:
        """Delete all message reactions.

        `DELETE /channels/{channel_id}/messages/{message_id}/reactions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_message_reactions_by_emoji(
        self,
        channel_id: str,
        message_id: str,
        emoji_name: str,
        after: str | None = None,
        limit: int | None = None,
        type: int | None = None,
    ) -> Any:
        """List message reactions by emoji.

        `GET /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_all_message_reactions_by_emoji(
        self, channel_id: str, message_id: str, emoji_name: str
    ) -> Any:
        """Delete all message reactions by emoji.

        `DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_my_message_reaction(self, channel_id: str, message_id: str, emoji_name: str) -> Any:
        """Add my message reaction.

        `PUT /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_my_message_reaction(self, channel_id: str, message_id: str, emoji_name: str) -> Any:
        """Delete my message reaction.

        `DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_message_reaction(
        self, channel_id: str, message_id: str, emoji_name: str, user_id: str
    ) -> Any:
        """Delete user message reaction.

        `DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def create_thread_from_message(
        self, channel_id: str, message_id: str, body: dict[str, Any]
    ) -> Any:
        """Create thread from message.

        `POST /channels/{channel_id}/messages/{message_id}/threads`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_channel_member_permissions(
        self, channel_id: str, user_id: str, implicit: bool | None = None
    ) -> Any:
        """Returns the fully cascaded permissions for a member in this channel, applying their roles and the channel's permission overwrites.

        `GET /channels/{channel_id}/permissions/member/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_channel_role_permissions(
        self, channel_id: str, role_id: str, implicit: bool | None = None
    ) -> Any:
        """Returns the permissions a role grants in this channel, applying the channel's permission overwrites on top of the role's guild-level permissions.

        `GET /channels/{channel_id}/permissions/role/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_channel_permission_overwrite(
        self, channel_id: str, overwrite_id: str, body: dict[str, Any]
    ) -> Any:
        """Set channel permission overwrite.

        `PUT /channels/{channel_id}/permissions/{overwrite_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_channel_permission_overwrite(self, channel_id: str, overwrite_id: str) -> Any:
        """Delete channel permission overwrite.

        `DELETE /channels/{channel_id}/permissions/{overwrite_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def deprecated_list_pins(self, channel_id: str) -> Any:
        """Deprecated list pins.

        `GET /channels/{channel_id}/pins`
        """
        raise NotImplementedError

    @capability()
    def deprecated_create_pin(self, channel_id: str, message_id: str) -> Any:
        """Deprecated create pin.

        `PUT /channels/{channel_id}/pins/{message_id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def deprecated_delete_pin(self, channel_id: str, message_id: str) -> Any:
        """Deprecated delete pin.

        `DELETE /channels/{channel_id}/pins/{message_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_answer_voters(
        self,
        channel_id: str,
        message_id: str,
        answer_id: int,
        after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get answer voters.

        `GET /channels/{channel_id}/polls/{message_id}/answers/{answer_id}`
        """
        raise NotImplementedError

    @capability()
    def poll_expire(self, channel_id: str, message_id: str) -> Any:
        """Poll expire.

        `POST /channels/{channel_id}/polls/{message_id}/expire`
        """
        raise NotImplementedError

    @capability()
    def add_group_dm_user(self, channel_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Add group dm user.

        `PUT /channels/{channel_id}/recipients/{user_id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_group_dm_user(self, channel_id: str, user_id: str) -> Any:
        """Delete group dm user.

        `DELETE /channels/{channel_id}/recipients/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def send_soundboard_sound(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Send soundboard sound.

        `POST /channels/{channel_id}/send-soundboard-sound`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_thread_members(
        self,
        channel_id: str,
        with_member: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
    ) -> Any:
        """List thread members.

        `GET /channels/{channel_id}/thread-members`
        """
        raise NotImplementedError

    @capability()
    def join_thread(self, channel_id: str) -> Any:
        """Join thread.

        `PUT /channels/{channel_id}/thread-members/@me`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def leave_thread(self, channel_id: str) -> Any:
        """Leave thread.

        `DELETE /channels/{channel_id}/thread-members/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_thread_member(
        self, channel_id: str, user_id: str, with_member: bool | None = None
    ) -> Any:
        """Get thread member.

        `GET /channels/{channel_id}/thread-members/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def add_thread_member(self, channel_id: str, user_id: str) -> Any:
        """Add thread member.

        `PUT /channels/{channel_id}/thread-members/{user_id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_thread_member(self, channel_id: str, user_id: str) -> Any:
        """Delete thread member.

        `DELETE /channels/{channel_id}/thread-members/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def create_thread(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Create thread.

        `POST /channels/{channel_id}/threads`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_private_archived_threads(
        self, channel_id: str, before: str | None = None, limit: int | None = None
    ) -> Any:
        """List private archived threads.

        `GET /channels/{channel_id}/threads/archived/private`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_public_archived_threads(
        self, channel_id: str, before: str | None = None, limit: int | None = None
    ) -> Any:
        """List public archived threads.

        `GET /channels/{channel_id}/threads/archived/public`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def thread_search(
        self,
        channel_id: str,
        name: str | None = None,
        slop: int | None = None,
        min_id: str | None = None,
        max_id: str | None = None,
        tag: str | list[str] | None = None,
        tag_setting: str | None = None,
        archived: bool | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> Any:
        """Thread search.

        `GET /channels/{channel_id}/threads/search`
        """
        raise NotImplementedError

    @capability()
    def trigger_typing_indicator(self, channel_id: str) -> Any:
        """Trigger typing indicator.

        `POST /channels/{channel_id}/typing`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_my_private_archived_threads(
        self, channel_id: str, before: str | None = None, limit: int | None = None
    ) -> Any:
        """List my private archived threads.

        `GET /channels/{channel_id}/users/@me/threads/archived/private`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_voice_channel_status(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Set a voice channel's status.

        `PUT /channels/{channel_id}/voice-status`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_channel_webhooks(self, channel_id: str) -> Any:
        """List channel webhooks.

        `GET /channels/{channel_id}/webhooks`
        """
        raise NotImplementedError

    @capability()
    def create_webhook(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Create webhook.

        `POST /channels/{channel_id}/webhooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_gateway(self) -> Any:
        """Get gateway.

        `GET /gateway`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_bot_gateway(self) -> Any:
        """Get bot gateway.

        `GET /gateway/bot`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_template(self, code: str) -> Any:
        """Get guild template.

        `GET /guilds/templates/{code}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild(self, guild_id: str, with_counts: bool | None = None) -> Any:
        """Get guild.

        `GET /guilds/{guild_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Update guild.

        `PATCH /guilds/{guild_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_audit_log_entries(
        self,
        guild_id: str,
        user_id: str | None = None,
        target_id: str | None = None,
        action_type: int | None = None,
        before: str | None = None,
        after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List guild audit log entries.

        `GET /guilds/{guild_id}/audit-logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_auto_moderation_rules(self, guild_id: str) -> Any:
        """List auto moderation rules.

        `GET /guilds/{guild_id}/auto-moderation/rules`
        """
        raise NotImplementedError

    @capability()
    def create_auto_moderation_rule(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create auto moderation rule.

        `POST /guilds/{guild_id}/auto-moderation/rules`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_auto_moderation_rule(self, guild_id: str, rule_id: str) -> Any:
        """Get auto moderation rule.

        `GET /guilds/{guild_id}/auto-moderation/rules/{rule_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_auto_moderation_rule(self, guild_id: str, rule_id: str) -> Any:
        """Delete auto moderation rule.

        `DELETE /guilds/{guild_id}/auto-moderation/rules/{rule_id}`
        """
        raise NotImplementedError

    @capability()
    def update_auto_moderation_rule(self, guild_id: str, rule_id: str, body: dict[str, Any]) -> Any:
        """Update auto moderation rule.

        `PATCH /guilds/{guild_id}/auto-moderation/rules/{rule_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_bans(
        self,
        guild_id: str,
        limit: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List guild bans.

        `GET /guilds/{guild_id}/bans`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_ban(self, guild_id: str, user_id: str) -> Any:
        """Get guild ban.

        `GET /guilds/{guild_id}/bans/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def ban_user_from_guild(self, guild_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Ban user from guild.

        `PUT /guilds/{guild_id}/bans/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def unban_user_from_guild(self, guild_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Unban user from guild.

        `DELETE /guilds/{guild_id}/bans/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def bulk_ban_users_from_guild(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Bulk ban users from guild.

        `POST /guilds/{guild_id}/bulk-ban`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_channels(self, guild_id: str) -> Any:
        """List guild channels.

        `GET /guilds/{guild_id}/channels`
        """
        raise NotImplementedError

    @capability()
    def create_guild_channel(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild channel.

        `POST /guilds/{guild_id}/channels`
        """
        raise NotImplementedError

    @capability()
    def bulk_update_guild_channels(self, guild_id: str, body: list[dict[str, Any]]) -> Any:
        """Bulk update guild channels.

        `PATCH /guilds/{guild_id}/channels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_emojis(self, guild_id: str) -> Any:
        """List guild emojis.

        `GET /guilds/{guild_id}/emojis`
        """
        raise NotImplementedError

    @capability()
    def create_guild_emoji(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild emoji.

        `POST /guilds/{guild_id}/emojis`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_emoji(self, guild_id: str, emoji_id: str) -> Any:
        """Get guild emoji.

        `GET /guilds/{guild_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_emoji(self, guild_id: str, emoji_id: str) -> Any:
        """Delete guild emoji.

        `DELETE /guilds/{guild_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_emoji(self, guild_id: str, emoji_id: str, body: dict[str, Any]) -> Any:
        """Update guild emoji.

        `PATCH /guilds/{guild_id}/emojis/{emoji_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_guild_incident_actions(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Modifies the incident actions of the guild.

        `PUT /guilds/{guild_id}/incident-actions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_integrations(self, guild_id: str) -> Any:
        """List guild integrations.

        `GET /guilds/{guild_id}/integrations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_integration(self, guild_id: str, integration_id: str) -> Any:
        """Delete guild integration.

        `DELETE /guilds/{guild_id}/integrations/{integration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_invites(self, guild_id: str) -> Any:
        """List guild invites.

        `GET /guilds/{guild_id}/invites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_members(
        self, guild_id: str, limit: int | None = None, after: str | None = None
    ) -> Any:
        """List guild members.

        `GET /guilds/{guild_id}/members`
        """
        raise NotImplementedError

    @capability()
    def update_my_guild_member(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Update my guild member.

        `PATCH /guilds/{guild_id}/members/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_guild_members(self, guild_id: str, query: str, limit: int | None = None) -> Any:
        """Search guild members.

        `GET /guilds/{guild_id}/members/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_member(self, guild_id: str, user_id: str) -> Any:
        """Get guild member.

        `GET /guilds/{guild_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_guild_member(self, guild_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Add guild member.

        `PUT /guilds/{guild_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_member(self, guild_id: str, user_id: str) -> Any:
        """Delete guild member.

        `DELETE /guilds/{guild_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_member(self, guild_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Update guild member.

        `PATCH /guilds/{guild_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_guild_member_role(self, guild_id: str, user_id: str, role_id: str) -> Any:
        """Add guild member role.

        `PUT /guilds/{guild_id}/members/{user_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_member_role(self, guild_id: str, user_id: str, role_id: str) -> Any:
        """Delete guild member role.

        `DELETE /guilds/{guild_id}/members/{user_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def guild_search(
        self,
        guild_id: str,
        sort_by: str | None = None,
        sort_order: str | None = None,
        content: str | None = None,
        slop: int | None = None,
        author_id: list[str] | None = None,
        author_type: list[str] | None = None,
        mentions: list[str] | None = None,
        mentions_role_id: list[str] | None = None,
        replied_to_user_id: list[str] | None = None,
        replied_to_message_id: list[str] | None = None,
        mention_everyone: bool | None = None,
        min_id: str | None = None,
        max_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        has: list[str] | None = None,
        link_hostname: list[str] | None = None,
        embed_provider: list[str] | None = None,
        embed_type: list[str] | None = None,
        attachment_extension: list[str] | None = None,
        attachment_filename: list[str] | None = None,
        pinned: bool | None = None,
        include_nsfw: bool | None = None,
        channel_id: list[str] | None = None,
    ) -> Any:
        """Guild search.

        `GET /guilds/{guild_id}/messages/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_new_member_welcome(self, guild_id: str) -> Any:
        """Get guild new member welcome.

        `GET /guilds/{guild_id}/new-member-welcome`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guilds_onboarding(self, guild_id: str) -> Any:
        """Get guilds onboarding.

        `GET /guilds/{guild_id}/onboarding`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_guilds_onboarding(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Put guilds onboarding.

        `PUT /guilds/{guild_id}/onboarding`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_member_permissions(self, guild_id: str, user_id: str) -> Any:
        """Returns the fully cascaded guild-level permissions for a member, applying all of their roles including @everyone's.

        `GET /guilds/{guild_id}/permissions/member/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_role_permissions(self, guild_id: str, role_id: str) -> Any:
        """Returns the permissions a role grants at the guild level, combining the role's own permissions with @everyone's.

        `GET /guilds/{guild_id}/permissions/role/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_preview(self, guild_id: str) -> Any:
        """Get guild preview.

        `GET /guilds/{guild_id}/preview`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def preview_prune_guild(
        self, guild_id: str, days: int | None = None, include_roles: str | list[str] | None = None
    ) -> Any:
        """Preview prune guild.

        `GET /guilds/{guild_id}/prune`
        """
        raise NotImplementedError

    @capability()
    def prune_guild(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Prune guild.

        `POST /guilds/{guild_id}/prune`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_voice_regions(self, guild_id: str) -> Any:
        """List guild voice regions.

        `GET /guilds/{guild_id}/regions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_join_requests(
        self,
        guild_id: str,
        status: str | None = None,
        limit: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List join requests for guild, optionally filtered by application status.

        `GET /guilds/{guild_id}/requests`
        """
        raise NotImplementedError

    @capability()
    def action_guild_join_request(
        self, guild_id: str, request_id: str, body: dict[str, Any]
    ) -> Any:
        """Approve or reject guild join request.

        `PATCH /guilds/{guild_id}/requests/{request_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_roles(self, guild_id: str) -> Any:
        """List guild roles.

        `GET /guilds/{guild_id}/roles`
        """
        raise NotImplementedError

    @capability()
    def create_guild_role(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild role.

        `POST /guilds/{guild_id}/roles`
        """
        raise NotImplementedError

    @capability()
    def bulk_update_guild_roles(self, guild_id: str, body: list[dict[str, Any]]) -> Any:
        """Bulk update guild roles.

        `PATCH /guilds/{guild_id}/roles`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def guild_role_member_counts(self, guild_id: str) -> Any:
        """Guild role member counts.

        `GET /guilds/{guild_id}/roles/member-counts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_role(self, guild_id: str, role_id: str) -> Any:
        """Get guild role.

        `GET /guilds/{guild_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_role(self, guild_id: str, role_id: str) -> Any:
        """Delete guild role.

        `DELETE /guilds/{guild_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_role(self, guild_id: str, role_id: str, body: dict[str, Any]) -> Any:
        """Update guild role.

        `PATCH /guilds/{guild_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_scheduled_events(
        self, guild_id: str, with_user_count: bool | None = None
    ) -> Any:
        """List guild scheduled events.

        `GET /guilds/{guild_id}/scheduled-events`
        """
        raise NotImplementedError

    @capability()
    def create_guild_scheduled_event(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild scheduled event.

        `POST /guilds/{guild_id}/scheduled-events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_scheduled_event(
        self, guild_id: str, guild_scheduled_event_id: str, with_user_count: bool | None = None
    ) -> Any:
        """Get guild scheduled event.

        `GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_scheduled_event(self, guild_id: str, guild_scheduled_event_id: str) -> Any:
        """Delete guild scheduled event.

        `DELETE /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_scheduled_event(
        self, guild_id: str, guild_scheduled_event_id: str, body: dict[str, Any]
    ) -> Any:
        """Update guild scheduled event.

        `PATCH /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`
        """
        raise NotImplementedError

    @capability()
    def create_guild_scheduled_event_exception(
        self, guild_id: str, guild_scheduled_event_id: str, body: dict[str, Any]
    ) -> Any:
        """Create an exception to a recurring guild scheduled event.

        `POST /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_scheduled_event_exception(
        self, guild_id: str, guild_scheduled_event_id: str, exception_id: str
    ) -> Any:
        """Delete an exception to a recurring guild scheduled event.

        `DELETE /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_scheduled_event_exception(
        self, guild_id: str, guild_scheduled_event_id: str, exception_id: str, body: dict[str, Any]
    ) -> Any:
        """Modify an exception to a recurring guild scheduled event.

        `PATCH /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_scheduled_event_users(
        self,
        guild_id: str,
        guild_scheduled_event_id: str,
        with_member: bool | None = None,
        limit: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List guild scheduled event users.

        `GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def count_guild_scheduled_event_users(
        self,
        guild_id: str,
        guild_scheduled_event_id: str,
        guild_scheduled_event_exception_ids: list[str] | None = None,
    ) -> Any:
        """Get the count of users subscribed to a guild scheduled event.

        `GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users/counts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_scheduled_event_exception_users(
        self,
        guild_id: str,
        guild_scheduled_event_id: str,
        guild_scheduled_event_exception_id: str,
        with_member: bool | None = None,
        limit: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """Get a list of users subscribed to a guild scheduled event exception.

        `GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/{guild_scheduled_event_exception_id}/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_soundboard_sounds(self, guild_id: str) -> Any:
        """List guild soundboard sounds.

        `GET /guilds/{guild_id}/soundboard-sounds`
        """
        raise NotImplementedError

    @capability()
    def create_guild_soundboard_sound(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild soundboard sound.

        `POST /guilds/{guild_id}/soundboard-sounds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_soundboard_sound(self, guild_id: str, sound_id: str) -> Any:
        """Get guild soundboard sound.

        `GET /guilds/{guild_id}/soundboard-sounds/{sound_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_soundboard_sound(self, guild_id: str, sound_id: str) -> Any:
        """Delete guild soundboard sound.

        `DELETE /guilds/{guild_id}/soundboard-sounds/{sound_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_soundboard_sound(
        self, guild_id: str, sound_id: str, body: dict[str, Any]
    ) -> Any:
        """Update guild soundboard sound.

        `PATCH /guilds/{guild_id}/soundboard-sounds/{sound_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_stickers(self, guild_id: str) -> Any:
        """List guild stickers.

        `GET /guilds/{guild_id}/stickers`
        """
        raise NotImplementedError

    @capability()
    def create_guild_sticker(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild sticker.

        `POST /guilds/{guild_id}/stickers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_sticker(self, guild_id: str, sticker_id: str) -> Any:
        """Get guild sticker.

        `GET /guilds/{guild_id}/stickers/{sticker_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_sticker(self, guild_id: str, sticker_id: str) -> Any:
        """Delete guild sticker.

        `DELETE /guilds/{guild_id}/stickers/{sticker_id}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_sticker(self, guild_id: str, sticker_id: str, body: dict[str, Any]) -> Any:
        """Update guild sticker.

        `PATCH /guilds/{guild_id}/stickers/{sticker_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_guild_templates(self, guild_id: str) -> Any:
        """List guild templates.

        `GET /guilds/{guild_id}/templates`
        """
        raise NotImplementedError

    @capability()
    def create_guild_template(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Create guild template.

        `POST /guilds/{guild_id}/templates`
        """
        raise NotImplementedError

    @capability()
    def sync_guild_template(self, guild_id: str, code: str) -> Any:
        """Sync guild template.

        `PUT /guilds/{guild_id}/templates/{code}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_guild_template(self, guild_id: str, code: str) -> Any:
        """Delete guild template.

        `DELETE /guilds/{guild_id}/templates/{code}`
        """
        raise NotImplementedError

    @capability()
    def update_guild_template(self, guild_id: str, code: str, body: dict[str, Any]) -> Any:
        """Update guild template.

        `PATCH /guilds/{guild_id}/templates/{code}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_active_guild_threads(self, guild_id: str) -> Any:
        """Get active guild threads.

        `GET /guilds/{guild_id}/threads/active`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_vanity_url(self, guild_id: str) -> Any:
        """Get guild vanity url.

        `GET /guilds/{guild_id}/vanity-url`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_self_voice_state(self, guild_id: str) -> Any:
        """Get self voice state.

        `GET /guilds/{guild_id}/voice-states/@me`
        """
        raise NotImplementedError

    @capability()
    def update_self_voice_state(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Update self voice state.

        `PATCH /guilds/{guild_id}/voice-states/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_voice_state(self, guild_id: str, user_id: str) -> Any:
        """Get voice state.

        `GET /guilds/{guild_id}/voice-states/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def update_voice_state(self, guild_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Update voice state.

        `PATCH /guilds/{guild_id}/voice-states/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_webhooks(self, guild_id: str) -> Any:
        """Get guild webhooks.

        `GET /guilds/{guild_id}/webhooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_welcome_screen(self, guild_id: str) -> Any:
        """Get guild welcome screen.

        `GET /guilds/{guild_id}/welcome-screen`
        """
        raise NotImplementedError

    @capability()
    def update_guild_welcome_screen(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Update guild welcome screen.

        `PATCH /guilds/{guild_id}/welcome-screen`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_widget_settings(self, guild_id: str) -> Any:
        """Get guild widget settings.

        `GET /guilds/{guild_id}/widget`
        """
        raise NotImplementedError

    @capability()
    def update_guild_widget_settings(self, guild_id: str, body: dict[str, Any]) -> Any:
        """Update guild widget settings.

        `PATCH /guilds/{guild_id}/widget`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_widget(self, guild_id: str) -> Any:
        """Get guild widget.

        `GET /guilds/{guild_id}/widget.json`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_guild_widget_png(self, guild_id: str, style: str | None = None) -> Any:
        """Get guild widget png.

        `GET /guilds/{guild_id}/widget.png`
        """
        raise NotImplementedError

    @capability()
    def create_interaction_response(
        self,
        interaction_id: str,
        interaction_token: str,
        body: dict[str, Any],
        with_response: bool | None = None,
    ) -> Any:
        """Create interaction response.

        `POST /interactions/{interaction_id}/{interaction_token}/callback`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def invite_resolve(
        self,
        code: str,
        with_counts: bool | None = None,
        guild_scheduled_event_id: str | None = None,
        target_channel_id: str | None = None,
        target_message_id: str | None = None,
    ) -> Any:
        """Invite resolve.

        `GET /invites/{code}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def invite_revoke(self, code: str) -> Any:
        """Invite revoke.

        `DELETE /invites/{code}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_invite_target_users(self, code: str) -> Any:
        """Get the target users for an invite.

        `GET /invites/{code}/target-users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_invite_target_users(self, code: str, body: dict[str, Any]) -> Any:
        """Update the target users for an existing invite.

        `PUT /invites/{code}/target-users`
        """
        raise NotImplementedError

    @capability()
    def bulk_add_invite_target_users(self, code: str, body: dict[str, Any]) -> Any:
        """Add multiple target users to an existing invite.

        `POST /invites/{code}/target-users/bulk-add`
        """
        raise NotImplementedError

    @capability()
    def bulk_remove_invite_target_users(self, code: str, body: dict[str, Any]) -> Any:
        """Remove multiple target users from an existing invite.

        `POST /invites/{code}/target-users/bulk-delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_invite_target_users_job_status(self, code: str) -> Any:
        """Get the target users job status for an invite.

        `GET /invites/{code}/target-users/job-status`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_invite_target_user(self, code: str, user_id: str) -> Any:
        """Add a target user to an existing invite.

        `PUT /invites/{code}/target-users/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_invite_target_user(self, code: str, user_id: str) -> Any:
        """Remove a target user from an existing invite.

        `DELETE /invites/{code}/target-users/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def create_or_join_lobby(self, body: dict[str, Any]) -> Any:
        """Create or join lobby.

        `PUT /lobbies`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def create_lobby(self, body: dict[str, Any]) -> Any:
        """Create lobby.

        `POST /lobbies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_lobby(self, lobby_id: str) -> Any:
        """Get lobby.

        `GET /lobbies/{lobby_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_lobby(self, lobby_id: str) -> Any:
        """Deletes the specified lobby if it exists.

        `DELETE /lobbies/{lobby_id}`
        """
        raise NotImplementedError

    @capability()
    def edit_lobby(self, lobby_id: str, body: dict[str, Any]) -> Any:
        """Edit lobby.

        `PATCH /lobbies/{lobby_id}`
        """
        raise NotImplementedError

    @capability()
    def edit_lobby_channel_link(self, lobby_id: str, body: dict[str, Any]) -> Any:
        """Edit lobby channel link.

        `PATCH /lobbies/{lobby_id}/channel-linking`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def leave_lobby(self, lobby_id: str) -> Any:
        """Leave lobby.

        `DELETE /lobbies/{lobby_id}/members/@me`
        """
        raise NotImplementedError

    @capability()
    def create_linked_lobby_guild_invite_for_self(self, lobby_id: str) -> Any:
        """Create linked lobby guild invite for self.

        `POST /lobbies/{lobby_id}/members/@me/invites`
        """
        raise NotImplementedError

    @capability()
    def bulk_update_lobby_members(self, lobby_id: str, body: list[dict[str, Any]]) -> Any:
        """Bulk update lobby members.

        `POST /lobbies/{lobby_id}/members/bulk`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_lobby_member(self, lobby_id: str, user_id: str, body: dict[str, Any]) -> Any:
        """Add lobby member.

        `PUT /lobbies/{lobby_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_lobby_member(self, lobby_id: str, user_id: str) -> Any:
        """Delete lobby member.

        `DELETE /lobbies/{lobby_id}/members/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def create_linked_lobby_guild_invite_for_user(self, lobby_id: str, user_id: str) -> Any:
        """Create linked lobby guild invite for user.

        `POST /lobbies/{lobby_id}/members/{user_id}/invites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_lobby_messages(self, lobby_id: str, limit: int | None = None) -> Any:
        """Get lobby messages.

        `GET /lobbies/{lobby_id}/messages`
        """
        raise NotImplementedError

    @capability()
    def create_lobby_message(self, lobby_id: str, body: dict[str, Any]) -> Any:
        """Create lobby message.

        `POST /lobbies/{lobby_id}/messages`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_lobby_message_external_moderation_metadata(
        self, lobby_id: str, message_id: str, body: dict[str, Any]
    ) -> Any:
        """Update the external moderation metadata for a lobby message.

        `PUT /lobbies/{lobby_id}/messages/{message_id}/moderation-metadata`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_oauth2_authorization(self) -> Any:
        """Get my oauth2 authorization.

        `GET /oauth2/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_oauth2_application(self) -> Any:
        """Get my oauth2 application.

        `GET /oauth2/applications/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_public_keys(self) -> Any:
        """Get public keys.

        `GET /oauth2/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_openid_connect_userinfo(self) -> Any:
        """Get openid connect userinfo.

        `GET /oauth2/userinfo`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_user_message_external_moderation_metadata(
        self, user_id_1: str, user_id_2: str, message_id: str, body: dict[str, Any]
    ) -> Any:
        """Update the external moderation metadata for a user message (DM).

        `PUT /partner-sdk/dms/{user_id_1}/{user_id_2}/messages/{message_id}/moderation-metadata`
        """
        raise NotImplementedError

    @capability()
    def partner_sdk_unmerge_provisional_account(self, body: dict[str, Any]) -> Any:
        """Partner sdk unmerge provisional account.

        `POST /partner-sdk/provisional-accounts/unmerge`
        """
        raise NotImplementedError

    @capability()
    def bot_partner_sdk_unmerge_provisional_account(self, body: dict[str, Any]) -> Any:
        """Bot partner sdk unmerge provisional account.

        `POST /partner-sdk/provisional-accounts/unmerge/bot`
        """
        raise NotImplementedError

    @capability()
    def partner_sdk_token(self, body: dict[str, Any]) -> Any:
        """Partner sdk token.

        `POST /partner-sdk/token`
        """
        raise NotImplementedError

    @capability()
    def bot_partner_sdk_token(self, body: dict[str, Any]) -> Any:
        """Bot partner sdk token.

        `POST /partner-sdk/token/bot`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sku_subscriptions(
        self,
        sku_id: str,
        before: str | None = None,
        after: str | None = None,
        limit: int | None = None,
        user_id: str | None = None,
    ) -> Any:
        """Returns all subscriptions containing the SKU, filtered by user.

        `GET /skus/{sku_id}/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sku_subscription(
        self, sku_id: str, subscription_id: str, user_id: str | None = None
    ) -> Any:
        """Get a subscription by its ID.

        `GET /skus/{sku_id}/subscriptions/{subscription_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_soundboard_default_sounds(self) -> Any:
        """Get soundboard default sounds.

        `GET /soundboard-default-sounds`
        """
        raise NotImplementedError

    @capability()
    def create_stage_instance(self, body: dict[str, Any]) -> Any:
        """Create stage instance.

        `POST /stage-instances`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_stage_instance(self, channel_id: str) -> Any:
        """Get stage instance.

        `GET /stage-instances/{channel_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_stage_instance(self, channel_id: str) -> Any:
        """Delete stage instance.

        `DELETE /stage-instances/{channel_id}`
        """
        raise NotImplementedError

    @capability()
    def update_stage_instance(self, channel_id: str, body: dict[str, Any]) -> Any:
        """Update stage instance.

        `PATCH /stage-instances/{channel_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_sticker_packs(self) -> Any:
        """List sticker packs.

        `GET /sticker-packs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sticker_pack(self, pack_id: str) -> Any:
        """Get sticker pack.

        `GET /sticker-packs/{pack_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sticker(self, sticker_id: str) -> Any:
        """Get sticker.

        `GET /stickers/{sticker_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_user(self) -> Any:
        """Get my user.

        `GET /users/@me`
        """
        raise NotImplementedError

    @capability()
    def update_my_user(self, body: dict[str, Any]) -> Any:
        """Update my user.

        `PATCH /users/@me`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_current_user_application_entitlements(
        self,
        application_id: str,
        sku_ids: str | list[str] | None = None,
        exclude_consumed: bool | None = None,
    ) -> Any:
        """Get current user application entitlements.

        `GET /users/@me/applications/{application_id}/entitlements`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_user_role_connection(self, application_id: str) -> Any:
        """Get application user role connection.

        `GET /users/@me/applications/{application_id}/role-connection`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_application_user_role_connection(
        self, application_id: str, body: dict[str, Any]
    ) -> Any:
        """Update application user role connection.

        `PUT /users/@me/applications/{application_id}/role-connection`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_application_user_role_connection(self, application_id: str) -> Any:
        """Delete application user role connection.

        `DELETE /users/@me/applications/{application_id}/role-connection`
        """
        raise NotImplementedError

    @capability()
    def create_dm(self, body: dict[str, Any]) -> Any:
        """Create dm.

        `POST /users/@me/channels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_my_connections(self) -> Any:
        """List my connections.

        `GET /users/@me/connections`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_my_guilds(
        self,
        before: str | None = None,
        after: str | None = None,
        limit: int | None = None,
        shard: int | None = None,
        with_counts: bool | None = None,
    ) -> Any:
        """List my guilds.

        `GET /users/@me/guilds`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def leave_guild(self, guild_id: str) -> Any:
        """Leave guild.

        `DELETE /users/@me/guilds/{guild_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_guild_member(self, guild_id: str) -> Any:
        """Get my guild member.

        `GET /users/@me/guilds/{guild_id}/member`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user(self, user_id: str) -> Any:
        """Get user.

        `GET /users/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_voice_regions(self) -> Any:
        """List voice regions.

        `GET /voice/regions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_webhook(self, webhook_id: str) -> Any:
        """Get webhook.

        `GET /webhooks/{webhook_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_webhook(self, webhook_id: str) -> Any:
        """Delete webhook.

        `DELETE /webhooks/{webhook_id}`
        """
        raise NotImplementedError

    @capability()
    def update_webhook(self, webhook_id: str, body: dict[str, Any]) -> Any:
        """Update webhook.

        `PATCH /webhooks/{webhook_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_webhook_by_token(self, webhook_id: str, webhook_token: str) -> Any:
        """Get webhook by token.

        `GET /webhooks/{webhook_id}/{webhook_token}`
        """
        raise NotImplementedError

    @capability()
    def execute_webhook(
        self,
        webhook_id: str,
        webhook_token: str,
        body: dict[str, Any],
        wait: bool | None = None,
        thread_id: str | None = None,
        with_components: bool | None = None,
    ) -> Any:
        """Execute webhook.

        `POST /webhooks/{webhook_id}/{webhook_token}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_webhook_by_token(self, webhook_id: str, webhook_token: str) -> Any:
        """Delete webhook by token.

        `DELETE /webhooks/{webhook_id}/{webhook_token}`
        """
        raise NotImplementedError

    @capability()
    def update_webhook_by_token(
        self, webhook_id: str, webhook_token: str, body: dict[str, Any]
    ) -> Any:
        """Update webhook by token.

        `PATCH /webhooks/{webhook_id}/{webhook_token}`
        """
        raise NotImplementedError

    @capability()
    def execute_github_compatible_webhook(
        self,
        webhook_id: str,
        webhook_token: str,
        body: dict[str, Any],
        wait: bool | None = None,
        thread_id: str | None = None,
    ) -> Any:
        """Execute github compatible webhook.

        `POST /webhooks/{webhook_id}/{webhook_token}/github`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_original_webhook_message(
        self, webhook_id: str, webhook_token: str, thread_id: str | None = None
    ) -> Any:
        """Get original webhook message.

        `GET /webhooks/{webhook_id}/{webhook_token}/messages/@original`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_original_webhook_message(
        self, webhook_id: str, webhook_token: str, thread_id: str | None = None
    ) -> Any:
        """Delete original webhook message.

        `DELETE /webhooks/{webhook_id}/{webhook_token}/messages/@original`
        """
        raise NotImplementedError

    @capability()
    def update_original_webhook_message(
        self,
        webhook_id: str,
        webhook_token: str,
        body: dict[str, Any],
        thread_id: str | None = None,
        with_components: bool | None = None,
    ) -> Any:
        """Update original webhook message.

        `PATCH /webhooks/{webhook_id}/{webhook_token}/messages/@original`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_webhook_message(
        self, webhook_id: str, webhook_token: str, message_id: str, thread_id: str | None = None
    ) -> Any:
        """Get webhook message.

        `GET /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_webhook_message(
        self, webhook_id: str, webhook_token: str, message_id: str, thread_id: str | None = None
    ) -> Any:
        """Delete webhook message.

        `DELETE /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`
        """
        raise NotImplementedError

    @capability()
    def update_webhook_message(
        self,
        webhook_id: str,
        webhook_token: str,
        message_id: str,
        body: dict[str, Any],
        thread_id: str | None = None,
        with_components: bool | None = None,
    ) -> Any:
        """Update webhook message.

        `PATCH /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`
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
