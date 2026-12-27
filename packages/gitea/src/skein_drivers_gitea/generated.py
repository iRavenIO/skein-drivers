"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Gitea(Driver):
    """Gitea API, version 0.0.0+GITEA-API-APP-VERSION.

    537 operations, by tag, and a raw call for each method:

    - admin: list_admin_workflow_jobs, get_admin_runners,
      admin_create_runner_registration_token, get_admin_runner, delete_admin_runner,
      update_admin_runner, list_admin_workflow_runs, admin_cron_list, admin_cron_run,
      admin_get_all_emails, admin_search_emails, admin_list_hooks, admin_create_hook,
      admin_get_hook, admin_delete_hook, admin_edit_hook, admin_get_all_orgs,
      admin_list_packages, admin_unadopted_list, admin_adopt_repository,
      admin_delete_unadopted_repository, admin_search_users, admin_create_user,
      admin_delete_user, admin_edit_user, admin_list_user_badges, admin_add_user_badges,
      admin_delete_user_badges, admin_create_public_key, admin_delete_user_public_key,
      admin_create_org, admin_rename_user, admin_create_repo
    - miscellaneous: list_gitignores_templates, get_gitignore_template_info,
      list_label_templates, get_label_template_info, list_license_templates,
      get_license_template_info, render_markdown, render_markdown_raw, render_markup,
      get_signing_key, get_signing_key_ssh, get_current_token, delete_current_token,
      get_version
    - notification: notify_get_list, notify_read_list, notify_new_available,
      notify_get_thread, notify_read_thread, notify_get_repo_list, notify_read_repo_list
    - organization: create_org_repo_deprecated, org_get_all, org_create, org_get,
      org_delete, org_edit, get_org_workflow_jobs, get_org_runners,
      org_create_runner_registration_token, get_org_runner, delete_org_runner,
      update_org_runner, get_org_workflow_runs, org_list_actions_secrets, update_org_secret,
      delete_org_secret, get_org_variables_list, get_org_variable, update_org_variable,
      create_org_variable, delete_org_variable, org_list_activity_feeds, org_update_avatar,
      org_delete_avatar, organization_list_blocks, organization_check_user_block,
      organization_block_user, organization_unblock_user, org_list_hooks, org_create_hook,
      org_get_hook, org_delete_hook, org_edit_hook, org_list_labels, org_create_label,
      org_get_label, org_delete_label, org_edit_label, org_list_members, org_is_member,
      org_delete_member, org_list_projects, org_create_project, org_get_project,
      org_delete_project, org_edit_project, org_list_project_columns,
      org_create_project_column, org_move_project_columns, org_get_project_column,
      org_delete_project_column, org_edit_project_column, org_set_default_project_column,
      org_list_project_column_issues, org_add_issue_to_project_column,
      org_remove_issue_from_project_column, org_move_project_issue, org_list_public_members,
      org_is_public_member, org_publicize_member, org_conceal_member, rename_org,
      org_list_repos, create_org_repo, org_delete_repos, org_list_teams, org_create_team,
      team_search, org_get_team, org_delete_team, org_edit_team,
      org_list_team_activity_feeds, org_list_team_members, org_list_team_member,
      org_add_team_member, org_remove_team_member, org_list_team_repos, org_list_team_repo,
      org_add_team_repository, org_remove_team_repository, org_list_current_user_orgs,
      org_list_user_orgs, org_get_user_permissions
    - package: list_packages, list_package_versions, delete_package,
      get_latest_package_version, link_package, unlink_package, get_package,
      delete_package_version, list_package_files
    - issue: issue_search_issues, issue_list_issues, issue_create_issue,
      issue_get_repo_comments, issue_get_comment, issue_delete_comment, issue_edit_comment,
      issue_list_issue_comment_attachments, issue_create_issue_comment_attachment,
      issue_get_issue_comment_attachment, issue_delete_issue_comment_attachment,
      issue_edit_issue_comment_attachment, issue_get_comment_reactions,
      issue_post_comment_reaction, issue_delete_comment_reaction, issue_get_issue,
      issue_delete, issue_edit_issue, issue_list_issue_attachments,
      issue_create_issue_attachment, issue_get_issue_attachment,
      issue_delete_issue_attachment, issue_edit_issue_attachment, issue_add_assignees,
      issue_remove_assignees, issue_check_assignee, issue_list_blocks,
      issue_create_issue_blocking, issue_remove_issue_blocking, issue_get_comments,
      issue_create_comment, issue_delete_comment_deprecated, issue_edit_comment_deprecated,
      issue_edit_issue_deadline, issue_list_issue_dependencies,
      issue_create_issue_dependencies, issue_remove_issue_dependencies, issue_get_labels,
      issue_replace_labels, issue_add_label, issue_clear_labels, issue_remove_label,
      issue_lock_issue, issue_unlock_issue, pin_issue, unpin_issue, move_issue_pin,
      issue_get_issue_reactions, issue_post_issue_reaction, issue_delete_issue_reaction,
      issue_delete_stop_watch, issue_start_stop_watch, issue_stop_stop_watch,
      issue_subscriptions, issue_check_subscription, issue_add_subscription,
      issue_delete_subscription, issue_get_comments_and_timeline, issue_tracked_times,
      issue_add_time, issue_reset_time, issue_delete_time, issue_list_labels,
      issue_create_label, issue_get_label, issue_delete_label, issue_edit_label,
      issue_get_milestones_list, issue_create_milestone, issue_get_milestone,
      issue_delete_milestone, issue_edit_milestone
    - repository: repo_migrate, repo_search, repo_get, repo_delete, repo_edit,
      get_artifacts, get_artifact, delete_artifact, download_artifact, list_workflow_jobs,
      get_workflow_job, download_actions_run_job_logs, get_repo_runners,
      repo_create_runner_registration_token, get_repo_runner, delete_repo_runner,
      update_repo_runner, get_workflow_runs, get_workflow_run, delete_action_run,
      approve_workflow_run, get_artifacts_of_run, get_workflow_run_attempt,
      list_workflow_run_attempt_jobs, cancel_workflow_run, force_cancel_workflow_run,
      list_workflow_run_jobs, rerun_workflow_job, get_workflow_run_logs, rerun_workflow_run,
      rerun_failed_workflow_run, repo_list_actions_secrets, update_repo_secret,
      delete_repo_secret, list_action_tasks, get_repo_variables_list, get_repo_variable,
      update_repo_variable, create_repo_variable, delete_repo_variable,
      actions_list_repository_workflows, actions_get_workflow, actions_disable_workflow,
      actions_dispatch_workflow, actions_enable_workflow, actions_list_workflow_runs,
      repo_list_activity_feeds, repo_get_archive, repo_get_assignees, repo_check_assignee,
      repo_update_avatar, repo_delete_avatar, repo_list_branch_protection,
      repo_create_branch_protection, repo_update_branch_protection_priories,
      repo_get_branch_protection, repo_delete_branch_protection,
      repo_edit_branch_protection, repo_list_branches, repo_create_branch, repo_get_branch,
      repo_update_branch, repo_delete_branch, repo_rename_branch, repo_list_collaborators,
      repo_check_collaborator, repo_add_collaborator, repo_delete_collaborator,
      repo_get_repo_permissions, repo_get_all_commits, repo_get_combined_status_by_ref,
      repo_list_statuses_by_ref, repo_get_commit_pull_request, repo_compare_diff,
      repo_get_contents_list, repo_change_files, repo_get_contents_ext, repo_get_contents,
      repo_update_file, repo_create_file, repo_delete_file, repo_apply_diff_patch,
      repo_get_editor_config, repo_get_file_contents, repo_get_file_contents_post,
      list_forks, create_fork, get_blob, repo_get_single_commit,
      repo_download_commit_diff_or_patch, repo_get_note, repo_list_all_git_refs,
      repo_list_git_refs, get_annotated_tag, get_tree, repo_list_hooks, repo_create_hook,
      repo_list_git_hooks, repo_get_git_hook, repo_delete_git_hook, repo_edit_git_hook,
      repo_get_hook, repo_delete_hook, repo_edit_hook, repo_test_hook,
      repo_get_issue_config, repo_validate_issue_config, repo_get_issue_templates,
      repo_list_pinned_issues, repo_list_keys, repo_create_key, repo_create_deploy_token,
      repo_get_key, repo_delete_key, repo_get_languages, repo_get_licenses,
      repo_get_raw_file_or_lfs, repo_merge_upstream, repo_mirror_sync, repo_new_pin_allowed,
      repo_list_projects, repo_create_project, repo_get_project, repo_delete_project,
      repo_edit_project, repo_list_project_columns, repo_create_project_column,
      repo_move_project_columns, repo_get_project_column, repo_delete_project_column,
      repo_edit_project_column, repo_set_default_project_column,
      repo_list_project_column_issues, repo_add_issue_to_project_column,
      repo_remove_issue_from_project_column, repo_move_project_issue,
      repo_list_pull_requests, repo_create_pull_request, repo_resolve_pull_review_comment,
      repo_unresolve_pull_review_comment, repo_list_pinned_pull_requests,
      repo_get_pull_request_by_base_head, repo_get_pull_request, repo_edit_pull_request,
      repo_download_pull_diff_or_patch, repo_create_pull_review_comment_reply,
      repo_get_pull_request_commits, repo_get_pull_request_files,
      repo_pull_request_is_merged, repo_merge_pull_request,
      repo_cancel_scheduled_auto_merge, repo_create_pull_review_requests,
      repo_delete_pull_review_requests, repo_list_pull_reviews, repo_create_pull_review,
      repo_get_pull_review, repo_submit_pull_review, repo_delete_pull_review,
      repo_get_pull_review_comments, repo_dismiss_pull_review, repo_un_dismiss_pull_review,
      repo_update_pull_request, repo_list_push_mirrors, repo_add_push_mirror,
      repo_push_mirror_sync, repo_get_push_mirror_by_remote_name, repo_delete_push_mirror,
      repo_get_raw_file, repo_list_releases, repo_create_release, repo_get_latest_release,
      repo_get_release_by_tag, repo_delete_release_by_tag, repo_get_release,
      repo_delete_release, repo_edit_release, repo_list_release_attachments,
      repo_create_release_attachment, repo_get_release_attachment,
      repo_delete_release_attachment, repo_edit_release_attachment, repo_get_reviewers,
      repo_signing_key, repo_signing_key_ssh, repo_list_stargazers, repo_list_statuses,
      repo_create_status, repo_list_subscribers, user_current_check_subscription,
      user_current_put_subscription, user_current_delete_subscription,
      repo_list_tag_protection, repo_create_tag_protection, repo_get_tag_protection,
      repo_delete_tag_protection, repo_edit_tag_protection, repo_list_tags, repo_create_tag,
      repo_get_tag, repo_delete_tag, repo_list_teams, repo_check_team, repo_add_team,
      repo_delete_team, repo_tracked_times, user_tracked_times, repo_list_topics,
      repo_update_topics, repo_add_topic, repo_delete_topic, repo_transfer,
      accept_repo_transfer, reject_repo_transfer, repo_create_wiki_page, repo_get_wiki_page,
      repo_delete_wiki_page, repo_edit_wiki_page, repo_get_wiki_pages,
      repo_get_wiki_page_revisions, generate_repo, repo_get_by_id, topic_search
    - settings: get_general_api_settings, get_general_attachment_settings,
      get_general_repository_settings, get_general_ui_settings
    - user: user_get_current, get_user_workflow_jobs, get_user_runners,
      user_create_runner_registration_token, get_user_runner, delete_user_runner,
      update_user_runner, get_user_workflow_runs, update_user_secret, delete_user_secret,
      get_user_variables_list, get_user_variable, update_user_variable,
      create_user_variable, delete_user_variable, user_get_oauth2_application,
      user_create_o_auth2_application, user_get_o_auth2_application,
      user_delete_o_auth2_application, user_update_o_auth2_application, user_update_avatar,
      user_delete_avatar, user_list_blocks, user_check_user_block, user_block_user,
      user_unblock_user, user_list_emails, user_add_email, user_delete_email,
      user_current_list_followers, user_current_list_following,
      user_current_check_following, user_current_put_follow, user_current_delete_follow,
      get_verification_token, user_verify_gpg_key, user_current_list_gpg_keys,
      user_current_post_gpg_key, user_current_get_gpg_key, user_current_delete_gpg_key,
      user_list_hooks, user_create_hook, user_get_hook, user_delete_hook, user_edit_hook,
      user_current_list_keys, user_current_post_key, user_current_get_key,
      user_current_delete_key, user_current_list_projects, user_current_create_project,
      user_current_get_project, user_current_delete_project, user_current_edit_project,
      user_current_list_project_columns, user_current_create_project_column,
      user_current_move_project_columns, user_current_get_project_column,
      user_current_delete_project_column, user_current_edit_project_column,
      user_current_set_default_project_column, user_current_list_project_column_issues,
      user_current_add_issue_to_project_column,
      user_current_remove_issue_from_project_column, user_current_move_project_issue,
      user_current_list_repos, create_current_user_repo, get_user_settings,
      update_user_settings, user_current_list_starred, user_current_check_starring,
      user_current_put_star, user_current_delete_star, user_get_stop_watches,
      user_current_list_subscriptions, user_list_teams, user_current_tracked_times,
      user_search, user_get, user_list_activity_feeds, user_list_followers,
      user_list_following, user_check_following, user_list_gpg_keys, user_get_heatmap_data,
      user_list_keys, user_list_projects, user_list_repos, user_list_starred,
      user_list_subscriptions, user_get_tokens, user_create_token, user_delete_access_token
    """

    server: ClassVar[str] = ""

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "list_admin_workflow_jobs": {
            "method": "GET",
            "path": "/admin/actions/jobs",
            "params": {
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
                "sort": "query sort",
                "order": "query order",
            },
        },
        "get_admin_runners": {
            "method": "GET",
            "path": "/admin/actions/runners",
            "params": {"disabled": "query disabled"},
        },
        "admin_create_runner_registration_token": {
            "method": "POST",
            "path": "/admin/actions/runners/registration-token",
        },
        "get_admin_runner": {
            "method": "GET",
            "path": "/admin/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
        },
        "delete_admin_runner": {
            "method": "DELETE",
            "path": "/admin/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
        },
        "update_admin_runner": {
            "method": "PATCH",
            "path": "/admin/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
            "body": "application/json",
        },
        "list_admin_workflow_runs": {
            "method": "GET",
            "path": "/admin/actions/runs",
            "params": {
                "event": "query event",
                "branch": "query branch",
                "status": "query status",
                "actor": "query actor",
                "head_sha": "query head_sha",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "admin_cron_list": {
            "method": "GET",
            "path": "/admin/cron",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "admin_cron_run": {
            "method": "POST",
            "path": "/admin/cron/{task}",
            "params": {"task": "path task"},
        },
        "admin_get_all_emails": {
            "method": "GET",
            "path": "/admin/emails",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "admin_search_emails": {
            "method": "GET",
            "path": "/admin/emails/search",
            "params": {"q": "query q", "page": "query page", "limit": "query limit"},
        },
        "admin_list_hooks": {
            "method": "GET",
            "path": "/admin/hooks",
            "params": {"page": "query page", "limit": "query limit", "type": "query type"},
        },
        "admin_create_hook": {"method": "POST", "path": "/admin/hooks", "body": "application/json"},
        "admin_get_hook": {
            "method": "GET",
            "path": "/admin/hooks/{id}",
            "params": {"id": "path id"},
        },
        "admin_delete_hook": {
            "method": "DELETE",
            "path": "/admin/hooks/{id}",
            "params": {"id": "path id"},
        },
        "admin_edit_hook": {
            "method": "PATCH",
            "path": "/admin/hooks/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "admin_get_all_orgs": {
            "method": "GET",
            "path": "/admin/orgs",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "admin_list_packages": {
            "method": "GET",
            "path": "/admin/packages",
            "params": {
                "page": "query page",
                "limit": "query limit",
                "type": "query type",
                "q": "query q",
            },
        },
        "admin_unadopted_list": {
            "method": "GET",
            "path": "/admin/unadopted",
            "params": {"page": "query page", "limit": "query limit", "query": "query query"},
        },
        "admin_adopt_repository": {
            "method": "POST",
            "path": "/admin/unadopted/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "admin_delete_unadopted_repository": {
            "method": "DELETE",
            "path": "/admin/unadopted/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "admin_search_users": {
            "method": "GET",
            "path": "/admin/users",
            "params": {
                "source_id": "query source_id",
                "login_name": "query login_name",
                "page": "query page",
                "limit": "query limit",
                "sort": "query sort",
                "order": "query order",
                "q": "query q",
                "visibility": "query visibility",
                "is_active": "query is_active",
                "is_admin": "query is_admin",
                "is_restricted": "query is_restricted",
                "is_2fa_enabled": "query is_2fa_enabled",
                "is_prohibit_login": "query is_prohibit_login",
            },
        },
        "admin_create_user": {"method": "POST", "path": "/admin/users", "body": "application/json"},
        "admin_delete_user": {
            "method": "DELETE",
            "path": "/admin/users/{username}",
            "params": {"username": "path username", "purge": "query purge"},
        },
        "admin_edit_user": {
            "method": "PATCH",
            "path": "/admin/users/{username}",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_list_user_badges": {
            "method": "GET",
            "path": "/admin/users/{username}/badges",
            "params": {"username": "path username"},
        },
        "admin_add_user_badges": {
            "method": "POST",
            "path": "/admin/users/{username}/badges",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_delete_user_badges": {
            "method": "DELETE",
            "path": "/admin/users/{username}/badges",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_create_public_key": {
            "method": "POST",
            "path": "/admin/users/{username}/keys",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_delete_user_public_key": {
            "method": "DELETE",
            "path": "/admin/users/{username}/keys/{id}",
            "params": {"username": "path username", "id": "path id"},
        },
        "admin_create_org": {
            "method": "POST",
            "path": "/admin/users/{username}/orgs",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_rename_user": {
            "method": "POST",
            "path": "/admin/users/{username}/rename",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "admin_create_repo": {
            "method": "POST",
            "path": "/admin/users/{username}/repos",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "list_gitignores_templates": {"method": "GET", "path": "/gitignore/templates"},
        "get_gitignore_template_info": {
            "method": "GET",
            "path": "/gitignore/templates/{name}",
            "params": {"name": "path name"},
        },
        "list_label_templates": {"method": "GET", "path": "/label/templates"},
        "get_label_template_info": {
            "method": "GET",
            "path": "/label/templates/{name}",
            "params": {"name": "path name"},
        },
        "list_license_templates": {"method": "GET", "path": "/licenses"},
        "get_license_template_info": {
            "method": "GET",
            "path": "/licenses/{name}",
            "params": {"name": "path name"},
        },
        "render_markdown": {"method": "POST", "path": "/markdown", "body": "application/json"},
        "render_markdown_raw": {"method": "POST", "path": "/markdown/raw", "body": "text/plain"},
        "render_markup": {"method": "POST", "path": "/markup", "body": "application/json"},
        "notify_get_list": {
            "method": "GET",
            "path": "/notifications",
            "params": {
                "all": "query all",
                "status_types": "query status-types",
                "subject_type": "query subject-type",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "notify_read_list": {
            "method": "PUT",
            "path": "/notifications",
            "params": {
                "last_read_at": "query last_read_at",
                "all": "query all",
                "status_types": "query status-types",
                "to_status": "query to-status",
            },
            "unsafe": True,
        },
        "notify_new_available": {"method": "GET", "path": "/notifications/new"},
        "notify_get_thread": {
            "method": "GET",
            "path": "/notifications/threads/{id}",
            "params": {"id": "path id"},
        },
        "notify_read_thread": {
            "method": "PATCH",
            "path": "/notifications/threads/{id}",
            "params": {"id": "path id", "to_status": "query to-status"},
        },
        "create_org_repo_deprecated": {
            "method": "POST",
            "path": "/org/{org}/repos",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_get_all": {
            "method": "GET",
            "path": "/orgs",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "org_create": {"method": "POST", "path": "/orgs", "body": "application/json"},
        "org_get": {"method": "GET", "path": "/orgs/{org}", "params": {"org": "path org"}},
        "org_delete": {"method": "DELETE", "path": "/orgs/{org}", "params": {"org": "path org"}},
        "org_edit": {
            "method": "PATCH",
            "path": "/orgs/{org}",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "get_org_workflow_jobs": {
            "method": "GET",
            "path": "/orgs/{org}/actions/jobs",
            "params": {
                "org": "path org",
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "get_org_runners": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners",
            "params": {"org": "path org", "disabled": "query disabled"},
        },
        "org_create_runner_registration_token": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runners/registration-token",
            "params": {"org": "path org"},
        },
        "get_org_runner": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners/{runner_id}",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "delete_org_runner": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runners/{runner_id}",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "update_org_runner": {
            "method": "PATCH",
            "path": "/orgs/{org}/actions/runners/{runner_id}",
            "params": {"org": "path org", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "get_org_workflow_runs": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runs",
            "params": {
                "org": "path org",
                "event": "query event",
                "branch": "query branch",
                "status": "query status",
                "actor": "query actor",
                "head_sha": "query head_sha",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_list_actions_secrets": {
            "method": "GET",
            "path": "/orgs/{org}/actions/secrets",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "update_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/secrets/{secretname}",
            "params": {"org": "path org", "secretname": "path secretname"},
            "body": "application/json",
        },
        "delete_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/secrets/{secretname}",
            "params": {"org": "path org", "secretname": "path secretname"},
        },
        "get_org_variables_list": {
            "method": "GET",
            "path": "/orgs/{org}/actions/variables",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "get_org_variable": {
            "method": "GET",
            "path": "/orgs/{org}/actions/variables/{variablename}",
            "params": {"org": "path org", "variablename": "path variablename"},
        },
        "update_org_variable": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/variables/{variablename}",
            "params": {"org": "path org", "variablename": "path variablename"},
            "body": "application/json",
        },
        "create_org_variable": {
            "method": "POST",
            "path": "/orgs/{org}/actions/variables/{variablename}",
            "params": {"org": "path org", "variablename": "path variablename"},
            "body": "application/json",
        },
        "delete_org_variable": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/variables/{variablename}",
            "params": {"org": "path org", "variablename": "path variablename"},
        },
        "org_list_activity_feeds": {
            "method": "GET",
            "path": "/orgs/{org}/activities/feeds",
            "params": {
                "org": "path org",
                "date": "query date",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_update_avatar": {
            "method": "POST",
            "path": "/orgs/{org}/avatar",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_delete_avatar": {
            "method": "DELETE",
            "path": "/orgs/{org}/avatar",
            "params": {"org": "path org"},
        },
        "organization_list_blocks": {
            "method": "GET",
            "path": "/orgs/{org}/blocks",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "organization_check_user_block": {
            "method": "GET",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "organization_block_user": {
            "method": "PUT",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username", "note": "query note"},
        },
        "organization_unblock_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "org_list_hooks": {
            "method": "GET",
            "path": "/orgs/{org}/hooks",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "org_create_hook": {
            "method": "POST",
            "path": "/orgs/{org}/hooks",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_get_hook": {
            "method": "GET",
            "path": "/orgs/{org}/hooks/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_delete_hook": {
            "method": "DELETE",
            "path": "/orgs/{org}/hooks/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_edit_hook": {
            "method": "PATCH",
            "path": "/orgs/{org}/hooks/{id}",
            "params": {"org": "path org", "id": "path id"},
            "body": "application/json",
        },
        "org_list_labels": {
            "method": "GET",
            "path": "/orgs/{org}/labels",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "org_create_label": {
            "method": "POST",
            "path": "/orgs/{org}/labels",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_get_label": {
            "method": "GET",
            "path": "/orgs/{org}/labels/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_delete_label": {
            "method": "DELETE",
            "path": "/orgs/{org}/labels/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_edit_label": {
            "method": "PATCH",
            "path": "/orgs/{org}/labels/{id}",
            "params": {"org": "path org", "id": "path id"},
            "body": "application/json",
        },
        "org_list_members": {
            "method": "GET",
            "path": "/orgs/{org}/members",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "org_is_member": {
            "method": "GET",
            "path": "/orgs/{org}/members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "org_delete_member": {
            "method": "DELETE",
            "path": "/orgs/{org}/members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "org_list_projects": {
            "method": "GET",
            "path": "/orgs/{org}/projects",
            "params": {
                "org": "path org",
                "state": "query state",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_create_project": {
            "method": "POST",
            "path": "/orgs/{org}/projects",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_get_project": {
            "method": "GET",
            "path": "/orgs/{org}/projects/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_delete_project": {
            "method": "DELETE",
            "path": "/orgs/{org}/projects/{id}",
            "params": {"org": "path org", "id": "path id"},
        },
        "org_edit_project": {
            "method": "PATCH",
            "path": "/orgs/{org}/projects/{id}",
            "params": {"org": "path org", "id": "path id"},
            "body": "application/json",
        },
        "org_list_project_columns": {
            "method": "GET",
            "path": "/orgs/{org}/projects/{id}/columns",
            "params": {
                "org": "path org",
                "id": "path id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_create_project_column": {
            "method": "POST",
            "path": "/orgs/{org}/projects/{id}/columns",
            "params": {"org": "path org", "id": "path id"},
            "body": "application/json",
        },
        "org_move_project_columns": {
            "method": "POST",
            "path": "/orgs/{org}/projects/{id}/columns/move",
            "params": {"org": "path org", "id": "path id"},
            "body": "application/json",
        },
        "org_get_project_column": {
            "method": "GET",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}",
            "params": {"org": "path org", "id": "path id", "column_id": "path column_id"},
        },
        "org_delete_project_column": {
            "method": "DELETE",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}",
            "params": {"org": "path org", "id": "path id", "column_id": "path column_id"},
        },
        "org_edit_project_column": {
            "method": "PATCH",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}",
            "params": {"org": "path org", "id": "path id", "column_id": "path column_id"},
            "body": "application/json",
        },
        "org_set_default_project_column": {
            "method": "POST",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}/default",
            "params": {"org": "path org", "id": "path id", "column_id": "path column_id"},
        },
        "org_list_project_column_issues": {
            "method": "GET",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}/issues",
            "params": {
                "org": "path org",
                "id": "path id",
                "column_id": "path column_id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_add_issue_to_project_column": {
            "method": "POST",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {
                "org": "path org",
                "id": "path id",
                "column_id": "path column_id",
                "issue_id": "path issue_id",
            },
        },
        "org_remove_issue_from_project_column": {
            "method": "DELETE",
            "path": "/orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {
                "org": "path org",
                "id": "path id",
                "column_id": "path column_id",
                "issue_id": "path issue_id",
            },
        },
        "org_move_project_issue": {
            "method": "POST",
            "path": "/orgs/{org}/projects/{id}/issues/{issue_id}/move",
            "params": {"org": "path org", "id": "path id", "issue_id": "path issue_id"},
            "body": "application/json",
        },
        "org_list_public_members": {
            "method": "GET",
            "path": "/orgs/{org}/public_members",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "org_is_public_member": {
            "method": "GET",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "org_publicize_member": {
            "method": "PUT",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "org_conceal_member": {
            "method": "DELETE",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "rename_org": {
            "method": "POST",
            "path": "/orgs/{org}/rename",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_list_repos": {
            "method": "GET",
            "path": "/orgs/{org}/repos",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "create_org_repo": {
            "method": "POST",
            "path": "/orgs/{org}/repos",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "org_delete_repos": {
            "method": "DELETE",
            "path": "/orgs/{org}/repos",
            "params": {"org": "path org"},
        },
        "org_list_teams": {
            "method": "GET",
            "path": "/orgs/{org}/teams",
            "params": {"org": "path org", "page": "query page", "limit": "query limit"},
        },
        "org_create_team": {
            "method": "POST",
            "path": "/orgs/{org}/teams",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "team_search": {
            "method": "GET",
            "path": "/orgs/{org}/teams/search",
            "params": {
                "org": "path org",
                "q": "query q",
                "include_desc": "query include_desc",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "list_packages": {
            "method": "GET",
            "path": "/packages/{owner}",
            "params": {
                "owner": "path owner",
                "page": "query page",
                "limit": "query limit",
                "type": "query type",
                "q": "query q",
            },
        },
        "list_package_versions": {
            "method": "GET",
            "path": "/packages/{owner}/{type}/{name}",
            "params": {
                "owner": "path owner",
                "type": "path type",
                "name": "path name",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "delete_package": {
            "method": "DELETE",
            "path": "/packages/{owner}/{type}/{name}",
            "params": {"owner": "path owner", "type": "path type", "name": "path name"},
        },
        "get_latest_package_version": {
            "method": "GET",
            "path": "/packages/{owner}/{type}/{name}/-/latest",
            "params": {"owner": "path owner", "type": "path type", "name": "path name"},
        },
        "link_package": {
            "method": "POST",
            "path": "/packages/{owner}/{type}/{name}/-/link/{repo_name}",
            "params": {
                "owner": "path owner",
                "type": "path type",
                "name": "path name",
                "repo_name": "path repo_name",
            },
        },
        "unlink_package": {
            "method": "POST",
            "path": "/packages/{owner}/{type}/{name}/-/unlink",
            "params": {"owner": "path owner", "type": "path type", "name": "path name"},
        },
        "get_package": {
            "method": "GET",
            "path": "/packages/{owner}/{type}/{name}/{version}",
            "params": {
                "owner": "path owner",
                "type": "path type",
                "name": "path name",
                "version": "path version",
            },
        },
        "delete_package_version": {
            "method": "DELETE",
            "path": "/packages/{owner}/{type}/{name}/{version}",
            "params": {
                "owner": "path owner",
                "type": "path type",
                "name": "path name",
                "version": "path version",
            },
        },
        "list_package_files": {
            "method": "GET",
            "path": "/packages/{owner}/{type}/{name}/{version}/files",
            "params": {
                "owner": "path owner",
                "type": "path type",
                "name": "path name",
                "version": "path version",
            },
        },
        "issue_search_issues": {
            "method": "GET",
            "path": "/repos/issues/search",
            "params": {
                "state": "query state",
                "labels": "query labels",
                "milestones": "query milestones",
                "q": "query q",
                "type": "query type",
                "since": "query since",
                "before": "query before",
                "assigned": "query assigned",
                "created": "query created",
                "mentioned": "query mentioned",
                "review_requested": "query review_requested",
                "reviewed": "query reviewed",
                "owner": "query owner",
                "created_by": "query created_by",
                "team": "query team",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_migrate": {"method": "POST", "path": "/repos/migrate", "body": "application/json"},
        "repo_search": {
            "method": "GET",
            "path": "/repos/search",
            "params": {
                "q": "query q",
                "topic": "query topic",
                "include_desc": "query includeDesc",
                "uid": "query uid",
                "priority_owner_id": "query priority_owner_id",
                "team_id": "query team_id",
                "starred_by": "query starredBy",
                "private": "query private",
                "is_private": "query is_private",
                "template": "query template",
                "archived": "query archived",
                "mode": "query mode",
                "exclusive": "query exclusive",
                "sort": "query sort",
                "order": "query order",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_delete": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_edit": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "get_artifacts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts",
            "params": {"owner": "path owner", "repo": "path repo", "name": "query name"},
        },
        "get_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
            },
        },
        "delete_artifact": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
            },
        },
        "download_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}/zip",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
            },
        },
        "list_workflow_jobs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
                "sort": "query sort",
                "order": "query order",
            },
        },
        "get_workflow_job": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}",
            "params": {"owner": "path owner", "repo": "path repo", "job_id": "path job_id"},
        },
        "download_actions_run_job_logs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}/logs",
            "params": {"owner": "path owner", "repo": "path repo", "job_id": "path job_id"},
        },
        "get_repo_runners": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners",
            "params": {"owner": "path owner", "repo": "path repo", "disabled": "query disabled"},
        },
        "repo_create_runner_registration_token": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runners/registration-token",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "get_repo_runner": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "delete_repo_runner": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "update_repo_runner": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "get_workflow_runs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "event": "query event",
                "branch": "query branch",
                "status": "query status",
                "actor": "query actor",
                "head_sha": "query head_sha",
                "exclude_pull_requests": "query exclude_pull_requests",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "get_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "delete_action_run": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "approve_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/approve",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "get_artifacts_of_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run": "path run",
                "name": "query name",
            },
        },
        "get_workflow_run_attempt": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run": "path run",
                "attempt": "path attempt",
            },
        },
        "list_workflow_run_attempt_jobs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}/jobs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run": "path run",
                "attempt": "path attempt",
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "cancel_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/cancel",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "force_cancel_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/force-cancel",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "list_workflow_run_jobs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/jobs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run": "path run",
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
                "sort": "query sort",
                "order": "query order",
            },
        },
        "rerun_workflow_job": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/jobs/{job_id}/rerun",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run": "path run",
                "job_id": "path job_id",
            },
        },
        "get_workflow_run_logs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/logs",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "rerun_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/rerun",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "rerun_failed_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run}/rerun-failed-jobs",
            "params": {"owner": "path owner", "repo": "path repo", "run": "path run"},
        },
        "repo_list_actions_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "update_repo_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/secrets/{secretname}",
            "params": {"owner": "path owner", "repo": "path repo", "secretname": "path secretname"},
            "body": "application/json",
        },
        "delete_repo_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/secrets/{secretname}",
            "params": {"owner": "path owner", "repo": "path repo", "secretname": "path secretname"},
        },
        "list_action_tasks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/tasks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "get_repo_variables_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "get_repo_variable": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/variables/{variablename}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "variablename": "path variablename",
            },
        },
        "update_repo_variable": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/variables/{variablename}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "variablename": "path variablename",
            },
            "body": "application/json",
        },
        "create_repo_variable": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/variables/{variablename}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "variablename": "path variablename",
            },
            "body": "application/json",
        },
        "delete_repo_variable": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/variables/{variablename}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "variablename": "path variablename",
            },
        },
        "actions_list_repository_workflows": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/workflows",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_get_workflow": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
            },
        },
        "actions_disable_workflow": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
            },
        },
        "actions_dispatch_workflow": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
                "return_run_details": "query return_run_details",
                "scoped_workflow_source_repo_id": "query scoped_workflow_source_repo_id",
            },
            "body": "application/json",
        },
        "actions_enable_workflow": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
            },
        },
        "actions_list_workflow_runs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
                "event": "query event",
                "branch": "query branch",
                "status": "query status",
                "actor": "query actor",
                "head_sha": "query head_sha",
                "exclude_pull_requests": "query exclude_pull_requests",
                "scoped_workflow_source_repo_id": "query scoped_workflow_source_repo_id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_list_activity_feeds": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/activities/feeds",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "date": "query date",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_get_archive": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/archive/{archive}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "archive": "path archive",
                "path": "query path",
            },
        },
        "repo_get_assignees": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/assignees",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_check_assignee": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/assignees/{assignee}",
            "params": {"owner": "path owner", "repo": "path repo", "assignee": "path assignee"},
        },
        "repo_update_avatar": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/avatar",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_delete_avatar": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/avatar",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_list_branch_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branch_protections",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_create_branch_protection": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branch_protections",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_update_branch_protection_priories": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branch_protections/priority",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_branch_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branch_protections/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "repo_delete_branch_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branch_protections/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "repo_edit_branch_protection": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/branch_protections/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
            "body": "application/json",
        },
        "repo_list_branches": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
                "q": "query q",
            },
        },
        "repo_create_branch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_branch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repo_update_branch": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
            "unsafe": True,
        },
        "repo_delete_branch": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repo_rename_branch": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/branches/{branch}",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repo_list_collaborators": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_check_collaborator": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators/{collaborator}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "collaborator": "path collaborator",
            },
        },
        "repo_add_collaborator": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/collaborators/{collaborator}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "collaborator": "path collaborator",
            },
            "body": "application/json",
        },
        "repo_delete_collaborator": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/collaborators/{collaborator}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "collaborator": "path collaborator",
            },
        },
        "repo_get_repo_permissions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators/{collaborator}/permission",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "collaborator": "path collaborator",
            },
        },
        "repo_get_all_commits": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "query sha",
                "path": "query path",
                "since": "query since",
                "until": "query until",
                "stat": "query stat",
                "verification": "query verification",
                "files": "query files",
                "page": "query page",
                "limit": "query limit",
                "not_": "query not",
            },
        },
        "repo_get_combined_status_by_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/status",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_list_statuses_by_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/statuses",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "sort": "query sort",
                "state": "query state",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_get_commit_pull_request": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{sha}/pull",
            "params": {"owner": "path owner", "repo": "path repo", "sha": "path sha"},
        },
        "repo_compare_diff": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/compare/{basehead}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "basehead": "path basehead",
                "output": "query output",
                "verification": "query verification",
                "files": "query files",
            },
        },
        "repo_get_contents_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/contents",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "query ref"},
        },
        "repo_change_files": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/contents",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_contents_ext": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/contents-ext/{filepath}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "filepath": "path filepath",
                "ref": "query ref",
                "includes": "query includes",
            },
        },
        "repo_get_contents": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/contents/{filepath}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "filepath": "path filepath",
                "ref": "query ref",
            },
        },
        "repo_update_file": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/contents/{filepath}",
            "params": {"owner": "path owner", "repo": "path repo", "filepath": "path filepath"},
            "body": "application/json",
        },
        "repo_create_file": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/contents/{filepath}",
            "params": {"owner": "path owner", "repo": "path repo", "filepath": "path filepath"},
            "body": "application/json",
        },
        "repo_delete_file": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/contents/{filepath}",
            "params": {"owner": "path owner", "repo": "path repo", "filepath": "path filepath"},
            "body": "application/json",
        },
        "repo_apply_diff_patch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/diffpatch",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_editor_config": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/editorconfig/{filepath}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "filepath": "path filepath",
                "ref": "query ref",
            },
        },
        "repo_get_file_contents": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/file-contents",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "body_": "query body",
                "ref": "query ref",
            },
        },
        "repo_get_file_contents_post": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/file-contents",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "query ref"},
            "body": "application/json",
        },
        "list_forks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/forks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "create_fork": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/forks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "get_blob": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/blobs/{sha}",
            "params": {"owner": "path owner", "repo": "path repo", "sha": "path sha"},
        },
        "repo_get_single_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/commits/{sha}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "path sha",
                "stat": "query stat",
                "verification": "query verification",
                "files": "query files",
            },
        },
        "repo_download_commit_diff_or_patch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/commits/{sha}.{diffType}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "path sha",
                "diff_type": "path diffType",
            },
        },
        "repo_get_note": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/notes/{sha}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "path sha",
                "verification": "query verification",
                "files": "query files",
            },
        },
        "repo_list_all_git_refs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/refs",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_list_git_refs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/refs/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "get_annotated_tag": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/tags/{sha}",
            "params": {"owner": "path owner", "repo": "path repo", "sha": "path sha"},
        },
        "get_tree": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/trees/{sha}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "path sha",
                "recursive": "query recursive",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "repo_list_hooks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_hook": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_list_git_hooks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/git",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_git_hook": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/git/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_git_hook": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/hooks/git/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_edit_git_hook": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/hooks/git/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_get_hook": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_hook": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/hooks/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_edit_hook": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/hooks/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_test_hook": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks/{id}/tests",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "ref": "query ref",
            },
        },
        "repo_get_issue_config": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issue_config",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_validate_issue_config": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issue_config/validate",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_issue_templates": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issue_templates",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "issue_list_issues": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "labels": "query labels",
                "q": "query q",
                "type": "query type",
                "milestones": "query milestones",
                "since": "query since",
                "before": "query before",
                "created_by": "query created_by",
                "assigned_by": "query assigned_by",
                "mentioned_by": "query mentioned_by",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_create_issue": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issue_get_repo_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_get_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_delete_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_edit_comment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "issue_list_issue_comment_attachments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/assets",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_create_issue_comment_attachment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/assets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "name": "query name",
            },
            "body": "multipart/form-data",
        },
        "issue_get_issue_comment_attachment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
        },
        "issue_delete_issue_comment_attachment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
        },
        "issue_edit_issue_comment_attachment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
            "body": "application/json",
        },
        "issue_get_comment_reactions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_post_comment_reaction": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "issue_delete_comment_reaction": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_list_pinned_issues": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/pinned",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "issue_get_issue": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_delete": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_edit_issue": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{index}",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_list_issue_attachments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/assets",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_create_issue_attachment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/assets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "name": "query name",
            },
            "body": "multipart/form-data",
        },
        "issue_get_issue_attachment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "attachment_id": "path attachment_id",
            },
        },
        "issue_delete_issue_attachment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "attachment_id": "path attachment_id",
            },
        },
        "issue_edit_issue_attachment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "attachment_id": "path attachment_id",
            },
            "body": "application/json",
        },
        "issue_add_assignees": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/assignees",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_remove_assignees": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/assignees",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_check_assignee": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/assignees/{assignee}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "assignee": "path assignee",
            },
        },
        "issue_list_blocks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/blocks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_create_issue_blocking": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/blocks",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_remove_issue_blocking": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/blocks",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_get_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "since": "query since",
                "before": "query before",
            },
        },
        "issue_create_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/comments",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_delete_comment_deprecated": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/comments/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "issue_edit_comment_deprecated": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{index}/comments/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
            "body": "application/json",
        },
        "issue_edit_issue_deadline": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/deadline",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_list_issue_dependencies": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/dependencies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_create_issue_dependencies": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/dependencies",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_remove_issue_dependencies": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/dependencies",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_get_labels": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_replace_labels": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{index}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_add_label": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_clear_labels": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_remove_label": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/labels/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "issue_lock_issue": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{index}/lock",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_unlock_issue": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/lock",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "pin_issue": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/pin",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "unpin_issue": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/pin",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "move_issue_pin": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{index}/pin/{position}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "position": "path position",
            },
        },
        "issue_get_issue_reactions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_post_issue_reaction": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_delete_issue_reaction": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_delete_stop_watch": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/stopwatch/delete",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_start_stop_watch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/stopwatch/start",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_stop_stop_watch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/stopwatch/stop",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_subscriptions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/subscriptions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_check_subscription": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/subscriptions/check",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_add_subscription": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{index}/subscriptions/{user}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "user": "path user",
            },
        },
        "issue_delete_subscription": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/subscriptions/{user}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "user": "path user",
            },
        },
        "issue_get_comments_and_timeline": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/timeline",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "since": "query since",
                "page": "query page",
                "limit": "query limit",
                "before": "query before",
            },
        },
        "issue_tracked_times": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{index}/times",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "user": "query user",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_add_time": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{index}/times",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "issue_reset_time": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/times",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "issue_delete_time": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{index}/times/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "repo_list_keys": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/keys",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "key_id": "query key_id",
                "fingerprint": "query fingerprint",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_key": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/keys",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_create_deploy_token": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/keys/tokens",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/keys/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_key": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/keys/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_list_labels": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_create_label": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/labels",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issue_get_label": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/labels/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_delete_label": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/labels/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_edit_label": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/labels/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_get_languages": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/languages",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_licenses": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/licenses",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_raw_file_or_lfs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/media/{filepath}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "filepath": "path filepath",
                "ref": "query ref",
            },
        },
        "repo_merge_upstream": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/merge-upstream",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issue_get_milestones_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/milestones",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "name": "query name",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "issue_create_milestone": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/milestones",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issue_get_milestone": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/milestones/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_delete_milestone": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/milestones/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "issue_edit_milestone": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/milestones/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_mirror_sync": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/mirror-sync",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_new_pin_allowed": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/new_pin_allowed",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "notify_get_repo_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/notifications",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "all": "query all",
                "status_types": "query status-types",
                "subject_type": "query subject-type",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "notify_read_repo_list": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/notifications",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "all": "query all",
                "status_types": "query status-types",
                "to_status": "query to-status",
                "last_read_at": "query last_read_at",
            },
            "unsafe": True,
        },
        "repo_list_projects": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/projects",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_project": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_project": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/projects/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_project": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/projects/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_edit_project": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/projects/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_list_project_columns": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_project_column": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_move_project_columns": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/move",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_get_project_column": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
            },
        },
        "repo_delete_project_column": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
            },
        },
        "repo_edit_project_column": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
            },
            "body": "application/json",
        },
        "repo_set_default_project_column": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}/default",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
            },
        },
        "repo_list_project_column_issues": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_add_issue_to_project_column": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
                "issue_id": "path issue_id",
            },
        },
        "repo_remove_issue_from_project_column": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "column_id": "path column_id",
                "issue_id": "path issue_id",
            },
        },
        "repo_move_project_issue": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/projects/{id}/issues/{issue_id}/move",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "issue_id": "path issue_id",
            },
            "body": "application/json",
        },
        "repo_list_pull_requests": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "base_branch": "query base_branch",
                "state": "query state",
                "sort": "query sort",
                "milestone": "query milestone",
                "labels": "query labels",
                "poster": "query poster",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_pull_request": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_resolve_pull_review_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/comments/{id}/resolve",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_unresolve_pull_review_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/comments/{id}/unresolve",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_list_pinned_pull_requests": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/pinned",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_pull_request_by_base_head": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{base}/{head}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "base": "path base",
                "head": "path head",
            },
        },
        "repo_get_pull_request": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "repo_edit_pull_request": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/pulls/{index}",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "repo_download_pull_diff_or_patch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}.{diffType}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "diff_type": "path diffType",
                "binary": "query binary",
            },
        },
        "repo_create_pull_review_comment_reply": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/comments/{id}/replies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
            "body": "application/json",
        },
        "repo_get_pull_request_commits": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/commits",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
                "verification": "query verification",
                "files": "query files",
            },
        },
        "repo_get_pull_request_files": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/files",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "skip_to": "query skip-to",
                "whitespace": "query whitespace",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_pull_request_is_merged": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/merge",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "repo_merge_pull_request": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/merge",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "repo_cancel_scheduled_auto_merge": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{index}/merge",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
        },
        "repo_create_pull_review_requests": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/requested_reviewers",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "repo_delete_pull_review_requests": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{index}/requested_reviewers",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "repo_list_pull_reviews": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_pull_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews",
            "params": {"owner": "path owner", "repo": "path repo", "index": "path index"},
            "body": "application/json",
        },
        "repo_get_pull_review": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "repo_submit_pull_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
            "body": "application/json",
        },
        "repo_delete_pull_review": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "repo_get_pull_review_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "repo_dismiss_pull_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/dismissals",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
            "body": "application/json",
        },
        "repo_un_dismiss_pull_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/reviews/{id}/undismissals",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "id": "path id",
            },
        },
        "repo_update_pull_request": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{index}/update",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "index": "path index",
                "style": "query style",
            },
        },
        "repo_list_push_mirrors": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/push_mirrors",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_add_push_mirror": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/push_mirrors",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_push_mirror_sync": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/push_mirrors-sync",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_push_mirror_by_remote_name": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/push_mirrors/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "repo_delete_push_mirror": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/push_mirrors/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "repo_get_raw_file": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/raw/{filepath}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "filepath": "path filepath",
                "ref": "query ref",
            },
        },
        "repo_list_releases": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "draft": "query draft",
                "pre_release": "query pre-release",
                "tag_filter": "query tag_filter",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_release": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_latest_release": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/latest",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_get_release_by_tag": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/tags/{tag}",
            "params": {"owner": "path owner", "repo": "path repo", "tag": "path tag"},
        },
        "repo_delete_release_by_tag": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/tags/{tag}",
            "params": {"owner": "path owner", "repo": "path repo", "tag": "path tag"},
        },
        "repo_get_release": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_release": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_edit_release": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/releases/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_list_release_attachments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{id}/assets",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_create_release_attachment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases/{id}/assets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "name": "query name",
            },
            "body": "multipart/form-data",
        },
        "repo_get_release_attachment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
        },
        "repo_delete_release_attachment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
        },
        "repo_edit_release_attachment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "id": "path id",
                "attachment_id": "path attachment_id",
            },
            "body": "application/json",
        },
        "repo_get_reviewers": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/reviewers",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_signing_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/signing-key.gpg",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_signing_key_ssh": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/signing-key.pub",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_list_stargazers": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stargazers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_list_statuses": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/statuses/{sha}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "path sha",
                "sort": "query sort",
                "state": "query state",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_status": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/statuses/{sha}",
            "params": {"owner": "path owner", "repo": "path repo", "sha": "path sha"},
            "body": "application/json",
        },
        "repo_list_subscribers": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/subscribers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_current_check_subscription": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "user_current_put_subscription": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "user_current_delete_subscription": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_list_tag_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tag_protections",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_create_tag_protection": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/tag_protections",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_tag_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tag_protections/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_delete_tag_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/tag_protections/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
        },
        "repo_edit_tag_protection": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/tag_protections/{id}",
            "params": {"owner": "path owner", "repo": "path repo", "id": "path id"},
            "body": "application/json",
        },
        "repo_list_tags": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tags",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_create_tag": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/tags",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_tag": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tags/{tag}",
            "params": {"owner": "path owner", "repo": "path repo", "tag": "path tag"},
        },
        "repo_delete_tag": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/tags/{tag}",
            "params": {"owner": "path owner", "repo": "path repo", "tag": "path tag"},
        },
        "repo_list_teams": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/teams",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_check_team": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/teams/{team}",
            "params": {"owner": "path owner", "repo": "path repo", "team": "path team"},
        },
        "repo_add_team": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/teams/{team}",
            "params": {"owner": "path owner", "repo": "path repo", "team": "path team"},
        },
        "repo_delete_team": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/teams/{team}",
            "params": {"owner": "path owner", "repo": "path repo", "team": "path team"},
        },
        "repo_tracked_times": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/times",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "user": "query user",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_tracked_times": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/times/{user}",
            "params": {"owner": "path owner", "repo": "path repo", "user": "path user"},
        },
        "repo_list_topics": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/topics",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_update_topics": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/topics",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_add_topic": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/topics/{topic}",
            "params": {"owner": "path owner", "repo": "path repo", "topic": "path topic"},
        },
        "repo_delete_topic": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/topics/{topic}",
            "params": {"owner": "path owner", "repo": "path repo", "topic": "path topic"},
        },
        "repo_transfer": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/transfer",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "accept_repo_transfer": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/transfer/accept",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "reject_repo_transfer": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/transfer/reject",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repo_create_wiki_page": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/wiki/new",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repo_get_wiki_page": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/wiki/page/{pageName}",
            "params": {"owner": "path owner", "repo": "path repo", "page_name": "path pageName"},
        },
        "repo_delete_wiki_page": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/wiki/page/{pageName}",
            "params": {"owner": "path owner", "repo": "path repo", "page_name": "path pageName"},
        },
        "repo_edit_wiki_page": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/wiki/page/{pageName}",
            "params": {"owner": "path owner", "repo": "path repo", "page_name": "path pageName"},
            "body": "application/json",
        },
        "repo_get_wiki_pages": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/wiki/pages",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "repo_get_wiki_page_revisions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/wiki/revisions/{pageName}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page_name": "path pageName",
                "page": "query page",
            },
        },
        "generate_repo": {
            "method": "POST",
            "path": "/repos/{template_owner}/{template_repo}/generate",
            "params": {
                "template_owner": "path template_owner",
                "template_repo": "path template_repo",
            },
            "body": "application/json",
        },
        "repo_get_by_id": {
            "method": "GET",
            "path": "/repositories/{id}",
            "params": {"id": "path id"},
        },
        "get_general_api_settings": {"method": "GET", "path": "/settings/api"},
        "get_general_attachment_settings": {"method": "GET", "path": "/settings/attachment"},
        "get_general_repository_settings": {"method": "GET", "path": "/settings/repository"},
        "get_general_ui_settings": {"method": "GET", "path": "/settings/ui"},
        "get_signing_key": {"method": "GET", "path": "/signing-key.gpg"},
        "get_signing_key_ssh": {"method": "GET", "path": "/signing-key.pub"},
        "org_get_team": {"method": "GET", "path": "/teams/{id}", "params": {"id": "path id"}},
        "org_delete_team": {"method": "DELETE", "path": "/teams/{id}", "params": {"id": "path id"}},
        "org_edit_team": {
            "method": "PATCH",
            "path": "/teams/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "org_list_team_activity_feeds": {
            "method": "GET",
            "path": "/teams/{id}/activities/feeds",
            "params": {
                "id": "path id",
                "date": "query date",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_list_team_members": {
            "method": "GET",
            "path": "/teams/{id}/members",
            "params": {"id": "path id", "page": "query page", "limit": "query limit"},
        },
        "org_list_team_member": {
            "method": "GET",
            "path": "/teams/{id}/members/{username}",
            "params": {"id": "path id", "username": "path username"},
        },
        "org_add_team_member": {
            "method": "PUT",
            "path": "/teams/{id}/members/{username}",
            "params": {"id": "path id", "username": "path username"},
        },
        "org_remove_team_member": {
            "method": "DELETE",
            "path": "/teams/{id}/members/{username}",
            "params": {"id": "path id", "username": "path username"},
        },
        "org_list_team_repos": {
            "method": "GET",
            "path": "/teams/{id}/repos",
            "params": {"id": "path id", "page": "query page", "limit": "query limit"},
        },
        "org_list_team_repo": {
            "method": "GET",
            "path": "/teams/{id}/repos/{org}/{repo}",
            "params": {"id": "path id", "org": "path org", "repo": "path repo"},
        },
        "org_add_team_repository": {
            "method": "PUT",
            "path": "/teams/{id}/repos/{org}/{repo}",
            "params": {"id": "path id", "org": "path org", "repo": "path repo"},
        },
        "org_remove_team_repository": {
            "method": "DELETE",
            "path": "/teams/{id}/repos/{org}/{repo}",
            "params": {"id": "path id", "org": "path org", "repo": "path repo"},
        },
        "get_current_token": {"method": "GET", "path": "/token"},
        "delete_current_token": {"method": "DELETE", "path": "/token"},
        "topic_search": {
            "method": "GET",
            "path": "/topics/search",
            "params": {"q": "query q", "page": "query page", "limit": "query limit"},
        },
        "user_get_current": {"method": "GET", "path": "/user"},
        "get_user_workflow_jobs": {
            "method": "GET",
            "path": "/user/actions/jobs",
            "params": {
                "status": "query status",
                "page": "query page",
                "limit": "query limit",
                "sort": "query sort",
                "order": "query order",
            },
        },
        "get_user_runners": {
            "method": "GET",
            "path": "/user/actions/runners",
            "params": {"disabled": "query disabled"},
        },
        "user_create_runner_registration_token": {
            "method": "POST",
            "path": "/user/actions/runners/registration-token",
        },
        "get_user_runner": {
            "method": "GET",
            "path": "/user/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
        },
        "delete_user_runner": {
            "method": "DELETE",
            "path": "/user/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
        },
        "update_user_runner": {
            "method": "PATCH",
            "path": "/user/actions/runners/{runner_id}",
            "params": {"runner_id": "path runner_id"},
            "body": "application/json",
        },
        "get_user_workflow_runs": {
            "method": "GET",
            "path": "/user/actions/runs",
            "params": {
                "event": "query event",
                "branch": "query branch",
                "status": "query status",
                "actor": "query actor",
                "head_sha": "query head_sha",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "update_user_secret": {
            "method": "PUT",
            "path": "/user/actions/secrets/{secretname}",
            "params": {"secretname": "path secretname"},
            "body": "application/json",
        },
        "delete_user_secret": {
            "method": "DELETE",
            "path": "/user/actions/secrets/{secretname}",
            "params": {"secretname": "path secretname"},
        },
        "get_user_variables_list": {
            "method": "GET",
            "path": "/user/actions/variables",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "get_user_variable": {
            "method": "GET",
            "path": "/user/actions/variables/{variablename}",
            "params": {"variablename": "path variablename"},
        },
        "update_user_variable": {
            "method": "PUT",
            "path": "/user/actions/variables/{variablename}",
            "params": {"variablename": "path variablename"},
            "body": "application/json",
        },
        "create_user_variable": {
            "method": "POST",
            "path": "/user/actions/variables/{variablename}",
            "params": {"variablename": "path variablename"},
            "body": "application/json",
        },
        "delete_user_variable": {
            "method": "DELETE",
            "path": "/user/actions/variables/{variablename}",
            "params": {"variablename": "path variablename"},
        },
        "user_get_oauth2_application": {
            "method": "GET",
            "path": "/user/applications/oauth2",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_create_o_auth2_application": {
            "method": "POST",
            "path": "/user/applications/oauth2",
            "body": "application/json",
        },
        "user_get_o_auth2_application": {
            "method": "GET",
            "path": "/user/applications/oauth2/{id}",
            "params": {"id": "path id"},
        },
        "user_delete_o_auth2_application": {
            "method": "DELETE",
            "path": "/user/applications/oauth2/{id}",
            "params": {"id": "path id"},
        },
        "user_update_o_auth2_application": {
            "method": "PATCH",
            "path": "/user/applications/oauth2/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "user_update_avatar": {
            "method": "POST",
            "path": "/user/avatar",
            "body": "application/json",
        },
        "user_delete_avatar": {"method": "DELETE", "path": "/user/avatar"},
        "user_list_blocks": {
            "method": "GET",
            "path": "/user/blocks",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_check_user_block": {
            "method": "GET",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username"},
        },
        "user_block_user": {
            "method": "PUT",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username", "note": "query note"},
        },
        "user_unblock_user": {
            "method": "DELETE",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username"},
        },
        "user_list_emails": {"method": "GET", "path": "/user/emails"},
        "user_add_email": {"method": "POST", "path": "/user/emails", "body": "application/json"},
        "user_delete_email": {
            "method": "DELETE",
            "path": "/user/emails",
            "body": "application/json",
        },
        "user_current_list_followers": {
            "method": "GET",
            "path": "/user/followers",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_list_following": {
            "method": "GET",
            "path": "/user/following",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_check_following": {
            "method": "GET",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "user_current_put_follow": {
            "method": "PUT",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "user_current_delete_follow": {
            "method": "DELETE",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "get_verification_token": {"method": "GET", "path": "/user/gpg_key_token"},
        "user_verify_gpg_key": {"method": "POST", "path": "/user/gpg_key_verify"},
        "user_current_list_gpg_keys": {
            "method": "GET",
            "path": "/user/gpg_keys",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_post_gpg_key": {
            "method": "POST",
            "path": "/user/gpg_keys",
            "body": "application/json",
        },
        "user_current_get_gpg_key": {
            "method": "GET",
            "path": "/user/gpg_keys/{id}",
            "params": {"id": "path id"},
        },
        "user_current_delete_gpg_key": {
            "method": "DELETE",
            "path": "/user/gpg_keys/{id}",
            "params": {"id": "path id"},
        },
        "user_list_hooks": {
            "method": "GET",
            "path": "/user/hooks",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_create_hook": {"method": "POST", "path": "/user/hooks", "body": "application/json"},
        "user_get_hook": {"method": "GET", "path": "/user/hooks/{id}", "params": {"id": "path id"}},
        "user_delete_hook": {
            "method": "DELETE",
            "path": "/user/hooks/{id}",
            "params": {"id": "path id"},
        },
        "user_edit_hook": {
            "method": "PATCH",
            "path": "/user/hooks/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "user_current_list_keys": {
            "method": "GET",
            "path": "/user/keys",
            "params": {
                "fingerprint": "query fingerprint",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_current_post_key": {
            "method": "POST",
            "path": "/user/keys",
            "body": "application/json",
        },
        "user_current_get_key": {
            "method": "GET",
            "path": "/user/keys/{id}",
            "params": {"id": "path id"},
        },
        "user_current_delete_key": {
            "method": "DELETE",
            "path": "/user/keys/{id}",
            "params": {"id": "path id"},
        },
        "org_list_current_user_orgs": {
            "method": "GET",
            "path": "/user/orgs",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_list_projects": {
            "method": "GET",
            "path": "/user/projects",
            "params": {"state": "query state", "page": "query page", "limit": "query limit"},
        },
        "user_current_create_project": {
            "method": "POST",
            "path": "/user/projects",
            "body": "application/json",
        },
        "user_current_get_project": {
            "method": "GET",
            "path": "/user/projects/{id}",
            "params": {"id": "path id"},
        },
        "user_current_delete_project": {
            "method": "DELETE",
            "path": "/user/projects/{id}",
            "params": {"id": "path id"},
        },
        "user_current_edit_project": {
            "method": "PATCH",
            "path": "/user/projects/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "user_current_list_project_columns": {
            "method": "GET",
            "path": "/user/projects/{id}/columns",
            "params": {"id": "path id", "page": "query page", "limit": "query limit"},
        },
        "user_current_create_project_column": {
            "method": "POST",
            "path": "/user/projects/{id}/columns",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "user_current_move_project_columns": {
            "method": "POST",
            "path": "/user/projects/{id}/columns/move",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "user_current_get_project_column": {
            "method": "GET",
            "path": "/user/projects/{id}/columns/{column_id}",
            "params": {"id": "path id", "column_id": "path column_id"},
        },
        "user_current_delete_project_column": {
            "method": "DELETE",
            "path": "/user/projects/{id}/columns/{column_id}",
            "params": {"id": "path id", "column_id": "path column_id"},
        },
        "user_current_edit_project_column": {
            "method": "PATCH",
            "path": "/user/projects/{id}/columns/{column_id}",
            "params": {"id": "path id", "column_id": "path column_id"},
            "body": "application/json",
        },
        "user_current_set_default_project_column": {
            "method": "POST",
            "path": "/user/projects/{id}/columns/{column_id}/default",
            "params": {"id": "path id", "column_id": "path column_id"},
        },
        "user_current_list_project_column_issues": {
            "method": "GET",
            "path": "/user/projects/{id}/columns/{column_id}/issues",
            "params": {
                "id": "path id",
                "column_id": "path column_id",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_current_add_issue_to_project_column": {
            "method": "POST",
            "path": "/user/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {"id": "path id", "column_id": "path column_id", "issue_id": "path issue_id"},
        },
        "user_current_remove_issue_from_project_column": {
            "method": "DELETE",
            "path": "/user/projects/{id}/columns/{column_id}/issues/{issue_id}",
            "params": {"id": "path id", "column_id": "path column_id", "issue_id": "path issue_id"},
        },
        "user_current_move_project_issue": {
            "method": "POST",
            "path": "/user/projects/{id}/issues/{issue_id}/move",
            "params": {"id": "path id", "issue_id": "path issue_id"},
            "body": "application/json",
        },
        "user_current_list_repos": {
            "method": "GET",
            "path": "/user/repos",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "create_current_user_repo": {
            "method": "POST",
            "path": "/user/repos",
            "body": "application/json",
        },
        "get_user_settings": {"method": "GET", "path": "/user/settings"},
        "update_user_settings": {
            "method": "PATCH",
            "path": "/user/settings",
            "body": "application/json",
        },
        "user_current_list_starred": {
            "method": "GET",
            "path": "/user/starred",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_check_starring": {
            "method": "GET",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "user_current_put_star": {
            "method": "PUT",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "user_current_delete_star": {
            "method": "DELETE",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "user_get_stop_watches": {
            "method": "GET",
            "path": "/user/stopwatches",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_list_subscriptions": {
            "method": "GET",
            "path": "/user/subscriptions",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_list_teams": {
            "method": "GET",
            "path": "/user/teams",
            "params": {"page": "query page", "limit": "query limit"},
        },
        "user_current_tracked_times": {
            "method": "GET",
            "path": "/user/times",
            "params": {
                "page": "query page",
                "limit": "query limit",
                "since": "query since",
                "before": "query before",
            },
        },
        "user_search": {
            "method": "GET",
            "path": "/users/search",
            "params": {
                "q": "query q",
                "uid": "query uid",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_get": {
            "method": "GET",
            "path": "/users/{username}",
            "params": {"username": "path username"},
        },
        "user_list_activity_feeds": {
            "method": "GET",
            "path": "/users/{username}/activities/feeds",
            "params": {
                "username": "path username",
                "only_performed_by": "query only-performed-by",
                "date": "query date",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_list_followers": {
            "method": "GET",
            "path": "/users/{username}/followers",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_list_following": {
            "method": "GET",
            "path": "/users/{username}/following",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_check_following": {
            "method": "GET",
            "path": "/users/{username}/following/{target}",
            "params": {"username": "path username", "target": "path target"},
        },
        "user_list_gpg_keys": {
            "method": "GET",
            "path": "/users/{username}/gpg_keys",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_get_heatmap_data": {
            "method": "GET",
            "path": "/users/{username}/heatmap",
            "params": {"username": "path username"},
        },
        "user_list_keys": {
            "method": "GET",
            "path": "/users/{username}/keys",
            "params": {
                "username": "path username",
                "fingerprint": "query fingerprint",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "org_list_user_orgs": {
            "method": "GET",
            "path": "/users/{username}/orgs",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "org_get_user_permissions": {
            "method": "GET",
            "path": "/users/{username}/orgs/{org}/permissions",
            "params": {"username": "path username", "org": "path org"},
        },
        "user_list_projects": {
            "method": "GET",
            "path": "/users/{username}/projects",
            "params": {
                "username": "path username",
                "state": "query state",
                "page": "query page",
                "limit": "query limit",
            },
        },
        "user_list_repos": {
            "method": "GET",
            "path": "/users/{username}/repos",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_list_starred": {
            "method": "GET",
            "path": "/users/{username}/starred",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_list_subscriptions": {
            "method": "GET",
            "path": "/users/{username}/subscriptions",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_get_tokens": {
            "method": "GET",
            "path": "/users/{username}/tokens",
            "params": {"username": "path username", "page": "query page", "limit": "query limit"},
        },
        "user_create_token": {
            "method": "POST",
            "path": "/users/{username}/tokens",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "user_delete_access_token": {
            "method": "DELETE",
            "path": "/users/{username}/tokens/{token}",
            "params": {"username": "path username", "token": "path token"},
        },
        "get_version": {"method": "GET", "path": "/version"},
    }

    @capability(read_only=True)
    def list_admin_workflow_jobs(
        self,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        order: str | None = None,
    ) -> Any:
        """Lists all jobs.

        `GET /admin/actions/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_admin_runners(self, disabled: bool | None = None) -> Any:
        """Get all runners.

        `GET /admin/actions/runners`
        """
        raise NotImplementedError

    @capability()
    def admin_create_runner_registration_token(self) -> Any:
        """Get a global actions runner registration token.

        `POST /admin/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_admin_runner(self, runner_id: str) -> Any:
        """Get a global runner.

        `GET /admin/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_admin_runner(self, runner_id: str) -> Any:
        """Delete a global runner.

        `DELETE /admin/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability()
    def update_admin_runner(self, runner_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update a global runner.

        `PATCH /admin/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_admin_workflow_runs(
        self,
        event: str | None = None,
        branch: str | None = None,
        status: str | None = None,
        actor: str | None = None,
        head_sha: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Lists all runs.

        `GET /admin/actions/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_cron_list(self, page: int | None = None, limit: int | None = None) -> Any:
        """List cron tasks.

        `GET /admin/cron`
        """
        raise NotImplementedError

    @capability()
    def admin_cron_run(self, task: str) -> Any:
        """Run cron task.

        `POST /admin/cron/{task}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_get_all_emails(self, page: int | None = None, limit: int | None = None) -> Any:
        """List all emails.

        `GET /admin/emails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_search_emails(
        self, q: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Search all emails.

        `GET /admin/emails/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_list_hooks(
        self, page: int | None = None, limit: int | None = None, type: str | None = None
    ) -> Any:
        """List system's webhooks.

        `GET /admin/hooks`
        """
        raise NotImplementedError

    @capability()
    def admin_create_hook(self, body: dict[str, Any]) -> Any:
        """Create a hook.

        `POST /admin/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_get_hook(self, id: int) -> Any:
        """Get a hook.

        `GET /admin/hooks/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def admin_delete_hook(self, id: int) -> Any:
        """Delete a hook.

        `DELETE /admin/hooks/{id}`
        """
        raise NotImplementedError

    @capability()
    def admin_edit_hook(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Update a hook.

        `PATCH /admin/hooks/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_get_all_orgs(self, page: int | None = None, limit: int | None = None) -> Any:
        """List all organizations.

        `GET /admin/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_list_packages(
        self,
        page: int | None = None,
        limit: int | None = None,
        type: str | None = None,
        q: str | None = None,
    ) -> Any:
        """List all packages.

        `GET /admin/packages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_unadopted_list(
        self, page: int | None = None, limit: int | None = None, query: str | None = None
    ) -> Any:
        """List unadopted repositories.

        `GET /admin/unadopted`
        """
        raise NotImplementedError

    @capability()
    def admin_adopt_repository(self, owner: str, repo: str) -> Any:
        """Adopt unadopted files as a repository.

        `POST /admin/unadopted/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def admin_delete_unadopted_repository(self, owner: str, repo: str) -> Any:
        """Delete unadopted files.

        `DELETE /admin/unadopted/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_search_users(
        self,
        source_id: int | None = None,
        login_name: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        order: str | None = None,
        q: str | None = None,
        visibility: str | None = None,
        is_active: bool | None = None,
        is_admin: bool | None = None,
        is_restricted: bool | None = None,
        is_2fa_enabled: bool | None = None,
        is_prohibit_login: bool | None = None,
    ) -> Any:
        """Search users according filter conditions.

        `GET /admin/users`
        """
        raise NotImplementedError

    @capability()
    def admin_create_user(self, body: dict[str, Any] | None = None) -> Any:
        """Create a user.

        `POST /admin/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def admin_delete_user(self, username: str, purge: bool | None = None) -> Any:
        """Delete a user.

        `DELETE /admin/users/{username}`
        """
        raise NotImplementedError

    @capability()
    def admin_edit_user(self, username: str, body: dict[str, Any] | None = None) -> Any:
        """Edit an existing user.

        `PATCH /admin/users/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def admin_list_user_badges(self, username: str) -> Any:
        """List a user's badges.

        `GET /admin/users/{username}/badges`
        """
        raise NotImplementedError

    @capability()
    def admin_add_user_badges(self, username: str, body: dict[str, Any] | None = None) -> Any:
        """Add a badge to a user.

        `POST /admin/users/{username}/badges`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def admin_delete_user_badges(self, username: str, body: dict[str, Any] | None = None) -> Any:
        """Remove a badge from a user.

        `DELETE /admin/users/{username}/badges`
        """
        raise NotImplementedError

    @capability()
    def admin_create_public_key(self, username: str, body: dict[str, Any] | None = None) -> Any:
        """Add a public key on behalf of a user.

        `POST /admin/users/{username}/keys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def admin_delete_user_public_key(self, username: str, id: int) -> Any:
        """Delete a user's public key.

        `DELETE /admin/users/{username}/keys/{id}`
        """
        raise NotImplementedError

    @capability()
    def admin_create_org(self, username: str, body: dict[str, Any]) -> Any:
        """Create an organization.

        `POST /admin/users/{username}/orgs`
        """
        raise NotImplementedError

    @capability()
    def admin_rename_user(self, username: str, body: dict[str, Any]) -> Any:
        """Rename a user.

        `POST /admin/users/{username}/rename`
        """
        raise NotImplementedError

    @capability()
    def admin_create_repo(self, username: str, body: dict[str, Any]) -> Any:
        """Create a repository on behalf of a user.

        `POST /admin/users/{username}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_gitignores_templates(self) -> Any:
        """Returns a list of all gitignore templates.

        `GET /gitignore/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_gitignore_template_info(self, name: str) -> Any:
        """Returns information about a gitignore template.

        `GET /gitignore/templates/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_label_templates(self) -> Any:
        """Returns a list of all label templates.

        `GET /label/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_label_template_info(self, name: str) -> Any:
        """Returns all labels in a template.

        `GET /label/templates/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_license_templates(self) -> Any:
        """Returns a list of all license templates.

        `GET /licenses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_license_template_info(self, name: str) -> Any:
        """Returns information about a license template.

        `GET /licenses/{name}`
        """
        raise NotImplementedError

    @capability()
    def render_markdown(self, body: dict[str, Any] | None = None) -> Any:
        """Render a markdown document as HTML.

        `POST /markdown`
        """
        raise NotImplementedError

    @capability()
    def render_markdown_raw(self, body: bytes | str) -> Any:
        """Render raw markdown as HTML.

        `POST /markdown/raw`
        """
        raise NotImplementedError

    @capability()
    def render_markup(self, body: dict[str, Any] | None = None) -> Any:
        """Render a markup document as HTML.

        `POST /markup`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notify_get_list(
        self,
        all: bool | None = None,
        status_types: list[str] | None = None,
        subject_type: list[str] | None = None,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List users's notification threads.

        `GET /notifications`
        """
        raise NotImplementedError

    @capability()
    def notify_read_list(
        self,
        last_read_at: str | None = None,
        all: str | None = None,
        status_types: list[str] | None = None,
        to_status: str | None = None,
    ) -> Any:
        """Mark notification threads as read, pinned or unread.

        `PUT /notifications`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notify_new_available(self) -> Any:
        """Check if unread notifications exist.

        `GET /notifications/new`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notify_get_thread(self, id: str) -> Any:
        """Get notification thread by ID.

        `GET /notifications/threads/{id}`
        """
        raise NotImplementedError

    @capability()
    def notify_read_thread(self, id: str, to_status: str | None = None) -> Any:
        """Mark notification thread as read by ID.

        `PATCH /notifications/threads/{id}`
        """
        raise NotImplementedError

    @capability()
    def create_org_repo_deprecated(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create a repository in an organization. Deprecated.

        `POST /org/{org}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_all(self, page: int | None = None, limit: int | None = None) -> Any:
        """Get list of organizations.

        `GET /orgs`
        """
        raise NotImplementedError

    @capability()
    def org_create(self, body: dict[str, Any]) -> Any:
        """Create an organization.

        `POST /orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get(self, org: str) -> Any:
        """Get an organization.

        `GET /orgs/{org}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete(self, org: str) -> Any:
        """Delete an organization.

        `DELETE /orgs/{org}`
        """
        raise NotImplementedError

    @capability()
    def org_edit(self, org: str, body: dict[str, Any]) -> Any:
        """Edit an organization.

        `PATCH /orgs/{org}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_workflow_jobs(
        self, org: str, status: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get org-level workflow jobs.

        `GET /orgs/{org}/actions/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_runners(self, org: str, disabled: bool | None = None) -> Any:
        """Get org-level runners.

        `GET /orgs/{org}/actions/runners`
        """
        raise NotImplementedError

    @capability()
    def org_create_runner_registration_token(self, org: str) -> Any:
        """Get an organization's actions runner registration token.

        `POST /orgs/{org}/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_runner(self, org: str, runner_id: str) -> Any:
        """Get an org-level runner.

        `GET /orgs/{org}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_runner(self, org: str, runner_id: str) -> Any:
        """Delete an org-level runner.

        `DELETE /orgs/{org}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_runner(
        self, org: str, runner_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an org-level runner.

        `PATCH /orgs/{org}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_workflow_runs(
        self,
        org: str,
        event: str | None = None,
        branch: str | None = None,
        status: str | None = None,
        actor: str | None = None,
        head_sha: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get org-level workflow runs.

        `GET /orgs/{org}/actions/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_actions_secrets(
        self, org: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List an organization's actions secrets.

        `GET /orgs/{org}/actions/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_org_secret(
        self, org: str, secretname: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create or Update a secret value in an organization.

        `PUT /orgs/{org}/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_secret(self, org: str, secretname: str) -> Any:
        """Delete a secret in an organization.

        `DELETE /orgs/{org}/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_variables_list(
        self, org: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get an org-level variables list.

        `GET /orgs/{org}/actions/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_variable(self, org: str, variablename: str) -> Any:
        """Get an org-level variable.

        `GET /orgs/{org}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_org_variable(
        self, org: str, variablename: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an org-level variable.

        `PUT /orgs/{org}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability()
    def create_org_variable(
        self, org: str, variablename: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create an org-level variable.

        `POST /orgs/{org}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_variable(self, org: str, variablename: str) -> Any:
        """Delete an org-level variable.

        `DELETE /orgs/{org}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_activity_feeds(
        self, org: str, date: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List an organization's activity feeds.

        `GET /orgs/{org}/activities/feeds`
        """
        raise NotImplementedError

    @capability()
    def org_update_avatar(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Update Avatar.

        `POST /orgs/{org}/avatar`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_avatar(self, org: str) -> Any:
        """Delete Avatar.

        `DELETE /orgs/{org}/avatar`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def organization_list_blocks(
        self, org: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List users blocked by the organization.

        `GET /orgs/{org}/blocks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def organization_check_user_block(self, org: str, username: str) -> Any:
        """Check if a user is blocked by the organization.

        `GET /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def organization_block_user(self, org: str, username: str, note: str | None = None) -> Any:
        """Block a user.

        `PUT /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def organization_unblock_user(self, org: str, username: str) -> Any:
        """Unblock a user.

        `DELETE /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_hooks(self, org: str, page: int | None = None, limit: int | None = None) -> Any:
        """List an organization's webhooks.

        `GET /orgs/{org}/hooks`
        """
        raise NotImplementedError

    @capability()
    def org_create_hook(self, org: str, body: dict[str, Any]) -> Any:
        """Create a hook.

        `POST /orgs/{org}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_hook(self, org: str, id: int) -> Any:
        """Get a hook.

        `GET /orgs/{org}/hooks/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_hook(self, org: str, id: int) -> Any:
        """Delete a hook.

        `DELETE /orgs/{org}/hooks/{id}`
        """
        raise NotImplementedError

    @capability()
    def org_edit_hook(self, org: str, id: int, body: dict[str, Any] | None = None) -> Any:
        """Update a hook.

        `PATCH /orgs/{org}/hooks/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_labels(self, org: str, page: int | None = None, limit: int | None = None) -> Any:
        """List an organization's labels.

        `GET /orgs/{org}/labels`
        """
        raise NotImplementedError

    @capability()
    def org_create_label(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create a label for an organization.

        `POST /orgs/{org}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_label(self, org: str, id: int) -> Any:
        """Get a single label.

        `GET /orgs/{org}/labels/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_label(self, org: str, id: int) -> Any:
        """Delete a label.

        `DELETE /orgs/{org}/labels/{id}`
        """
        raise NotImplementedError

    @capability()
    def org_edit_label(self, org: str, id: int, body: dict[str, Any] | None = None) -> Any:
        """Update a label.

        `PATCH /orgs/{org}/labels/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_members(self, org: str, page: int | None = None, limit: int | None = None) -> Any:
        """List an organization's members.

        `GET /orgs/{org}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_is_member(self, org: str, username: str) -> Any:
        """Check if a user is a member of an organization.

        `GET /orgs/{org}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_member(self, org: str, username: str) -> Any:
        """Remove a member from an organization.

        `DELETE /orgs/{org}/members/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_projects(
        self, org: str, state: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List an organization's projects.

        `GET /orgs/{org}/projects`
        """
        raise NotImplementedError

    @capability()
    def org_create_project(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create a project owned by an organization.

        `POST /orgs/{org}/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_project(self, org: str, id: int) -> Any:
        """Get a project.

        `GET /orgs/{org}/projects/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_project(self, org: str, id: int) -> Any:
        """Delete a project.

        `DELETE /orgs/{org}/projects/{id}`
        """
        raise NotImplementedError

    @capability()
    def org_edit_project(self, org: str, id: int, body: dict[str, Any] | None = None) -> Any:
        """Edit a project.

        `PATCH /orgs/{org}/projects/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_project_columns(
        self, org: str, id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a project's columns.

        `GET /orgs/{org}/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def org_create_project_column(
        self, org: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a column in a project.

        `POST /orgs/{org}/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def org_move_project_columns(
        self, org: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Reorder a project's columns.

        `POST /orgs/{org}/projects/{id}/columns/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_project_column(self, org: str, id: int, column_id: int) -> Any:
        """Get a project column.

        `GET /orgs/{org}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_project_column(self, org: str, id: int, column_id: int) -> Any:
        """Delete a project column.

        `DELETE /orgs/{org}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def org_edit_project_column(
        self, org: str, id: int, column_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a project column.

        `PATCH /orgs/{org}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def org_set_default_project_column(self, org: str, id: int, column_id: int) -> Any:
        """Set a project's default column.

        `POST /orgs/{org}/projects/{id}/columns/{column_id}/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_project_column_issues(
        self, org: str, id: int, column_id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the issues in a project column.

        `GET /orgs/{org}/projects/{id}/columns/{column_id}/issues`
        """
        raise NotImplementedError

    @capability()
    def org_add_issue_to_project_column(
        self, org: str, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Add an issue to a project column.

        `POST /orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_remove_issue_from_project_column(
        self, org: str, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Remove an issue from a project column.

        `DELETE /orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability()
    def org_move_project_issue(
        self, org: str, id: int, issue_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Move an issue between a project's columns.

        `POST /orgs/{org}/projects/{id}/issues/{issue_id}/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_public_members(
        self, org: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List an organization's public members.

        `GET /orgs/{org}/public_members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_is_public_member(self, org: str, username: str) -> Any:
        """Check if a user is a public member of an organization.

        `GET /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_publicize_member(self, org: str, username: str) -> Any:
        """Publicize a user's membership.

        `PUT /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_conceal_member(self, org: str, username: str) -> Any:
        """Conceal a user's membership.

        `DELETE /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability()
    def rename_org(self, org: str, body: dict[str, Any]) -> Any:
        """Rename an organization.

        `POST /orgs/{org}/rename`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_repos(self, org: str, page: int | None = None, limit: int | None = None) -> Any:
        """List an organization's repos.

        `GET /orgs/{org}/repos`
        """
        raise NotImplementedError

    @capability()
    def create_org_repo(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create a repository in an organization.

        `POST /orgs/{org}/repos`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_repos(self, org: str) -> Any:
        """Delete all repositories in an organization.

        `DELETE /orgs/{org}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_teams(self, org: str, page: int | None = None, limit: int | None = None) -> Any:
        """List an organization's teams.

        `GET /orgs/{org}/teams`
        """
        raise NotImplementedError

    @capability()
    def org_create_team(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create a team.

        `POST /orgs/{org}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def team_search(
        self,
        org: str,
        q: str | None = None,
        include_desc: bool | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Search for teams within an organization.

        `GET /orgs/{org}/teams/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_packages(
        self,
        owner: str,
        page: int | None = None,
        limit: int | None = None,
        type: str | None = None,
        q: str | None = None,
    ) -> Any:
        """Gets all packages of an owner.

        `GET /packages/{owner}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_package_versions(
        self, owner: str, type: str, name: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Gets all versions of a package.

        `GET /packages/{owner}/{type}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_package(self, owner: str, type: str, name: str) -> Any:
        """Delete a package.

        `DELETE /packages/{owner}/{type}/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_latest_package_version(self, owner: str, type: str, name: str) -> Any:
        """Gets the latest version of a package.

        `GET /packages/{owner}/{type}/{name}/-/latest`
        """
        raise NotImplementedError

    @capability()
    def link_package(self, owner: str, type: str, name: str, repo_name: str) -> Any:
        """Link a package to a repository.

        `POST /packages/{owner}/{type}/{name}/-/link/{repo_name}`
        """
        raise NotImplementedError

    @capability()
    def unlink_package(self, owner: str, type: str, name: str) -> Any:
        """Unlink a package from a repository.

        `POST /packages/{owner}/{type}/{name}/-/unlink`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_package(self, owner: str, type: str, name: str, version: str) -> Any:
        """Gets a package.

        `GET /packages/{owner}/{type}/{name}/{version}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_package_version(self, owner: str, type: str, name: str, version: str) -> Any:
        """Delete a package version.

        `DELETE /packages/{owner}/{type}/{name}/{version}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_package_files(self, owner: str, type: str, name: str, version: str) -> Any:
        """Gets all files of a package.

        `GET /packages/{owner}/{type}/{name}/{version}/files`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_search_issues(
        self,
        state: str | None = None,
        labels: str | None = None,
        milestones: str | None = None,
        q: str | None = None,
        type: str | None = None,
        since: str | None = None,
        before: str | None = None,
        assigned: bool | None = None,
        created: bool | None = None,
        mentioned: bool | None = None,
        review_requested: bool | None = None,
        reviewed: bool | None = None,
        owner: str | None = None,
        created_by: str | None = None,
        team: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Search for issues across the repositories that the user has access to.

        `GET /repos/issues/search`
        """
        raise NotImplementedError

    @capability()
    def repo_migrate(self, body: dict[str, Any] | None = None) -> Any:
        """Migrate a remote git repository.

        `POST /repos/migrate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_search(
        self,
        q: str | None = None,
        topic: bool | None = None,
        include_desc: bool | None = None,
        uid: int | None = None,
        priority_owner_id: int | None = None,
        team_id: int | None = None,
        starred_by: int | None = None,
        private: bool | None = None,
        is_private: bool | None = None,
        template: bool | None = None,
        archived: bool | None = None,
        mode: str | None = None,
        exclusive: bool | None = None,
        sort: str | None = None,
        order: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Search for repositories.

        `GET /repos/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get(self, owner: str, repo: str) -> Any:
        """Get a repository.

        `GET /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete(self, owner: str, repo: str) -> Any:
        """Delete a repository.

        `DELETE /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Edit a repository's properties. Only fields that are set will be changed.

        `PATCH /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_artifacts(self, owner: str, repo: str, name: str | None = None) -> Any:
        """Lists all artifacts for a repository.

        `GET /repos/{owner}/{repo}/actions/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_artifact(self, owner: str, repo: str, artifact_id: str) -> Any:
        """Gets a specific artifact for a workflow run.

        `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_artifact(self, owner: str, repo: str, artifact_id: str) -> Any:
        """Deletes a specific artifact for a workflow run.

        `DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def download_artifact(self, owner: str, repo: str, artifact_id: str) -> Any:
        """Downloads a specific artifact for a workflow run redirects to blob url.

        `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}/zip`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_workflow_jobs(
        self,
        owner: str,
        repo: str,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        order: str | None = None,
    ) -> Any:
        """Lists all jobs for a repository.

        `GET /repos/{owner}/{repo}/actions/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_job(self, owner: str, repo: str, job_id: str) -> Any:
        """Gets a specific workflow job for a workflow run.

        `GET /repos/{owner}/{repo}/actions/jobs/{job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def download_actions_run_job_logs(self, owner: str, repo: str, job_id: int) -> Any:
        """Downloads the job logs for a workflow run.

        `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repo_runners(self, owner: str, repo: str, disabled: bool | None = None) -> Any:
        """Get repo-level runners.

        `GET /repos/{owner}/{repo}/actions/runners`
        """
        raise NotImplementedError

    @capability()
    def repo_create_runner_registration_token(self, owner: str, repo: str) -> Any:
        """Get a repository's actions runner registration token.

        `POST /repos/{owner}/{repo}/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repo_runner(self, owner: str, repo: str, runner_id: str) -> Any:
        """Get a repo-level runner.

        `GET /repos/{owner}/{repo}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repo_runner(self, owner: str, repo: str, runner_id: str) -> Any:
        """Delete a repo-level runner.

        `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability()
    def update_repo_runner(
        self, owner: str, repo: str, runner_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a repo-level runner.

        `PATCH /repos/{owner}/{repo}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_runs(
        self,
        owner: str,
        repo: str,
        event: str | None = None,
        branch: str | None = None,
        status: str | None = None,
        actor: str | None = None,
        head_sha: str | None = None,
        exclude_pull_requests: bool | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Lists all runs for a repository run.

        `GET /repos/{owner}/{repo}/actions/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Gets a specific workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_action_run(self, owner: str, repo: str, run: int) -> Any:
        """Delete a workflow run.

        `DELETE /repos/{owner}/{repo}/actions/runs/{run}`
        """
        raise NotImplementedError

    @capability()
    def approve_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Approve a workflow run that requires approval.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/approve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_artifacts_of_run(self, owner: str, repo: str, run: int, name: str | None = None) -> Any:
        """Lists all artifacts for a repository run.

        `GET /repos/{owner}/{repo}/actions/runs/{run}/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_run_attempt(self, owner: str, repo: str, run: int, attempt: int) -> Any:
        """Gets a specific workflow run attempt.

        `GET /repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_workflow_run_attempt_jobs(
        self,
        owner: str,
        repo: str,
        run: int,
        attempt: int,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Lists all jobs for a workflow run attempt.

        `GET /repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}/jobs`
        """
        raise NotImplementedError

    @capability()
    def cancel_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Cancel a workflow run and its jobs.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/cancel`
        """
        raise NotImplementedError

    @capability()
    def force_cancel_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Force-cancel a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/force-cancel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_workflow_run_jobs(
        self,
        owner: str,
        repo: str,
        run: int,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        order: str | None = None,
    ) -> Any:
        """Lists all jobs for a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run}/jobs`
        """
        raise NotImplementedError

    @capability()
    def rerun_workflow_job(self, owner: str, repo: str, run: int, job_id: int) -> Any:
        """Reruns a specific workflow job in a run.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/jobs/{job_id}/rerun`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_run_logs(self, owner: str, repo: str, run: int) -> Any:
        """Download workflow run logs as archive.

        `GET /repos/{owner}/{repo}/actions/runs/{run}/logs`
        """
        raise NotImplementedError

    @capability()
    def rerun_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Reruns an entire workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/rerun`
        """
        raise NotImplementedError

    @capability()
    def rerun_failed_workflow_run(self, owner: str, repo: str, run: int) -> Any:
        """Reruns all failed jobs in a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run}/rerun-failed-jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_actions_secrets(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repo's actions secrets.

        `GET /repos/{owner}/{repo}/actions/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_repo_secret(
        self, owner: str, repo: str, secretname: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create or Update a secret value in a repository.

        `PUT /repos/{owner}/{repo}/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repo_secret(self, owner: str, repo: str, secretname: str) -> Any:
        """Delete a secret in a repository.

        `DELETE /repos/{owner}/{repo}/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_action_tasks(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repository's action tasks.

        `GET /repos/{owner}/{repo}/actions/tasks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repo_variables_list(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get repo-level variables list.

        `GET /repos/{owner}/{repo}/actions/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repo_variable(self, owner: str, repo: str, variablename: str) -> Any:
        """Get a repo-level variable.

        `GET /repos/{owner}/{repo}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_repo_variable(
        self, owner: str, repo: str, variablename: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a repo-level variable.

        `PUT /repos/{owner}/{repo}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability()
    def create_repo_variable(
        self, owner: str, repo: str, variablename: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a repo-level variable.

        `POST /repos/{owner}/{repo}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repo_variable(self, owner: str, repo: str, variablename: str) -> Any:
        """Delete a repo-level variable.

        `DELETE /repos/{owner}/{repo}/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repository_workflows(self, owner: str, repo: str) -> Any:
        """List repository workflows.

        `GET /repos/{owner}/{repo}/actions/workflows`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow(self, owner: str, repo: str, workflow_id: str) -> Any:
        """Get a workflow.

        `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_disable_workflow(self, owner: str, repo: str, workflow_id: str) -> Any:
        """Disable a workflow.

        `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable`
        """
        raise NotImplementedError

    @capability()
    def actions_dispatch_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: str,
        return_run_details: bool | None = None,
        scoped_workflow_source_repo_id: int | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create a workflow dispatch event.

        `POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_enable_workflow(self, owner: str, repo: str, workflow_id: str) -> Any:
        """Enable a workflow.

        `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_workflow_runs(
        self,
        owner: str,
        repo: str,
        workflow_id: str,
        event: str | None = None,
        branch: str | None = None,
        status: str | None = None,
        actor: str | None = None,
        head_sha: str | None = None,
        exclude_pull_requests: bool | None = None,
        scoped_workflow_source_repo_id: int | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List runs for a workflow.

        `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_activity_feeds(
        self,
        owner: str,
        repo: str,
        date: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repository's activity feeds.

        `GET /repos/{owner}/{repo}/activities/feeds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_archive(
        self, owner: str, repo: str, archive: str, path: list[str] | None = None
    ) -> Any:
        """Get an archive of a repository.

        `GET /repos/{owner}/{repo}/archive/{archive}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_assignees(self, owner: str, repo: str) -> Any:
        """Return all users that have write access and can be assigned to issues.

        `GET /repos/{owner}/{repo}/assignees`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_check_assignee(self, owner: str, repo: str, assignee: str) -> Any:
        """Check if a user can be assigned to issues in a repository.

        `GET /repos/{owner}/{repo}/assignees/{assignee}`
        """
        raise NotImplementedError

    @capability()
    def repo_update_avatar(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Update avatar.

        `POST /repos/{owner}/{repo}/avatar`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_avatar(self, owner: str, repo: str) -> Any:
        """Delete avatar.

        `DELETE /repos/{owner}/{repo}/avatar`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_branch_protection(self, owner: str, repo: str) -> Any:
        """List branch protections for a repository.

        `GET /repos/{owner}/{repo}/branch_protections`
        """
        raise NotImplementedError

    @capability()
    def repo_create_branch_protection(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a branch protections for a repository.

        `POST /repos/{owner}/{repo}/branch_protections`
        """
        raise NotImplementedError

    @capability()
    def repo_update_branch_protection_priories(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update the priorities of branch protections for a repository.

        `POST /repos/{owner}/{repo}/branch_protections/priority`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_branch_protection(self, owner: str, repo: str, name: str) -> Any:
        """Get a specific branch protection for the repository.

        `GET /repos/{owner}/{repo}/branch_protections/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_branch_protection(self, owner: str, repo: str, name: str) -> Any:
        """Delete a specific branch protection for the repository.

        `DELETE /repos/{owner}/{repo}/branch_protections/{name}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_branch_protection(
        self, owner: str, repo: str, name: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a branch protections for a repository. Only fields that are set will be changed.

        `PATCH /repos/{owner}/{repo}/branch_protections/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_branches(
        self,
        owner: str,
        repo: str,
        page: int | None = None,
        limit: int | None = None,
        q: str | None = None,
    ) -> Any:
        """List a repository's branches.

        `GET /repos/{owner}/{repo}/branches`
        """
        raise NotImplementedError

    @capability()
    def repo_create_branch(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a branch.

        `POST /repos/{owner}/{repo}/branches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_branch(self, owner: str, repo: str, branch: str) -> Any:
        """Retrieve a specific branch from a repository, including its effective branch protection.

        `GET /repos/{owner}/{repo}/branches/{branch}`
        """
        raise NotImplementedError

    @capability()
    def repo_update_branch(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a branch reference to a new commit.

        `PUT /repos/{owner}/{repo}/branches/{branch}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_branch(self, owner: str, repo: str, branch: str) -> Any:
        """Delete a specific branch from a repository.

        `DELETE /repos/{owner}/{repo}/branches/{branch}`
        """
        raise NotImplementedError

    @capability()
    def repo_rename_branch(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Rename a branch.

        `PATCH /repos/{owner}/{repo}/branches/{branch}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_collaborators(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repository's collaborators.

        `GET /repos/{owner}/{repo}/collaborators`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_check_collaborator(self, owner: str, repo: str, collaborator: str) -> Any:
        """Check if a user is a collaborator of a repository.

        `GET /repos/{owner}/{repo}/collaborators/{collaborator}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_add_collaborator(
        self, owner: str, repo: str, collaborator: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add or Update a collaborator to a repository.

        `PUT /repos/{owner}/{repo}/collaborators/{collaborator}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_collaborator(self, owner: str, repo: str, collaborator: str) -> Any:
        """Delete a collaborator from a repository.

        `DELETE /repos/{owner}/{repo}/collaborators/{collaborator}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_repo_permissions(self, owner: str, repo: str, collaborator: str) -> Any:
        """Get repository permissions for a user.

        `GET /repos/{owner}/{repo}/collaborators/{collaborator}/permission`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_all_commits(
        self,
        owner: str,
        repo: str,
        sha: str | None = None,
        path: str | None = None,
        since: str | None = None,
        until: str | None = None,
        stat: bool | None = None,
        verification: bool | None = None,
        files: bool | None = None,
        page: int | None = None,
        limit: int | None = None,
        not_: str | None = None,
    ) -> Any:
        """Get a list of all commits from a repository.

        `GET /repos/{owner}/{repo}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_combined_status_by_ref(
        self, owner: str, repo: str, ref: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get a commit's combined status, by branch/tag/commit reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/status`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_statuses_by_ref(
        self,
        owner: str,
        repo: str,
        ref: str,
        sort: str | None = None,
        state: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a commit's statuses, by branch/tag/commit reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_commit_pull_request(self, owner: str, repo: str, sha: str) -> Any:
        """Get the merged pull request of the commit.

        `GET /repos/{owner}/{repo}/commits/{sha}/pull`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_compare_diff(
        self,
        owner: str,
        repo: str,
        basehead: str,
        output: str | None = None,
        verification: bool | None = None,
        files: bool | None = None,
    ) -> Any:
        """Get commit comparison information.

        `GET /repos/{owner}/{repo}/compare/{basehead}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_contents_list(self, owner: str, repo: str, ref: str | None = None) -> Any:
        """Gets the metadata of all the entries of the root dir.

        `GET /repos/{owner}/{repo}/contents`
        """
        raise NotImplementedError

    @capability()
    def repo_change_files(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Modify multiple files in a repository.

        `POST /repos/{owner}/{repo}/contents`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_contents_ext(
        self,
        owner: str,
        repo: str,
        filepath: str,
        ref: str | None = None,
        includes: str | None = None,
    ) -> Any:
        """The extended \"contents\" API, to get file metadata and/or content, or list a directory.

        `GET /repos/{owner}/{repo}/contents-ext/{filepath}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_contents(
        self, owner: str, repo: str, filepath: str, ref: str | None = None
    ) -> Any:
        """Gets the metadata and contents (if a file) of an entry in a repository, or a list of entries if a dir.

        `GET /repos/{owner}/{repo}/contents/{filepath}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_update_file(self, owner: str, repo: str, filepath: str, body: dict[str, Any]) -> Any:
        """Update a file in a repository if SHA is set, or create the file if SHA is not set.

        `PUT /repos/{owner}/{repo}/contents/{filepath}`
        """
        raise NotImplementedError

    @capability()
    def repo_create_file(self, owner: str, repo: str, filepath: str, body: dict[str, Any]) -> Any:
        """Create a file in a repository.

        `POST /repos/{owner}/{repo}/contents/{filepath}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_file(self, owner: str, repo: str, filepath: str, body: dict[str, Any]) -> Any:
        """Delete a file in a repository.

        `DELETE /repos/{owner}/{repo}/contents/{filepath}`
        """
        raise NotImplementedError

    @capability()
    def repo_apply_diff_patch(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Apply diff patch to repository.

        `POST /repos/{owner}/{repo}/diffpatch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_editor_config(
        self, owner: str, repo: str, filepath: str, ref: str | None = None
    ) -> Any:
        """Get the EditorConfig definitions of a file in a repository.

        `GET /repos/{owner}/{repo}/editorconfig/{filepath}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_file_contents(
        self, owner: str, repo: str, body_: str, ref: str | None = None
    ) -> Any:
        """Get the metadata and contents of requested files.

        `GET /repos/{owner}/{repo}/file-contents`
        """
        raise NotImplementedError

    @capability()
    def repo_get_file_contents_post(
        self, owner: str, repo: str, body: dict[str, Any], ref: str | None = None
    ) -> Any:
        """Get the metadata and contents of requested files.

        `POST /repos/{owner}/{repo}/file-contents`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_forks(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repository's forks.

        `GET /repos/{owner}/{repo}/forks`
        """
        raise NotImplementedError

    @capability()
    def create_fork(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Fork a repository.

        `POST /repos/{owner}/{repo}/forks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_blob(self, owner: str, repo: str, sha: str) -> Any:
        """Gets the blob of a repository.

        `GET /repos/{owner}/{repo}/git/blobs/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_single_commit(
        self,
        owner: str,
        repo: str,
        sha: str,
        stat: bool | None = None,
        verification: bool | None = None,
        files: bool | None = None,
    ) -> Any:
        """Get a single commit from a repository, it has a GitHub-compatible alias \"/repos/{owner}/{repo}/commits/{ref}\".

        `GET /repos/{owner}/{repo}/git/commits/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_download_commit_diff_or_patch(
        self, owner: str, repo: str, sha: str, diff_type: str
    ) -> Any:
        """Get a commit's diff or patch.

        `GET /repos/{owner}/{repo}/git/commits/{sha}.{diffType}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_note(
        self,
        owner: str,
        repo: str,
        sha: str,
        verification: bool | None = None,
        files: bool | None = None,
    ) -> Any:
        """Get a note corresponding to a single commit from a repository.

        `GET /repos/{owner}/{repo}/git/notes/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_all_git_refs(self, owner: str, repo: str) -> Any:
        """Get specified ref or filtered repository's refs.

        `GET /repos/{owner}/{repo}/git/refs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_git_refs(self, owner: str, repo: str, ref: str) -> Any:
        """Get specified ref or filtered repository's refs.

        `GET /repos/{owner}/{repo}/git/refs/{ref}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_annotated_tag(self, owner: str, repo: str, sha: str) -> Any:
        """Gets the tag object of an annotated tag (not lightweight tags).

        `GET /repos/{owner}/{repo}/git/tags/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_tree(
        self,
        owner: str,
        repo: str,
        sha: str,
        recursive: bool | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """Gets the tree of a repository.

        `GET /repos/{owner}/{repo}/git/trees/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_hooks(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the hooks in a repository.

        `GET /repos/{owner}/{repo}/hooks`
        """
        raise NotImplementedError

    @capability()
    def repo_create_hook(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a hook.

        `POST /repos/{owner}/{repo}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_git_hooks(self, owner: str, repo: str) -> Any:
        """List the Git hooks in a repository.

        `GET /repos/{owner}/{repo}/hooks/git`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_git_hook(self, owner: str, repo: str, id: str) -> Any:
        """Get a Git hook.

        `GET /repos/{owner}/{repo}/hooks/git/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_git_hook(self, owner: str, repo: str, id: str) -> Any:
        """Delete a Git hook in a repository.

        `DELETE /repos/{owner}/{repo}/hooks/git/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_git_hook(
        self, owner: str, repo: str, id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a Git hook in a repository.

        `PATCH /repos/{owner}/{repo}/hooks/git/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_hook(self, owner: str, repo: str, id: int) -> Any:
        """Get a hook.

        `GET /repos/{owner}/{repo}/hooks/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_hook(self, owner: str, repo: str, id: int) -> Any:
        """Delete a hook in a repository.

        `DELETE /repos/{owner}/{repo}/hooks/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_hook(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a hook in a repository.

        `PATCH /repos/{owner}/{repo}/hooks/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_test_hook(self, owner: str, repo: str, id: int, ref: str | None = None) -> Any:
        """Test a push webhook.

        `POST /repos/{owner}/{repo}/hooks/{id}/tests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_issue_config(self, owner: str, repo: str) -> Any:
        """Returns the issue config for a repo.

        `GET /repos/{owner}/{repo}/issue_config`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_validate_issue_config(self, owner: str, repo: str) -> Any:
        """Returns the validation information for a issue config.

        `GET /repos/{owner}/{repo}/issue_config/validate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_issue_templates(self, owner: str, repo: str) -> Any:
        """Get available issue templates for a repository.

        `GET /repos/{owner}/{repo}/issue_templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_issues(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        labels: str | None = None,
        q: str | None = None,
        type: str | None = None,
        milestones: str | None = None,
        since: str | None = None,
        before: str | None = None,
        created_by: str | None = None,
        assigned_by: str | None = None,
        mentioned_by: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repository's issues.

        `GET /repos/{owner}/{repo}/issues`
        """
        raise NotImplementedError

    @capability()
    def issue_create_issue(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create an issue. If using deadline only the date will be taken into account, and time of day ignored.

        `POST /repos/{owner}/{repo}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_repo_comments(
        self,
        owner: str,
        repo: str,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List all comments in a repository.

        `GET /repos/{owner}/{repo}/issues/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_comment(self, owner: str, repo: str, id: int) -> Any:
        """Get a comment.

        `GET /repos/{owner}/{repo}/issues/comments/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_comment(self, owner: str, repo: str, id: int) -> Any:
        """Delete a comment.

        `DELETE /repos/{owner}/{repo}/issues/comments/{id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_comment(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a comment.

        `PATCH /repos/{owner}/{repo}/issues/comments/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_issue_comment_attachments(self, owner: str, repo: str, id: int) -> Any:
        """List comment's attachments.

        `GET /repos/{owner}/{repo}/issues/comments/{id}/assets`
        """
        raise NotImplementedError

    @capability()
    def issue_create_issue_comment_attachment(
        self, owner: str, repo: str, id: int, body: dict[str, Any], name: str | None = None
    ) -> Any:
        """Create a comment attachment.

        `POST /repos/{owner}/{repo}/issues/comments/{id}/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_issue_comment_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int
    ) -> Any:
        """Get a comment attachment.

        `GET /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_issue_comment_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int
    ) -> Any:
        """Delete a comment attachment.

        `DELETE /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_issue_comment_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a comment attachment.

        `PATCH /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_comment_reactions(self, owner: str, repo: str, id: int) -> Any:
        """Get a list of reactions from a comment of an issue.

        `GET /repos/{owner}/{repo}/issues/comments/{id}/reactions`
        """
        raise NotImplementedError

    @capability()
    def issue_post_comment_reaction(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a reaction to a comment of an issue.

        `POST /repos/{owner}/{repo}/issues/comments/{id}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_comment_reaction(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Remove a reaction from a comment of an issue.

        `DELETE /repos/{owner}/{repo}/issues/comments/{id}/reactions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_pinned_issues(self, owner: str, repo: str) -> Any:
        """List a repo's pinned issues.

        `GET /repos/{owner}/{repo}/issues/pinned`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_issue(self, owner: str, repo: str, index: int) -> Any:
        """Get an issue.

        `GET /repos/{owner}/{repo}/issues/{index}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete(self, owner: str, repo: str, index: int) -> Any:
        """Delete an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_issue(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit an issue. If using deadline only the date will be taken into account, and time of day ignored.

        `PATCH /repos/{owner}/{repo}/issues/{index}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_issue_attachments(self, owner: str, repo: str, index: int) -> Any:
        """List issue's attachments.

        `GET /repos/{owner}/{repo}/issues/{index}/assets`
        """
        raise NotImplementedError

    @capability()
    def issue_create_issue_attachment(
        self, owner: str, repo: str, index: int, body: dict[str, Any], name: str | None = None
    ) -> Any:
        """Create an issue attachment.

        `POST /repos/{owner}/{repo}/issues/{index}/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_issue_attachment(
        self, owner: str, repo: str, index: int, attachment_id: int
    ) -> Any:
        """Get an issue attachment.

        `GET /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_issue_attachment(
        self, owner: str, repo: str, index: int, attachment_id: int
    ) -> Any:
        """Delete an issue attachment.

        `DELETE /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_issue_attachment(
        self,
        owner: str,
        repo: str,
        index: int,
        attachment_id: int,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Edit an issue attachment.

        `PATCH /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability()
    def issue_add_assignees(self, owner: str, repo: str, index: int, body: dict[str, Any]) -> Any:
        """Add assignees to an issue.

        `POST /repos/{owner}/{repo}/issues/{index}/assignees`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_remove_assignees(
        self, owner: str, repo: str, index: int, body: dict[str, Any]
    ) -> Any:
        """Remove assignees from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/assignees`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_check_assignee(self, owner: str, repo: str, index: int, assignee: str) -> Any:
        """Check if a user can be assigned to an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/assignees/{assignee}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_blocks(
        self, owner: str, repo: str, index: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List issues that are blocked by this issue.

        `GET /repos/{owner}/{repo}/issues/{index}/blocks`
        """
        raise NotImplementedError

    @capability()
    def issue_create_issue_blocking(
        self, owner: str, repo: str, index: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Block the issue given in the body by the issue in path.

        `POST /repos/{owner}/{repo}/issues/{index}/blocks`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_remove_issue_blocking(
        self, owner: str, repo: str, index: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Unblock the issue given in the body by the issue in path.

        `DELETE /repos/{owner}/{repo}/issues/{index}/blocks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_comments(
        self, owner: str, repo: str, index: int, since: str | None = None, before: str | None = None
    ) -> Any:
        """List all comments on an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/comments`
        """
        raise NotImplementedError

    @capability()
    def issue_create_comment(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a comment to an issue.

        `POST /repos/{owner}/{repo}/issues/{index}/comments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_comment_deprecated(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Delete a comment. Deprecated.

        `DELETE /repos/{owner}/{repo}/issues/{index}/comments/{id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_comment_deprecated(
        self, owner: str, repo: str, index: int, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a comment. Deprecated.

        `PATCH /repos/{owner}/{repo}/issues/{index}/comments/{id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_issue_deadline(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Set an issue deadline. If set to null, the deadline is deleted. If using deadline only the date will be taken into account, and time of day ignored.

        `POST /repos/{owner}/{repo}/issues/{index}/deadline`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_issue_dependencies(
        self, owner: str, repo: str, index: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List an issue's dependencies, i.e all issues that block this issue.

        `GET /repos/{owner}/{repo}/issues/{index}/dependencies`
        """
        raise NotImplementedError

    @capability()
    def issue_create_issue_dependencies(
        self, owner: str, repo: str, index: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Make the issue in the url depend on the issue in the form.

        `POST /repos/{owner}/{repo}/issues/{index}/dependencies`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_remove_issue_dependencies(
        self, owner: str, repo: str, index: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Remove an issue dependency.

        `DELETE /repos/{owner}/{repo}/issues/{index}/dependencies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_labels(self, owner: str, repo: str, index: int) -> Any:
        """Get an issue's labels.

        `GET /repos/{owner}/{repo}/issues/{index}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_replace_labels(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Replace an issue's labels.

        `PUT /repos/{owner}/{repo}/issues/{index}/labels`
        """
        raise NotImplementedError

    @capability()
    def issue_add_label(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a label to an issue.

        `POST /repos/{owner}/{repo}/issues/{index}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_clear_labels(self, owner: str, repo: str, index: int) -> Any:
        """Remove all labels from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_remove_label(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Remove a label from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/labels/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_lock_issue(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Lock an issue.

        `PUT /repos/{owner}/{repo}/issues/{index}/lock`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_unlock_issue(self, owner: str, repo: str, index: int) -> Any:
        """Unlock an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/lock`
        """
        raise NotImplementedError

    @capability()
    def pin_issue(self, owner: str, repo: str, index: int) -> Any:
        """Pin an Issue.

        `POST /repos/{owner}/{repo}/issues/{index}/pin`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def unpin_issue(self, owner: str, repo: str, index: int) -> Any:
        """Unpin an Issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/pin`
        """
        raise NotImplementedError

    @capability()
    def move_issue_pin(self, owner: str, repo: str, index: int, position: int) -> Any:
        """Moves the Pin to the given Position.

        `PATCH /repos/{owner}/{repo}/issues/{index}/pin/{position}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_issue_reactions(
        self, owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get a list reactions of an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/reactions`
        """
        raise NotImplementedError

    @capability()
    def issue_post_issue_reaction(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a reaction to an issue.

        `POST /repos/{owner}/{repo}/issues/{index}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_issue_reaction(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Remove a reaction from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_stop_watch(self, owner: str, repo: str, index: int) -> Any:
        """Delete an issue's existing stopwatch.

        `DELETE /repos/{owner}/{repo}/issues/{index}/stopwatch/delete`
        """
        raise NotImplementedError

    @capability()
    def issue_start_stop_watch(self, owner: str, repo: str, index: int) -> Any:
        """Start stopwatch on an issue.

        `POST /repos/{owner}/{repo}/issues/{index}/stopwatch/start`
        """
        raise NotImplementedError

    @capability()
    def issue_stop_stop_watch(self, owner: str, repo: str, index: int) -> Any:
        """Stop an issue's existing stopwatch.

        `POST /repos/{owner}/{repo}/issues/{index}/stopwatch/stop`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_subscriptions(
        self, owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get users who subscribed on an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_check_subscription(self, owner: str, repo: str, index: int) -> Any:
        """Check if user is subscribed to an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/subscriptions/check`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_add_subscription(self, owner: str, repo: str, index: int, user: str) -> Any:
        """Subscribe user to issue.

        `PUT /repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_subscription(self, owner: str, repo: str, index: int, user: str) -> Any:
        """Unsubscribe user from issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_comments_and_timeline(
        self,
        owner: str,
        repo: str,
        index: int,
        since: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        before: str | None = None,
    ) -> Any:
        """List all comments and events on an issue.

        `GET /repos/{owner}/{repo}/issues/{index}/timeline`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_tracked_times(
        self,
        owner: str,
        repo: str,
        index: int,
        user: str | None = None,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List an issue's tracked times.

        `GET /repos/{owner}/{repo}/issues/{index}/times`
        """
        raise NotImplementedError

    @capability()
    def issue_add_time(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add tracked time to a issue.

        `POST /repos/{owner}/{repo}/issues/{index}/times`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_reset_time(self, owner: str, repo: str, index: int) -> Any:
        """Reset a tracked time of an issue.

        `DELETE /repos/{owner}/{repo}/issues/{index}/times`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_time(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Delete specific tracked time.

        `DELETE /repos/{owner}/{repo}/issues/{index}/times/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_keys(
        self,
        owner: str,
        repo: str,
        key_id: int | None = None,
        fingerprint: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repository's keys.

        `GET /repos/{owner}/{repo}/keys`
        """
        raise NotImplementedError

    @capability()
    def repo_create_key(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Add a key to a repository.

        `POST /repos/{owner}/{repo}/keys`
        """
        raise NotImplementedError

    @capability()
    def repo_create_deploy_token(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a deploy token to a repository, it authenticates git over HTTPS.

        `POST /repos/{owner}/{repo}/keys/tokens`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_key(self, owner: str, repo: str, id: int) -> Any:
        """Get a repository's key by id.

        `GET /repos/{owner}/{repo}/keys/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_key(self, owner: str, repo: str, id: int) -> Any:
        """Delete a key from a repository.

        `DELETE /repos/{owner}/{repo}/keys/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_list_labels(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get all of a repository's labels.

        `GET /repos/{owner}/{repo}/labels`
        """
        raise NotImplementedError

    @capability()
    def issue_create_label(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a label.

        `POST /repos/{owner}/{repo}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_label(self, owner: str, repo: str, id: int) -> Any:
        """Get a single label.

        `GET /repos/{owner}/{repo}/labels/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_label(self, owner: str, repo: str, id: int) -> Any:
        """Delete a label.

        `DELETE /repos/{owner}/{repo}/labels/{id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_label(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a label.

        `PATCH /repos/{owner}/{repo}/labels/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_languages(self, owner: str, repo: str) -> Any:
        """Get languages and number of bytes of code written.

        `GET /repos/{owner}/{repo}/languages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_licenses(self, owner: str, repo: str) -> Any:
        """Get repo licenses.

        `GET /repos/{owner}/{repo}/licenses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_raw_file_or_lfs(
        self, owner: str, repo: str, filepath: str, ref: str | None = None
    ) -> Any:
        """Get a file or it's LFS object from a repository.

        `GET /repos/{owner}/{repo}/media/{filepath}`
        """
        raise NotImplementedError

    @capability()
    def repo_merge_upstream(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Merge a branch from upstream.

        `POST /repos/{owner}/{repo}/merge-upstream`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_milestones_list(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        name: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get all of a repository's opened milestones.

        `GET /repos/{owner}/{repo}/milestones`
        """
        raise NotImplementedError

    @capability()
    def issue_create_milestone(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a milestone.

        `POST /repos/{owner}/{repo}/milestones`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issue_get_milestone(self, owner: str, repo: str, id: str) -> Any:
        """Get a milestone.

        `GET /repos/{owner}/{repo}/milestones/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issue_delete_milestone(self, owner: str, repo: str, id: str) -> Any:
        """Delete a milestone.

        `DELETE /repos/{owner}/{repo}/milestones/{id}`
        """
        raise NotImplementedError

    @capability()
    def issue_edit_milestone(
        self, owner: str, repo: str, id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a milestone.

        `PATCH /repos/{owner}/{repo}/milestones/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_mirror_sync(self, owner: str, repo: str) -> Any:
        """Sync a mirrored repository.

        `POST /repos/{owner}/{repo}/mirror-sync`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_new_pin_allowed(self, owner: str, repo: str) -> Any:
        """Returns if new Issue Pins are allowed.

        `GET /repos/{owner}/{repo}/new_pin_allowed`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notify_get_repo_list(
        self,
        owner: str,
        repo: str,
        all: bool | None = None,
        status_types: list[str] | None = None,
        subject_type: list[str] | None = None,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List users's notification threads on a specific repo.

        `GET /repos/{owner}/{repo}/notifications`
        """
        raise NotImplementedError

    @capability()
    def notify_read_repo_list(
        self,
        owner: str,
        repo: str,
        all: str | None = None,
        status_types: list[str] | None = None,
        to_status: str | None = None,
        last_read_at: str | None = None,
    ) -> Any:
        """Mark notification threads as read, pinned or unread on a specific repo.

        `PUT /repos/{owner}/{repo}/notifications`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_projects(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repository's projects.

        `GET /repos/{owner}/{repo}/projects`
        """
        raise NotImplementedError

    @capability()
    def repo_create_project(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a project owned by a repository.

        `POST /repos/{owner}/{repo}/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_project(self, owner: str, repo: str, id: int) -> Any:
        """Get a project.

        `GET /repos/{owner}/{repo}/projects/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_project(self, owner: str, repo: str, id: int) -> Any:
        """Delete a project.

        `DELETE /repos/{owner}/{repo}/projects/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_project(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a project.

        `PATCH /repos/{owner}/{repo}/projects/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_project_columns(
        self, owner: str, repo: str, id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a project's columns.

        `GET /repos/{owner}/{repo}/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def repo_create_project_column(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a column in a project.

        `POST /repos/{owner}/{repo}/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def repo_move_project_columns(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Reorder a project's columns.

        `POST /repos/{owner}/{repo}/projects/{id}/columns/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_project_column(self, owner: str, repo: str, id: int, column_id: int) -> Any:
        """Get a project column.

        `GET /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_project_column(self, owner: str, repo: str, id: int, column_id: int) -> Any:
        """Delete a project column.

        `DELETE /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_project_column(
        self, owner: str, repo: str, id: int, column_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a project column.

        `PATCH /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def repo_set_default_project_column(
        self, owner: str, repo: str, id: int, column_id: int
    ) -> Any:
        """Set a project's default column.

        `POST /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_project_column_issues(
        self,
        owner: str,
        repo: str,
        id: int,
        column_id: int,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List the issues in a project column.

        `GET /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues`
        """
        raise NotImplementedError

    @capability()
    def repo_add_issue_to_project_column(
        self, owner: str, repo: str, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Add an issue to a project column.

        `POST /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_remove_issue_from_project_column(
        self, owner: str, repo: str, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Remove an issue from a project column.

        `DELETE /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability()
    def repo_move_project_issue(
        self, owner: str, repo: str, id: int, issue_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Move an issue between a project's columns.

        `POST /repos/{owner}/{repo}/projects/{id}/issues/{issue_id}/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_pull_requests(
        self,
        owner: str,
        repo: str,
        base_branch: str | None = None,
        state: str | None = None,
        sort: str | None = None,
        milestone: int | None = None,
        labels: list[int] | None = None,
        poster: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repo's pull requests.

        `GET /repos/{owner}/{repo}/pulls`
        """
        raise NotImplementedError

    @capability()
    def repo_create_pull_request(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a pull request.

        `POST /repos/{owner}/{repo}/pulls`
        """
        raise NotImplementedError

    @capability()
    def repo_resolve_pull_review_comment(self, owner: str, repo: str, id: int) -> Any:
        """Resolve a pull request review comment.

        `POST /repos/{owner}/{repo}/pulls/comments/{id}/resolve`
        """
        raise NotImplementedError

    @capability()
    def repo_unresolve_pull_review_comment(self, owner: str, repo: str, id: int) -> Any:
        """Unresolve a pull request review comment.

        `POST /repos/{owner}/{repo}/pulls/comments/{id}/unresolve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_pinned_pull_requests(self, owner: str, repo: str) -> Any:
        """List a repo's pinned pull requests.

        `GET /repos/{owner}/{repo}/pulls/pinned`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_request_by_base_head(
        self, owner: str, repo: str, base: str, head: str
    ) -> Any:
        """Get a pull request by base and head.

        `GET /repos/{owner}/{repo}/pulls/{base}/{head}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_request(self, owner: str, repo: str, index: int) -> Any:
        """Get a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_pull_request(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a pull request. If using deadline only the date will be taken into account, and time of day ignored.

        `PATCH /repos/{owner}/{repo}/pulls/{index}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_download_pull_diff_or_patch(
        self, owner: str, repo: str, index: int, diff_type: str, binary: bool | None = None
    ) -> Any:
        """Get a pull request diff or patch.

        `GET /repos/{owner}/{repo}/pulls/{index}.{diffType}`
        """
        raise NotImplementedError

    @capability()
    def repo_create_pull_review_comment_reply(
        self, owner: str, repo: str, index: int, id: int, body: dict[str, Any]
    ) -> Any:
        """Reply to a pull request review comment.

        `POST /repos/{owner}/{repo}/pulls/{index}/comments/{id}/replies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_request_commits(
        self,
        owner: str,
        repo: str,
        index: int,
        page: int | None = None,
        limit: int | None = None,
        verification: bool | None = None,
        files: bool | None = None,
    ) -> Any:
        """Get commits for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_request_files(
        self,
        owner: str,
        repo: str,
        index: int,
        skip_to: str | None = None,
        whitespace: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get changed files for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}/files`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_pull_request_is_merged(self, owner: str, repo: str, index: int) -> Any:
        """Check if a pull request has been merged.

        `GET /repos/{owner}/{repo}/pulls/{index}/merge`
        """
        raise NotImplementedError

    @capability()
    def repo_merge_pull_request(
        self, owner: str, repo: str, index: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Merge a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/merge`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_cancel_scheduled_auto_merge(self, owner: str, repo: str, index: int) -> Any:
        """Cancel the scheduled auto merge for the given pull request.

        `DELETE /repos/{owner}/{repo}/pulls/{index}/merge`
        """
        raise NotImplementedError

    @capability()
    def repo_create_pull_review_requests(
        self, owner: str, repo: str, index: int, body: dict[str, Any]
    ) -> Any:
        """create review requests for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_pull_review_requests(
        self, owner: str, repo: str, index: int, body: dict[str, Any]
    ) -> Any:
        """cancel review requests for a pull request.

        `DELETE /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_pull_reviews(
        self, owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List all reviews for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}/reviews`
        """
        raise NotImplementedError

    @capability()
    def repo_create_pull_review(
        self, owner: str, repo: str, index: int, body: dict[str, Any]
    ) -> Any:
        """Create a review to a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/reviews`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_review(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Get a specific review for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_submit_pull_review(
        self, owner: str, repo: str, index: int, id: int, body: dict[str, Any]
    ) -> Any:
        """Submit a pending review to a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_pull_review(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Delete a specific review from a pull request.

        `DELETE /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_pull_review_comments(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Get a specific review for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments`
        """
        raise NotImplementedError

    @capability()
    def repo_dismiss_pull_review(
        self, owner: str, repo: str, index: int, id: int, body: dict[str, Any]
    ) -> Any:
        """Dismiss a review for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/dismissals`
        """
        raise NotImplementedError

    @capability()
    def repo_un_dismiss_pull_review(self, owner: str, repo: str, index: int, id: int) -> Any:
        """Cancel to dismiss a review for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/undismissals`
        """
        raise NotImplementedError

    @capability()
    def repo_update_pull_request(
        self, owner: str, repo: str, index: int, style: str | None = None
    ) -> Any:
        """Merge PR's baseBranch into headBranch.

        `POST /repos/{owner}/{repo}/pulls/{index}/update`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_push_mirrors(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get all push mirrors of the repository.

        `GET /repos/{owner}/{repo}/push_mirrors`
        """
        raise NotImplementedError

    @capability()
    def repo_add_push_mirror(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """add a push mirror to the repository.

        `POST /repos/{owner}/{repo}/push_mirrors`
        """
        raise NotImplementedError

    @capability()
    def repo_push_mirror_sync(self, owner: str, repo: str) -> Any:
        """Sync all push mirrored repository.

        `POST /repos/{owner}/{repo}/push_mirrors-sync`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_push_mirror_by_remote_name(self, owner: str, repo: str, name: str) -> Any:
        """Get push mirror of the repository by remoteName.

        `GET /repos/{owner}/{repo}/push_mirrors/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_push_mirror(self, owner: str, repo: str, name: str) -> Any:
        """deletes a push mirror from a repository by remoteName.

        `DELETE /repos/{owner}/{repo}/push_mirrors/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_raw_file(
        self, owner: str, repo: str, filepath: str, ref: str | None = None
    ) -> Any:
        """Get a file from a repository.

        `GET /repos/{owner}/{repo}/raw/{filepath}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_releases(
        self,
        owner: str,
        repo: str,
        draft: bool | None = None,
        pre_release: bool | None = None,
        tag_filter: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repo's releases.

        `GET /repos/{owner}/{repo}/releases`
        """
        raise NotImplementedError

    @capability()
    def repo_create_release(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a release.

        `POST /repos/{owner}/{repo}/releases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_latest_release(self, owner: str, repo: str) -> Any:
        """Gets the most recent non-prerelease, non-draft release of a repository, sorted by created_at.

        `GET /repos/{owner}/{repo}/releases/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_release_by_tag(self, owner: str, repo: str, tag: str) -> Any:
        """Get a release by tag name.

        `GET /repos/{owner}/{repo}/releases/tags/{tag}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_release_by_tag(self, owner: str, repo: str, tag: str) -> Any:
        """Delete a release by tag name.

        `DELETE /repos/{owner}/{repo}/releases/tags/{tag}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_release(self, owner: str, repo: str, id: int) -> Any:
        """Get a release.

        `GET /repos/{owner}/{repo}/releases/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_release(self, owner: str, repo: str, id: int) -> Any:
        """Delete a release.

        `DELETE /repos/{owner}/{repo}/releases/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_release(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a release.

        `PATCH /repos/{owner}/{repo}/releases/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_release_attachments(self, owner: str, repo: str, id: int) -> Any:
        """List release's attachments.

        `GET /repos/{owner}/{repo}/releases/{id}/assets`
        """
        raise NotImplementedError

    @capability()
    def repo_create_release_attachment(
        self,
        owner: str,
        repo: str,
        id: int,
        name: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create a release attachment.

        `POST /repos/{owner}/{repo}/releases/{id}/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_release_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int
    ) -> Any:
        """Get a release attachment.

        `GET /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_release_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int
    ) -> Any:
        """Delete a release attachment.

        `DELETE /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_release_attachment(
        self, owner: str, repo: str, id: int, attachment_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a release attachment.

        `PATCH /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_reviewers(self, owner: str, repo: str) -> Any:
        """Return all users that can be requested to review in this repo.

        `GET /repos/{owner}/{repo}/reviewers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_signing_key(self, owner: str, repo: str) -> Any:
        """Get signing-key.gpg for given repository.

        `GET /repos/{owner}/{repo}/signing-key.gpg`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_signing_key_ssh(self, owner: str, repo: str) -> Any:
        """Get signing-key.pub for given repository.

        `GET /repos/{owner}/{repo}/signing-key.pub`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_stargazers(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repo's stargazers.

        `GET /repos/{owner}/{repo}/stargazers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_statuses(
        self,
        owner: str,
        repo: str,
        sha: str,
        sort: str | None = None,
        state: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a commit's statuses.

        `GET /repos/{owner}/{repo}/statuses/{sha}`
        """
        raise NotImplementedError

    @capability()
    def repo_create_status(
        self, owner: str, repo: str, sha: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a commit status.

        `POST /repos/{owner}/{repo}/statuses/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_subscribers(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repo's watchers.

        `GET /repos/{owner}/{repo}/subscribers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_check_subscription(self, owner: str, repo: str) -> Any:
        """Check if the current user is watching a repo.

        `GET /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_put_subscription(self, owner: str, repo: str) -> Any:
        """Watch a repo.

        `PUT /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_subscription(self, owner: str, repo: str) -> Any:
        """Unwatch a repo.

        `DELETE /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_tag_protection(self, owner: str, repo: str) -> Any:
        """List tag protections for a repository.

        `GET /repos/{owner}/{repo}/tag_protections`
        """
        raise NotImplementedError

    @capability()
    def repo_create_tag_protection(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a tag protections for a repository.

        `POST /repos/{owner}/{repo}/tag_protections`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_tag_protection(self, owner: str, repo: str, id: int) -> Any:
        """Get a specific tag protection for the repository.

        `GET /repos/{owner}/{repo}/tag_protections/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_tag_protection(self, owner: str, repo: str, id: int) -> Any:
        """Delete a specific tag protection for the repository.

        `DELETE /repos/{owner}/{repo}/tag_protections/{id}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_tag_protection(
        self, owner: str, repo: str, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a tag protections for a repository. Only fields that are set will be changed.

        `PATCH /repos/{owner}/{repo}/tag_protections/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_tags(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a repository's tags.

        `GET /repos/{owner}/{repo}/tags`
        """
        raise NotImplementedError

    @capability()
    def repo_create_tag(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a new git tag in a repository.

        `POST /repos/{owner}/{repo}/tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_tag(self, owner: str, repo: str, tag: str) -> Any:
        """Get the tag of a repository by tag name.

        `GET /repos/{owner}/{repo}/tags/{tag}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_tag(self, owner: str, repo: str, tag: str) -> Any:
        """Delete a repository's tag by name.

        `DELETE /repos/{owner}/{repo}/tags/{tag}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_teams(self, owner: str, repo: str) -> Any:
        """List a repository's teams.

        `GET /repos/{owner}/{repo}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_check_team(self, owner: str, repo: str, team: str) -> Any:
        """Check if a team is assigned to a repository.

        `GET /repos/{owner}/{repo}/teams/{team}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_add_team(self, owner: str, repo: str, team: str) -> Any:
        """Add a team to a repository.

        `PUT /repos/{owner}/{repo}/teams/{team}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_team(self, owner: str, repo: str, team: str) -> Any:
        """Delete a team from a repository.

        `DELETE /repos/{owner}/{repo}/teams/{team}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_tracked_times(
        self,
        owner: str,
        repo: str,
        user: str | None = None,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a repo's tracked times.

        `GET /repos/{owner}/{repo}/times`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_tracked_times(self, owner: str, repo: str, user: str) -> Any:
        """List a user's tracked times in a repo. Deprecated.

        `GET /repos/{owner}/{repo}/times/{user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_list_topics(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get list of topics that a repository has.

        `GET /repos/{owner}/{repo}/topics`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_update_topics(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Replace list of topics for a repository.

        `PUT /repos/{owner}/{repo}/topics`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_add_topic(self, owner: str, repo: str, topic: str) -> Any:
        """Add a topic to a repository.

        `PUT /repos/{owner}/{repo}/topics/{topic}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_topic(self, owner: str, repo: str, topic: str) -> Any:
        """Delete a topic from a repository.

        `DELETE /repos/{owner}/{repo}/topics/{topic}`
        """
        raise NotImplementedError

    @capability()
    def repo_transfer(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Transfer a repo ownership.

        `POST /repos/{owner}/{repo}/transfer`
        """
        raise NotImplementedError

    @capability()
    def accept_repo_transfer(self, owner: str, repo: str) -> Any:
        """Accept a repo transfer.

        `POST /repos/{owner}/{repo}/transfer/accept`
        """
        raise NotImplementedError

    @capability()
    def reject_repo_transfer(self, owner: str, repo: str) -> Any:
        """Reject a repo transfer.

        `POST /repos/{owner}/{repo}/transfer/reject`
        """
        raise NotImplementedError

    @capability()
    def repo_create_wiki_page(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a wiki page.

        `POST /repos/{owner}/{repo}/wiki/new`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_wiki_page(self, owner: str, repo: str, page_name: str) -> Any:
        """Get a wiki page.

        `GET /repos/{owner}/{repo}/wiki/page/{pageName}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_delete_wiki_page(self, owner: str, repo: str, page_name: str) -> Any:
        """Delete a wiki page.

        `DELETE /repos/{owner}/{repo}/wiki/page/{pageName}`
        """
        raise NotImplementedError

    @capability()
    def repo_edit_wiki_page(
        self, owner: str, repo: str, page_name: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a wiki page.

        `PATCH /repos/{owner}/{repo}/wiki/page/{pageName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_wiki_pages(
        self, owner: str, repo: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """Get all wiki pages.

        `GET /repos/{owner}/{repo}/wiki/pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_wiki_page_revisions(
        self, owner: str, repo: str, page_name: str, page: int | None = None
    ) -> Any:
        """Get revisions of a wiki page.

        `GET /repos/{owner}/{repo}/wiki/revisions/{pageName}`
        """
        raise NotImplementedError

    @capability()
    def generate_repo(
        self, template_owner: str, template_repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a repository using a template.

        `POST /repos/{template_owner}/{template_repo}/generate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_get_by_id(self, id: int) -> Any:
        """Get a repository by id.

        `GET /repositories/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_general_api_settings(self) -> Any:
        """Get instance's global settings for api.

        `GET /settings/api`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_general_attachment_settings(self) -> Any:
        """Get instance's global settings for Attachment.

        `GET /settings/attachment`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_general_repository_settings(self) -> Any:
        """Get instance's global settings for repositories.

        `GET /settings/repository`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_general_ui_settings(self) -> Any:
        """Get instance's global settings for ui.

        `GET /settings/ui`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_signing_key(self) -> Any:
        """Get default signing-key.gpg.

        `GET /signing-key.gpg`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_signing_key_ssh(self) -> Any:
        """Get default signing-key.pub.

        `GET /signing-key.pub`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_team(self, id: int) -> Any:
        """Get a team.

        `GET /teams/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_delete_team(self, id: int) -> Any:
        """Delete a team.

        `DELETE /teams/{id}`
        """
        raise NotImplementedError

    @capability()
    def org_edit_team(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Edit a team.

        `PATCH /teams/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_team_activity_feeds(
        self, id: int, date: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a team's activity feeds.

        `GET /teams/{id}/activities/feeds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_team_members(
        self, id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a team's members.

        `GET /teams/{id}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_team_member(self, id: int, username: str) -> Any:
        """List a particular member of team.

        `GET /teams/{id}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_add_team_member(self, id: int, username: str) -> Any:
        """Add a team member.

        `PUT /teams/{id}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_remove_team_member(self, id: int, username: str) -> Any:
        """Remove a team member.

        `DELETE /teams/{id}/members/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_team_repos(
        self, id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a team's repos.

        `GET /teams/{id}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_team_repo(self, id: int, org: str, repo: str) -> Any:
        """List a particular repo of team.

        `GET /teams/{id}/repos/{org}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_add_team_repository(self, id: int, org: str, repo: str) -> Any:
        """Add a repository to a team.

        `PUT /teams/{id}/repos/{org}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def org_remove_team_repository(self, id: int, org: str, repo: str) -> Any:
        """Remove a repository from a team.

        `DELETE /teams/{id}/repos/{org}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_current_token(self) -> Any:
        """Get the currently authenticated token.

        `GET /token`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_current_token(self) -> Any:
        """Delete the currently authenticated token.

        `DELETE /token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def topic_search(self, q: str, page: int | None = None, limit: int | None = None) -> Any:
        """search topics via keyword.

        `GET /topics/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_current(self) -> Any:
        """Get the authenticated user.

        `GET /user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_workflow_jobs(
        self,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        order: str | None = None,
    ) -> Any:
        """Get workflow jobs.

        `GET /user/actions/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_runners(self, disabled: bool | None = None) -> Any:
        """Get user-level runners.

        `GET /user/actions/runners`
        """
        raise NotImplementedError

    @capability()
    def user_create_runner_registration_token(self) -> Any:
        """Get a user's actions runner registration token.

        `POST /user/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_runner(self, runner_id: str) -> Any:
        """Get a user-level runner.

        `GET /user/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_runner(self, runner_id: str) -> Any:
        """Delete a user-level runner.

        `DELETE /user/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability()
    def update_user_runner(self, runner_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update a user-level runner.

        `PATCH /user/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_workflow_runs(
        self,
        event: str | None = None,
        branch: str | None = None,
        status: str | None = None,
        actor: str | None = None,
        head_sha: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get workflow runs.

        `GET /user/actions/runs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_user_secret(self, secretname: str, body: dict[str, Any] | None = None) -> Any:
        """Create or Update a secret value in a user scope.

        `PUT /user/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_secret(self, secretname: str) -> Any:
        """Delete a secret in a user scope.

        `DELETE /user/actions/secrets/{secretname}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_variables_list(self, page: int | None = None, limit: int | None = None) -> Any:
        """Get the user-level list of variables which is created by current doer.

        `GET /user/actions/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_variable(self, variablename: str) -> Any:
        """Get a user-level variable which is created by current doer.

        `GET /user/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_user_variable(self, variablename: str, body: dict[str, Any] | None = None) -> Any:
        """Update a user-level variable which is created by current doer.

        `PUT /user/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability()
    def create_user_variable(self, variablename: str, body: dict[str, Any] | None = None) -> Any:
        """Create a user-level variable.

        `POST /user/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_variable(self, variablename: str) -> Any:
        """Delete a user-level variable which is created by current doer.

        `DELETE /user/actions/variables/{variablename}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_oauth2_application(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the authenticated user's oauth2 applications.

        `GET /user/applications/oauth2`
        """
        raise NotImplementedError

    @capability()
    def user_create_o_auth2_application(self, body: dict[str, Any]) -> Any:
        """creates a new OAuth2 application.

        `POST /user/applications/oauth2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_o_auth2_application(self, id: int) -> Any:
        """get an OAuth2 Application.

        `GET /user/applications/oauth2/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_delete_o_auth2_application(self, id: int) -> Any:
        """delete an OAuth2 Application.

        `DELETE /user/applications/oauth2/{id}`
        """
        raise NotImplementedError

    @capability()
    def user_update_o_auth2_application(self, id: int, body: dict[str, Any]) -> Any:
        """update an OAuth2 Application, this includes regenerating the client secret.

        `PATCH /user/applications/oauth2/{id}`
        """
        raise NotImplementedError

    @capability()
    def user_update_avatar(self, body: dict[str, Any] | None = None) -> Any:
        """Update Avatar.

        `POST /user/avatar`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_delete_avatar(self) -> Any:
        """Delete Avatar.

        `DELETE /user/avatar`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_blocks(self, page: int | None = None, limit: int | None = None) -> Any:
        """List users blocked by the authenticated user.

        `GET /user/blocks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_check_user_block(self, username: str) -> Any:
        """Check if a user is blocked by the authenticated user.

        `GET /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_block_user(self, username: str, note: str | None = None) -> Any:
        """Block a user.

        `PUT /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_unblock_user(self, username: str) -> Any:
        """Unblock a user.

        `DELETE /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_emails(self) -> Any:
        """List the authenticated user's email addresses.

        `GET /user/emails`
        """
        raise NotImplementedError

    @capability()
    def user_add_email(self, body: dict[str, Any] | None = None) -> Any:
        """Add email addresses.

        `POST /user/emails`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_delete_email(self, body: dict[str, Any] | None = None) -> Any:
        """Delete email addresses.

        `DELETE /user/emails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_followers(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the authenticated user's followers.

        `GET /user/followers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_following(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the users that the authenticated user is following.

        `GET /user/following`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_check_following(self, username: str) -> Any:
        """Check whether a user is followed by the authenticated user.

        `GET /user/following/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_put_follow(self, username: str) -> Any:
        """Follow a user.

        `PUT /user/following/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_follow(self, username: str) -> Any:
        """Unfollow a user.

        `DELETE /user/following/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_verification_token(self) -> Any:
        """Get a Token to verify.

        `GET /user/gpg_key_token`
        """
        raise NotImplementedError

    @capability()
    def user_verify_gpg_key(self) -> Any:
        """Verify a GPG key.

        `POST /user/gpg_key_verify`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_gpg_keys(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the authenticated user's GPG keys.

        `GET /user/gpg_keys`
        """
        raise NotImplementedError

    @capability()
    def user_current_post_gpg_key(self, body: dict[str, Any] | None = None) -> Any:
        """Create a GPG key.

        `POST /user/gpg_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_get_gpg_key(self, id: int) -> Any:
        """Get a GPG key.

        `GET /user/gpg_keys/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_gpg_key(self, id: int) -> Any:
        """Remove a GPG key.

        `DELETE /user/gpg_keys/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_hooks(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the authenticated user's webhooks.

        `GET /user/hooks`
        """
        raise NotImplementedError

    @capability()
    def user_create_hook(self, body: dict[str, Any]) -> Any:
        """Create a hook.

        `POST /user/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_hook(self, id: int) -> Any:
        """Get a hook.

        `GET /user/hooks/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_delete_hook(self, id: int) -> Any:
        """Delete a hook.

        `DELETE /user/hooks/{id}`
        """
        raise NotImplementedError

    @capability()
    def user_edit_hook(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Update a hook.

        `PATCH /user/hooks/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_keys(
        self, fingerprint: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the authenticated user's public keys.

        `GET /user/keys`
        """
        raise NotImplementedError

    @capability()
    def user_current_post_key(self, body: dict[str, Any] | None = None) -> Any:
        """Create a public key.

        `POST /user/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_get_key(self, id: int) -> Any:
        """Get a public key.

        `GET /user/keys/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_key(self, id: int) -> Any:
        """Delete a public key.

        `DELETE /user/keys/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_current_user_orgs(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the current user's organizations.

        `GET /user/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_projects(
        self, state: str | None = None, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List your projects.

        `GET /user/projects`
        """
        raise NotImplementedError

    @capability()
    def user_current_create_project(self, body: dict[str, Any] | None = None) -> Any:
        """Create a project owned by the authenticated user.

        `POST /user/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_get_project(self, id: int) -> Any:
        """Get a project.

        `GET /user/projects/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_project(self, id: int) -> Any:
        """Delete a project.

        `DELETE /user/projects/{id}`
        """
        raise NotImplementedError

    @capability()
    def user_current_edit_project(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Edit a project.

        `PATCH /user/projects/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_project_columns(
        self, id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a project's columns.

        `GET /user/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def user_current_create_project_column(
        self, id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a column in a project.

        `POST /user/projects/{id}/columns`
        """
        raise NotImplementedError

    @capability()
    def user_current_move_project_columns(self, id: int, body: dict[str, Any] | None = None) -> Any:
        """Reorder a project's columns.

        `POST /user/projects/{id}/columns/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_get_project_column(self, id: int, column_id: int) -> Any:
        """Get a project column.

        `GET /user/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_project_column(self, id: int, column_id: int) -> Any:
        """Delete a project column.

        `DELETE /user/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def user_current_edit_project_column(
        self, id: int, column_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a project column.

        `PATCH /user/projects/{id}/columns/{column_id}`
        """
        raise NotImplementedError

    @capability()
    def user_current_set_default_project_column(self, id: int, column_id: int) -> Any:
        """Set a project's default column.

        `POST /user/projects/{id}/columns/{column_id}/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_project_column_issues(
        self, id: int, column_id: int, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the issues in a project column.

        `GET /user/projects/{id}/columns/{column_id}/issues`
        """
        raise NotImplementedError

    @capability()
    def user_current_add_issue_to_project_column(
        self, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Add an issue to a project column.

        `POST /user/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_remove_issue_from_project_column(
        self, id: int, column_id: int, issue_id: int
    ) -> Any:
        """Remove an issue from a project column.

        `DELETE /user/projects/{id}/columns/{column_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability()
    def user_current_move_project_issue(
        self, id: int, issue_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Move an issue between a project's columns.

        `POST /user/projects/{id}/issues/{issue_id}/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_repos(self, page: int | None = None, limit: int | None = None) -> Any:
        """List the repos that the authenticated user owns.

        `GET /user/repos`
        """
        raise NotImplementedError

    @capability()
    def create_current_user_repo(self, body: dict[str, Any] | None = None) -> Any:
        """Create a repository.

        `POST /user/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_settings(self) -> Any:
        """Get user settings.

        `GET /user/settings`
        """
        raise NotImplementedError

    @capability()
    def update_user_settings(self, body: dict[str, Any] | None = None) -> Any:
        """Update user settings.

        `PATCH /user/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_starred(self, page: int | None = None, limit: int | None = None) -> Any:
        """The repos that the authenticated user has starred.

        `GET /user/starred`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_check_starring(self, owner: str, repo: str) -> Any:
        """Whether the authenticated is starring the repo.

        `GET /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_put_star(self, owner: str, repo: str) -> Any:
        """Star the given repo.

        `PUT /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_current_delete_star(self, owner: str, repo: str) -> Any:
        """Unstar the given repo.

        `DELETE /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_stop_watches(self, page: int | None = None, limit: int | None = None) -> Any:
        """Get list of all existing stopwatches.

        `GET /user/stopwatches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_list_subscriptions(
        self, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List repositories watched by the authenticated user.

        `GET /user/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_teams(self, page: int | None = None, limit: int | None = None) -> Any:
        """List all the teams a user belongs to.

        `GET /user/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_current_tracked_times(
        self,
        page: int | None = None,
        limit: int | None = None,
        since: str | None = None,
        before: str | None = None,
    ) -> Any:
        """List the current user's tracked times.

        `GET /user/times`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_search(
        self,
        q: str | None = None,
        uid: int | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """Search for users.

        `GET /users/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get(self, username: str) -> Any:
        """Get a user.

        `GET /users/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_activity_feeds(
        self,
        username: str,
        only_performed_by: bool | None = None,
        date: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a user's activity feeds.

        `GET /users/{username}/activities/feeds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_followers(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the given user's followers.

        `GET /users/{username}/followers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_following(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the users that the given user is following.

        `GET /users/{username}/following`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_check_following(self, username: str, target: str) -> Any:
        """Check if one user is following another user.

        `GET /users/{username}/following/{target}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_gpg_keys(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the given user's GPG keys.

        `GET /users/{username}/gpg_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_heatmap_data(self, username: str) -> Any:
        """Get a user's heatmap.

        `GET /users/{username}/heatmap`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_keys(
        self,
        username: str,
        fingerprint: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List the given user's public keys.

        `GET /users/{username}/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_list_user_orgs(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List a user's organizations.

        `GET /users/{username}/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def org_get_user_permissions(self, username: str, org: str) -> Any:
        """Get user permissions in organization.

        `GET /users/{username}/orgs/{org}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_projects(
        self,
        username: str,
        state: str | None = None,
        page: int | None = None,
        limit: int | None = None,
    ) -> Any:
        """List a user's projects.

        `GET /users/{username}/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_repos(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the repos owned by the given user.

        `GET /users/{username}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_starred(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """The repos that the given user has starred.

        `GET /users/{username}/starred`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_list_subscriptions(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the repositories watched by a user.

        `GET /users/{username}/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def user_get_tokens(
        self, username: str, page: int | None = None, limit: int | None = None
    ) -> Any:
        """List the authenticated user's access tokens.

        `GET /users/{username}/tokens`
        """
        raise NotImplementedError

    @capability()
    def user_create_token(self, username: str, body: dict[str, Any] | None = None) -> Any:
        """Create an access token.

        `POST /users/{username}/tokens`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def user_delete_access_token(self, username: str, token: str) -> Any:
        """delete an access token.

        `DELETE /users/{username}/tokens/{token}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_version(self) -> Any:
        """Returns the version of the Gitea application.

        `GET /version`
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
