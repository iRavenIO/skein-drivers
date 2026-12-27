# Driver `gitlab`: Mobile push subscriptions

[All groups](driver-gitlab.md)

## Capabilities

### `post_user_push_subscriptions(body: dict[str, typing.Any]) -> Any`

Register a mobile device for push notifications.

`POST /api/v4/user/push_subscriptions`

- Flags: neither
- A step that uses it is safe: no

### `delete_user_push_subscriptions(device_token: str) -> Any`

Unregister a mobile device from push notifications.

`DELETE /api/v4/user/push_subscriptions`

- Flags: idempotent
- A step that uses it is safe: yes
