# Driver `discord`

Discord HTTP API (Preview), version 10.

Package `skein-drivers-discord` · interface 1

## About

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

## Capabilities

### `get_my_application() -> Any`

Get my application.

`GET /applications/@me`

- Flags: read-only
- A step that uses it is safe: yes

### `update_my_application(body: dict[str, typing.Any]) -> Any`

Update my application.

`PATCH /applications/@me`

- Flags: neither
- A step that uses it is safe: no

### `get_application(application_id: str) -> Any`

Get application.

`GET /applications/{application_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_application(application_id: str, body: dict[str, typing.Any]) -> Any`

Update application.

`PATCH /applications/{application_id}`

- Flags: neither
- A step that uses it is safe: no

### `applications_get_activity_instance(application_id: str, instance_id: str) -> Any`

Applications get activity instance.

`GET /applications/{application_id}/activity-instances/{instance_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_application_attachment(application_id: str, body: dict[str, typing.Any]) -> Any`

Upload application attachment.

`POST /applications/{application_id}/attachment`

- Flags: neither
- A step that uses it is safe: no

### `list_application_commands(application_id: str, with_localizations: bool | None = None) -> Any`

List application commands.

`GET /applications/{application_id}/commands`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_set_application_commands(application_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk set application commands.

`PUT /applications/{application_id}/commands`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_application_command(application_id: str, body: dict[str, typing.Any]) -> Any`

Create application command.

`POST /applications/{application_id}/commands`

- Flags: neither
- A step that uses it is safe: no

### `get_application_command(application_id: str, command_id: str) -> Any`

Get application command.

`GET /applications/{application_id}/commands/{command_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_application_command(application_id: str, command_id: str) -> Any`

Delete application command.

`DELETE /applications/{application_id}/commands/{command_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_application_command(application_id: str, command_id: str, body: dict[str, typing.Any]) -> Any`

Update application command.

`PATCH /applications/{application_id}/commands/{command_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_application_emojis(application_id: str) -> Any`

List application emojis.

`GET /applications/{application_id}/emojis`

- Flags: read-only
- A step that uses it is safe: yes

### `create_application_emoji(application_id: str, body: dict[str, typing.Any]) -> Any`

Create application emoji.

`POST /applications/{application_id}/emojis`

- Flags: neither
- A step that uses it is safe: no

### `get_application_emoji(application_id: str, emoji_id: str) -> Any`

Get application emoji.

`GET /applications/{application_id}/emojis/{emoji_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_application_emoji(application_id: str, emoji_id: str) -> Any`

Delete application emoji.

`DELETE /applications/{application_id}/emojis/{emoji_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_application_emoji(application_id: str, emoji_id: str, body: dict[str, typing.Any]) -> Any`

Update application emoji.

`PATCH /applications/{application_id}/emojis/{emoji_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_entitlements(application_id: str, user_id: str | None = None, sku_ids: str | list[str] | None = None, guild_id: str | None = None, before: str | None = None, after: str | None = None, limit: int | None = None, exclude_ended: bool | None = None, exclude_deleted: bool | None = None, only_active: bool | None = None) -> Any`

Get entitlements.

`GET /applications/{application_id}/entitlements`

- Flags: read-only
- A step that uses it is safe: yes

### `create_entitlement(application_id: str, body: dict[str, typing.Any]) -> Any`

Create entitlement.

`POST /applications/{application_id}/entitlements`

- Flags: neither
- A step that uses it is safe: no

### `get_entitlement(application_id: str, entitlement_id: str) -> Any`

Get entitlement.

`GET /applications/{application_id}/entitlements/{entitlement_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_entitlement(application_id: str, entitlement_id: str) -> Any`

Delete entitlement.

`DELETE /applications/{application_id}/entitlements/{entitlement_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `consume_entitlement(application_id: str, entitlement_id: str) -> Any`

Consume entitlement.

`POST /applications/{application_id}/entitlements/{entitlement_id}/consume`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_application_commands(application_id: str, guild_id: str, with_localizations: bool | None = None) -> Any`

List guild application commands.

`GET /applications/{application_id}/guilds/{guild_id}/commands`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_set_guild_application_commands(application_id: str, guild_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk set guild application commands.

`PUT /applications/{application_id}/guilds/{guild_id}/commands`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_guild_application_command(application_id: str, guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild application command.

`POST /applications/{application_id}/guilds/{guild_id}/commands`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_application_command_permissions(application_id: str, guild_id: str) -> Any`

List guild application command permissions.

`GET /applications/{application_id}/guilds/{guild_id}/commands/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_application_command(application_id: str, guild_id: str, command_id: str) -> Any`

Get guild application command.

`GET /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_application_command(application_id: str, guild_id: str, command_id: str) -> Any`

Delete guild application command.

`DELETE /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_application_command(application_id: str, guild_id: str, command_id: str, body: dict[str, typing.Any]) -> Any`

Update guild application command.

`PATCH /applications/{application_id}/guilds/{guild_id}/commands/{command_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_application_command_permissions(application_id: str, guild_id: str, command_id: str) -> Any`

Get guild application command permissions.

`GET /applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `set_guild_application_command_permissions(application_id: str, guild_id: str, command_id: str, body: dict[str, typing.Any]) -> Any`

Set guild application command permissions.

`PUT /applications/{application_id}/guilds/{guild_id}/commands/{command_id}/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_application_role_connections_metadata(application_id: str) -> Any`

Get application role connections metadata.

`GET /applications/{application_id}/role-connections/metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `update_application_role_connections_metadata(application_id: str, body: list[dict[str, typing.Any]]) -> Any`

Update application role connections metadata.

`PUT /applications/{application_id}/role-connections/metadata`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_channel(channel_id: str) -> Any`

Get channel.

`GET /channels/{channel_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_channel(channel_id: str) -> Any`

Delete channel.

`DELETE /channels/{channel_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_channel(channel_id: str, body: dict[str, typing.Any]) -> Any`

Update channel.

`PATCH /channels/{channel_id}`

- Flags: neither
- A step that uses it is safe: no

### `follow_channel(channel_id: str, body: dict[str, typing.Any]) -> Any`

Follow channel.

`POST /channels/{channel_id}/followers`

- Flags: neither
- A step that uses it is safe: no

### `list_channel_invites(channel_id: str) -> Any`

List channel invites.

`GET /channels/{channel_id}/invites`

- Flags: read-only
- A step that uses it is safe: yes

### `create_channel_invite(channel_id: str, body: dict[str, typing.Any]) -> Any`

Create channel invite.

`POST /channels/{channel_id}/invites`

- Flags: neither
- A step that uses it is safe: no

### `list_messages(channel_id: str, around: str | None = None, before: str | None = None, after: str | None = None, limit: int | None = None) -> Any`

List messages.

`GET /channels/{channel_id}/messages`

- Flags: read-only
- A step that uses it is safe: yes

### `create_message(channel_id: str, body: dict[str, typing.Any]) -> Any`

Create message.

`POST /channels/{channel_id}/messages`

- Flags: neither
- A step that uses it is safe: no

### `bulk_delete_messages(channel_id: str, body: dict[str, typing.Any]) -> Any`

Bulk delete messages.

`POST /channels/{channel_id}/messages/bulk-delete`

- Flags: neither
- A step that uses it is safe: no

### `list_pins(channel_id: str, before: str | None = None, limit: int | None = None) -> Any`

List pins.

`GET /channels/{channel_id}/messages/pins`

- Flags: read-only
- A step that uses it is safe: yes

### `create_pin(channel_id: str, message_id: str) -> Any`

Create pin.

`PUT /channels/{channel_id}/messages/pins/{message_id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_pin(channel_id: str, message_id: str) -> Any`

Delete pin.

`DELETE /channels/{channel_id}/messages/pins/{message_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_message(channel_id: str, message_id: str) -> Any`

Get message.

`GET /channels/{channel_id}/messages/{message_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_message(channel_id: str, message_id: str) -> Any`

Delete message.

`DELETE /channels/{channel_id}/messages/{message_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_message(channel_id: str, message_id: str, body: dict[str, typing.Any]) -> Any`

Update message.

`PATCH /channels/{channel_id}/messages/{message_id}`

- Flags: neither
- A step that uses it is safe: no

### `crosspost_message(channel_id: str, message_id: str) -> Any`

Crosspost message.

`POST /channels/{channel_id}/messages/{message_id}/crosspost`

- Flags: neither
- A step that uses it is safe: no

### `delete_all_message_reactions(channel_id: str, message_id: str) -> Any`

Delete all message reactions.

`DELETE /channels/{channel_id}/messages/{message_id}/reactions`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_message_reactions_by_emoji(channel_id: str, message_id: str, emoji_name: str, after: str | None = None, limit: int | None = None, type: int | None = None) -> Any`

List message reactions by emoji.

`GET /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_all_message_reactions_by_emoji(channel_id: str, message_id: str, emoji_name: str) -> Any`

Delete all message reactions by emoji.

`DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_my_message_reaction(channel_id: str, message_id: str, emoji_name: str) -> Any`

Add my message reaction.

`PUT /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_my_message_reaction(channel_id: str, message_id: str, emoji_name: str) -> Any`

Delete my message reaction.

`DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/@me`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_user_message_reaction(channel_id: str, message_id: str, emoji_name: str, user_id: str) -> Any`

Delete user message reaction.

`DELETE /channels/{channel_id}/messages/{message_id}/reactions/{emoji_name}/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_thread_from_message(channel_id: str, message_id: str, body: dict[str, typing.Any]) -> Any`

Create thread from message.

`POST /channels/{channel_id}/messages/{message_id}/threads`

- Flags: neither
- A step that uses it is safe: no

### `get_channel_member_permissions(channel_id: str, user_id: str, implicit: bool | None = None) -> Any`

Returns the fully cascaded permissions for a member in this channel, applying their roles and the channel's permission overwrites.

`GET /channels/{channel_id}/permissions/member/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_channel_role_permissions(channel_id: str, role_id: str, implicit: bool | None = None) -> Any`

Returns the permissions a role grants in this channel, applying the channel's permission overwrites on top of the role's guild-level permissions.

`GET /channels/{channel_id}/permissions/role/{role_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_channel_permission_overwrite(channel_id: str, overwrite_id: str, body: dict[str, typing.Any]) -> Any`

Set channel permission overwrite.

`PUT /channels/{channel_id}/permissions/{overwrite_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_channel_permission_overwrite(channel_id: str, overwrite_id: str) -> Any`

Delete channel permission overwrite.

`DELETE /channels/{channel_id}/permissions/{overwrite_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `deprecated_list_pins(channel_id: str) -> Any`

Deprecated list pins.

`GET /channels/{channel_id}/pins`

- Flags: read-only
- A step that uses it is safe: yes

### `deprecated_create_pin(channel_id: str, message_id: str) -> Any`

Deprecated create pin.

`PUT /channels/{channel_id}/pins/{message_id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `deprecated_delete_pin(channel_id: str, message_id: str) -> Any`

Deprecated delete pin.

`DELETE /channels/{channel_id}/pins/{message_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_answer_voters(channel_id: str, message_id: str, answer_id: int, after: str | None = None, limit: int | None = None) -> Any`

Get answer voters.

`GET /channels/{channel_id}/polls/{message_id}/answers/{answer_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `poll_expire(channel_id: str, message_id: str) -> Any`

Poll expire.

`POST /channels/{channel_id}/polls/{message_id}/expire`

- Flags: neither
- A step that uses it is safe: no

### `add_group_dm_user(channel_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Add group dm user.

`PUT /channels/{channel_id}/recipients/{user_id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_group_dm_user(channel_id: str, user_id: str) -> Any`

Delete group dm user.

`DELETE /channels/{channel_id}/recipients/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `send_soundboard_sound(channel_id: str, body: dict[str, typing.Any]) -> Any`

Send soundboard sound.

`POST /channels/{channel_id}/send-soundboard-sound`

- Flags: neither
- A step that uses it is safe: no

### `list_thread_members(channel_id: str, with_member: bool | None = None, limit: int | None = None, after: str | None = None) -> Any`

List thread members.

`GET /channels/{channel_id}/thread-members`

- Flags: read-only
- A step that uses it is safe: yes

### `join_thread(channel_id: str) -> Any`

Join thread.

`PUT /channels/{channel_id}/thread-members/@me`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `leave_thread(channel_id: str) -> Any`

Leave thread.

`DELETE /channels/{channel_id}/thread-members/@me`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_thread_member(channel_id: str, user_id: str, with_member: bool | None = None) -> Any`

Get thread member.

`GET /channels/{channel_id}/thread-members/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `add_thread_member(channel_id: str, user_id: str) -> Any`

Add thread member.

`PUT /channels/{channel_id}/thread-members/{user_id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_thread_member(channel_id: str, user_id: str) -> Any`

Delete thread member.

`DELETE /channels/{channel_id}/thread-members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_thread(channel_id: str, body: dict[str, typing.Any]) -> Any`

Create thread.

`POST /channels/{channel_id}/threads`

- Flags: neither
- A step that uses it is safe: no

### `list_private_archived_threads(channel_id: str, before: str | None = None, limit: int | None = None) -> Any`

List private archived threads.

`GET /channels/{channel_id}/threads/archived/private`

- Flags: read-only
- A step that uses it is safe: yes

### `list_public_archived_threads(channel_id: str, before: str | None = None, limit: int | None = None) -> Any`

List public archived threads.

`GET /channels/{channel_id}/threads/archived/public`

- Flags: read-only
- A step that uses it is safe: yes

### `thread_search(channel_id: str, name: str | None = None, slop: int | None = None, min_id: str | None = None, max_id: str | None = None, tag: str | list[str] | None = None, tag_setting: str | None = None, archived: bool | None = None, sort_by: str | None = None, sort_order: str | None = None, limit: int | None = None, offset: int | None = None) -> Any`

Thread search.

`GET /channels/{channel_id}/threads/search`

- Flags: read-only
- A step that uses it is safe: yes

### `trigger_typing_indicator(channel_id: str) -> Any`

Trigger typing indicator.

`POST /channels/{channel_id}/typing`

- Flags: neither
- A step that uses it is safe: no

### `list_my_private_archived_threads(channel_id: str, before: str | None = None, limit: int | None = None) -> Any`

List my private archived threads.

`GET /channels/{channel_id}/users/@me/threads/archived/private`

- Flags: read-only
- A step that uses it is safe: yes

### `update_voice_channel_status(channel_id: str, body: dict[str, typing.Any]) -> Any`

Set a voice channel's status.

`PUT /channels/{channel_id}/voice-status`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_channel_webhooks(channel_id: str) -> Any`

List channel webhooks.

`GET /channels/{channel_id}/webhooks`

- Flags: read-only
- A step that uses it is safe: yes

### `create_webhook(channel_id: str, body: dict[str, typing.Any]) -> Any`

Create webhook.

`POST /channels/{channel_id}/webhooks`

- Flags: neither
- A step that uses it is safe: no

### `get_gateway() -> Any`

Get gateway.

`GET /gateway`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bot_gateway() -> Any`

Get bot gateway.

`GET /gateway/bot`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_template(code: str) -> Any`

Get guild template.

`GET /guilds/templates/{code}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild(guild_id: str, with_counts: bool | None = None) -> Any`

Get guild.

`GET /guilds/{guild_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_guild(guild_id: str, body: dict[str, typing.Any]) -> Any`

Update guild.

`PATCH /guilds/{guild_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_audit_log_entries(guild_id: str, user_id: str | None = None, target_id: str | None = None, action_type: int | None = None, before: str | None = None, after: str | None = None, limit: int | None = None) -> Any`

List guild audit log entries.

`GET /guilds/{guild_id}/audit-logs`

- Flags: read-only
- A step that uses it is safe: yes

### `list_auto_moderation_rules(guild_id: str) -> Any`

List auto moderation rules.

`GET /guilds/{guild_id}/auto-moderation/rules`

- Flags: read-only
- A step that uses it is safe: yes

### `create_auto_moderation_rule(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create auto moderation rule.

`POST /guilds/{guild_id}/auto-moderation/rules`

- Flags: neither
- A step that uses it is safe: no

### `get_auto_moderation_rule(guild_id: str, rule_id: str) -> Any`

Get auto moderation rule.

`GET /guilds/{guild_id}/auto-moderation/rules/{rule_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_auto_moderation_rule(guild_id: str, rule_id: str) -> Any`

Delete auto moderation rule.

`DELETE /guilds/{guild_id}/auto-moderation/rules/{rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_auto_moderation_rule(guild_id: str, rule_id: str, body: dict[str, typing.Any]) -> Any`

Update auto moderation rule.

`PATCH /guilds/{guild_id}/auto-moderation/rules/{rule_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_bans(guild_id: str, limit: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List guild bans.

`GET /guilds/{guild_id}/bans`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_ban(guild_id: str, user_id: str) -> Any`

Get guild ban.

`GET /guilds/{guild_id}/bans/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `ban_user_from_guild(guild_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Ban user from guild.

`PUT /guilds/{guild_id}/bans/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `unban_user_from_guild(guild_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Unban user from guild.

`DELETE /guilds/{guild_id}/bans/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `bulk_ban_users_from_guild(guild_id: str, body: dict[str, typing.Any]) -> Any`

Bulk ban users from guild.

`POST /guilds/{guild_id}/bulk-ban`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_channels(guild_id: str) -> Any`

List guild channels.

`GET /guilds/{guild_id}/channels`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_channel(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild channel.

`POST /guilds/{guild_id}/channels`

- Flags: neither
- A step that uses it is safe: no

### `bulk_update_guild_channels(guild_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk update guild channels.

`PATCH /guilds/{guild_id}/channels`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_emojis(guild_id: str) -> Any`

List guild emojis.

`GET /guilds/{guild_id}/emojis`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_emoji(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild emoji.

`POST /guilds/{guild_id}/emojis`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_emoji(guild_id: str, emoji_id: str) -> Any`

Get guild emoji.

`GET /guilds/{guild_id}/emojis/{emoji_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_emoji(guild_id: str, emoji_id: str) -> Any`

Delete guild emoji.

`DELETE /guilds/{guild_id}/emojis/{emoji_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_emoji(guild_id: str, emoji_id: str, body: dict[str, typing.Any]) -> Any`

Update guild emoji.

`PATCH /guilds/{guild_id}/emojis/{emoji_id}`

- Flags: neither
- A step that uses it is safe: no

### `update_guild_incident_actions(guild_id: str, body: dict[str, typing.Any]) -> Any`

Modifies the incident actions of the guild.

`PUT /guilds/{guild_id}/incident-actions`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_guild_integrations(guild_id: str) -> Any`

List guild integrations.

`GET /guilds/{guild_id}/integrations`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_integration(guild_id: str, integration_id: str) -> Any`

Delete guild integration.

`DELETE /guilds/{guild_id}/integrations/{integration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_guild_invites(guild_id: str) -> Any`

List guild invites.

`GET /guilds/{guild_id}/invites`

- Flags: read-only
- A step that uses it is safe: yes

### `list_guild_members(guild_id: str, limit: int | None = None, after: str | None = None) -> Any`

List guild members.

`GET /guilds/{guild_id}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `update_my_guild_member(guild_id: str, body: dict[str, typing.Any]) -> Any`

Update my guild member.

`PATCH /guilds/{guild_id}/members/@me`

- Flags: neither
- A step that uses it is safe: no

### `search_guild_members(guild_id: str, query: str, limit: int | None = None) -> Any`

Search guild members.

`GET /guilds/{guild_id}/members/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_member(guild_id: str, user_id: str) -> Any`

Get guild member.

`GET /guilds/{guild_id}/members/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `add_guild_member(guild_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Add guild member.

`PUT /guilds/{guild_id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_guild_member(guild_id: str, user_id: str) -> Any`

Delete guild member.

`DELETE /guilds/{guild_id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_member(guild_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Update guild member.

`PATCH /guilds/{guild_id}/members/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `add_guild_member_role(guild_id: str, user_id: str, role_id: str) -> Any`

Add guild member role.

`PUT /guilds/{guild_id}/members/{user_id}/roles/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_guild_member_role(guild_id: str, user_id: str, role_id: str) -> Any`

Delete guild member role.

`DELETE /guilds/{guild_id}/members/{user_id}/roles/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `guild_search(guild_id: str, sort_by: str | None = None, sort_order: str | None = None, content: str | None = None, slop: int | None = None, author_id: list[str] | None = None, author_type: list[str] | None = None, mentions: list[str] | None = None, mentions_role_id: list[str] | None = None, replied_to_user_id: list[str] | None = None, replied_to_message_id: list[str] | None = None, mention_everyone: bool | None = None, min_id: str | None = None, max_id: str | None = None, limit: int | None = None, offset: int | None = None, has: list[str] | None = None, link_hostname: list[str] | None = None, embed_provider: list[str] | None = None, embed_type: list[str] | None = None, attachment_extension: list[str] | None = None, attachment_filename: list[str] | None = None, pinned: bool | None = None, include_nsfw: bool | None = None, channel_id: list[str] | None = None) -> Any`

Guild search.

`GET /guilds/{guild_id}/messages/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_new_member_welcome(guild_id: str) -> Any`

Get guild new member welcome.

`GET /guilds/{guild_id}/new-member-welcome`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guilds_onboarding(guild_id: str) -> Any`

Get guilds onboarding.

`GET /guilds/{guild_id}/onboarding`

- Flags: read-only
- A step that uses it is safe: yes

### `put_guilds_onboarding(guild_id: str, body: dict[str, typing.Any]) -> Any`

Put guilds onboarding.

`PUT /guilds/{guild_id}/onboarding`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_guild_member_permissions(guild_id: str, user_id: str) -> Any`

Returns the fully cascaded guild-level permissions for a member, applying all of their roles including @everyone's.

`GET /guilds/{guild_id}/permissions/member/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_role_permissions(guild_id: str, role_id: str) -> Any`

Returns the permissions a role grants at the guild level, combining the role's own permissions with @everyone's.

`GET /guilds/{guild_id}/permissions/role/{role_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_preview(guild_id: str) -> Any`

Get guild preview.

`GET /guilds/{guild_id}/preview`

- Flags: read-only
- A step that uses it is safe: yes

### `preview_prune_guild(guild_id: str, days: int | None = None, include_roles: str | list[str] | None = None) -> Any`

Preview prune guild.

`GET /guilds/{guild_id}/prune`

- Flags: read-only
- A step that uses it is safe: yes

### `prune_guild(guild_id: str, body: dict[str, typing.Any]) -> Any`

Prune guild.

`POST /guilds/{guild_id}/prune`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_voice_regions(guild_id: str) -> Any`

List guild voice regions.

`GET /guilds/{guild_id}/regions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_join_requests(guild_id: str, status: str | None = None, limit: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List join requests for guild, optionally filtered by application status.

`GET /guilds/{guild_id}/requests`

- Flags: read-only
- A step that uses it is safe: yes

### `action_guild_join_request(guild_id: str, request_id: str, body: dict[str, typing.Any]) -> Any`

Approve or reject guild join request.

`PATCH /guilds/{guild_id}/requests/{request_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_roles(guild_id: str) -> Any`

List guild roles.

`GET /guilds/{guild_id}/roles`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_role(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild role.

`POST /guilds/{guild_id}/roles`

- Flags: neither
- A step that uses it is safe: no

### `bulk_update_guild_roles(guild_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk update guild roles.

`PATCH /guilds/{guild_id}/roles`

- Flags: neither
- A step that uses it is safe: no

### `guild_role_member_counts(guild_id: str) -> Any`

Guild role member counts.

`GET /guilds/{guild_id}/roles/member-counts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_role(guild_id: str, role_id: str) -> Any`

Get guild role.

`GET /guilds/{guild_id}/roles/{role_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_role(guild_id: str, role_id: str) -> Any`

Delete guild role.

`DELETE /guilds/{guild_id}/roles/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_role(guild_id: str, role_id: str, body: dict[str, typing.Any]) -> Any`

Update guild role.

`PATCH /guilds/{guild_id}/roles/{role_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_scheduled_events(guild_id: str, with_user_count: bool | None = None) -> Any`

List guild scheduled events.

`GET /guilds/{guild_id}/scheduled-events`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_scheduled_event(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild scheduled event.

`POST /guilds/{guild_id}/scheduled-events`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_scheduled_event(guild_id: str, guild_scheduled_event_id: str, with_user_count: bool | None = None) -> Any`

Get guild scheduled event.

`GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_scheduled_event(guild_id: str, guild_scheduled_event_id: str) -> Any`

Delete guild scheduled event.

`DELETE /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_scheduled_event(guild_id: str, guild_scheduled_event_id: str, body: dict[str, typing.Any]) -> Any`

Update guild scheduled event.

`PATCH /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}`

- Flags: neither
- A step that uses it is safe: no

### `create_guild_scheduled_event_exception(guild_id: str, guild_scheduled_event_id: str, body: dict[str, typing.Any]) -> Any`

Create an exception to a recurring guild scheduled event.

`POST /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions`

- Flags: neither
- A step that uses it is safe: no

### `delete_guild_scheduled_event_exception(guild_id: str, guild_scheduled_event_id: str, exception_id: str) -> Any`

Delete an exception to a recurring guild scheduled event.

`DELETE /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_scheduled_event_exception(guild_id: str, guild_scheduled_event_id: str, exception_id: str, body: dict[str, typing.Any]) -> Any`

Modify an exception to a recurring guild scheduled event.

`PATCH /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/exceptions/{exception_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_scheduled_event_users(guild_id: str, guild_scheduled_event_id: str, with_member: bool | None = None, limit: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List guild scheduled event users.

`GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `count_guild_scheduled_event_users(guild_id: str, guild_scheduled_event_id: str, guild_scheduled_event_exception_ids: list[str] | None = None) -> Any`

Get the count of users subscribed to a guild scheduled event.

`GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/users/counts`

- Flags: read-only
- A step that uses it is safe: yes

### `list_guild_scheduled_event_exception_users(guild_id: str, guild_scheduled_event_id: str, guild_scheduled_event_exception_id: str, with_member: bool | None = None, limit: int | None = None, before: str | None = None, after: str | None = None) -> Any`

Get a list of users subscribed to a guild scheduled event exception.

`GET /guilds/{guild_id}/scheduled-events/{guild_scheduled_event_id}/{guild_scheduled_event_exception_id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `list_guild_soundboard_sounds(guild_id: str) -> Any`

List guild soundboard sounds.

`GET /guilds/{guild_id}/soundboard-sounds`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_soundboard_sound(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild soundboard sound.

`POST /guilds/{guild_id}/soundboard-sounds`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_soundboard_sound(guild_id: str, sound_id: str) -> Any`

Get guild soundboard sound.

`GET /guilds/{guild_id}/soundboard-sounds/{sound_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_soundboard_sound(guild_id: str, sound_id: str) -> Any`

Delete guild soundboard sound.

`DELETE /guilds/{guild_id}/soundboard-sounds/{sound_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_soundboard_sound(guild_id: str, sound_id: str, body: dict[str, typing.Any]) -> Any`

Update guild soundboard sound.

`PATCH /guilds/{guild_id}/soundboard-sounds/{sound_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_stickers(guild_id: str) -> Any`

List guild stickers.

`GET /guilds/{guild_id}/stickers`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_sticker(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild sticker.

`POST /guilds/{guild_id}/stickers`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_sticker(guild_id: str, sticker_id: str) -> Any`

Get guild sticker.

`GET /guilds/{guild_id}/stickers/{sticker_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_guild_sticker(guild_id: str, sticker_id: str) -> Any`

Delete guild sticker.

`DELETE /guilds/{guild_id}/stickers/{sticker_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_sticker(guild_id: str, sticker_id: str, body: dict[str, typing.Any]) -> Any`

Update guild sticker.

`PATCH /guilds/{guild_id}/stickers/{sticker_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_guild_templates(guild_id: str) -> Any`

List guild templates.

`GET /guilds/{guild_id}/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `create_guild_template(guild_id: str, body: dict[str, typing.Any]) -> Any`

Create guild template.

`POST /guilds/{guild_id}/templates`

- Flags: neither
- A step that uses it is safe: no

### `sync_guild_template(guild_id: str, code: str) -> Any`

Sync guild template.

`PUT /guilds/{guild_id}/templates/{code}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_guild_template(guild_id: str, code: str) -> Any`

Delete guild template.

`DELETE /guilds/{guild_id}/templates/{code}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_guild_template(guild_id: str, code: str, body: dict[str, typing.Any]) -> Any`

Update guild template.

`PATCH /guilds/{guild_id}/templates/{code}`

- Flags: neither
- A step that uses it is safe: no

### `get_active_guild_threads(guild_id: str) -> Any`

Get active guild threads.

`GET /guilds/{guild_id}/threads/active`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_vanity_url(guild_id: str) -> Any`

Get guild vanity url.

`GET /guilds/{guild_id}/vanity-url`

- Flags: read-only
- A step that uses it is safe: yes

### `get_self_voice_state(guild_id: str) -> Any`

Get self voice state.

`GET /guilds/{guild_id}/voice-states/@me`

- Flags: read-only
- A step that uses it is safe: yes

### `update_self_voice_state(guild_id: str, body: dict[str, typing.Any]) -> Any`

Update self voice state.

`PATCH /guilds/{guild_id}/voice-states/@me`

- Flags: neither
- A step that uses it is safe: no

### `get_voice_state(guild_id: str, user_id: str) -> Any`

Get voice state.

`GET /guilds/{guild_id}/voice-states/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_voice_state(guild_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Update voice state.

`PATCH /guilds/{guild_id}/voice-states/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_webhooks(guild_id: str) -> Any`

Get guild webhooks.

`GET /guilds/{guild_id}/webhooks`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_welcome_screen(guild_id: str) -> Any`

Get guild welcome screen.

`GET /guilds/{guild_id}/welcome-screen`

- Flags: read-only
- A step that uses it is safe: yes

### `update_guild_welcome_screen(guild_id: str, body: dict[str, typing.Any]) -> Any`

Update guild welcome screen.

`PATCH /guilds/{guild_id}/welcome-screen`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_widget_settings(guild_id: str) -> Any`

Get guild widget settings.

`GET /guilds/{guild_id}/widget`

- Flags: read-only
- A step that uses it is safe: yes

### `update_guild_widget_settings(guild_id: str, body: dict[str, typing.Any]) -> Any`

Update guild widget settings.

`PATCH /guilds/{guild_id}/widget`

- Flags: neither
- A step that uses it is safe: no

### `get_guild_widget(guild_id: str) -> Any`

Get guild widget.

`GET /guilds/{guild_id}/widget.json`

- Flags: read-only
- A step that uses it is safe: yes

### `get_guild_widget_png(guild_id: str, style: str | None = None) -> Any`

Get guild widget png.

`GET /guilds/{guild_id}/widget.png`

- Flags: read-only
- A step that uses it is safe: yes

### `create_interaction_response(interaction_id: str, interaction_token: str, body: dict[str, typing.Any], with_response: bool | None = None) -> Any`

Create interaction response.

`POST /interactions/{interaction_id}/{interaction_token}/callback`

- Flags: neither
- A step that uses it is safe: no

### `invite_resolve(code: str, with_counts: bool | None = None, guild_scheduled_event_id: str | None = None, target_channel_id: str | None = None, target_message_id: str | None = None) -> Any`

Invite resolve.

`GET /invites/{code}`

- Flags: read-only
- A step that uses it is safe: yes

### `invite_revoke(code: str) -> Any`

Invite revoke.

`DELETE /invites/{code}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_invite_target_users(code: str) -> Any`

Get the target users for an invite.

`GET /invites/{code}/target-users`

- Flags: read-only
- A step that uses it is safe: yes

### `update_invite_target_users(code: str, body: dict[str, typing.Any]) -> Any`

Update the target users for an existing invite.

`PUT /invites/{code}/target-users`

- Flags: idempotent
- A step that uses it is safe: yes

### `bulk_add_invite_target_users(code: str, body: dict[str, typing.Any]) -> Any`

Add multiple target users to an existing invite.

`POST /invites/{code}/target-users/bulk-add`

- Flags: neither
- A step that uses it is safe: no

### `bulk_remove_invite_target_users(code: str, body: dict[str, typing.Any]) -> Any`

Remove multiple target users from an existing invite.

`POST /invites/{code}/target-users/bulk-delete`

- Flags: neither
- A step that uses it is safe: no

### `get_invite_target_users_job_status(code: str) -> Any`

Get the target users job status for an invite.

`GET /invites/{code}/target-users/job-status`

- Flags: read-only
- A step that uses it is safe: yes

### `add_invite_target_user(code: str, user_id: str) -> Any`

Add a target user to an existing invite.

`PUT /invites/{code}/target-users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_invite_target_user(code: str, user_id: str) -> Any`

Remove a target user from an existing invite.

`DELETE /invites/{code}/target-users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_or_join_lobby(body: dict[str, typing.Any]) -> Any`

Create or join lobby.

`PUT /lobbies`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `create_lobby(body: dict[str, typing.Any]) -> Any`

Create lobby.

`POST /lobbies`

- Flags: neither
- A step that uses it is safe: no

### `get_lobby(lobby_id: str) -> Any`

Get lobby.

`GET /lobbies/{lobby_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_lobby(lobby_id: str) -> Any`

Deletes the specified lobby if it exists.

`DELETE /lobbies/{lobby_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `edit_lobby(lobby_id: str, body: dict[str, typing.Any]) -> Any`

Edit lobby.

`PATCH /lobbies/{lobby_id}`

- Flags: neither
- A step that uses it is safe: no

### `edit_lobby_channel_link(lobby_id: str, body: dict[str, typing.Any]) -> Any`

Edit lobby channel link.

`PATCH /lobbies/{lobby_id}/channel-linking`

- Flags: neither
- A step that uses it is safe: no

### `leave_lobby(lobby_id: str) -> Any`

Leave lobby.

`DELETE /lobbies/{lobby_id}/members/@me`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_linked_lobby_guild_invite_for_self(lobby_id: str) -> Any`

Create linked lobby guild invite for self.

`POST /lobbies/{lobby_id}/members/@me/invites`

- Flags: neither
- A step that uses it is safe: no

### `bulk_update_lobby_members(lobby_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk update lobby members.

`POST /lobbies/{lobby_id}/members/bulk`

- Flags: neither
- A step that uses it is safe: no

### `add_lobby_member(lobby_id: str, user_id: str, body: dict[str, typing.Any]) -> Any`

Add lobby member.

`PUT /lobbies/{lobby_id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_lobby_member(lobby_id: str, user_id: str) -> Any`

Delete lobby member.

`DELETE /lobbies/{lobby_id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_linked_lobby_guild_invite_for_user(lobby_id: str, user_id: str) -> Any`

Create linked lobby guild invite for user.

`POST /lobbies/{lobby_id}/members/{user_id}/invites`

- Flags: neither
- A step that uses it is safe: no

### `get_lobby_messages(lobby_id: str, limit: int | None = None) -> Any`

Get lobby messages.

`GET /lobbies/{lobby_id}/messages`

- Flags: read-only
- A step that uses it is safe: yes

### `create_lobby_message(lobby_id: str, body: dict[str, typing.Any]) -> Any`

Create lobby message.

`POST /lobbies/{lobby_id}/messages`

- Flags: neither
- A step that uses it is safe: no

### `update_lobby_message_external_moderation_metadata(lobby_id: str, message_id: str, body: dict[str, typing.Any]) -> Any`

Update the external moderation metadata for a lobby message.

`PUT /lobbies/{lobby_id}/messages/{message_id}/moderation-metadata`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_my_oauth2_authorization() -> Any`

Get my oauth2 authorization.

`GET /oauth2/@me`

- Flags: read-only
- A step that uses it is safe: yes

### `get_my_oauth2_application() -> Any`

Get my oauth2 application.

`GET /oauth2/applications/@me`

- Flags: read-only
- A step that uses it is safe: yes

### `get_public_keys() -> Any`

Get public keys.

`GET /oauth2/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `get_openid_connect_userinfo() -> Any`

Get openid connect userinfo.

`GET /oauth2/userinfo`

- Flags: read-only
- A step that uses it is safe: yes

### `update_user_message_external_moderation_metadata(user_id_1: str, user_id_2: str, message_id: str, body: dict[str, typing.Any]) -> Any`

Update the external moderation metadata for a user message (DM).

`PUT /partner-sdk/dms/{user_id_1}/{user_id_2}/messages/{message_id}/moderation-metadata`

- Flags: idempotent
- A step that uses it is safe: yes

### `partner_sdk_unmerge_provisional_account(body: dict[str, typing.Any]) -> Any`

Partner sdk unmerge provisional account.

`POST /partner-sdk/provisional-accounts/unmerge`

- Flags: neither
- A step that uses it is safe: no

### `bot_partner_sdk_unmerge_provisional_account(body: dict[str, typing.Any]) -> Any`

Bot partner sdk unmerge provisional account.

`POST /partner-sdk/provisional-accounts/unmerge/bot`

- Flags: neither
- A step that uses it is safe: no

### `partner_sdk_token(body: dict[str, typing.Any]) -> Any`

Partner sdk token.

`POST /partner-sdk/token`

- Flags: neither
- A step that uses it is safe: no

### `bot_partner_sdk_token(body: dict[str, typing.Any]) -> Any`

Bot partner sdk token.

`POST /partner-sdk/token/bot`

- Flags: neither
- A step that uses it is safe: no

### `get_sku_subscriptions(sku_id: str, before: str | None = None, after: str | None = None, limit: int | None = None, user_id: str | None = None) -> Any`

Returns all subscriptions containing the SKU, filtered by user.

`GET /skus/{sku_id}/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sku_subscription(sku_id: str, subscription_id: str, user_id: str | None = None) -> Any`

Get a subscription by its ID.

`GET /skus/{sku_id}/subscriptions/{subscription_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_soundboard_default_sounds() -> Any`

Get soundboard default sounds.

`GET /soundboard-default-sounds`

- Flags: read-only
- A step that uses it is safe: yes

### `create_stage_instance(body: dict[str, typing.Any]) -> Any`

Create stage instance.

`POST /stage-instances`

- Flags: neither
- A step that uses it is safe: no

### `get_stage_instance(channel_id: str) -> Any`

Get stage instance.

`GET /stage-instances/{channel_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_stage_instance(channel_id: str) -> Any`

Delete stage instance.

`DELETE /stage-instances/{channel_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_stage_instance(channel_id: str, body: dict[str, typing.Any]) -> Any`

Update stage instance.

`PATCH /stage-instances/{channel_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_sticker_packs() -> Any`

List sticker packs.

`GET /sticker-packs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sticker_pack(pack_id: str) -> Any`

Get sticker pack.

`GET /sticker-packs/{pack_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sticker(sticker_id: str) -> Any`

Get sticker.

`GET /stickers/{sticker_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_my_user() -> Any`

Get my user.

`GET /users/@me`

- Flags: read-only
- A step that uses it is safe: yes

### `update_my_user(body: dict[str, typing.Any]) -> Any`

Update my user.

`PATCH /users/@me`

- Flags: neither
- A step that uses it is safe: no

### `get_current_user_application_entitlements(application_id: str, sku_ids: str | list[str] | None = None, exclude_consumed: bool | None = None) -> Any`

Get current user application entitlements.

`GET /users/@me/applications/{application_id}/entitlements`

- Flags: read-only
- A step that uses it is safe: yes

### `get_application_user_role_connection(application_id: str) -> Any`

Get application user role connection.

`GET /users/@me/applications/{application_id}/role-connection`

- Flags: read-only
- A step that uses it is safe: yes

### `update_application_user_role_connection(application_id: str, body: dict[str, typing.Any]) -> Any`

Update application user role connection.

`PUT /users/@me/applications/{application_id}/role-connection`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_application_user_role_connection(application_id: str) -> Any`

Delete application user role connection.

`DELETE /users/@me/applications/{application_id}/role-connection`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_dm(body: dict[str, typing.Any]) -> Any`

Create dm.

`POST /users/@me/channels`

- Flags: neither
- A step that uses it is safe: no

### `list_my_connections() -> Any`

List my connections.

`GET /users/@me/connections`

- Flags: read-only
- A step that uses it is safe: yes

### `list_my_guilds(before: str | None = None, after: str | None = None, limit: int | None = None, shard: int | None = None, with_counts: bool | None = None) -> Any`

List my guilds.

`GET /users/@me/guilds`

- Flags: read-only
- A step that uses it is safe: yes

### `leave_guild(guild_id: str) -> Any`

Leave guild.

`DELETE /users/@me/guilds/{guild_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_my_guild_member(guild_id: str) -> Any`

Get my guild member.

`GET /users/@me/guilds/{guild_id}/member`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user(user_id: str) -> Any`

Get user.

`GET /users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_voice_regions() -> Any`

List voice regions.

`GET /voice/regions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_webhook(webhook_id: str) -> Any`

Get webhook.

`GET /webhooks/{webhook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_webhook(webhook_id: str) -> Any`

Delete webhook.

`DELETE /webhooks/{webhook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_webhook(webhook_id: str, body: dict[str, typing.Any]) -> Any`

Update webhook.

`PATCH /webhooks/{webhook_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_webhook_by_token(webhook_id: str, webhook_token: str) -> Any`

Get webhook by token.

`GET /webhooks/{webhook_id}/{webhook_token}`

- Flags: read-only
- A step that uses it is safe: yes

### `execute_webhook(webhook_id: str, webhook_token: str, body: dict[str, typing.Any], wait: bool | None = None, thread_id: str | None = None, with_components: bool | None = None) -> Any`

Execute webhook.

`POST /webhooks/{webhook_id}/{webhook_token}`

- Flags: neither
- A step that uses it is safe: no

### `delete_webhook_by_token(webhook_id: str, webhook_token: str) -> Any`

Delete webhook by token.

`DELETE /webhooks/{webhook_id}/{webhook_token}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_webhook_by_token(webhook_id: str, webhook_token: str, body: dict[str, typing.Any]) -> Any`

Update webhook by token.

`PATCH /webhooks/{webhook_id}/{webhook_token}`

- Flags: neither
- A step that uses it is safe: no

### `execute_github_compatible_webhook(webhook_id: str, webhook_token: str, body: dict[str, typing.Any], wait: bool | None = None, thread_id: str | None = None) -> Any`

Execute github compatible webhook.

`POST /webhooks/{webhook_id}/{webhook_token}/github`

- Flags: neither
- A step that uses it is safe: no

### `get_original_webhook_message(webhook_id: str, webhook_token: str, thread_id: str | None = None) -> Any`

Get original webhook message.

`GET /webhooks/{webhook_id}/{webhook_token}/messages/@original`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_original_webhook_message(webhook_id: str, webhook_token: str, thread_id: str | None = None) -> Any`

Delete original webhook message.

`DELETE /webhooks/{webhook_id}/{webhook_token}/messages/@original`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_original_webhook_message(webhook_id: str, webhook_token: str, body: dict[str, typing.Any], thread_id: str | None = None, with_components: bool | None = None) -> Any`

Update original webhook message.

`PATCH /webhooks/{webhook_id}/{webhook_token}/messages/@original`

- Flags: neither
- A step that uses it is safe: no

### `get_webhook_message(webhook_id: str, webhook_token: str, message_id: str, thread_id: str | None = None) -> Any`

Get webhook message.

`GET /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_webhook_message(webhook_id: str, webhook_token: str, message_id: str, thread_id: str | None = None) -> Any`

Delete webhook message.

`DELETE /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_webhook_message(webhook_id: str, webhook_token: str, message_id: str, body: dict[str, typing.Any], thread_id: str | None = None, with_components: bool | None = None) -> Any`

Update webhook message.

`PATCH /webhooks/{webhook_id}/{webhook_token}/messages/{message_id}`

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

### `DiscordApi`

Calls Discord as a bot.

```toml
[drivers.discord]
use = "skein_drivers_discord.driver:DiscordApi"
```

Install: `uv add "skein-drivers-discord @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/discord"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://discord.com/api/v10" | no | The address of the API. | `base_url` | `SKEIN_DRIVERS__DISCORD__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__DISCORD__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__DISCORD__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__DISCORD__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__DISCORD__CLIENT_KEY` |
| `auth` | str | "bot" | no | bot, bearer or none. | `auth` | `SKEIN_DRIVERS__DISCORD__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__DISCORD__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__DISCORD__MAX_ANSWER_MB` |
| `user_agent` | str | "DiscordBot (https://github.com/iRavenIO/skein-drivers, 0.1.0)" | no | The name Discord sees in User-Agent; it asks for this form. | `user_agent` | `SKEIN_DRIVERS__DISCORD__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__DISCORD__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__DISCORD__MAX_PAGES` |

### `ScriptedDiscord`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.discord]
use = "skein_drivers_discord.driver:ScriptedDiscord"
```

Install: `uv add "skein-drivers-discord @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/discord"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Discord.
# Real ones are in <capability>.json.
answers:
  get_my_application: {}
  update_my_application: {}
  get_application: {}
  update_application: {}
  applications_get_activity_instance: {}
  upload_application_attachment: {}
  list_application_commands: []
  bulk_set_application_commands: []
  create_application_command: {}
  get_application_command: {}
  delete_application_command: null
  update_application_command: {}
  list_application_emojis: {}
  create_application_emoji: {}
  get_application_emoji: {}
  delete_application_emoji: null
  update_application_emoji: {}
  get_entitlements: []
  create_entitlement: {}
  get_entitlement: {}
  delete_entitlement: null
  consume_entitlement: null
  list_guild_application_commands: []
  bulk_set_guild_application_commands: []
  create_guild_application_command: {}
  list_guild_application_command_permissions: []
  get_guild_application_command: {}
  delete_guild_application_command: null
  update_guild_application_command: {}
  get_guild_application_command_permissions: {}
  set_guild_application_command_permissions: {}
  get_application_role_connections_metadata: []
  update_application_role_connections_metadata: []
  get_channel: {}
  delete_channel: {}
  update_channel: {}
  follow_channel: {}
  list_channel_invites: []
  create_channel_invite: {}
  list_messages: []
  create_message: {}
  bulk_delete_messages: null
  list_pins: {}
  create_pin: null
  delete_pin: null
  get_message: {}
  delete_message: null
  update_message: {}
  crosspost_message: {}
  delete_all_message_reactions: null
  list_message_reactions_by_emoji: []
  delete_all_message_reactions_by_emoji: null
  add_my_message_reaction: null
  delete_my_message_reaction: null
  delete_user_message_reaction: null
  create_thread_from_message: {}
  get_channel_member_permissions: {}
  get_channel_role_permissions: {}
  set_channel_permission_overwrite: null
  delete_channel_permission_overwrite: null
  deprecated_list_pins: []
  deprecated_create_pin: null
  deprecated_delete_pin: null
  get_answer_voters: {}
  poll_expire: {}
  add_group_dm_user: {}
  delete_group_dm_user: null
  send_soundboard_sound: null
  list_thread_members: []
  join_thread: null
  leave_thread: null
  get_thread_member: {}
  add_thread_member: null
  delete_thread_member: null
  create_thread: {}
  list_private_archived_threads: {}
  list_public_archived_threads: {}
  thread_search: {}
  trigger_typing_indicator: {}
  list_my_private_archived_threads: {}
  update_voice_channel_status: null
  list_channel_webhooks: []
  create_webhook: {}
  get_gateway: {}
  get_bot_gateway: {}
  get_guild_template: {}
  get_guild: {}
  update_guild: {}
  list_guild_audit_log_entries: {}
  list_auto_moderation_rules: []
  create_auto_moderation_rule: {}
  get_auto_moderation_rule: {}
  delete_auto_moderation_rule: null
  update_auto_moderation_rule: {}
  list_guild_bans: []
  get_guild_ban: {}
  ban_user_from_guild: null
  unban_user_from_guild: null
  bulk_ban_users_from_guild: {}
  list_guild_channels: []
  create_guild_channel: {}
  bulk_update_guild_channels: null
  list_guild_emojis: []
  create_guild_emoji: {}
  get_guild_emoji: {}
  delete_guild_emoji: null
  update_guild_emoji: {}
  update_guild_incident_actions: {}
  list_guild_integrations: []
  delete_guild_integration: null
  list_guild_invites: []
  list_guild_members: []
  update_my_guild_member: {}
  search_guild_members: []
  get_guild_member: {}
  add_guild_member: {}
  delete_guild_member: null
  update_guild_member: {}
  add_guild_member_role: null
  delete_guild_member_role: null
  guild_search: {}
  get_guild_new_member_welcome: {}
  get_guilds_onboarding: {}
  put_guilds_onboarding: {}
  get_guild_member_permissions: {}
  get_guild_role_permissions: {}
  get_guild_preview: {}
  preview_prune_guild: {}
  prune_guild: {}
  list_guild_voice_regions: []
  get_guild_join_requests: {}
  action_guild_join_request: {}
  list_guild_roles: []
  create_guild_role: {}
  bulk_update_guild_roles: []
  guild_role_member_counts: {}
  get_guild_role: {}
  delete_guild_role: null
  update_guild_role: {}
  list_guild_scheduled_events: []
  create_guild_scheduled_event: {}
  get_guild_scheduled_event: {}
  delete_guild_scheduled_event: null
  update_guild_scheduled_event: {}
  create_guild_scheduled_event_exception: {}
  delete_guild_scheduled_event_exception: null
  update_guild_scheduled_event_exception: {}
  list_guild_scheduled_event_users: []
  count_guild_scheduled_event_users: {}
  list_guild_scheduled_event_exception_users: []
  list_guild_soundboard_sounds: {}
  create_guild_soundboard_sound: {}
  get_guild_soundboard_sound: {}
  delete_guild_soundboard_sound: null
  update_guild_soundboard_sound: {}
  list_guild_stickers: []
  create_guild_sticker: {}
  get_guild_sticker: {}
  delete_guild_sticker: null
  update_guild_sticker: {}
  list_guild_templates: []
  create_guild_template: {}
  sync_guild_template: {}
  delete_guild_template: {}
  update_guild_template: {}
  get_active_guild_threads: {}
  get_guild_vanity_url: {}
  get_self_voice_state: {}
  update_self_voice_state: null
  get_voice_state: {}
  update_voice_state: null
  get_guild_webhooks: []
  get_guild_welcome_screen: {}
  update_guild_welcome_screen: {}
  get_guild_widget_settings: {}
  update_guild_widget_settings: {}
  get_guild_widget: {}
  get_guild_widget_png: null
  create_interaction_response: {}
  invite_resolve: {}
  invite_revoke: {}
  get_invite_target_users: null
  update_invite_target_users: null
  bulk_add_invite_target_users: null
  bulk_remove_invite_target_users: null
  get_invite_target_users_job_status: {}
  add_invite_target_user: null
  remove_invite_target_user: null
  create_or_join_lobby: {}
  create_lobby: {}
  get_lobby: {}
  delete_lobby: null
  edit_lobby: {}
  edit_lobby_channel_link: {}
  leave_lobby: null
  create_linked_lobby_guild_invite_for_self: {}
  bulk_update_lobby_members: []
  add_lobby_member: {}
  delete_lobby_member: null
  create_linked_lobby_guild_invite_for_user: {}
  get_lobby_messages: []
  create_lobby_message: {}
  update_lobby_message_external_moderation_metadata: null
  get_my_oauth2_authorization: {}
  get_my_oauth2_application: {}
  get_public_keys: {}
  get_openid_connect_userinfo: {}
  update_user_message_external_moderation_metadata: null
  partner_sdk_unmerge_provisional_account: null
  bot_partner_sdk_unmerge_provisional_account: null
  partner_sdk_token: {}
  bot_partner_sdk_token: {}
  get_sku_subscriptions: []
  get_sku_subscription: {}
  get_soundboard_default_sounds: []
  create_stage_instance: {}
  get_stage_instance: {}
  delete_stage_instance: null
  update_stage_instance: {}
  list_sticker_packs: {}
  get_sticker_pack: {}
  get_sticker: {}
  get_my_user: {}
  update_my_user: {}
  get_current_user_application_entitlements: []
  get_application_user_role_connection: {}
  update_application_user_role_connection: {}
  delete_application_user_role_connection: null
  create_dm: {}
  list_my_connections: []
  list_my_guilds: []
  leave_guild: null
  get_my_guild_member: {}
  get_user: {}
  list_voice_regions: []
  get_webhook: {}
  delete_webhook: null
  update_webhook: {}
  get_webhook_by_token: {}
  execute_webhook: {}
  delete_webhook_by_token: null
  update_webhook_by_token: {}
  execute_github_compatible_webhook: null
  get_original_webhook_message: {}
  delete_original_webhook_message: null
  update_original_webhook_message: {}
  get_webhook_message: {}
  delete_webhook_message: null
  update_webhook_message: {}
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
