"""The kind of an error that Slack reports in an answer with status 200 (docs/slack.md · Errors)."""

from __future__ import annotations

from typing import Any

AUTH = {
    "access_denied",
    "accesslimited",
    "account_inactive",
    "app_access_restricted",
    "ekm_access_denied",
    "enterprise_is_restricted",
    "invalid_auth",
    "missing_scope",
    "no_permission",
    "not_allowed_token_type",
    "not_authed",
    "not_in_channel",
    "org_login_required",
    "posting_to_channel_denied",
    "team_access_not_granted",
    "token_expired",
    "token_revoked",
    "two_factor_setup_required",
}
KINDS = {
    "ratelimited": "rate_limit",
    "rate_limited": "rate_limit",
    "request_timeout": "timeout",
    "external_channel_migrating": "unavailable",
    "fatal_error": "unavailable",
    "internal_error": "unavailable",
    "service_unavailable": "unavailable",
    "team_added_to_org": "unavailable",
}


def kind_of(code: str) -> str:
    """A code that is not known is a request that Slack refused."""
    if code in AUTH or code.startswith("restricted_action"):
        return "auth"
    return KINDS.get(code, "not_found" if code.endswith("_not_found") else "invalid_request")


def details(answer: dict[str, Any]) -> str:
    """What the answer says beside the code: a scope that is missing, a wrong argument."""
    found = [f"{name}: {answer[name]}" for name in ("needed", "arg") if answer.get(name)]
    metadata = answer.get("response_metadata")
    messages = metadata.get("messages") if isinstance(metadata, dict) else None
    found += map(str, messages if isinstance(messages, list) else [])
    return f" ({'; '.join(found)})" if found else ""
