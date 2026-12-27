# Driver `gitea`

Gitea API.

Package `skein-drivers-gitea` · interface 1

## About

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

## Capabilities

### `list_admin_workflow_jobs(status: str | None = None, page: int | None = None, limit: int | None = None, sort: str | None = None, order: str | None = None) -> Any`

Lists all jobs.

`GET /admin/actions/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_runners(disabled: bool | None = None) -> Any`

Get all runners.

`GET /admin/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_create_runner_registration_token() -> Any`

Get a global actions runner registration token.

`POST /admin/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `get_admin_runner(runner_id: str) -> Any`

Get a global runner.

`GET /admin/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_admin_runner(runner_id: str) -> Any`

Delete a global runner.

`DELETE /admin/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_admin_runner(runner_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a global runner.

`PATCH /admin/actions/runners/{runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_admin_workflow_runs(event: str | None = None, branch: str | None = None, status: str | None = None, actor: str | None = None, head_sha: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Lists all runs.

`GET /admin/actions/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_cron_list(page: int | None = None, limit: int | None = None) -> Any`

List cron tasks.

`GET /admin/cron`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_cron_run(task: str) -> Any`

Run cron task.

`POST /admin/cron/{task}`

- Flags: neither
- A step that uses it is safe: no

### `admin_get_all_emails(page: int | None = None, limit: int | None = None) -> Any`

List all emails.

`GET /admin/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_search_emails(q: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Search all emails.

`GET /admin/emails/search`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_list_hooks(page: int | None = None, limit: int | None = None, type: str | None = None) -> Any`

List system's webhooks.

`GET /admin/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_create_hook(body: dict[str, typing.Any]) -> Any`

Create a hook.

`POST /admin/hooks`

- Flags: neither
- A step that uses it is safe: no

### `admin_get_hook(id: int) -> Any`

Get a hook.

`GET /admin/hooks/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_delete_hook(id: int) -> Any`

Delete a hook.

`DELETE /admin/hooks/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `admin_edit_hook(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a hook.

`PATCH /admin/hooks/{id}`

- Flags: neither
- A step that uses it is safe: no

### `admin_get_all_orgs(page: int | None = None, limit: int | None = None) -> Any`

List all organizations.

`GET /admin/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_list_packages(page: int | None = None, limit: int | None = None, type: str | None = None, q: str | None = None) -> Any`

List all packages.

`GET /admin/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_unadopted_list(page: int | None = None, limit: int | None = None, query: str | None = None) -> Any`

List unadopted repositories.

`GET /admin/unadopted`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_adopt_repository(owner: str, repo: str) -> Any`

Adopt unadopted files as a repository.

`POST /admin/unadopted/{owner}/{repo}`

- Flags: neither
- A step that uses it is safe: no

### `admin_delete_unadopted_repository(owner: str, repo: str) -> Any`

Delete unadopted files.

`DELETE /admin/unadopted/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `admin_search_users(source_id: int | None = None, login_name: str | None = None, page: int | None = None, limit: int | None = None, sort: str | None = None, order: str | None = None, q: str | None = None, visibility: str | None = None, is_active: bool | None = None, is_admin: bool | None = None, is_restricted: bool | None = None, is_2fa_enabled: bool | None = None, is_prohibit_login: bool | None = None) -> Any`

Search users according filter conditions.

`GET /admin/users`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_create_user(body: dict[str, typing.Any] | None = None) -> Any`

Create a user.

`POST /admin/users`

- Flags: neither
- A step that uses it is safe: no

### `admin_delete_user(username: str, purge: bool | None = None) -> Any`

Delete a user.

`DELETE /admin/users/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `admin_edit_user(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit an existing user.

`PATCH /admin/users/{username}`

- Flags: neither
- A step that uses it is safe: no

### `admin_list_user_badges(username: str) -> Any`

List a user's badges.

`GET /admin/users/{username}/badges`

- Flags: read-only
- A step that uses it is safe: yes

### `admin_add_user_badges(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a badge to a user.

`POST /admin/users/{username}/badges`

- Flags: neither
- A step that uses it is safe: no

### `admin_delete_user_badges(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Remove a badge from a user.

`DELETE /admin/users/{username}/badges`

- Flags: idempotent
- A step that uses it is safe: yes

### `admin_create_public_key(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a public key on behalf of a user.

`POST /admin/users/{username}/keys`

- Flags: neither
- A step that uses it is safe: no

### `admin_delete_user_public_key(username: str, id: int) -> Any`

Delete a user's public key.

`DELETE /admin/users/{username}/keys/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `admin_create_org(username: str, body: dict[str, typing.Any]) -> Any`

Create an organization.

`POST /admin/users/{username}/orgs`

- Flags: neither
- A step that uses it is safe: no

### `admin_rename_user(username: str, body: dict[str, typing.Any]) -> Any`

Rename a user.

`POST /admin/users/{username}/rename`

- Flags: neither
- A step that uses it is safe: no

### `admin_create_repo(username: str, body: dict[str, typing.Any]) -> Any`

Create a repository on behalf of a user.

`POST /admin/users/{username}/repos`

- Flags: neither
- A step that uses it is safe: no

### `list_gitignores_templates() -> Any`

Returns a list of all gitignore templates.

`GET /gitignore/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `get_gitignore_template_info(name: str) -> Any`

Returns information about a gitignore template.

`GET /gitignore/templates/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_label_templates() -> Any`

Returns a list of all label templates.

`GET /label/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `get_label_template_info(name: str) -> Any`

Returns all labels in a template.

`GET /label/templates/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_license_templates() -> Any`

Returns a list of all license templates.

`GET /licenses`

- Flags: read-only
- A step that uses it is safe: yes

### `get_license_template_info(name: str) -> Any`

Returns information about a license template.

`GET /licenses/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `render_markdown(body: dict[str, typing.Any] | None = None) -> Any`

Render a markdown document as HTML.

`POST /markdown`

- Flags: neither
- A step that uses it is safe: no

### `render_markdown_raw(body: bytes | str) -> Any`

Render raw markdown as HTML.

`POST /markdown/raw`

- Flags: neither
- A step that uses it is safe: no

### `render_markup(body: dict[str, typing.Any] | None = None) -> Any`

Render a markup document as HTML.

`POST /markup`

- Flags: neither
- A step that uses it is safe: no

### `notify_get_list(all: bool | None = None, status_types: list[str] | None = None, subject_type: list[str] | None = None, since: str | None = None, before: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List users's notification threads.

`GET /notifications`

- Flags: read-only
- A step that uses it is safe: yes

### `notify_read_list(last_read_at: str | None = None, all: str | None = None, status_types: list[str] | None = None, to_status: str | None = None) -> Any`

Mark notification threads as read, pinned or unread.

`PUT /notifications`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `notify_new_available() -> Any`

Check if unread notifications exist.

`GET /notifications/new`

- Flags: read-only
- A step that uses it is safe: yes

### `notify_get_thread(id: str) -> Any`

Get notification thread by ID.

`GET /notifications/threads/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `notify_read_thread(id: str, to_status: str | None = None) -> Any`

Mark notification thread as read by ID.

`PATCH /notifications/threads/{id}`

- Flags: neither
- A step that uses it is safe: no

### `create_org_repo_deprecated(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository in an organization. Deprecated.

`POST /org/{org}/repos`

- Flags: neither
- A step that uses it is safe: no

### `org_get_all(page: int | None = None, limit: int | None = None) -> Any`

Get list of organizations.

`GET /orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create(body: dict[str, typing.Any]) -> Any`

Create an organization.

`POST /orgs`

- Flags: neither
- A step that uses it is safe: no

### `org_get(org: str) -> Any`

Get an organization.

`GET /orgs/{org}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete(org: str) -> Any`

Delete an organization.

`DELETE /orgs/{org}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit(org: str, body: dict[str, typing.Any]) -> Any`

Edit an organization.

`PATCH /orgs/{org}`

- Flags: neither
- A step that uses it is safe: no

### `get_org_workflow_jobs(org: str, status: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get org-level workflow jobs.

`GET /orgs/{org}/actions/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_org_runners(org: str, disabled: bool | None = None) -> Any`

Get org-level runners.

`GET /orgs/{org}/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_runner_registration_token(org: str) -> Any`

Get an organization's actions runner registration token.

`POST /orgs/{org}/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `get_org_runner(org: str, runner_id: str) -> Any`

Get an org-level runner.

`GET /orgs/{org}/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_org_runner(org: str, runner_id: str) -> Any`

Delete an org-level runner.

`DELETE /orgs/{org}/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_org_runner(org: str, runner_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an org-level runner.

`PATCH /orgs/{org}/actions/runners/{runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_org_workflow_runs(org: str, event: str | None = None, branch: str | None = None, status: str | None = None, actor: str | None = None, head_sha: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get org-level workflow runs.

`GET /orgs/{org}/actions/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `org_list_actions_secrets(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's actions secrets.

`GET /orgs/{org}/actions/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_secret(org: str, secretname: str, body: dict[str, typing.Any] | None = None) -> Any`

Create or Update a secret value in an organization.

`PUT /orgs/{org}/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_org_secret(org: str, secretname: str) -> Any`

Delete a secret in an organization.

`DELETE /orgs/{org}/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_org_variables_list(org: str, page: int | None = None, limit: int | None = None) -> Any`

Get an org-level variables list.

`GET /orgs/{org}/actions/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `get_org_variable(org: str, variablename: str) -> Any`

Get an org-level variable.

`GET /orgs/{org}/actions/variables/{variablename}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_variable(org: str, variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an org-level variable.

`PUT /orgs/{org}/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_org_variable(org: str, variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an org-level variable.

`POST /orgs/{org}/actions/variables/{variablename}`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_variable(org: str, variablename: str) -> Any`

Delete an org-level variable.

`DELETE /orgs/{org}/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_activity_feeds(org: str, date: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List an organization's activity feeds.

`GET /orgs/{org}/activities/feeds`

- Flags: read-only
- A step that uses it is safe: yes

### `org_update_avatar(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Update Avatar.

`POST /orgs/{org}/avatar`

- Flags: neither
- A step that uses it is safe: no

### `org_delete_avatar(org: str) -> Any`

Delete Avatar.

`DELETE /orgs/{org}/avatar`

- Flags: idempotent
- A step that uses it is safe: yes

### `organization_list_blocks(org: str, page: int | None = None, limit: int | None = None) -> Any`

List users blocked by the organization.

`GET /orgs/{org}/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `organization_check_user_block(org: str, username: str) -> Any`

Check if a user is blocked by the organization.

`GET /orgs/{org}/blocks/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `organization_block_user(org: str, username: str, note: str | None = None) -> Any`

Block a user.

`PUT /orgs/{org}/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `organization_unblock_user(org: str, username: str) -> Any`

Unblock a user.

`DELETE /orgs/{org}/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_hooks(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's webhooks.

`GET /orgs/{org}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_hook(org: str, body: dict[str, typing.Any]) -> Any`

Create a hook.

`POST /orgs/{org}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `org_get_hook(org: str, id: int) -> Any`

Get a hook.

`GET /orgs/{org}/hooks/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_hook(org: str, id: int) -> Any`

Delete a hook.

`DELETE /orgs/{org}/hooks/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit_hook(org: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a hook.

`PATCH /orgs/{org}/hooks/{id}`

- Flags: neither
- A step that uses it is safe: no

### `org_list_labels(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's labels.

`GET /orgs/{org}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_label(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a label for an organization.

`POST /orgs/{org}/labels`

- Flags: neither
- A step that uses it is safe: no

### `org_get_label(org: str, id: int) -> Any`

Get a single label.

`GET /orgs/{org}/labels/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_label(org: str, id: int) -> Any`

Delete a label.

`DELETE /orgs/{org}/labels/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit_label(org: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a label.

`PATCH /orgs/{org}/labels/{id}`

- Flags: neither
- A step that uses it is safe: no

### `org_list_members(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's members.

`GET /orgs/{org}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `org_is_member(org: str, username: str) -> Any`

Check if a user is a member of an organization.

`GET /orgs/{org}/members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_member(org: str, username: str) -> Any`

Remove a member from an organization.

`DELETE /orgs/{org}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_projects(org: str, state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List an organization's projects.

`GET /orgs/{org}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_project(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a project owned by an organization.

`POST /orgs/{org}/projects`

- Flags: neither
- A step that uses it is safe: no

### `org_get_project(org: str, id: int) -> Any`

Get a project.

`GET /orgs/{org}/projects/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_project(org: str, id: int) -> Any`

Delete a project.

`DELETE /orgs/{org}/projects/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit_project(org: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project.

`PATCH /orgs/{org}/projects/{id}`

- Flags: neither
- A step that uses it is safe: no

### `org_list_project_columns(org: str, id: int, page: int | None = None, limit: int | None = None) -> Any`

List a project's columns.

`GET /orgs/{org}/projects/{id}/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_project_column(org: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a column in a project.

`POST /orgs/{org}/projects/{id}/columns`

- Flags: neither
- A step that uses it is safe: no

### `org_move_project_columns(org: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a project's columns.

`POST /orgs/{org}/projects/{id}/columns/move`

- Flags: neither
- A step that uses it is safe: no

### `org_get_project_column(org: str, id: int, column_id: int) -> Any`

Get a project column.

`GET /orgs/{org}/projects/{id}/columns/{column_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_project_column(org: str, id: int, column_id: int) -> Any`

Delete a project column.

`DELETE /orgs/{org}/projects/{id}/columns/{column_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit_project_column(org: str, id: int, column_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project column.

`PATCH /orgs/{org}/projects/{id}/columns/{column_id}`

- Flags: neither
- A step that uses it is safe: no

### `org_set_default_project_column(org: str, id: int, column_id: int) -> Any`

Set a project's default column.

`POST /orgs/{org}/projects/{id}/columns/{column_id}/default`

- Flags: neither
- A step that uses it is safe: no

### `org_list_project_column_issues(org: str, id: int, column_id: int, page: int | None = None, limit: int | None = None) -> Any`

List the issues in a project column.

`GET /orgs/{org}/projects/{id}/columns/{column_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `org_add_issue_to_project_column(org: str, id: int, column_id: int, issue_id: int) -> Any`

Add an issue to a project column.

`POST /orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: neither
- A step that uses it is safe: no

### `org_remove_issue_from_project_column(org: str, id: int, column_id: int, issue_id: int) -> Any`

Remove an issue from a project column.

`DELETE /orgs/{org}/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_move_project_issue(org: str, id: int, issue_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Move an issue between a project's columns.

`POST /orgs/{org}/projects/{id}/issues/{issue_id}/move`

- Flags: neither
- A step that uses it is safe: no

### `org_list_public_members(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's public members.

`GET /orgs/{org}/public_members`

- Flags: read-only
- A step that uses it is safe: yes

### `org_is_public_member(org: str, username: str) -> Any`

Check if a user is a public member of an organization.

`GET /orgs/{org}/public_members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_publicize_member(org: str, username: str) -> Any`

Publicize a user's membership.

`PUT /orgs/{org}/public_members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_conceal_member(org: str, username: str) -> Any`

Conceal a user's membership.

`DELETE /orgs/{org}/public_members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `rename_org(org: str, body: dict[str, typing.Any]) -> Any`

Rename an organization.

`POST /orgs/{org}/rename`

- Flags: neither
- A step that uses it is safe: no

### `org_list_repos(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's repos.

`GET /orgs/{org}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_repo(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository in an organization.

`POST /orgs/{org}/repos`

- Flags: neither
- A step that uses it is safe: no

### `org_delete_repos(org: str) -> Any`

Delete all repositories in an organization.

`DELETE /orgs/{org}/repos`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_teams(org: str, page: int | None = None, limit: int | None = None) -> Any`

List an organization's teams.

`GET /orgs/{org}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `org_create_team(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a team.

`POST /orgs/{org}/teams`

- Flags: neither
- A step that uses it is safe: no

### `team_search(org: str, q: str | None = None, include_desc: bool | None = None, page: int | None = None, limit: int | None = None) -> Any`

Search for teams within an organization.

`GET /orgs/{org}/teams/search`

- Flags: read-only
- A step that uses it is safe: yes

### `list_packages(owner: str, page: int | None = None, limit: int | None = None, type: str | None = None, q: str | None = None) -> Any`

Gets all packages of an owner.

`GET /packages/{owner}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_package_versions(owner: str, type: str, name: str, page: int | None = None, limit: int | None = None) -> Any`

Gets all versions of a package.

`GET /packages/{owner}/{type}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_package(owner: str, type: str, name: str) -> Any`

Delete a package.

`DELETE /packages/{owner}/{type}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_latest_package_version(owner: str, type: str, name: str) -> Any`

Gets the latest version of a package.

`GET /packages/{owner}/{type}/{name}/-/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `link_package(owner: str, type: str, name: str, repo_name: str) -> Any`

Link a package to a repository.

`POST /packages/{owner}/{type}/{name}/-/link/{repo_name}`

- Flags: neither
- A step that uses it is safe: no

### `unlink_package(owner: str, type: str, name: str) -> Any`

Unlink a package from a repository.

`POST /packages/{owner}/{type}/{name}/-/unlink`

- Flags: neither
- A step that uses it is safe: no

### `get_package(owner: str, type: str, name: str, version: str) -> Any`

Gets a package.

`GET /packages/{owner}/{type}/{name}/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_package_version(owner: str, type: str, name: str, version: str) -> Any`

Delete a package version.

`DELETE /packages/{owner}/{type}/{name}/{version}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_package_files(owner: str, type: str, name: str, version: str) -> Any`

Gets all files of a package.

`GET /packages/{owner}/{type}/{name}/{version}/files`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_search_issues(state: str | None = None, labels: str | None = None, milestones: str | None = None, q: str | None = None, type: str | None = None, since: str | None = None, before: str | None = None, assigned: bool | None = None, created: bool | None = None, mentioned: bool | None = None, review_requested: bool | None = None, reviewed: bool | None = None, owner: str | None = None, created_by: str | None = None, team: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Search for issues across the repositories that the user has access to.

`GET /repos/issues/search`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_migrate(body: dict[str, typing.Any] | None = None) -> Any`

Migrate a remote git repository.

`POST /repos/migrate`

- Flags: neither
- A step that uses it is safe: no

### `repo_search(q: str | None = None, topic: bool | None = None, include_desc: bool | None = None, uid: int | None = None, priority_owner_id: int | None = None, team_id: int | None = None, starred_by: int | None = None, private: bool | None = None, is_private: bool | None = None, template: bool | None = None, archived: bool | None = None, mode: str | None = None, exclusive: bool | None = None, sort: str | None = None, order: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Search for repositories.

`GET /repos/search`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get(owner: str, repo: str) -> Any`

Get a repository.

`GET /repos/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete(owner: str, repo: str) -> Any`

Delete a repository.

`DELETE /repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit a repository's properties. Only fields that are set will be changed.

`PATCH /repos/{owner}/{repo}`

- Flags: neither
- A step that uses it is safe: no

### `get_artifacts(owner: str, repo: str, name: str | None = None) -> Any`

Lists all artifacts for a repository.

`GET /repos/{owner}/{repo}/actions/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_artifact(owner: str, repo: str, artifact_id: str) -> Any`

Gets a specific artifact for a workflow run.

`GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_artifact(owner: str, repo: str, artifact_id: str) -> Any`

Deletes a specific artifact for a workflow run.

`DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `download_artifact(owner: str, repo: str, artifact_id: str) -> Any`

Downloads a specific artifact for a workflow run redirects to blob url.

`GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}/zip`

- Flags: read-only
- A step that uses it is safe: yes

### `list_workflow_jobs(owner: str, repo: str, status: str | None = None, page: int | None = None, limit: int | None = None, sort: str | None = None, order: str | None = None) -> Any`

Lists all jobs for a repository.

`GET /repos/{owner}/{repo}/actions/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workflow_job(owner: str, repo: str, job_id: str) -> Any`

Gets a specific workflow job for a workflow run.

`GET /repos/{owner}/{repo}/actions/jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `download_actions_run_job_logs(owner: str, repo: str, job_id: int) -> Any`

Downloads the job logs for a workflow run.

`GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repo_runners(owner: str, repo: str, disabled: bool | None = None) -> Any`

Get repo-level runners.

`GET /repos/{owner}/{repo}/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_runner_registration_token(owner: str, repo: str) -> Any`

Get a repository's actions runner registration token.

`POST /repos/{owner}/{repo}/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `get_repo_runner(owner: str, repo: str, runner_id: str) -> Any`

Get a repo-level runner.

`GET /repos/{owner}/{repo}/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repo_runner(owner: str, repo: str, runner_id: str) -> Any`

Delete a repo-level runner.

`DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_repo_runner(owner: str, repo: str, runner_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a repo-level runner.

`PATCH /repos/{owner}/{repo}/actions/runners/{runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_workflow_runs(owner: str, repo: str, event: str | None = None, branch: str | None = None, status: str | None = None, actor: str | None = None, head_sha: str | None = None, exclude_pull_requests: bool | None = None, page: int | None = None, limit: int | None = None) -> Any`

Lists all runs for a repository run.

`GET /repos/{owner}/{repo}/actions/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workflow_run(owner: str, repo: str, run: int) -> Any`

Gets a specific workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_action_run(owner: str, repo: str, run: int) -> Any`

Delete a workflow run.

`DELETE /repos/{owner}/{repo}/actions/runs/{run}`

- Flags: idempotent
- A step that uses it is safe: yes

### `approve_workflow_run(owner: str, repo: str, run: int) -> Any`

Approve a workflow run that requires approval.

`POST /repos/{owner}/{repo}/actions/runs/{run}/approve`

- Flags: neither
- A step that uses it is safe: no

### `get_artifacts_of_run(owner: str, repo: str, run: int, name: str | None = None) -> Any`

Lists all artifacts for a repository run.

`GET /repos/{owner}/{repo}/actions/runs/{run}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workflow_run_attempt(owner: str, repo: str, run: int, attempt: int) -> Any`

Gets a specific workflow run attempt.

`GET /repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_workflow_run_attempt_jobs(owner: str, repo: str, run: int, attempt: int, status: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Lists all jobs for a workflow run attempt.

`GET /repos/{owner}/{repo}/actions/runs/{run}/attempts/{attempt}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `cancel_workflow_run(owner: str, repo: str, run: int) -> Any`

Cancel a workflow run and its jobs.

`POST /repos/{owner}/{repo}/actions/runs/{run}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `force_cancel_workflow_run(owner: str, repo: str, run: int) -> Any`

Force-cancel a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run}/force-cancel`

- Flags: neither
- A step that uses it is safe: no

### `list_workflow_run_jobs(owner: str, repo: str, run: int, status: str | None = None, page: int | None = None, limit: int | None = None, sort: str | None = None, order: str | None = None) -> Any`

Lists all jobs for a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `rerun_workflow_job(owner: str, repo: str, run: int, job_id: int) -> Any`

Reruns a specific workflow job in a run.

`POST /repos/{owner}/{repo}/actions/runs/{run}/jobs/{job_id}/rerun`

- Flags: neither
- A step that uses it is safe: no

### `get_workflow_run_logs(owner: str, repo: str, run: int) -> Any`

Download workflow run logs as archive.

`GET /repos/{owner}/{repo}/actions/runs/{run}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `rerun_workflow_run(owner: str, repo: str, run: int) -> Any`

Reruns an entire workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run}/rerun`

- Flags: neither
- A step that uses it is safe: no

### `rerun_failed_workflow_run(owner: str, repo: str, run: int) -> Any`

Reruns all failed jobs in a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run}/rerun-failed-jobs`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_actions_secrets(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repo's actions secrets.

`GET /repos/{owner}/{repo}/actions/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_repo_secret(owner: str, repo: str, secretname: str, body: dict[str, typing.Any] | None = None) -> Any`

Create or Update a secret value in a repository.

`PUT /repos/{owner}/{repo}/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repo_secret(owner: str, repo: str, secretname: str) -> Any`

Delete a secret in a repository.

`DELETE /repos/{owner}/{repo}/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_action_tasks(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repository's action tasks.

`GET /repos/{owner}/{repo}/actions/tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repo_variables_list(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

Get repo-level variables list.

`GET /repos/{owner}/{repo}/actions/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repo_variable(owner: str, repo: str, variablename: str) -> Any`

Get a repo-level variable.

`GET /repos/{owner}/{repo}/actions/variables/{variablename}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_repo_variable(owner: str, repo: str, variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a repo-level variable.

`PUT /repos/{owner}/{repo}/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_repo_variable(owner: str, repo: str, variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repo-level variable.

`POST /repos/{owner}/{repo}/actions/variables/{variablename}`

- Flags: neither
- A step that uses it is safe: no

### `delete_repo_variable(owner: str, repo: str, variablename: str) -> Any`

Delete a repo-level variable.

`DELETE /repos/{owner}/{repo}/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_repository_workflows(owner: str, repo: str) -> Any`

List repository workflows.

`GET /repos/{owner}/{repo}/actions/workflows`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_workflow(owner: str, repo: str, workflow_id: str) -> Any`

Get a workflow.

`GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_disable_workflow(owner: str, repo: str, workflow_id: str) -> Any`

Disable a workflow.

`PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_dispatch_workflow(owner: str, repo: str, workflow_id: str, return_run_details: bool | None = None, scoped_workflow_source_repo_id: int | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create a workflow dispatch event.

`POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches`

- Flags: neither
- A step that uses it is safe: no

### `actions_enable_workflow(owner: str, repo: str, workflow_id: str) -> Any`

Enable a workflow.

`PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_workflow_runs(owner: str, repo: str, workflow_id: str, event: str | None = None, branch: str | None = None, status: str | None = None, actor: str | None = None, head_sha: str | None = None, exclude_pull_requests: bool | None = None, scoped_workflow_source_repo_id: int | None = None, page: int | None = None, limit: int | None = None) -> Any`

List runs for a workflow.

`GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_activity_feeds(owner: str, repo: str, date: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repository's activity feeds.

`GET /repos/{owner}/{repo}/activities/feeds`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_archive(owner: str, repo: str, archive: str, path: list[str] | None = None) -> Any`

Get an archive of a repository.

`GET /repos/{owner}/{repo}/archive/{archive}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_assignees(owner: str, repo: str) -> Any`

Return all users that have write access and can be assigned to issues.

`GET /repos/{owner}/{repo}/assignees`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_check_assignee(owner: str, repo: str, assignee: str) -> Any`

Check if a user can be assigned to issues in a repository.

`GET /repos/{owner}/{repo}/assignees/{assignee}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_update_avatar(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Update avatar.

`POST /repos/{owner}/{repo}/avatar`

- Flags: neither
- A step that uses it is safe: no

### `repo_delete_avatar(owner: str, repo: str) -> Any`

Delete avatar.

`DELETE /repos/{owner}/{repo}/avatar`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_branch_protection(owner: str, repo: str) -> Any`

List branch protections for a repository.

`GET /repos/{owner}/{repo}/branch_protections`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_branch_protection(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a branch protections for a repository.

`POST /repos/{owner}/{repo}/branch_protections`

- Flags: neither
- A step that uses it is safe: no

### `repo_update_branch_protection_priories(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Update the priorities of branch protections for a repository.

`POST /repos/{owner}/{repo}/branch_protections/priority`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_branch_protection(owner: str, repo: str, name: str) -> Any`

Get a specific branch protection for the repository.

`GET /repos/{owner}/{repo}/branch_protections/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_branch_protection(owner: str, repo: str, name: str) -> Any`

Delete a specific branch protection for the repository.

`DELETE /repos/{owner}/{repo}/branch_protections/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_branch_protection(owner: str, repo: str, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit a branch protections for a repository. Only fields that are set will be changed.

`PATCH /repos/{owner}/{repo}/branch_protections/{name}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_branches(owner: str, repo: str, page: int | None = None, limit: int | None = None, q: str | None = None) -> Any`

List a repository's branches.

`GET /repos/{owner}/{repo}/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_branch(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a branch.

`POST /repos/{owner}/{repo}/branches`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_branch(owner: str, repo: str, branch: str) -> Any`

Retrieve a specific branch from a repository, including its effective branch protection.

`GET /repos/{owner}/{repo}/branches/{branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_update_branch(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a branch reference to a new commit.

`PUT /repos/{owner}/{repo}/branches/{branch}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `repo_delete_branch(owner: str, repo: str, branch: str) -> Any`

Delete a specific branch from a repository.

`DELETE /repos/{owner}/{repo}/branches/{branch}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_rename_branch(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | None = None) -> Any`

Rename a branch.

`PATCH /repos/{owner}/{repo}/branches/{branch}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_collaborators(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repository's collaborators.

`GET /repos/{owner}/{repo}/collaborators`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_check_collaborator(owner: str, repo: str, collaborator: str) -> Any`

Check if a user is a collaborator of a repository.

`GET /repos/{owner}/{repo}/collaborators/{collaborator}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_add_collaborator(owner: str, repo: str, collaborator: str, body: dict[str, typing.Any] | None = None) -> Any`

Add or Update a collaborator to a repository.

`PUT /repos/{owner}/{repo}/collaborators/{collaborator}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_delete_collaborator(owner: str, repo: str, collaborator: str) -> Any`

Delete a collaborator from a repository.

`DELETE /repos/{owner}/{repo}/collaborators/{collaborator}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_get_repo_permissions(owner: str, repo: str, collaborator: str) -> Any`

Get repository permissions for a user.

`GET /repos/{owner}/{repo}/collaborators/{collaborator}/permission`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_all_commits(owner: str, repo: str, sha: str | None = None, path: str | None = None, since: str | None = None, until: str | None = None, stat: bool | None = None, verification: bool | None = None, files: bool | None = None, page: int | None = None, limit: int | None = None, not_: str | None = None) -> Any`

Get a list of all commits from a repository.

`GET /repos/{owner}/{repo}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_combined_status_by_ref(owner: str, repo: str, ref: str, page: int | None = None, limit: int | None = None) -> Any`

Get a commit's combined status, by branch/tag/commit reference.

`GET /repos/{owner}/{repo}/commits/{ref}/status`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_statuses_by_ref(owner: str, repo: str, ref: str, sort: str | None = None, state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get a commit's statuses, by branch/tag/commit reference.

`GET /repos/{owner}/{repo}/commits/{ref}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_commit_pull_request(owner: str, repo: str, sha: str) -> Any`

Get the merged pull request of the commit.

`GET /repos/{owner}/{repo}/commits/{sha}/pull`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_compare_diff(owner: str, repo: str, basehead: str, output: str | None = None, verification: bool | None = None, files: bool | None = None) -> Any`

Get commit comparison information.

`GET /repos/{owner}/{repo}/compare/{basehead}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_contents_list(owner: str, repo: str, ref: str | None = None) -> Any`

Gets the metadata of all the entries of the root dir.

`GET /repos/{owner}/{repo}/contents`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_change_files(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Modify multiple files in a repository.

`POST /repos/{owner}/{repo}/contents`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_contents_ext(owner: str, repo: str, filepath: str, ref: str | None = None, includes: str | None = None) -> Any`

The extended "contents" API, to get file metadata and/or content, or list a directory.

`GET /repos/{owner}/{repo}/contents-ext/{filepath}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_contents(owner: str, repo: str, filepath: str, ref: str | None = None) -> Any`

Gets the metadata and contents (if a file) of an entry in a repository, or a list of entries if a dir.

`GET /repos/{owner}/{repo}/contents/{filepath}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_update_file(owner: str, repo: str, filepath: str, body: dict[str, typing.Any]) -> Any`

Update a file in a repository if SHA is set, or create the file if SHA is not set.

`PUT /repos/{owner}/{repo}/contents/{filepath}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_create_file(owner: str, repo: str, filepath: str, body: dict[str, typing.Any]) -> Any`

Create a file in a repository.

`POST /repos/{owner}/{repo}/contents/{filepath}`

- Flags: neither
- A step that uses it is safe: no

### `repo_delete_file(owner: str, repo: str, filepath: str, body: dict[str, typing.Any]) -> Any`

Delete a file in a repository.

`DELETE /repos/{owner}/{repo}/contents/{filepath}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_apply_diff_patch(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Apply diff patch to repository.

`POST /repos/{owner}/{repo}/diffpatch`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_editor_config(owner: str, repo: str, filepath: str, ref: str | None = None) -> Any`

Get the EditorConfig definitions of a file in a repository.

`GET /repos/{owner}/{repo}/editorconfig/{filepath}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_file_contents(owner: str, repo: str, body_: str, ref: str | None = None) -> Any`

Get the metadata and contents of requested files.

`GET /repos/{owner}/{repo}/file-contents`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_file_contents_post(owner: str, repo: str, body: dict[str, typing.Any], ref: str | None = None) -> Any`

Get the metadata and contents of requested files.

`POST /repos/{owner}/{repo}/file-contents`

- Flags: neither
- A step that uses it is safe: no

### `list_forks(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repository's forks.

`GET /repos/{owner}/{repo}/forks`

- Flags: read-only
- A step that uses it is safe: yes

### `create_fork(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Fork a repository.

`POST /repos/{owner}/{repo}/forks`

- Flags: neither
- A step that uses it is safe: no

### `get_blob(owner: str, repo: str, sha: str) -> Any`

Gets the blob of a repository.

`GET /repos/{owner}/{repo}/git/blobs/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_single_commit(owner: str, repo: str, sha: str, stat: bool | None = None, verification: bool | None = None, files: bool | None = None) -> Any`

Get a single commit from a repository, it has a GitHub-compatible alias "/repos/{owner}/{repo}/commits/{ref}".

`GET /repos/{owner}/{repo}/git/commits/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_download_commit_diff_or_patch(owner: str, repo: str, sha: str, diff_type: str) -> Any`

Get a commit's diff or patch.

`GET /repos/{owner}/{repo}/git/commits/{sha}.{diffType}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_note(owner: str, repo: str, sha: str, verification: bool | None = None, files: bool | None = None) -> Any`

Get a note corresponding to a single commit from a repository.

`GET /repos/{owner}/{repo}/git/notes/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_all_git_refs(owner: str, repo: str) -> Any`

Get specified ref or filtered repository's refs.

`GET /repos/{owner}/{repo}/git/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_git_refs(owner: str, repo: str, ref: str) -> Any`

Get specified ref or filtered repository's refs.

`GET /repos/{owner}/{repo}/git/refs/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_annotated_tag(owner: str, repo: str, sha: str) -> Any`

Gets the tag object of an annotated tag (not lightweight tags).

`GET /repos/{owner}/{repo}/git/tags/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_tree(owner: str, repo: str, sha: str, recursive: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

Gets the tree of a repository.

`GET /repos/{owner}/{repo}/git/trees/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_hooks(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List the hooks in a repository.

`GET /repos/{owner}/{repo}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_hook(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a hook.

`POST /repos/{owner}/{repo}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_git_hooks(owner: str, repo: str) -> Any`

List the Git hooks in a repository.

`GET /repos/{owner}/{repo}/hooks/git`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_git_hook(owner: str, repo: str, id: str) -> Any`

Get a Git hook.

`GET /repos/{owner}/{repo}/hooks/git/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_git_hook(owner: str, repo: str, id: str) -> Any`

Delete a Git hook in a repository.

`DELETE /repos/{owner}/{repo}/hooks/git/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_git_hook(owner: str, repo: str, id: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit a Git hook in a repository.

`PATCH /repos/{owner}/{repo}/hooks/git/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_hook(owner: str, repo: str, id: int) -> Any`

Get a hook.

`GET /repos/{owner}/{repo}/hooks/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_hook(owner: str, repo: str, id: int) -> Any`

Delete a hook in a repository.

`DELETE /repos/{owner}/{repo}/hooks/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_hook(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a hook in a repository.

`PATCH /repos/{owner}/{repo}/hooks/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_test_hook(owner: str, repo: str, id: int, ref: str | None = None) -> Any`

Test a push webhook.

`POST /repos/{owner}/{repo}/hooks/{id}/tests`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_issue_config(owner: str, repo: str) -> Any`

Returns the issue config for a repo.

`GET /repos/{owner}/{repo}/issue_config`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_validate_issue_config(owner: str, repo: str) -> Any`

Returns the validation information for a issue config.

`GET /repos/{owner}/{repo}/issue_config/validate`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_issue_templates(owner: str, repo: str) -> Any`

Get available issue templates for a repository.

`GET /repos/{owner}/{repo}/issue_templates`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_list_issues(owner: str, repo: str, state: str | None = None, labels: str | None = None, q: str | None = None, type: str | None = None, milestones: str | None = None, since: str | None = None, before: str | None = None, created_by: str | None = None, assigned_by: str | None = None, mentioned_by: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repository's issues.

`GET /repos/{owner}/{repo}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_issue(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an issue. If using deadline only the date will be taken into account, and time of day ignored.

`POST /repos/{owner}/{repo}/issues`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_repo_comments(owner: str, repo: str, since: str | None = None, before: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List all comments in a repository.

`GET /repos/{owner}/{repo}/issues/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_get_comment(owner: str, repo: str, id: int) -> Any`

Get a comment.

`GET /repos/{owner}/{repo}/issues/comments/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete_comment(owner: str, repo: str, id: int) -> Any`

Delete a comment.

`DELETE /repos/{owner}/{repo}/issues/comments/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_comment(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a comment.

`PATCH /repos/{owner}/{repo}/issues/comments/{id}`

- Flags: neither
- A step that uses it is safe: no

### `issue_list_issue_comment_attachments(owner: str, repo: str, id: int) -> Any`

List comment's attachments.

`GET /repos/{owner}/{repo}/issues/comments/{id}/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_issue_comment_attachment(owner: str, repo: str, id: int, body: dict[str, typing.Any], name: str | None = None) -> Any`

Create a comment attachment.

`POST /repos/{owner}/{repo}/issues/comments/{id}/assets`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_issue_comment_attachment(owner: str, repo: str, id: int, attachment_id: int) -> Any`

Get a comment attachment.

`GET /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete_issue_comment_attachment(owner: str, repo: str, id: int, attachment_id: int) -> Any`

Delete a comment attachment.

`DELETE /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_issue_comment_attachment(owner: str, repo: str, id: int, attachment_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a comment attachment.

`PATCH /repos/{owner}/{repo}/issues/comments/{id}/assets/{attachment_id}`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_comment_reactions(owner: str, repo: str, id: int) -> Any`

Get a list of reactions from a comment of an issue.

`GET /repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_post_comment_reaction(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a reaction to a comment of an issue.

`POST /repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `issue_delete_comment_reaction(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Remove a reaction from a comment of an issue.

`DELETE /repos/{owner}/{repo}/issues/comments/{id}/reactions`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_pinned_issues(owner: str, repo: str) -> Any`

List a repo's pinned issues.

`GET /repos/{owner}/{repo}/issues/pinned`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_get_issue(owner: str, repo: str, index: int) -> Any`

Get an issue.

`GET /repos/{owner}/{repo}/issues/{index}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete(owner: str, repo: str, index: int) -> Any`

Delete an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_issue(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit an issue. If using deadline only the date will be taken into account, and time of day ignored.

`PATCH /repos/{owner}/{repo}/issues/{index}`

- Flags: neither
- A step that uses it is safe: no

### `issue_list_issue_attachments(owner: str, repo: str, index: int) -> Any`

List issue's attachments.

`GET /repos/{owner}/{repo}/issues/{index}/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_issue_attachment(owner: str, repo: str, index: int, body: dict[str, typing.Any], name: str | None = None) -> Any`

Create an issue attachment.

`POST /repos/{owner}/{repo}/issues/{index}/assets`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_issue_attachment(owner: str, repo: str, index: int, attachment_id: int) -> Any`

Get an issue attachment.

`GET /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete_issue_attachment(owner: str, repo: str, index: int, attachment_id: int) -> Any`

Delete an issue attachment.

`DELETE /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_issue_attachment(owner: str, repo: str, index: int, attachment_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit an issue attachment.

`PATCH /repos/{owner}/{repo}/issues/{index}/assets/{attachment_id}`

- Flags: neither
- A step that uses it is safe: no

### `issue_add_assignees(owner: str, repo: str, index: int, body: dict[str, typing.Any]) -> Any`

Add assignees to an issue.

`POST /repos/{owner}/{repo}/issues/{index}/assignees`

- Flags: neither
- A step that uses it is safe: no

### `issue_remove_assignees(owner: str, repo: str, index: int, body: dict[str, typing.Any]) -> Any`

Remove assignees from an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/assignees`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_check_assignee(owner: str, repo: str, index: int, assignee: str) -> Any`

Check if a user can be assigned to an issue.

`GET /repos/{owner}/{repo}/issues/{index}/assignees/{assignee}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_list_blocks(owner: str, repo: str, index: str, page: int | None = None, limit: int | None = None) -> Any`

List issues that are blocked by this issue.

`GET /repos/{owner}/{repo}/issues/{index}/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_issue_blocking(owner: str, repo: str, index: str, body: dict[str, typing.Any] | None = None) -> Any`

Block the issue given in the body by the issue in path.

`POST /repos/{owner}/{repo}/issues/{index}/blocks`

- Flags: neither
- A step that uses it is safe: no

### `issue_remove_issue_blocking(owner: str, repo: str, index: str, body: dict[str, typing.Any] | None = None) -> Any`

Unblock the issue given in the body by the issue in path.

`DELETE /repos/{owner}/{repo}/issues/{index}/blocks`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_get_comments(owner: str, repo: str, index: int, since: str | None = None, before: str | None = None) -> Any`

List all comments on an issue.

`GET /repos/{owner}/{repo}/issues/{index}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_comment(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a comment to an issue.

`POST /repos/{owner}/{repo}/issues/{index}/comments`

- Flags: neither
- A step that uses it is safe: no

### `issue_delete_comment_deprecated(owner: str, repo: str, index: int, id: int) -> Any`

Delete a comment. Deprecated.

`DELETE /repos/{owner}/{repo}/issues/{index}/comments/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_comment_deprecated(owner: str, repo: str, index: int, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a comment. Deprecated.

`PATCH /repos/{owner}/{repo}/issues/{index}/comments/{id}`

- Flags: neither
- A step that uses it is safe: no

### `issue_edit_issue_deadline(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Set an issue deadline. If set to null, the deadline is deleted. If using deadline only the date will be taken into account, and time of day ignored.

`POST /repos/{owner}/{repo}/issues/{index}/deadline`

- Flags: neither
- A step that uses it is safe: no

### `issue_list_issue_dependencies(owner: str, repo: str, index: str, page: int | None = None, limit: int | None = None) -> Any`

List an issue's dependencies, i.e all issues that block this issue.

`GET /repos/{owner}/{repo}/issues/{index}/dependencies`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_issue_dependencies(owner: str, repo: str, index: str, body: dict[str, typing.Any] | None = None) -> Any`

Make the issue in the url depend on the issue in the form.

`POST /repos/{owner}/{repo}/issues/{index}/dependencies`

- Flags: neither
- A step that uses it is safe: no

### `issue_remove_issue_dependencies(owner: str, repo: str, index: str, body: dict[str, typing.Any] | None = None) -> Any`

Remove an issue dependency.

`DELETE /repos/{owner}/{repo}/issues/{index}/dependencies`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_get_labels(owner: str, repo: str, index: int) -> Any`

Get an issue's labels.

`GET /repos/{owner}/{repo}/issues/{index}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_replace_labels(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Replace an issue's labels.

`PUT /repos/{owner}/{repo}/issues/{index}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_add_label(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a label to an issue.

`POST /repos/{owner}/{repo}/issues/{index}/labels`

- Flags: neither
- A step that uses it is safe: no

### `issue_clear_labels(owner: str, repo: str, index: int) -> Any`

Remove all labels from an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_remove_label(owner: str, repo: str, index: int, id: int) -> Any`

Remove a label from an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/labels/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_lock_issue(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Lock an issue.

`PUT /repos/{owner}/{repo}/issues/{index}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_unlock_issue(owner: str, repo: str, index: int) -> Any`

Unlock an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `pin_issue(owner: str, repo: str, index: int) -> Any`

Pin an Issue.

`POST /repos/{owner}/{repo}/issues/{index}/pin`

- Flags: neither
- A step that uses it is safe: no

### `unpin_issue(owner: str, repo: str, index: int) -> Any`

Unpin an Issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/pin`

- Flags: idempotent
- A step that uses it is safe: yes

### `move_issue_pin(owner: str, repo: str, index: int, position: int) -> Any`

Moves the Pin to the given Position.

`PATCH /repos/{owner}/{repo}/issues/{index}/pin/{position}`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_issue_reactions(owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None) -> Any`

Get a list reactions of an issue.

`GET /repos/{owner}/{repo}/issues/{index}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_post_issue_reaction(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a reaction to an issue.

`POST /repos/{owner}/{repo}/issues/{index}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `issue_delete_issue_reaction(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Remove a reaction from an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/reactions`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_delete_stop_watch(owner: str, repo: str, index: int) -> Any`

Delete an issue's existing stopwatch.

`DELETE /repos/{owner}/{repo}/issues/{index}/stopwatch/delete`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_start_stop_watch(owner: str, repo: str, index: int) -> Any`

Start stopwatch on an issue.

`POST /repos/{owner}/{repo}/issues/{index}/stopwatch/start`

- Flags: neither
- A step that uses it is safe: no

### `issue_stop_stop_watch(owner: str, repo: str, index: int) -> Any`

Stop an issue's existing stopwatch.

`POST /repos/{owner}/{repo}/issues/{index}/stopwatch/stop`

- Flags: neither
- A step that uses it is safe: no

### `issue_subscriptions(owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None) -> Any`

Get users who subscribed on an issue.

`GET /repos/{owner}/{repo}/issues/{index}/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_check_subscription(owner: str, repo: str, index: int) -> Any`

Check if user is subscribed to an issue.

`GET /repos/{owner}/{repo}/issues/{index}/subscriptions/check`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_add_subscription(owner: str, repo: str, index: int, user: str) -> Any`

Subscribe user to issue.

`PUT /repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_delete_subscription(owner: str, repo: str, index: int, user: str) -> Any`

Unsubscribe user from issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/subscriptions/{user}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_get_comments_and_timeline(owner: str, repo: str, index: int, since: str | None = None, page: int | None = None, limit: int | None = None, before: str | None = None) -> Any`

List all comments and events on an issue.

`GET /repos/{owner}/{repo}/issues/{index}/timeline`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_tracked_times(owner: str, repo: str, index: int, user: str | None = None, since: str | None = None, before: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List an issue's tracked times.

`GET /repos/{owner}/{repo}/issues/{index}/times`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_add_time(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Add tracked time to a issue.

`POST /repos/{owner}/{repo}/issues/{index}/times`

- Flags: neither
- A step that uses it is safe: no

### `issue_reset_time(owner: str, repo: str, index: int) -> Any`

Reset a tracked time of an issue.

`DELETE /repos/{owner}/{repo}/issues/{index}/times`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_delete_time(owner: str, repo: str, index: int, id: int) -> Any`

Delete specific tracked time.

`DELETE /repos/{owner}/{repo}/issues/{index}/times/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_keys(owner: str, repo: str, key_id: int | None = None, fingerprint: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repository's keys.

`GET /repos/{owner}/{repo}/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_key(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a key to a repository.

`POST /repos/{owner}/{repo}/keys`

- Flags: neither
- A step that uses it is safe: no

### `repo_create_deploy_token(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a deploy token to a repository, it authenticates git over HTTPS.

`POST /repos/{owner}/{repo}/keys/tokens`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_key(owner: str, repo: str, id: int) -> Any`

Get a repository's key by id.

`GET /repos/{owner}/{repo}/keys/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_key(owner: str, repo: str, id: int) -> Any`

Delete a key from a repository.

`DELETE /repos/{owner}/{repo}/keys/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_list_labels(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

Get all of a repository's labels.

`GET /repos/{owner}/{repo}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_label(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a label.

`POST /repos/{owner}/{repo}/labels`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_label(owner: str, repo: str, id: int) -> Any`

Get a single label.

`GET /repos/{owner}/{repo}/labels/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete_label(owner: str, repo: str, id: int) -> Any`

Delete a label.

`DELETE /repos/{owner}/{repo}/labels/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_label(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a label.

`PATCH /repos/{owner}/{repo}/labels/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_languages(owner: str, repo: str) -> Any`

Get languages and number of bytes of code written.

`GET /repos/{owner}/{repo}/languages`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_licenses(owner: str, repo: str) -> Any`

Get repo licenses.

`GET /repos/{owner}/{repo}/licenses`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_raw_file_or_lfs(owner: str, repo: str, filepath: str, ref: str | None = None) -> Any`

Get a file or it's LFS object from a repository.

`GET /repos/{owner}/{repo}/media/{filepath}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_merge_upstream(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Merge a branch from upstream.

`POST /repos/{owner}/{repo}/merge-upstream`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_milestones_list(owner: str, repo: str, state: str | None = None, name: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get all of a repository's opened milestones.

`GET /repos/{owner}/{repo}/milestones`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_create_milestone(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a milestone.

`POST /repos/{owner}/{repo}/milestones`

- Flags: neither
- A step that uses it is safe: no

### `issue_get_milestone(owner: str, repo: str, id: str) -> Any`

Get a milestone.

`GET /repos/{owner}/{repo}/milestones/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `issue_delete_milestone(owner: str, repo: str, id: str) -> Any`

Delete a milestone.

`DELETE /repos/{owner}/{repo}/milestones/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `issue_edit_milestone(owner: str, repo: str, id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a milestone.

`PATCH /repos/{owner}/{repo}/milestones/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_mirror_sync(owner: str, repo: str) -> Any`

Sync a mirrored repository.

`POST /repos/{owner}/{repo}/mirror-sync`

- Flags: neither
- A step that uses it is safe: no

### `repo_new_pin_allowed(owner: str, repo: str) -> Any`

Returns if new Issue Pins are allowed.

`GET /repos/{owner}/{repo}/new_pin_allowed`

- Flags: read-only
- A step that uses it is safe: yes

### `notify_get_repo_list(owner: str, repo: str, all: bool | None = None, status_types: list[str] | None = None, subject_type: list[str] | None = None, since: str | None = None, before: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List users's notification threads on a specific repo.

`GET /repos/{owner}/{repo}/notifications`

- Flags: read-only
- A step that uses it is safe: yes

### `notify_read_repo_list(owner: str, repo: str, all: str | None = None, status_types: list[str] | None = None, to_status: str | None = None, last_read_at: str | None = None) -> Any`

Mark notification threads as read, pinned or unread on a specific repo.

`PUT /repos/{owner}/{repo}/notifications`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `repo_list_projects(owner: str, repo: str, state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repository's projects.

`GET /repos/{owner}/{repo}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_project(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a project owned by a repository.

`POST /repos/{owner}/{repo}/projects`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_project(owner: str, repo: str, id: int) -> Any`

Get a project.

`GET /repos/{owner}/{repo}/projects/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_project(owner: str, repo: str, id: int) -> Any`

Delete a project.

`DELETE /repos/{owner}/{repo}/projects/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_project(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project.

`PATCH /repos/{owner}/{repo}/projects/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_project_columns(owner: str, repo: str, id: int, page: int | None = None, limit: int | None = None) -> Any`

List a project's columns.

`GET /repos/{owner}/{repo}/projects/{id}/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_project_column(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a column in a project.

`POST /repos/{owner}/{repo}/projects/{id}/columns`

- Flags: neither
- A step that uses it is safe: no

### `repo_move_project_columns(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a project's columns.

`POST /repos/{owner}/{repo}/projects/{id}/columns/move`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_project_column(owner: str, repo: str, id: int, column_id: int) -> Any`

Get a project column.

`GET /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_project_column(owner: str, repo: str, id: int, column_id: int) -> Any`

Delete a project column.

`DELETE /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_project_column(owner: str, repo: str, id: int, column_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project column.

`PATCH /repos/{owner}/{repo}/projects/{id}/columns/{column_id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_set_default_project_column(owner: str, repo: str, id: int, column_id: int) -> Any`

Set a project's default column.

`POST /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/default`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_project_column_issues(owner: str, repo: str, id: int, column_id: int, page: int | None = None, limit: int | None = None) -> Any`

List the issues in a project column.

`GET /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_add_issue_to_project_column(owner: str, repo: str, id: int, column_id: int, issue_id: int) -> Any`

Add an issue to a project column.

`POST /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_remove_issue_from_project_column(owner: str, repo: str, id: int, column_id: int, issue_id: int) -> Any`

Remove an issue from a project column.

`DELETE /repos/{owner}/{repo}/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_move_project_issue(owner: str, repo: str, id: int, issue_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Move an issue between a project's columns.

`POST /repos/{owner}/{repo}/projects/{id}/issues/{issue_id}/move`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_pull_requests(owner: str, repo: str, base_branch: str | None = None, state: str | None = None, sort: str | None = None, milestone: int | None = None, labels: list[int] | None = None, poster: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repo's pull requests.

`GET /repos/{owner}/{repo}/pulls`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_pull_request(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a pull request.

`POST /repos/{owner}/{repo}/pulls`

- Flags: neither
- A step that uses it is safe: no

### `repo_resolve_pull_review_comment(owner: str, repo: str, id: int) -> Any`

Resolve a pull request review comment.

`POST /repos/{owner}/{repo}/pulls/comments/{id}/resolve`

- Flags: neither
- A step that uses it is safe: no

### `repo_unresolve_pull_review_comment(owner: str, repo: str, id: int) -> Any`

Unresolve a pull request review comment.

`POST /repos/{owner}/{repo}/pulls/comments/{id}/unresolve`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_pinned_pull_requests(owner: str, repo: str) -> Any`

List a repo's pinned pull requests.

`GET /repos/{owner}/{repo}/pulls/pinned`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_pull_request_by_base_head(owner: str, repo: str, base: str, head: str) -> Any`

Get a pull request by base and head.

`GET /repos/{owner}/{repo}/pulls/{base}/{head}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_pull_request(owner: str, repo: str, index: int) -> Any`

Get a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_edit_pull_request(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pull request. If using deadline only the date will be taken into account, and time of day ignored.

`PATCH /repos/{owner}/{repo}/pulls/{index}`

- Flags: neither
- A step that uses it is safe: no

### `repo_download_pull_diff_or_patch(owner: str, repo: str, index: int, diff_type: str, binary: bool | None = None) -> Any`

Get a pull request diff or patch.

`GET /repos/{owner}/{repo}/pulls/{index}.{diffType}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_pull_review_comment_reply(owner: str, repo: str, index: int, id: int, body: dict[str, typing.Any]) -> Any`

Reply to a pull request review comment.

`POST /repos/{owner}/{repo}/pulls/{index}/comments/{id}/replies`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_pull_request_commits(owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None, verification: bool | None = None, files: bool | None = None) -> Any`

Get commits for a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_pull_request_files(owner: str, repo: str, index: int, skip_to: str | None = None, whitespace: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get changed files for a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}/files`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_pull_request_is_merged(owner: str, repo: str, index: int) -> Any`

Check if a pull request has been merged.

`GET /repos/{owner}/{repo}/pulls/{index}/merge`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_merge_pull_request(owner: str, repo: str, index: int, body: dict[str, typing.Any] | None = None) -> Any`

Merge a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/merge`

- Flags: neither
- A step that uses it is safe: no

### `repo_cancel_scheduled_auto_merge(owner: str, repo: str, index: int) -> Any`

Cancel the scheduled auto merge for the given pull request.

`DELETE /repos/{owner}/{repo}/pulls/{index}/merge`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_create_pull_review_requests(owner: str, repo: str, index: int, body: dict[str, typing.Any]) -> Any`

create review requests for a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`

- Flags: neither
- A step that uses it is safe: no

### `repo_delete_pull_review_requests(owner: str, repo: str, index: int, body: dict[str, typing.Any]) -> Any`

cancel review requests for a pull request.

`DELETE /repos/{owner}/{repo}/pulls/{index}/requested_reviewers`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_pull_reviews(owner: str, repo: str, index: int, page: int | None = None, limit: int | None = None) -> Any`

List all reviews for a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}/reviews`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_pull_review(owner: str, repo: str, index: int, body: dict[str, typing.Any]) -> Any`

Create a review to a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/reviews`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_pull_review(owner: str, repo: str, index: int, id: int) -> Any`

Get a specific review for a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_submit_pull_review(owner: str, repo: str, index: int, id: int, body: dict[str, typing.Any]) -> Any`

Submit a pending review to a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_delete_pull_review(owner: str, repo: str, index: int, id: int) -> Any`

Delete a specific review from a pull request.

`DELETE /repos/{owner}/{repo}/pulls/{index}/reviews/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_get_pull_review_comments(owner: str, repo: str, index: int, id: int) -> Any`

Get a specific review for a pull request.

`GET /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_dismiss_pull_review(owner: str, repo: str, index: int, id: int, body: dict[str, typing.Any]) -> Any`

Dismiss a review for a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/dismissals`

- Flags: neither
- A step that uses it is safe: no

### `repo_un_dismiss_pull_review(owner: str, repo: str, index: int, id: int) -> Any`

Cancel to dismiss a review for a pull request.

`POST /repos/{owner}/{repo}/pulls/{index}/reviews/{id}/undismissals`

- Flags: neither
- A step that uses it is safe: no

### `repo_update_pull_request(owner: str, repo: str, index: int, style: str | None = None) -> Any`

Merge PR's baseBranch into headBranch.

`POST /repos/{owner}/{repo}/pulls/{index}/update`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_push_mirrors(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

Get all push mirrors of the repository.

`GET /repos/{owner}/{repo}/push_mirrors`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_add_push_mirror(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

add a push mirror to the repository.

`POST /repos/{owner}/{repo}/push_mirrors`

- Flags: neither
- A step that uses it is safe: no

### `repo_push_mirror_sync(owner: str, repo: str) -> Any`

Sync all push mirrored repository.

`POST /repos/{owner}/{repo}/push_mirrors-sync`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_push_mirror_by_remote_name(owner: str, repo: str, name: str) -> Any`

Get push mirror of the repository by remoteName.

`GET /repos/{owner}/{repo}/push_mirrors/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_push_mirror(owner: str, repo: str, name: str) -> Any`

deletes a push mirror from a repository by remoteName.

`DELETE /repos/{owner}/{repo}/push_mirrors/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_get_raw_file(owner: str, repo: str, filepath: str, ref: str | None = None) -> Any`

Get a file from a repository.

`GET /repos/{owner}/{repo}/raw/{filepath}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_releases(owner: str, repo: str, draft: bool | None = None, pre_release: bool | None = None, tag_filter: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repo's releases.

`GET /repos/{owner}/{repo}/releases`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_release(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a release.

`POST /repos/{owner}/{repo}/releases`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_latest_release(owner: str, repo: str) -> Any`

Gets the most recent non-prerelease, non-draft release of a repository, sorted by created_at.

`GET /repos/{owner}/{repo}/releases/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_release_by_tag(owner: str, repo: str, tag: str) -> Any`

Get a release by tag name.

`GET /repos/{owner}/{repo}/releases/tags/{tag}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_release_by_tag(owner: str, repo: str, tag: str) -> Any`

Delete a release by tag name.

`DELETE /repos/{owner}/{repo}/releases/tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_get_release(owner: str, repo: str, id: int) -> Any`

Get a release.

`GET /repos/{owner}/{repo}/releases/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_release(owner: str, repo: str, id: int) -> Any`

Delete a release.

`DELETE /repos/{owner}/{repo}/releases/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_release(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a release.

`PATCH /repos/{owner}/{repo}/releases/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_release_attachments(owner: str, repo: str, id: int) -> Any`

List release's attachments.

`GET /repos/{owner}/{repo}/releases/{id}/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_release_attachment(owner: str, repo: str, id: int, name: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create a release attachment.

`POST /repos/{owner}/{repo}/releases/{id}/assets`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_release_attachment(owner: str, repo: str, id: int, attachment_id: int) -> Any`

Get a release attachment.

`GET /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_release_attachment(owner: str, repo: str, id: int, attachment_id: int) -> Any`

Delete a release attachment.

`DELETE /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_release_attachment(owner: str, repo: str, id: int, attachment_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a release attachment.

`PATCH /repos/{owner}/{repo}/releases/{id}/assets/{attachment_id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_reviewers(owner: str, repo: str) -> Any`

Return all users that can be requested to review in this repo.

`GET /repos/{owner}/{repo}/reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_signing_key(owner: str, repo: str) -> Any`

Get signing-key.gpg for given repository.

`GET /repos/{owner}/{repo}/signing-key.gpg`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_signing_key_ssh(owner: str, repo: str) -> Any`

Get signing-key.pub for given repository.

`GET /repos/{owner}/{repo}/signing-key.pub`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_stargazers(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repo's stargazers.

`GET /repos/{owner}/{repo}/stargazers`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_statuses(owner: str, repo: str, sha: str, sort: str | None = None, state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get a commit's statuses.

`GET /repos/{owner}/{repo}/statuses/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_status(owner: str, repo: str, sha: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a commit status.

`POST /repos/{owner}/{repo}/statuses/{sha}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_subscribers(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repo's watchers.

`GET /repos/{owner}/{repo}/subscribers`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_check_subscription(owner: str, repo: str) -> Any`

Check if the current user is watching a repo.

`GET /repos/{owner}/{repo}/subscription`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_put_subscription(owner: str, repo: str) -> Any`

Watch a repo.

`PUT /repos/{owner}/{repo}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_delete_subscription(owner: str, repo: str) -> Any`

Unwatch a repo.

`DELETE /repos/{owner}/{repo}/subscription`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_tag_protection(owner: str, repo: str) -> Any`

List tag protections for a repository.

`GET /repos/{owner}/{repo}/tag_protections`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_tag_protection(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a tag protections for a repository.

`POST /repos/{owner}/{repo}/tag_protections`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_tag_protection(owner: str, repo: str, id: int) -> Any`

Get a specific tag protection for the repository.

`GET /repos/{owner}/{repo}/tag_protections/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_tag_protection(owner: str, repo: str, id: int) -> Any`

Delete a specific tag protection for the repository.

`DELETE /repos/{owner}/{repo}/tag_protections/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_tag_protection(owner: str, repo: str, id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a tag protections for a repository. Only fields that are set will be changed.

`PATCH /repos/{owner}/{repo}/tag_protections/{id}`

- Flags: neither
- A step that uses it is safe: no

### `repo_list_tags(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

List a repository's tags.

`GET /repos/{owner}/{repo}/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_create_tag(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new git tag in a repository.

`POST /repos/{owner}/{repo}/tags`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_tag(owner: str, repo: str, tag: str) -> Any`

Get the tag of a repository by tag name.

`GET /repos/{owner}/{repo}/tags/{tag}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_tag(owner: str, repo: str, tag: str) -> Any`

Delete a repository's tag by name.

`DELETE /repos/{owner}/{repo}/tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_list_teams(owner: str, repo: str) -> Any`

List a repository's teams.

`GET /repos/{owner}/{repo}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_check_team(owner: str, repo: str, team: str) -> Any`

Check if a team is assigned to a repository.

`GET /repos/{owner}/{repo}/teams/{team}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_add_team(owner: str, repo: str, team: str) -> Any`

Add a team to a repository.

`PUT /repos/{owner}/{repo}/teams/{team}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_delete_team(owner: str, repo: str, team: str) -> Any`

Delete a team from a repository.

`DELETE /repos/{owner}/{repo}/teams/{team}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_tracked_times(owner: str, repo: str, user: str | None = None, since: str | None = None, before: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a repo's tracked times.

`GET /repos/{owner}/{repo}/times`

- Flags: read-only
- A step that uses it is safe: yes

### `user_tracked_times(owner: str, repo: str, user: str) -> Any`

List a user's tracked times in a repo. Deprecated.

`GET /repos/{owner}/{repo}/times/{user}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_list_topics(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

Get list of topics that a repository has.

`GET /repos/{owner}/{repo}/topics`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_update_topics(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Replace list of topics for a repository.

`PUT /repos/{owner}/{repo}/topics`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_add_topic(owner: str, repo: str, topic: str) -> Any`

Add a topic to a repository.

`PUT /repos/{owner}/{repo}/topics/{topic}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_delete_topic(owner: str, repo: str, topic: str) -> Any`

Delete a topic from a repository.

`DELETE /repos/{owner}/{repo}/topics/{topic}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_transfer(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Transfer a repo ownership.

`POST /repos/{owner}/{repo}/transfer`

- Flags: neither
- A step that uses it is safe: no

### `accept_repo_transfer(owner: str, repo: str) -> Any`

Accept a repo transfer.

`POST /repos/{owner}/{repo}/transfer/accept`

- Flags: neither
- A step that uses it is safe: no

### `reject_repo_transfer(owner: str, repo: str) -> Any`

Reject a repo transfer.

`POST /repos/{owner}/{repo}/transfer/reject`

- Flags: neither
- A step that uses it is safe: no

### `repo_create_wiki_page(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a wiki page.

`POST /repos/{owner}/{repo}/wiki/new`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_wiki_page(owner: str, repo: str, page_name: str) -> Any`

Get a wiki page.

`GET /repos/{owner}/{repo}/wiki/page/{pageName}`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_delete_wiki_page(owner: str, repo: str, page_name: str) -> Any`

Delete a wiki page.

`DELETE /repos/{owner}/{repo}/wiki/page/{pageName}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_edit_wiki_page(owner: str, repo: str, page_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit a wiki page.

`PATCH /repos/{owner}/{repo}/wiki/page/{pageName}`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_wiki_pages(owner: str, repo: str, page: int | None = None, limit: int | None = None) -> Any`

Get all wiki pages.

`GET /repos/{owner}/{repo}/wiki/pages`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_get_wiki_page_revisions(owner: str, repo: str, page_name: str, page: int | None = None) -> Any`

Get revisions of a wiki page.

`GET /repos/{owner}/{repo}/wiki/revisions/{pageName}`

- Flags: read-only
- A step that uses it is safe: yes

### `generate_repo(template_owner: str, template_repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository using a template.

`POST /repos/{template_owner}/{template_repo}/generate`

- Flags: neither
- A step that uses it is safe: no

### `repo_get_by_id(id: int) -> Any`

Get a repository by id.

`GET /repositories/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_general_api_settings() -> Any`

Get instance's global settings for api.

`GET /settings/api`

- Flags: read-only
- A step that uses it is safe: yes

### `get_general_attachment_settings() -> Any`

Get instance's global settings for Attachment.

`GET /settings/attachment`

- Flags: read-only
- A step that uses it is safe: yes

### `get_general_repository_settings() -> Any`

Get instance's global settings for repositories.

`GET /settings/repository`

- Flags: read-only
- A step that uses it is safe: yes

### `get_general_ui_settings() -> Any`

Get instance's global settings for ui.

`GET /settings/ui`

- Flags: read-only
- A step that uses it is safe: yes

### `get_signing_key() -> Any`

Get default signing-key.gpg.

`GET /signing-key.gpg`

- Flags: read-only
- A step that uses it is safe: yes

### `get_signing_key_ssh() -> Any`

Get default signing-key.pub.

`GET /signing-key.pub`

- Flags: read-only
- A step that uses it is safe: yes

### `org_get_team(id: int) -> Any`

Get a team.

`GET /teams/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_delete_team(id: int) -> Any`

Delete a team.

`DELETE /teams/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_edit_team(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a team.

`PATCH /teams/{id}`

- Flags: neither
- A step that uses it is safe: no

### `org_list_team_activity_feeds(id: int, date: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a team's activity feeds.

`GET /teams/{id}/activities/feeds`

- Flags: read-only
- A step that uses it is safe: yes

### `org_list_team_members(id: int, page: int | None = None, limit: int | None = None) -> Any`

List a team's members.

`GET /teams/{id}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `org_list_team_member(id: int, username: str) -> Any`

List a particular member of team.

`GET /teams/{id}/members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_add_team_member(id: int, username: str) -> Any`

Add a team member.

`PUT /teams/{id}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_remove_team_member(id: int, username: str) -> Any`

Remove a team member.

`DELETE /teams/{id}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_team_repos(id: int, page: int | None = None, limit: int | None = None) -> Any`

List a team's repos.

`GET /teams/{id}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `org_list_team_repo(id: int, org: str, repo: str) -> Any`

List a particular repo of team.

`GET /teams/{id}/repos/{org}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `org_add_team_repository(id: int, org: str, repo: str) -> Any`

Add a repository to a team.

`PUT /teams/{id}/repos/{org}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_remove_team_repository(id: int, org: str, repo: str) -> Any`

Remove a repository from a team.

`DELETE /teams/{id}/repos/{org}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_current_token() -> Any`

Get the currently authenticated token.

`GET /token`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_current_token() -> Any`

Delete the currently authenticated token.

`DELETE /token`

- Flags: idempotent
- A step that uses it is safe: yes

### `topic_search(q: str, page: int | None = None, limit: int | None = None) -> Any`

search topics via keyword.

`GET /topics/search`

- Flags: read-only
- A step that uses it is safe: yes

### `user_get_current() -> Any`

Get the authenticated user.

`GET /user`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_workflow_jobs(status: str | None = None, page: int | None = None, limit: int | None = None, sort: str | None = None, order: str | None = None) -> Any`

Get workflow jobs.

`GET /user/actions/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_runners(disabled: bool | None = None) -> Any`

Get user-level runners.

`GET /user/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `user_create_runner_registration_token() -> Any`

Get a user's actions runner registration token.

`POST /user/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `get_user_runner(runner_id: str) -> Any`

Get a user-level runner.

`GET /user/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_runner(runner_id: str) -> Any`

Delete a user-level runner.

`DELETE /user/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_user_runner(runner_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a user-level runner.

`PATCH /user/actions/runners/{runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_user_workflow_runs(event: str | None = None, branch: str | None = None, status: str | None = None, actor: str | None = None, head_sha: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

Get workflow runs.

`GET /user/actions/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `update_user_secret(secretname: str, body: dict[str, typing.Any] | None = None) -> Any`

Create or Update a secret value in a user scope.

`PUT /user/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_user_secret(secretname: str) -> Any`

Delete a secret in a user scope.

`DELETE /user/actions/secrets/{secretname}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_variables_list(page: int | None = None, limit: int | None = None) -> Any`

Get the user-level list of variables which is created by current doer.

`GET /user/actions/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_variable(variablename: str) -> Any`

Get a user-level variable which is created by current doer.

`GET /user/actions/variables/{variablename}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_user_variable(variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a user-level variable which is created by current doer.

`PUT /user/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_user_variable(variablename: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a user-level variable.

`POST /user/actions/variables/{variablename}`

- Flags: neither
- A step that uses it is safe: no

### `delete_user_variable(variablename: str) -> Any`

Delete a user-level variable which is created by current doer.

`DELETE /user/actions/variables/{variablename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_get_oauth2_application(page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's oauth2 applications.

`GET /user/applications/oauth2`

- Flags: read-only
- A step that uses it is safe: yes

### `user_create_o_auth2_application(body: dict[str, typing.Any]) -> Any`

creates a new OAuth2 application.

`POST /user/applications/oauth2`

- Flags: neither
- A step that uses it is safe: no

### `user_get_o_auth2_application(id: int) -> Any`

get an OAuth2 Application.

`GET /user/applications/oauth2/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_delete_o_auth2_application(id: int) -> Any`

delete an OAuth2 Application.

`DELETE /user/applications/oauth2/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_update_o_auth2_application(id: int, body: dict[str, typing.Any]) -> Any`

update an OAuth2 Application, this includes regenerating the client secret.

`PATCH /user/applications/oauth2/{id}`

- Flags: neither
- A step that uses it is safe: no

### `user_update_avatar(body: dict[str, typing.Any] | None = None) -> Any`

Update Avatar.

`POST /user/avatar`

- Flags: neither
- A step that uses it is safe: no

### `user_delete_avatar() -> Any`

Delete Avatar.

`DELETE /user/avatar`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_list_blocks(page: int | None = None, limit: int | None = None) -> Any`

List users blocked by the authenticated user.

`GET /user/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `user_check_user_block(username: str) -> Any`

Check if a user is blocked by the authenticated user.

`GET /user/blocks/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_block_user(username: str, note: str | None = None) -> Any`

Block a user.

`PUT /user/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_unblock_user(username: str) -> Any`

Unblock a user.

`DELETE /user/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_list_emails() -> Any`

List the authenticated user's email addresses.

`GET /user/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `user_add_email(body: dict[str, typing.Any] | None = None) -> Any`

Add email addresses.

`POST /user/emails`

- Flags: neither
- A step that uses it is safe: no

### `user_delete_email(body: dict[str, typing.Any] | None = None) -> Any`

Delete email addresses.

`DELETE /user/emails`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_list_followers(page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's followers.

`GET /user/followers`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_list_following(page: int | None = None, limit: int | None = None) -> Any`

List the users that the authenticated user is following.

`GET /user/following`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_check_following(username: str) -> Any`

Check whether a user is followed by the authenticated user.

`GET /user/following/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_put_follow(username: str) -> Any`

Follow a user.

`PUT /user/following/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_delete_follow(username: str) -> Any`

Unfollow a user.

`DELETE /user/following/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_verification_token() -> Any`

Get a Token to verify.

`GET /user/gpg_key_token`

- Flags: read-only
- A step that uses it is safe: yes

### `user_verify_gpg_key() -> Any`

Verify a GPG key.

`POST /user/gpg_key_verify`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_gpg_keys(page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's GPG keys.

`GET /user/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_post_gpg_key(body: dict[str, typing.Any] | None = None) -> Any`

Create a GPG key.

`POST /user/gpg_keys`

- Flags: neither
- A step that uses it is safe: no

### `user_current_get_gpg_key(id: int) -> Any`

Get a GPG key.

`GET /user/gpg_keys/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_delete_gpg_key(id: int) -> Any`

Remove a GPG key.

`DELETE /user/gpg_keys/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_list_hooks(page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's webhooks.

`GET /user/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `user_create_hook(body: dict[str, typing.Any]) -> Any`

Create a hook.

`POST /user/hooks`

- Flags: neither
- A step that uses it is safe: no

### `user_get_hook(id: int) -> Any`

Get a hook.

`GET /user/hooks/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_delete_hook(id: int) -> Any`

Delete a hook.

`DELETE /user/hooks/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_edit_hook(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a hook.

`PATCH /user/hooks/{id}`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_keys(fingerprint: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's public keys.

`GET /user/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_post_key(body: dict[str, typing.Any] | None = None) -> Any`

Create a public key.

`POST /user/keys`

- Flags: neither
- A step that uses it is safe: no

### `user_current_get_key(id: int) -> Any`

Get a public key.

`GET /user/keys/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_delete_key(id: int) -> Any`

Delete a public key.

`DELETE /user/keys/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `org_list_current_user_orgs(page: int | None = None, limit: int | None = None) -> Any`

List the current user's organizations.

`GET /user/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_list_projects(state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List your projects.

`GET /user/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_create_project(body: dict[str, typing.Any] | None = None) -> Any`

Create a project owned by the authenticated user.

`POST /user/projects`

- Flags: neither
- A step that uses it is safe: no

### `user_current_get_project(id: int) -> Any`

Get a project.

`GET /user/projects/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_delete_project(id: int) -> Any`

Delete a project.

`DELETE /user/projects/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_edit_project(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project.

`PATCH /user/projects/{id}`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_project_columns(id: int, page: int | None = None, limit: int | None = None) -> Any`

List a project's columns.

`GET /user/projects/{id}/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_create_project_column(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a column in a project.

`POST /user/projects/{id}/columns`

- Flags: neither
- A step that uses it is safe: no

### `user_current_move_project_columns(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a project's columns.

`POST /user/projects/{id}/columns/move`

- Flags: neither
- A step that uses it is safe: no

### `user_current_get_project_column(id: int, column_id: int) -> Any`

Get a project column.

`GET /user/projects/{id}/columns/{column_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_delete_project_column(id: int, column_id: int) -> Any`

Delete a project column.

`DELETE /user/projects/{id}/columns/{column_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_edit_project_column(id: int, column_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit a project column.

`PATCH /user/projects/{id}/columns/{column_id}`

- Flags: neither
- A step that uses it is safe: no

### `user_current_set_default_project_column(id: int, column_id: int) -> Any`

Set a project's default column.

`POST /user/projects/{id}/columns/{column_id}/default`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_project_column_issues(id: int, column_id: int, page: int | None = None, limit: int | None = None) -> Any`

List the issues in a project column.

`GET /user/projects/{id}/columns/{column_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_add_issue_to_project_column(id: int, column_id: int, issue_id: int) -> Any`

Add an issue to a project column.

`POST /user/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: neither
- A step that uses it is safe: no

### `user_current_remove_issue_from_project_column(id: int, column_id: int, issue_id: int) -> Any`

Remove an issue from a project column.

`DELETE /user/projects/{id}/columns/{column_id}/issues/{issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_move_project_issue(id: int, issue_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Move an issue between a project's columns.

`POST /user/projects/{id}/issues/{issue_id}/move`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_repos(page: int | None = None, limit: int | None = None) -> Any`

List the repos that the authenticated user owns.

`GET /user/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `create_current_user_repo(body: dict[str, typing.Any] | None = None) -> Any`

Create a repository.

`POST /user/repos`

- Flags: neither
- A step that uses it is safe: no

### `get_user_settings() -> Any`

Get user settings.

`GET /user/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `update_user_settings(body: dict[str, typing.Any] | None = None) -> Any`

Update user settings.

`PATCH /user/settings`

- Flags: neither
- A step that uses it is safe: no

### `user_current_list_starred(page: int | None = None, limit: int | None = None) -> Any`

The repos that the authenticated user has starred.

`GET /user/starred`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_check_starring(owner: str, repo: str) -> Any`

Whether the authenticated is starring the repo.

`GET /user/starred/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_put_star(owner: str, repo: str) -> Any`

Star the given repo.

`PUT /user/starred/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_current_delete_star(owner: str, repo: str) -> Any`

Unstar the given repo.

`DELETE /user/starred/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `user_get_stop_watches(page: int | None = None, limit: int | None = None) -> Any`

Get list of all existing stopwatches.

`GET /user/stopwatches`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_list_subscriptions(page: int | None = None, limit: int | None = None) -> Any`

List repositories watched by the authenticated user.

`GET /user/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_teams(page: int | None = None, limit: int | None = None) -> Any`

List all the teams a user belongs to.

`GET /user/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `user_current_tracked_times(page: int | None = None, limit: int | None = None, since: str | None = None, before: str | None = None) -> Any`

List the current user's tracked times.

`GET /user/times`

- Flags: read-only
- A step that uses it is safe: yes

### `user_search(q: str | None = None, uid: int | None = None, page: int | None = None, limit: int | None = None) -> Any`

Search for users.

`GET /users/search`

- Flags: read-only
- A step that uses it is safe: yes

### `user_get(username: str) -> Any`

Get a user.

`GET /users/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_activity_feeds(username: str, only_performed_by: bool | None = None, date: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a user's activity feeds.

`GET /users/{username}/activities/feeds`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_followers(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the given user's followers.

`GET /users/{username}/followers`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_following(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the users that the given user is following.

`GET /users/{username}/following`

- Flags: read-only
- A step that uses it is safe: yes

### `user_check_following(username: str, target: str) -> Any`

Check if one user is following another user.

`GET /users/{username}/following/{target}`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_gpg_keys(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the given user's GPG keys.

`GET /users/{username}/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `user_get_heatmap_data(username: str) -> Any`

Get a user's heatmap.

`GET /users/{username}/heatmap`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_keys(username: str, fingerprint: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List the given user's public keys.

`GET /users/{username}/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `org_list_user_orgs(username: str, page: int | None = None, limit: int | None = None) -> Any`

List a user's organizations.

`GET /users/{username}/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `org_get_user_permissions(username: str, org: str) -> Any`

Get user permissions in organization.

`GET /users/{username}/orgs/{org}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_projects(username: str, state: str | None = None, page: int | None = None, limit: int | None = None) -> Any`

List a user's projects.

`GET /users/{username}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_repos(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the repos owned by the given user.

`GET /users/{username}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_starred(username: str, page: int | None = None, limit: int | None = None) -> Any`

The repos that the given user has starred.

`GET /users/{username}/starred`

- Flags: read-only
- A step that uses it is safe: yes

### `user_list_subscriptions(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the repositories watched by a user.

`GET /users/{username}/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `user_get_tokens(username: str, page: int | None = None, limit: int | None = None) -> Any`

List the authenticated user's access tokens.

`GET /users/{username}/tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `user_create_token(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an access token.

`POST /users/{username}/tokens`

- Flags: neither
- A step that uses it is safe: no

### `user_delete_access_token(username: str, token: str) -> Any`

delete an access token.

`DELETE /users/{username}/tokens/{token}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_version() -> Any`

Returns the version of the Gitea application.

`GET /version`

- Flags: read-only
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

### `GiteaApi`

Calls a Gitea or a Forgejo server.

```toml
[drivers.gitea]
use = "skein_drivers_gitea.driver:GiteaApi"
```

Install: `uv add "skein-drivers-gitea @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/gitea"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the API of the server, such as https://git.example.com/api/v1. | `base_url` | `SKEIN_DRIVERS__GITEA__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__GITEA__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__GITEA__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__GITEA__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__GITEA__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__GITEA__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__GITEA__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__GITEA__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__GITEA__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__GITEA__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__GITEA__MAX_PAGES` |

### `ScriptedGitea`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.gitea]
use = "skein_drivers_gitea.driver:ScriptedGitea"
```

Install: `uv add "skein-drivers-gitea @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/gitea"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Gitea.
# Real ones are in <capability>.json.
answers:
  list_admin_workflow_jobs: {}
  get_admin_runners: {}
  admin_create_runner_registration_token: null
  get_admin_runner: {}
  delete_admin_runner: null
  update_admin_runner: {}
  list_admin_workflow_runs: {}
  admin_cron_list: []
  admin_cron_run: null
  admin_get_all_emails: []
  admin_search_emails: []
  admin_list_hooks: []
  admin_create_hook: {}
  admin_get_hook: {}
  admin_delete_hook: null
  admin_edit_hook: {}
  admin_get_all_orgs: []
  admin_list_packages: []
  admin_unadopted_list: []
  admin_adopt_repository: null
  admin_delete_unadopted_repository: null
  admin_search_users: []
  admin_create_user: {}
  admin_delete_user: null
  admin_edit_user: {}
  admin_list_user_badges: []
  admin_add_user_badges: null
  admin_delete_user_badges: null
  admin_create_public_key: {}
  admin_delete_user_public_key: null
  admin_create_org: {}
  admin_rename_user: null
  admin_create_repo: {}
  list_gitignores_templates: []
  get_gitignore_template_info: {}
  list_label_templates: []
  get_label_template_info: []
  list_license_templates: []
  get_license_template_info: {}
  render_markdown: null
  render_markdown_raw: null
  render_markup: null
  notify_get_list: []
  notify_read_list: []
  notify_new_available: {}
  notify_get_thread: {}
  notify_read_thread: {}
  create_org_repo_deprecated: {}
  org_get_all: []
  org_create: {}
  org_get: {}
  org_delete: null
  org_edit: {}
  get_org_workflow_jobs: {}
  get_org_runners: {}
  org_create_runner_registration_token: null
  get_org_runner: {}
  delete_org_runner: null
  update_org_runner: {}
  get_org_workflow_runs: {}
  org_list_actions_secrets: []
  update_org_secret: null
  delete_org_secret: null
  get_org_variables_list: []
  get_org_variable: {}
  update_org_variable: null
  create_org_variable: null
  delete_org_variable: {}
  org_list_activity_feeds: []
  org_update_avatar: null
  org_delete_avatar: null
  organization_list_blocks: []
  organization_check_user_block: null
  organization_block_user: null
  organization_unblock_user: null
  org_list_hooks: []
  org_create_hook: {}
  org_get_hook: {}
  org_delete_hook: null
  org_edit_hook: {}
  org_list_labels: []
  org_create_label: {}
  org_get_label: {}
  org_delete_label: null
  org_edit_label: {}
  org_list_members: []
  org_is_member: null
  org_delete_member: null
  org_list_projects: []
  org_create_project: {}
  org_get_project: {}
  org_delete_project: null
  org_edit_project: {}
  org_list_project_columns: []
  org_create_project_column: {}
  org_move_project_columns: null
  org_get_project_column: {}
  org_delete_project_column: null
  org_edit_project_column: {}
  org_set_default_project_column: null
  org_list_project_column_issues: []
  org_add_issue_to_project_column: null
  org_remove_issue_from_project_column: null
  org_move_project_issue: null
  org_list_public_members: []
  org_is_public_member: null
  org_publicize_member: null
  org_conceal_member: null
  rename_org: null
  org_list_repos: []
  create_org_repo: {}
  org_delete_repos: null
  org_list_teams: []
  org_create_team: {}
  team_search: {}
  list_packages: []
  list_package_versions: []
  delete_package: null
  get_latest_package_version: {}
  link_package: null
  unlink_package: null
  get_package: {}
  delete_package_version: null
  list_package_files: []
  issue_search_issues: []
  repo_migrate: {}
  repo_search: {}
  repo_get: {}
  repo_delete: null
  repo_edit: {}
  get_artifacts: {}
  get_artifact: {}
  delete_artifact: null
  download_artifact: null
  list_workflow_jobs: {}
  get_workflow_job: {}
  download_actions_run_job_logs: null
  get_repo_runners: {}
  repo_create_runner_registration_token: null
  get_repo_runner: {}
  delete_repo_runner: null
  update_repo_runner: {}
  get_workflow_runs: {}
  get_workflow_run: {}
  delete_action_run: null
  approve_workflow_run: {}
  get_artifacts_of_run: {}
  get_workflow_run_attempt: {}
  list_workflow_run_attempt_jobs: {}
  cancel_workflow_run: {}
  force_cancel_workflow_run: {}
  list_workflow_run_jobs: {}
  rerun_workflow_job: {}
  get_workflow_run_logs: null
  rerun_workflow_run: {}
  rerun_failed_workflow_run: null
  repo_list_actions_secrets: []
  update_repo_secret: null
  delete_repo_secret: null
  list_action_tasks: {}
  get_repo_variables_list: []
  get_repo_variable: {}
  update_repo_variable: null
  create_repo_variable: null
  delete_repo_variable: {}
  actions_list_repository_workflows: {}
  actions_get_workflow: {}
  actions_disable_workflow: null
  actions_dispatch_workflow: {}
  actions_enable_workflow: null
  actions_list_workflow_runs: {}
  repo_list_activity_feeds: []
  repo_get_archive: null
  repo_get_assignees: []
  repo_check_assignee: null
  repo_update_avatar: null
  repo_delete_avatar: null
  repo_list_branch_protection: []
  repo_create_branch_protection: {}
  repo_update_branch_protection_priories: null
  repo_get_branch_protection: {}
  repo_delete_branch_protection: null
  repo_edit_branch_protection: {}
  repo_list_branches: []
  repo_create_branch: {}
  repo_get_branch: {}
  repo_update_branch: null
  repo_delete_branch: null
  repo_rename_branch: null
  repo_list_collaborators: []
  repo_check_collaborator: null
  repo_add_collaborator: null
  repo_delete_collaborator: null
  repo_get_repo_permissions: {}
  repo_get_all_commits: []
  repo_get_combined_status_by_ref: {}
  repo_list_statuses_by_ref: []
  repo_get_commit_pull_request: {}
  repo_compare_diff: {}
  repo_get_contents_list: []
  repo_change_files: {}
  repo_get_contents_ext: {}
  repo_get_contents: {}
  repo_update_file: {}
  repo_create_file: {}
  repo_delete_file: {}
  repo_apply_diff_patch: {}
  repo_get_editor_config: null
  repo_get_file_contents: []
  repo_get_file_contents_post: []
  list_forks: []
  create_fork: {}
  get_blob: {}
  repo_get_single_commit: {}
  repo_download_commit_diff_or_patch: null
  repo_get_note: {}
  repo_list_all_git_refs: []
  repo_list_git_refs: []
  get_annotated_tag: {}
  get_tree: {}
  repo_list_hooks: []
  repo_create_hook: {}
  repo_list_git_hooks: []
  repo_get_git_hook: {}
  repo_delete_git_hook: null
  repo_edit_git_hook: {}
  repo_get_hook: {}
  repo_delete_hook: null
  repo_edit_hook: {}
  repo_test_hook: null
  repo_get_issue_config: {}
  repo_validate_issue_config: {}
  repo_get_issue_templates: []
  issue_list_issues: []
  issue_create_issue: {}
  issue_get_repo_comments: []
  issue_get_comment: {}
  issue_delete_comment: null
  issue_edit_comment: {}
  issue_list_issue_comment_attachments: []
  issue_create_issue_comment_attachment: {}
  issue_get_issue_comment_attachment: {}
  issue_delete_issue_comment_attachment: null
  issue_edit_issue_comment_attachment: {}
  issue_get_comment_reactions: []
  issue_post_comment_reaction: {}
  issue_delete_comment_reaction: null
  repo_list_pinned_issues: []
  issue_get_issue: {}
  issue_delete: null
  issue_edit_issue: {}
  issue_list_issue_attachments: []
  issue_create_issue_attachment: {}
  issue_get_issue_attachment: {}
  issue_delete_issue_attachment: null
  issue_edit_issue_attachment: {}
  issue_add_assignees: {}
  issue_remove_assignees: {}
  issue_check_assignee: null
  issue_list_blocks: []
  issue_create_issue_blocking: {}
  issue_remove_issue_blocking: {}
  issue_get_comments: []
  issue_create_comment: {}
  issue_delete_comment_deprecated: null
  issue_edit_comment_deprecated: {}
  issue_edit_issue_deadline: {}
  issue_list_issue_dependencies: []
  issue_create_issue_dependencies: {}
  issue_remove_issue_dependencies: {}
  issue_get_labels: []
  issue_replace_labels: []
  issue_add_label: []
  issue_clear_labels: null
  issue_remove_label: null
  issue_lock_issue: null
  issue_unlock_issue: null
  pin_issue: null
  unpin_issue: null
  move_issue_pin: null
  issue_get_issue_reactions: []
  issue_post_issue_reaction: {}
  issue_delete_issue_reaction: null
  issue_delete_stop_watch: null
  issue_start_stop_watch: null
  issue_stop_stop_watch: null
  issue_subscriptions: []
  issue_check_subscription: {}
  issue_add_subscription: null
  issue_delete_subscription: null
  issue_get_comments_and_timeline: []
  issue_tracked_times: []
  issue_add_time: {}
  issue_reset_time: null
  issue_delete_time: null
  repo_list_keys: []
  repo_create_key: {}
  repo_create_deploy_token: {}
  repo_get_key: {}
  repo_delete_key: null
  issue_list_labels: []
  issue_create_label: {}
  issue_get_label: {}
  issue_delete_label: null
  issue_edit_label: {}
  repo_get_languages: {}
  repo_get_licenses: []
  repo_get_raw_file_or_lfs: null
  repo_merge_upstream: {}
  issue_get_milestones_list: []
  issue_create_milestone: {}
  issue_get_milestone: {}
  issue_delete_milestone: null
  issue_edit_milestone: {}
  repo_mirror_sync: null
  repo_new_pin_allowed: {}
  notify_get_repo_list: []
  notify_read_repo_list: []
  repo_list_projects: []
  repo_create_project: {}
  repo_get_project: {}
  repo_delete_project: null
  repo_edit_project: {}
  repo_list_project_columns: []
  repo_create_project_column: {}
  repo_move_project_columns: null
  repo_get_project_column: {}
  repo_delete_project_column: null
  repo_edit_project_column: {}
  repo_set_default_project_column: null
  repo_list_project_column_issues: []
  repo_add_issue_to_project_column: null
  repo_remove_issue_from_project_column: null
  repo_move_project_issue: null
  repo_list_pull_requests: []
  repo_create_pull_request: {}
  repo_resolve_pull_review_comment: null
  repo_unresolve_pull_review_comment: null
  repo_list_pinned_pull_requests: []
  repo_get_pull_request_by_base_head: {}
  repo_get_pull_request: {}
  repo_edit_pull_request: {}
  repo_download_pull_diff_or_patch: null
  repo_create_pull_review_comment_reply: {}
  repo_get_pull_request_commits: []
  repo_get_pull_request_files: []
  repo_pull_request_is_merged: null
  repo_merge_pull_request: null
  repo_cancel_scheduled_auto_merge: null
  repo_create_pull_review_requests: []
  repo_delete_pull_review_requests: null
  repo_list_pull_reviews: []
  repo_create_pull_review: {}
  repo_get_pull_review: {}
  repo_submit_pull_review: {}
  repo_delete_pull_review: null
  repo_get_pull_review_comments: []
  repo_dismiss_pull_review: {}
  repo_un_dismiss_pull_review: {}
  repo_update_pull_request: null
  repo_list_push_mirrors: []
  repo_add_push_mirror: {}
  repo_push_mirror_sync: null
  repo_get_push_mirror_by_remote_name: {}
  repo_delete_push_mirror: null
  repo_get_raw_file: null
  repo_list_releases: []
  repo_create_release: {}
  repo_get_latest_release: {}
  repo_get_release_by_tag: {}
  repo_delete_release_by_tag: null
  repo_get_release: {}
  repo_delete_release: null
  repo_edit_release: {}
  repo_list_release_attachments: []
  repo_create_release_attachment: {}
  repo_get_release_attachment: {}
  repo_delete_release_attachment: null
  repo_edit_release_attachment: {}
  repo_get_reviewers: []
  repo_signing_key: null
  repo_signing_key_ssh: null
  repo_list_stargazers: []
  repo_list_statuses: []
  repo_create_status: {}
  repo_list_subscribers: []
  user_current_check_subscription: {}
  user_current_put_subscription: {}
  user_current_delete_subscription: null
  repo_list_tag_protection: []
  repo_create_tag_protection: {}
  repo_get_tag_protection: {}
  repo_delete_tag_protection: null
  repo_edit_tag_protection: {}
  repo_list_tags: []
  repo_create_tag: {}
  repo_get_tag: {}
  repo_delete_tag: null
  repo_list_teams: []
  repo_check_team: {}
  repo_add_team: null
  repo_delete_team: null
  repo_tracked_times: []
  user_tracked_times: []
  repo_list_topics: {}
  repo_update_topics: null
  repo_add_topic: null
  repo_delete_topic: null
  repo_transfer: {}
  accept_repo_transfer: {}
  reject_repo_transfer: {}
  repo_create_wiki_page: {}
  repo_get_wiki_page: {}
  repo_delete_wiki_page: null
  repo_edit_wiki_page: {}
  repo_get_wiki_pages: []
  repo_get_wiki_page_revisions: {}
  generate_repo: {}
  repo_get_by_id: {}
  get_general_api_settings: {}
  get_general_attachment_settings: {}
  get_general_repository_settings: {}
  get_general_ui_settings: {}
  get_signing_key: null
  get_signing_key_ssh: null
  org_get_team: {}
  org_delete_team: null
  org_edit_team: {}
  org_list_team_activity_feeds: []
  org_list_team_members: []
  org_list_team_member: {}
  org_add_team_member: null
  org_remove_team_member: null
  org_list_team_repos: []
  org_list_team_repo: {}
  org_add_team_repository: null
  org_remove_team_repository: null
  get_current_token: {}
  delete_current_token: null
  topic_search: {}
  user_get_current: {}
  get_user_workflow_jobs: {}
  get_user_runners: {}
  user_create_runner_registration_token: null
  get_user_runner: {}
  delete_user_runner: null
  update_user_runner: {}
  get_user_workflow_runs: {}
  update_user_secret: null
  delete_user_secret: null
  get_user_variables_list: []
  get_user_variable: {}
  update_user_variable: null
  create_user_variable: null
  delete_user_variable: null
  user_get_oauth2_application: []
  user_create_o_auth2_application: {}
  user_get_o_auth2_application: {}
  user_delete_o_auth2_application: null
  user_update_o_auth2_application: {}
  user_update_avatar: null
  user_delete_avatar: null
  user_list_blocks: []
  user_check_user_block: null
  user_block_user: null
  user_unblock_user: null
  user_list_emails: []
  user_add_email: []
  user_delete_email: null
  user_current_list_followers: []
  user_current_list_following: []
  user_current_check_following: null
  user_current_put_follow: null
  user_current_delete_follow: null
  get_verification_token: null
  user_verify_gpg_key: {}
  user_current_list_gpg_keys: []
  user_current_post_gpg_key: {}
  user_current_get_gpg_key: {}
  user_current_delete_gpg_key: null
  user_list_hooks: []
  user_create_hook: {}
  user_get_hook: {}
  user_delete_hook: null
  user_edit_hook: {}
  user_current_list_keys: []
  user_current_post_key: {}
  user_current_get_key: {}
  user_current_delete_key: null
  org_list_current_user_orgs: []
  user_current_list_projects: []
  user_current_create_project: {}
  user_current_get_project: {}
  user_current_delete_project: null
  user_current_edit_project: {}
  user_current_list_project_columns: []
  user_current_create_project_column: {}
  user_current_move_project_columns: null
  user_current_get_project_column: {}
  user_current_delete_project_column: null
  user_current_edit_project_column: {}
  user_current_set_default_project_column: null
  user_current_list_project_column_issues: []
  user_current_add_issue_to_project_column: null
  user_current_remove_issue_from_project_column: null
  user_current_move_project_issue: null
  user_current_list_repos: []
  create_current_user_repo: {}
  get_user_settings: {}
  update_user_settings: {}
  user_current_list_starred: []
  user_current_check_starring: null
  user_current_put_star: null
  user_current_delete_star: null
  user_get_stop_watches: []
  user_current_list_subscriptions: []
  user_list_teams: []
  user_current_tracked_times: []
  user_search: {}
  user_get: {}
  user_list_activity_feeds: []
  user_list_followers: []
  user_list_following: []
  user_check_following: null
  user_list_gpg_keys: []
  user_get_heatmap_data: []
  user_list_keys: []
  org_list_user_orgs: []
  org_get_user_permissions: {}
  user_list_projects: []
  user_list_repos: []
  user_list_starred: []
  user_list_subscriptions: []
  user_get_tokens: []
  user_create_token: {}
  user_delete_access_token: null
  get_version: {}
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
