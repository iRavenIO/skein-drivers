# Driver `bitbucket`

Bitbucket API, version 2.0.

Package `skein-drivers-bitbucket` · interface 1

## How to use

```toml
# skein.toml
[drivers.bitbucket]
use = "skein_drivers_bitbucket:BitbucketApi"
```

The token comes from the environment: `SKEIN_DRIVERS__BITBUCKET__TOKEN`. Other ways to log in, files, pages and flags: [docs/bitbucket.md](../docs/bitbucket.md).

`post_repositories_hooks` and `post_repositories_pipelines_config_runners` have no body, because Atlassian's description gives none. Send one with `api_post`, such as `api_post("/repositories/{workspace}/{repo_slug}/hooks", body={...})`.

## About

298 operations, by tag, and a raw call for each method:

- Addon: delete_addon, put_addon, get_addon_client_key
- Webhooks: get_hook_events, get_hook_events_by_subject_type
- Repositories: get_repositories_by_workspace, delete_repositories_by_repo_slug,
  get_repositories_by_repo_slug, post_repositories_by_repo_slug,
  put_repositories_by_repo_slug, get_repositories_forks, post_repositories_forks,
  get_repositories_hooks, post_repositories_hooks, get_repositories_hooks_by_uid,
  put_repositories_hooks_by_uid, delete_repositories_hooks_by_uid,
  get_repositories_override_settings, put_repositories_override_settings,
  get_repositories_permissions_config_groups,
  delete_repositories_permissions_config_groups_by_group_slug,
  get_repositories_permissions_config_groups_by_group_slug,
  put_repositories_permissions_config_groups_by_group_slug,
  get_repositories_permissions_config_users,
  delete_repositories_permissions_config_users_by_selected_user_id,
  get_repositories_permissions_config_users_by_selected_user_id,
  put_repositories_permissions_config_users_by_selected_user_id,
  get_repositories_watchers, get_user_workspaces_permissions_repositories
- Branch restrictions: get_repositories_branch_restrictions,
  post_repositories_branch_restrictions, delete_repositories_branch_restrictions_by_id,
  get_repositories_branch_restrictions_by_id, put_repositories_branch_restrictions_by_id
- Branching model: get_repositories_branching_model,
  get_repositories_branching_model_settings, put_repositories_branching_model_settings,
  get_repositories_effective_branching_model, get_workspaces_projects_branching_model,
  get_workspaces_projects_branching_model_settings,
  put_workspaces_projects_branching_model_settings
- Commits: get_repositories_commit_by_commit, delete_repositories_commit_approve,
  post_repositories_commit_approve, get_repositories_commit_comments,
  post_repositories_commit_comments, delete_repositories_commit_comments_by_comment_id,
  get_repositories_commit_comments_by_comment_id,
  put_repositories_commit_comments_by_comment_id, get_repositories_commits,
  post_repositories_commits, get_repositories_commits_by_revision,
  post_repositories_commits_by_revision, get_repositories_diff_by_spec,
  get_repositories_diffstat_by_spec, get_repositories_file_conflicts_by_spec,
  get_repositories_merge_base_by_revspec, get_repositories_patch_by_spec
- properties: put_repositories_commit_properties_by_property_name,
  delete_repositories_commit_properties_by_property_name,
  get_repositories_commit_properties_by_property_name,
  put_repositories_properties_by_property_name,
  delete_repositories_properties_by_property_name,
  get_repositories_properties_by_property_name,
  put_repositories_pullrequests_properties_by_property_name,
  delete_repositories_pullrequests_properties_by_property_name,
  get_repositories_pullrequests_properties_by_property_name,
  put_users_properties_by_property_name, delete_users_properties_by_property_name,
  get_users_properties_by_property_name
- Pullrequests: get_repositories_commit_pullrequests,
  get_repositories_default_reviewers,
  delete_repositories_default_reviewers_by_target_username,
  get_repositories_default_reviewers_by_target_username,
  put_repositories_default_reviewers_by_target_username,
  get_repositories_effective_default_reviewers, get_repositories_pullrequests,
  post_repositories_pullrequests,
  get_repositories_by_workspace_by_repo_slug_pullrequests_activity,
  get_repositories_pullrequests_by_pull_request_id,
  put_repositories_pullrequests_by_pull_request_id,
  get_repositories_by_workspace_by_repo_slug_pullrequests_by_pull_request_id_activity,
  delete_repositories_pullrequests_approve, post_repositories_pullrequests_approve,
  get_repositories_pullrequests_comments, post_repositories_pullrequests_comments,
  delete_repositories_pullrequests_comments_by_comment_id,
  get_repositories_pullrequests_comments_by_comment_id,
  put_repositories_pullrequests_comments_by_comment_id,
  delete_repositories_pullrequests_comments_resolve,
  post_repositories_pullrequests_comments_resolve,
  get_repositories_pullrequests_commits, get_repositories_pullrequests_conflicts,
  post_repositories_pullrequests_decline, get_repositories_pullrequests_diff,
  get_repositories_pullrequests_diffstat, post_repositories_pullrequests_merge,
  get_repositories_pullrequests_merge_task_status_by_task_id,
  get_repositories_pullrequests_mergeability_checks,
  get_repositories_pullrequests_patch, delete_repositories_pullrequests_request_changes,
  post_repositories_pullrequests_request_changes,
  get_repositories_pullrequests_statuses, get_repositories_pullrequests_tasks,
  post_repositories_pullrequests_tasks,
  delete_repositories_pullrequests_tasks_by_task_id,
  get_repositories_pullrequests_tasks_by_task_id,
  put_repositories_pullrequests_tasks_by_task_id
- Reports: get_repositories_commit_reports,
  put_repositories_commit_reports_by_report_id,
  get_repositories_commit_reports_by_report_id,
  delete_repositories_commit_reports_by_report_id,
  get_repositories_commit_reports_annotations,
  post_repositories_commit_reports_annotations,
  get_repositories_commit_reports_annotations_by_annotation_id,
  put_repositories_commit_reports_annotations_by_annotation_id,
  delete_repositories_commit_reports_annotations_by_annotation_id
- Commit statuses: get_repositories_commit_statuses,
  post_repositories_commit_statuses_build,
  get_repositories_commit_statuses_build_by_key,
  put_repositories_commit_statuses_build_by_key
- Deployments: get_repositories_deploy_keys, post_repositories_deploy_keys,
  delete_repositories_deploy_keys_by_key_id, get_repositories_deploy_keys_by_key_id,
  put_repositories_deploy_keys_by_key_id, get_repositories_deployments,
  get_repositories_deployments_by_deployment_uuid, get_repositories_environments,
  post_repositories_environments, get_repositories_environments_by_environment_uuid,
  delete_repositories_environments_by_environment_uuid,
  post_repositories_environments_changes, get_workspaces_projects_deploy_keys,
  post_workspaces_projects_deploy_keys,
  delete_workspaces_projects_deploy_keys_by_key_id,
  get_workspaces_projects_deploy_keys_by_key_id
- Pipelines: get_repositories_deployments_config_environments_variables,
  post_repositories_deployments_config_environments_variables,
  put_repositories_deployments_config_environments_variables_by_variable_uuid,
  delete_repositories_deployments_config_environments_variables_by_variable_uuid,
  get_repositories_pipelines, post_repositories_pipelines,
  get_repositories_pipelines_config_caches, delete_repositories_pipelines_config_caches,
  delete_repositories_pipelines_config_caches_by_cache_uuid,
  get_repositories_pipelines_config_caches_content_uri,
  get_repositories_pipelines_config_runners, post_repositories_pipelines_config_runners,
  get_repositories_pipelines_config_runners_by_runner_uuid,
  put_repositories_pipelines_config_runners_by_runner_uuid,
  delete_repositories_pipelines_config_runners_by_runner_uuid,
  get_repositories_pipelines_by_pipeline_uuid, get_repositories_pipelines_steps,
  get_repositories_pipelines_steps_by_step_uuid, get_repositories_pipelines_steps_log,
  get_repositories_pipelines_steps_logs_by_log_uuid,
  post_repositories_pipelines_steps_start,
  get_repositories_pipelines_steps_test_reports,
  get_repositories_pipelines_steps_test_reports_test_cases,
  get_repositories_pipelines_steps_test_reports_test_cases_test_case_reasons,
  post_repositories_pipelines_stop_pipeline, get_repositories_pipelines_config,
  put_repositories_pipelines_config, put_repositories_pipelines_config_build_number,
  post_repositories_pipelines_config_schedules,
  get_repositories_pipelines_config_schedules,
  get_repositories_pipelines_config_schedules_by_schedule_uuid,
  put_repositories_pipelines_config_schedules_by_schedule_uuid,
  delete_repositories_pipelines_config_schedules_by_schedule_uuid,
  get_repositories_pipelines_config_schedules_executions,
  get_repositories_pipelines_config_ssh_key_pair,
  put_repositories_pipelines_config_ssh_key_pair,
  delete_repositories_pipelines_config_ssh_key_pair,
  get_repositories_pipelines_config_ssh_known_hosts,
  post_repositories_pipelines_config_ssh_known_hosts,
  get_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid,
  put_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid,
  delete_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid,
  get_repositories_pipelines_config_variables,
  post_repositories_pipelines_config_variables,
  get_repositories_pipelines_config_variables_by_variable_uuid,
  put_repositories_pipelines_config_variables_by_variable_uuid,
  delete_repositories_pipelines_config_variables_by_variable_uuid,
  get_teams_pipelines_config_variables, post_teams_pipelines_config_variables,
  get_teams_pipelines_config_variables_by_variable_uuid,
  put_teams_pipelines_config_variables_by_variable_uuid,
  delete_teams_pipelines_config_variables_by_variable_uuid,
  get_users_pipelines_config_variables, post_users_pipelines_config_variables,
  get_users_pipelines_config_variables_by_variable_uuid,
  put_users_pipelines_config_variables_by_variable_uuid,
  delete_users_pipelines_config_variables_by_variable_uuid,
  get_workspaces_pipelines_config_identity_oidc_well_known_openid_configuration,
  get_workspaces_pipelines_config_identity_oidc_keys_json,
  get_workspaces_pipelines_config_runners, post_workspaces_pipelines_config_runners,
  get_workspaces_pipelines_config_runners_by_runner_uuid,
  put_workspaces_pipelines_config_runners_by_runner_uuid,
  delete_workspaces_pipelines_config_runners_by_runner_uuid,
  get_workspaces_pipelines_config_variables, post_workspaces_pipelines_config_variables,
  get_workspaces_pipelines_config_variables_by_variable_uuid,
  put_workspaces_pipelines_config_variables_by_variable_uuid,
  delete_workspaces_pipelines_config_variables_by_variable_uuid
- Downloads: get_repositories_downloads, post_repositories_downloads,
  delete_repositories_downloads_by_filename, get_repositories_downloads_by_filename
- Source: get_repositories_filehistory_by_path, get_repositories_src,
  post_repositories_src, get_repositories_src_by_path
- Merge queues: get_repositories_merge_queues,
  get_repositories_merge_queues_by_merge_queue_uuid,
  get_repositories_merge_queues_queue,
  get_repositories_merge_queues_queue_by_pullrequest_id,
  delete_repositories_merge_queues_queue_by_pullrequest_id
- Refs: get_repositories_refs, get_repositories_refs_branches,
  post_repositories_refs_branches, delete_repositories_refs_branches_by_name,
  get_repositories_refs_branches_by_name, get_repositories_refs_tags,
  post_repositories_refs_tags, delete_repositories_refs_tags_by_name,
  get_repositories_refs_tags_by_name
- Snippets: post_snippets, get_snippets_by_workspace, post_snippets_by_workspace,
  delete_snippets_by_encoded_id, get_snippets_by_encoded_id, put_snippets_by_encoded_id,
  get_snippets_comments, post_snippets_comments, delete_snippets_comments_by_comment_id,
  get_snippets_comments_by_comment_id, put_snippets_comments_by_comment_id,
  get_snippets_commits, get_snippets_commits_by_revision,
  get_snippets_by_workspace_by_encoded_id_files_by_path, delete_snippets_watch,
  get_snippets_watch, put_snippets_watch, get_snippets_watchers,
  delete_snippets_by_node_id, get_snippets_by_node_id, put_snippets_by_node_id,
  get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path, get_snippets_diff,
  get_snippets_patch
- Users: get_user, get_user_emails, get_user_emails_by_email, get_users_by_selected_user
- Workspaces: get_user_workspaces, get_user_workspaces_permission,
  get_workspaces_by_workspace, post_workspaces_codesearch, get_workspaces_hooks,
  post_workspaces_hooks, get_workspaces_hooks_by_uid, put_workspaces_hooks_by_uid,
  delete_workspaces_hooks_by_uid, get_workspaces_members,
  get_workspaces_members_by_member, get_workspaces_permissions,
  get_workspaces_permissions_repositories,
  get_workspaces_permissions_repositories_by_repo_slug, get_workspaces_projects,
  get_workspaces_pullrequests_by_selected_user, get_workspaces_settings_gpg_public_key
- GPG: get_users_gpg_keys, post_users_gpg_keys, delete_users_gpg_keys_by_fingerprint,
  get_users_gpg_keys_by_fingerprint
- SSH: get_users_ssh_keys, post_users_ssh_keys, delete_users_ssh_keys_by_key_id,
  get_users_ssh_keys_by_key_id, put_users_ssh_keys_by_key_id
- Projects: post_workspaces_projects, delete_workspaces_projects_by_project_key,
  get_workspaces_projects_by_project_key, put_workspaces_projects_by_project_key,
  get_workspaces_projects_default_reviewers,
  delete_workspaces_projects_default_reviewers_by_selected_user,
  get_workspaces_projects_default_reviewers_by_selected_user,
  put_workspaces_projects_default_reviewers_by_selected_user,
  get_workspaces_projects_permissions_config_groups,
  delete_workspaces_projects_permissions_config_groups_by_group_slug,
  get_workspaces_projects_permissions_config_groups_by_group_slug,
  put_workspaces_projects_permissions_config_groups_by_group_slug,
  get_workspaces_projects_permissions_config_users,
  delete_workspaces_projects_permissions_config_users_by_selected_user_id,
  get_workspaces_projects_permissions_config_users_by_selected_user_id,
  put_workspaces_projects_permissions_config_users_by_selected_user_id

## Capabilities

### `delete_addon() -> Any`

Delete an app.

`DELETE /addon`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_addon() -> Any`

Update an installed app.

`PUT /addon`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_addon_client_key(addon_key: str) -> Any`

Get the client key of a Connect addon.

`GET /addon/{addon_key}/client-key`

- Flags: read-only
- A step that uses it is safe: yes

### `get_hook_events() -> Any`

Get a webhook resource.

`GET /hook_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_hook_events_by_subject_type(subject_type: str) -> Any`

List subscribable webhook types.

`GET /hook_events/{subject_type}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_by_workspace(workspace: str, role: str | None = None, q: str | None = None, sort: str | None = None) -> Any`

List repositories in a workspace.

`GET /repositories/{workspace}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_by_repo_slug(workspace: str, repo_slug: str, redirect_to: str | None = None) -> Any`

Delete a repository.

`DELETE /repositories/{workspace}/{repo_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_by_repo_slug(workspace: str, repo_slug: str) -> Any`

Get a repository.

`GET /repositories/{workspace}/{repo_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_by_repo_slug(workspace: str, repo_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository.

`POST /repositories/{workspace}/{repo_slug}`

- Flags: neither
- A step that uses it is safe: no

### `put_repositories_by_repo_slug(workspace: str, repo_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a repository.

`PUT /repositories/{workspace}/{repo_slug}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_branch_restrictions(workspace: str, repo_slug: str, kind: str | None = None, pattern: str | None = None) -> Any`

List branch restrictions.

`GET /repositories/{workspace}/{repo_slug}/branch-restrictions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_branch_restrictions(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create a branch restriction rule.

`POST /repositories/{workspace}/{repo_slug}/branch-restrictions`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_branch_restrictions_by_id(workspace: str, repo_slug: str, id: str) -> Any`

Delete a branch restriction rule.

`DELETE /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_branch_restrictions_by_id(workspace: str, repo_slug: str, id: str) -> Any`

Get a branch restriction rule.

`GET /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_branch_restrictions_by_id(workspace: str, repo_slug: str, id: str, body: dict[str, typing.Any]) -> Any`

Update a branch restriction rule.

`PUT /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_branching_model(workspace: str, repo_slug: str) -> Any`

Get the branching model for a repository.

`GET /repositories/{workspace}/{repo_slug}/branching-model`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_branching_model_settings(workspace: str, repo_slug: str) -> Any`

Get the branching model config for a repository.

`GET /repositories/{workspace}/{repo_slug}/branching-model/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_branching_model_settings(workspace: str, repo_slug: str) -> Any`

Update the branching model config for a repository.

`PUT /repositories/{workspace}/{repo_slug}/branching-model/settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_by_commit(workspace: str, repo_slug: str, commit: str) -> Any`

Get a commit.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_commit_approve(workspace: str, repo_slug: str, commit: str) -> Any`

Unapprove a commit.

`DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/approve`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_commit_approve(workspace: str, repo_slug: str, commit: str) -> Any`

Approve a commit.

`POST /repositories/{workspace}/{repo_slug}/commit/{commit}/approve`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_commit_comments(workspace: str, repo_slug: str, commit: str, q: str | None = None, sort: str | None = None) -> Any`

List a commit's comments.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_commit_comments(workspace: str, repo_slug: str, commit: str, body: dict[str, typing.Any]) -> Any`

Create comment for a commit.

`POST /repositories/{workspace}/{repo_slug}/commit/{commit}/comments`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_commit_comments_by_comment_id(workspace: str, repo_slug: str, commit: str, comment_id: int) -> Any`

Delete a commit comment.

`DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_comments_by_comment_id(workspace: str, repo_slug: str, commit: str, comment_id: int) -> Any`

Get a commit comment.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_commit_comments_by_comment_id(workspace: str, repo_slug: str, commit: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a commit comment.

`PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_repositories_commit_properties_by_property_name(workspace: str, repo_slug: str, commit: str, app_key: str, property_name: str, body: dict[str, typing.Any]) -> Any`

Update a commit application property. Deprecated.

`PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_commit_properties_by_property_name(workspace: str, repo_slug: str, commit: str, app_key: str, property_name: str) -> Any`

Delete a commit application property. Deprecated.

`DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_properties_by_property_name(workspace: str, repo_slug: str, commit: str, app_key: str, property_name: str) -> Any`

Get a commit application property. Deprecated.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_commit_pullrequests(workspace: str, repo_slug: str, commit: str, page: int | None = None, pagelen: int | None = None) -> Any`

List pull requests that contain a commit.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/pullrequests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_commit_reports(workspace: str, repo_slug: str, commit: str) -> Any`

List reports.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_commit_reports_by_report_id(workspace: str, repo_slug: str, commit: str, report_id: str, body: dict[str, typing.Any]) -> Any`

Create or update a report.

`PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_reports_by_report_id(workspace: str, repo_slug: str, commit: str, report_id: str) -> Any`

Get a report.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_commit_reports_by_report_id(workspace: str, repo_slug: str, commit: str, report_id: str) -> Any`

Delete a report.

`DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_reports_annotations(workspace: str, repo_slug: str, commit: str, report_id: str) -> Any`

List annotations.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_commit_reports_annotations(workspace: str, repo_slug: str, commit: str, report_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk create or update annotations.

`POST /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_commit_reports_annotations_by_annotation_id(workspace: str, repo_slug: str, commit: str, report_id: str, annotation_id: str) -> Any`

Get an annotation.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_commit_reports_annotations_by_annotation_id(workspace: str, repo_slug: str, commit: str, report_id: str, annotation_id: str, body: dict[str, typing.Any]) -> Any`

Create or update an annotation.

`PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_commit_reports_annotations_by_annotation_id(workspace: str, repo_slug: str, commit: str, report_id: str, annotation_id: str) -> Any`

Delete an annotation.

`DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commit_statuses(workspace: str, repo_slug: str, commit: str, refname: str | None = None, q: str | None = None, sort: str | None = None) -> Any`

List commit statuses for a commit.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_commit_statuses_build(workspace: str, repo_slug: str, commit: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a build status for a commit.

`POST /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_commit_statuses_build_by_key(workspace: str, repo_slug: str, commit: str, key: str) -> Any`

Get a build status for a commit.

`GET /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_commit_statuses_build_by_key(workspace: str, repo_slug: str, commit: str, key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a build status for a commit.

`PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_commits(workspace: str, repo_slug: str) -> Any`

List commits.

`GET /repositories/{workspace}/{repo_slug}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_commits(workspace: str, repo_slug: str) -> Any`

List commits with include/exclude.

`POST /repositories/{workspace}/{repo_slug}/commits`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_commits_by_revision(workspace: str, repo_slug: str, revision: str) -> Any`

List commits for revision.

`GET /repositories/{workspace}/{repo_slug}/commits/{revision}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_commits_by_revision(workspace: str, repo_slug: str, revision: str) -> Any`

List commits for revision using include/exclude.

`POST /repositories/{workspace}/{repo_slug}/commits/{revision}`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_default_reviewers(workspace: str, repo_slug: str) -> Any`

List default reviewers.

`GET /repositories/{workspace}/{repo_slug}/default-reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_default_reviewers_by_target_username(workspace: str, repo_slug: str, target_username: str) -> Any`

Remove a user from the default reviewers.

`DELETE /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_default_reviewers_by_target_username(workspace: str, repo_slug: str, target_username: str) -> Any`

Get a default reviewer.

`GET /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_default_reviewers_by_target_username(workspace: str, repo_slug: str, target_username: str) -> Any`

Add a user to the default reviewers.

`PUT /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_deploy_keys(workspace: str, repo_slug: str) -> Any`

List repository deploy keys.

`GET /repositories/{workspace}/{repo_slug}/deploy-keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_deploy_keys(workspace: str, repo_slug: str) -> Any`

Add a repository deploy key.

`POST /repositories/{workspace}/{repo_slug}/deploy-keys`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_deploy_keys_by_key_id(workspace: str, repo_slug: str, key_id: str) -> Any`

Delete a repository deploy key.

`DELETE /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_deploy_keys_by_key_id(workspace: str, repo_slug: str, key_id: str) -> Any`

Get a repository deploy key.

`GET /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_deploy_keys_by_key_id(workspace: str, repo_slug: str, key_id: str) -> Any`

Update a repository deploy key.

`PUT /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_deployments(workspace: str, repo_slug: str) -> Any`

List deployments.

`GET /repositories/{workspace}/{repo_slug}/deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_deployments_by_deployment_uuid(workspace: str, repo_slug: str, deployment_uuid: str) -> Any`

Get a deployment.

`GET /repositories/{workspace}/{repo_slug}/deployments/{deployment_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_deployments_config_environments_variables(workspace: str, repo_slug: str, environment_uuid: str) -> Any`

List variables for an environment.

`GET /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_deployments_config_environments_variables(workspace: str, repo_slug: str, environment_uuid: str, body: dict[str, typing.Any]) -> Any`

Create a variable for an environment.

`POST /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables`

- Flags: neither
- A step that uses it is safe: no

### `put_repositories_deployments_config_environments_variables_by_variable_uuid(workspace: str, repo_slug: str, environment_uuid: str, variable_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a variable for an environment.

`PUT /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_deployments_config_environments_variables_by_variable_uuid(workspace: str, repo_slug: str, environment_uuid: str, variable_uuid: str) -> Any`

Delete a variable for an environment.

`DELETE /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_diff_by_spec(workspace: str, repo_slug: str, spec: str, context: int | None = None, path: str | None = None, ignore_whitespace: bool | None = None, binary: bool | None = None, renames: bool | None = None, merge: bool | None = None, topic: bool | None = None) -> Any`

Compare two commits.

`GET /repositories/{workspace}/{repo_slug}/diff/{spec}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_diffstat_by_spec(workspace: str, repo_slug: str, spec: str, ignore_whitespace: bool | None = None, merge: bool | None = None, path: str | None = None, renames: bool | None = None, topic: bool | None = None) -> Any`

Compare two commit diff stats.

`GET /repositories/{workspace}/{repo_slug}/diffstat/{spec}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_downloads(workspace: str, repo_slug: str) -> Any`

List download artifacts.

`GET /repositories/{workspace}/{repo_slug}/downloads`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_downloads(workspace: str, repo_slug: str) -> Any`

Upload a download artifact.

`POST /repositories/{workspace}/{repo_slug}/downloads`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_downloads_by_filename(workspace: str, repo_slug: str, filename: str) -> Any`

Delete a download artifact.

`DELETE /repositories/{workspace}/{repo_slug}/downloads/{filename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_downloads_by_filename(workspace: str, repo_slug: str, filename: str) -> Any`

Get a download artifact link.

`GET /repositories/{workspace}/{repo_slug}/downloads/{filename}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_effective_branching_model(workspace: str, repo_slug: str) -> Any`

Get the effective, or currently applied, branching model for a repository.

`GET /repositories/{workspace}/{repo_slug}/effective-branching-model`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_effective_default_reviewers(workspace: str, repo_slug: str) -> Any`

List effective default reviewers.

`GET /repositories/{workspace}/{repo_slug}/effective-default-reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_environments(workspace: str, repo_slug: str) -> Any`

List environments.

`GET /repositories/{workspace}/{repo_slug}/environments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_environments(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create an environment.

`POST /repositories/{workspace}/{repo_slug}/environments`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_environments_by_environment_uuid(workspace: str, repo_slug: str, environment_uuid: str) -> Any`

Get an environment.

`GET /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_environments_by_environment_uuid(workspace: str, repo_slug: str, environment_uuid: str) -> Any`

Delete an environment.

`DELETE /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_environments_changes(workspace: str, repo_slug: str, environment_uuid: str) -> Any`

Update an environment.

`POST /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}/changes`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_file_conflicts_by_spec(workspace: str, repo_slug: str, spec: str) -> Any`

Get file conflicts for a commit spec.

`GET /repositories/{workspace}/{repo_slug}/file-conflicts/{spec}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_filehistory_by_path(workspace: str, repo_slug: str, commit: str, path: str, renames: str | None = None, q: str | None = None, sort: str | None = None) -> Any`

List commits that modified a file.

`GET /repositories/{workspace}/{repo_slug}/filehistory/{commit}/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_forks(workspace: str, repo_slug: str, role: str | None = None, q: str | None = None, sort: str | None = None) -> Any`

List repository forks.

`GET /repositories/{workspace}/{repo_slug}/forks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_forks(workspace: str, repo_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Fork a repository.

`POST /repositories/{workspace}/{repo_slug}/forks`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_hooks(workspace: str, repo_slug: str) -> Any`

List webhooks for a repository.

`GET /repositories/{workspace}/{repo_slug}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_hooks(workspace: str, repo_slug: str) -> Any`

Create a webhook for a repository.

`POST /repositories/{workspace}/{repo_slug}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_hooks_by_uid(workspace: str, repo_slug: str, uid: str) -> Any`

Get a webhook for a repository.

`GET /repositories/{workspace}/{repo_slug}/hooks/{uid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_hooks_by_uid(workspace: str, repo_slug: str, uid: str) -> Any`

Update a webhook for a repository.

`PUT /repositories/{workspace}/{repo_slug}/hooks/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_hooks_by_uid(workspace: str, repo_slug: str, uid: str) -> Any`

Delete a webhook for a repository.

`DELETE /repositories/{workspace}/{repo_slug}/hooks/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_merge_base_by_revspec(workspace: str, repo_slug: str, revspec: str) -> Any`

Get the common ancestor between two commits.

`GET /repositories/{workspace}/{repo_slug}/merge-base/{revspec}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_merge_queues(workspace: str, repo_slug: str, target_branch: str | None = None, page: int | None = None, pagelen: int | None = None) -> Any`

List merge queues.

`GET /repositories/{workspace}/{repo_slug}/merge-queues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_merge_queues_by_merge_queue_uuid(workspace: str, repo_slug: str, merge_queue_uuid: str) -> Any`

Get a merge queue.

`GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_merge_queues_queue(workspace: str, repo_slug: str, merge_queue_uuid: str, page: int | None = None, pagelen: int | None = None) -> Any`

List pullrequests in a merge queue.

`GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_merge_queues_queue_by_pullrequest_id(workspace: str, repo_slug: str, merge_queue_uuid: str, pullrequest_id: int) -> Any`

Get a pullrequest in a merge queue.

`GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_merge_queues_queue_by_pullrequest_id(workspace: str, repo_slug: str, merge_queue_uuid: str, pullrequest_id: int) -> Any`

Remove a pullrequest from a merge queue.

`DELETE /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_override_settings(workspace: str, repo_slug: str) -> Any`

Retrieve the inheritance state for repository settings.

`GET /repositories/{workspace}/{repo_slug}/override-settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_override_settings(workspace: str, repo_slug: str) -> Any`

Set the inheritance state for repository settings.

`PUT /repositories/{workspace}/{repo_slug}/override-settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_patch_by_spec(workspace: str, repo_slug: str, spec: str) -> Any`

Get a patch for two commits.

`GET /repositories/{workspace}/{repo_slug}/patch/{spec}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_permissions_config_groups(workspace: str, repo_slug: str) -> Any`

List explicit group permissions for a repository.

`GET /repositories/{workspace}/{repo_slug}/permissions-config/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_permissions_config_groups_by_group_slug(workspace: str, repo_slug: str, group_slug: str) -> Any`

Delete an explicit group permission for a repository.

`DELETE /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_permissions_config_groups_by_group_slug(workspace: str, repo_slug: str, group_slug: str) -> Any`

Get an explicit group permission for a repository.

`GET /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_permissions_config_groups_by_group_slug(workspace: str, repo_slug: str, group_slug: str, body: dict[str, typing.Any]) -> Any`

Update an explicit group permission for a repository.

`PUT /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_permissions_config_users(workspace: str, repo_slug: str) -> Any`

List explicit user permissions for a repository.

`GET /repositories/{workspace}/{repo_slug}/permissions-config/users`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_permissions_config_users_by_selected_user_id(workspace: str, repo_slug: str, selected_user_id: str) -> Any`

Delete an explicit user permission for a repository.

`DELETE /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_permissions_config_users_by_selected_user_id(workspace: str, repo_slug: str, selected_user_id: str) -> Any`

Get an explicit user permission for a repository.

`GET /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_permissions_config_users_by_selected_user_id(workspace: str, repo_slug: str, selected_user_id: str, body: dict[str, typing.Any]) -> Any`

Update an explicit user permission for a repository.

`PUT /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines(workspace: str, repo_slug: str, creator_uuid: str | None = None, target_ref_type: str | None = None, target_ref_name: str | None = None, target_branch: str | None = None, target_commit_hash: str | None = None, target_selector_pattern: str | None = None, target_selector_type: str | None = None, created_on: str | None = None, trigger_type: str | None = None, status: str | None = None, sort: str | None = None, page: int | None = None, pagelen: int | None = None) -> Any`

List pipelines.

`GET /repositories/{workspace}/{repo_slug}/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines(workspace: str, repo_slug: str, body: dict[str, typing.Any], merge_defaults: bool | None = None, target_branch_to_create: str | None = None) -> Any`

Run a pipeline.

`POST /repositories/{workspace}/{repo_slug}/pipelines`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config_caches(workspace: str, repo_slug: str) -> Any`

List caches.

`GET /repositories/{workspace}/{repo_slug}/pipelines-config/caches`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_caches(workspace: str, repo_slug: str, name: str) -> Any`

Delete caches.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/caches`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_pipelines_config_caches_by_cache_uuid(workspace: str, repo_slug: str, cache_uuid: str) -> Any`

Delete a cache.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_caches_content_uri(workspace: str, repo_slug: str, cache_uuid: str) -> Any`

Get cache content URI.

`GET /repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}/content-uri`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_runners(workspace: str, repo_slug: str) -> Any`

Get repository runners.

`GET /repositories/{workspace}/{repo_slug}/pipelines-config/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines_config_runners(workspace: str, repo_slug: str) -> Any`

Create repository runner.

`POST /repositories/{workspace}/{repo_slug}/pipelines-config/runners`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config_runners_by_runner_uuid(workspace: str, repo_slug: str, runner_uuid: str) -> Any`

Get repository runner.

`GET /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_runners_by_runner_uuid(workspace: str, repo_slug: str, runner_uuid: str) -> Any`

Update repository runner.

`PUT /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_runners_by_runner_uuid(workspace: str, repo_slug: str, runner_uuid: str) -> Any`

Delete repository runner.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines_by_pipeline_uuid(workspace: str, repo_slug: str, pipeline_uuid: str) -> Any`

Get a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps(workspace: str, repo_slug: str, pipeline_uuid: str) -> Any`

List steps for a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps_by_step_uuid(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str) -> Any`

Get a step of a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps_log(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str) -> Any`

Get log file for a step.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/log`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps_logs_by_log_uuid(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str, log_uuid: str) -> Any`

Get the logs for the build container or a service container for a given step of a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/logs/{log_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines_steps_start(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str) -> Any`

Resume a pipeline step.

`POST /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/start`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_steps_test_reports(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str) -> Any`

Get a summary of test reports for a given step of a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps_test_reports_test_cases(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str) -> Any`

Get test cases for a given step of a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_steps_test_reports_test_cases_test_case_reasons(workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str, test_case_uuid: str) -> Any`

Get test case reasons (output) for a given test case in a step of a pipeline.

`GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases/{test_case_uuid}/test_case_reasons`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines_stop_pipeline(workspace: str, repo_slug: str, pipeline_uuid: str) -> Any`

Stop a pipeline.

`POST /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/stopPipeline`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config(workspace: str, repo_slug: str) -> Any`

Get configuration.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Update configuration.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_build_number(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Update the next build number.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config/build_number`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_pipelines_config_schedules(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create a schedule.

`POST /repositories/{workspace}/{repo_slug}/pipelines_config/schedules`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config_schedules(workspace: str, repo_slug: str) -> Any`

List schedules.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_schedules_by_schedule_uuid(workspace: str, repo_slug: str, schedule_uuid: str) -> Any`

Get a schedule.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_schedules_by_schedule_uuid(workspace: str, repo_slug: str, schedule_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a schedule.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_schedules_by_schedule_uuid(workspace: str, repo_slug: str, schedule_uuid: str) -> Any`

Delete a schedule.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_schedules_executions(workspace: str, repo_slug: str, schedule_uuid: str) -> Any`

List executions of a schedule.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}/executions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_ssh_key_pair(workspace: str, repo_slug: str) -> Any`

Get SSH key pair.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_ssh_key_pair(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Update SSH key pair.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_ssh_key_pair(workspace: str, repo_slug: str) -> Any`

Delete SSH key pair.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_ssh_known_hosts(workspace: str, repo_slug: str) -> Any`

List known hosts.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines_config_ssh_known_hosts(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create a known host.

`POST /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(workspace: str, repo_slug: str, known_host_uuid: str) -> Any`

Get a known host.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(workspace: str, repo_slug: str, known_host_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a known host.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(workspace: str, repo_slug: str, known_host_uuid: str) -> Any`

Delete a known host.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pipelines_config_variables(workspace: str, repo_slug: str) -> Any`

List variables for a repository.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pipelines_config_variables(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create a variable for a repository.

`POST /repositories/{workspace}/{repo_slug}/pipelines_config/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pipelines_config_variables_by_variable_uuid(workspace: str, repo_slug: str, variable_uuid: str) -> Any`

Get a variable for a repository.

`GET /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pipelines_config_variables_by_variable_uuid(workspace: str, repo_slug: str, variable_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a variable for a repository.

`PUT /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pipelines_config_variables_by_variable_uuid(workspace: str, repo_slug: str, variable_uuid: str) -> Any`

Delete a variable for a repository.

`DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_repositories_properties_by_property_name(workspace: str, repo_slug: str, app_key: str, property_name: str, body: dict[str, typing.Any]) -> Any`

Update a repository application property. Deprecated.

`PUT /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_properties_by_property_name(workspace: str, repo_slug: str, app_key: str, property_name: str) -> Any`

Delete a repository application property. Deprecated.

`DELETE /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_properties_by_property_name(workspace: str, repo_slug: str, app_key: str, property_name: str) -> Any`

Get a repository application property. Deprecated.

`GET /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests(workspace: str, repo_slug: str, state: str | None = None) -> Any`

List pull requests.

`GET /repositories/{workspace}/{repo_slug}/pullrequests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pullrequests(workspace: str, repo_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_by_workspace_by_repo_slug_pullrequests_activity(workspace: str, repo_slug: str) -> Any`

List a pull request activity log.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/activity`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_by_pull_request_id(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Get a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pullrequests_by_pull_request_id(workspace: str, repo_slug: str, pull_request_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pull request.

`PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_by_workspace_by_repo_slug_pullrequests_by_pull_request_id_activity(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

List a pull request activity log.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/activity`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_pullrequests_approve(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Unapprove a pull request.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_pullrequests_approve(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Approve a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pullrequests_comments(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

List comments on a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pullrequests_comments(workspace: str, repo_slug: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Create a comment on a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_pullrequests_comments_by_comment_id(workspace: str, repo_slug: str, pull_request_id: int, comment_id: int) -> Any`

Delete a comment on a pull request.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pullrequests_comments_by_comment_id(workspace: str, repo_slug: str, pull_request_id: int, comment_id: int) -> Any`

Get a comment on a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pullrequests_comments_by_comment_id(workspace: str, repo_slug: str, pull_request_id: int, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a comment on a pull request.

`PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pullrequests_comments_resolve(workspace: str, repo_slug: str, pull_request_id: int, comment_id: int) -> Any`

Reopen a comment thread.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_pullrequests_comments_resolve(workspace: str, repo_slug: str, pull_request_id: int, comment_id: int) -> Any`

Resolve a comment thread.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pullrequests_commits(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

List commits on a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_conflicts(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Get file conflicts for a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/conflicts`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pullrequests_decline(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Decline a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/decline`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pullrequests_diff(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

List changes in a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diff`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_diffstat(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Get the diff stat for a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diffstat`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pullrequests_merge(workspace: str, repo_slug: str, pull_request_id: int, async_: bool | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Merge a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pullrequests_merge_task_status_by_task_id(workspace: str, repo_slug: str, pull_request_id: int, task_id: str) -> Any`

Get the merge task status for a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge/task-status/{task_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_mergeability_checks(workspace: str, repo_slug: str, pull_request_id: int, q: str | None = None) -> Any`

List pull request mergeability checks.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/mergeability/checks`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_patch(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Get the patch for a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/patch`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_repositories_pullrequests_request_changes(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Remove change request for a pull request.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_repositories_pullrequests_request_changes(workspace: str, repo_slug: str, pull_request_id: int) -> Any`

Request changes for a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_pullrequests_statuses(workspace: str, repo_slug: str, pull_request_id: int, q: str | None = None, sort: str | None = None) -> Any`

List commit statuses for a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_pullrequests_tasks(workspace: str, repo_slug: str, pull_request_id: int, q: str | None = None, sort: str | None = None, pagelen: int | None = None) -> Any`

List tasks on a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_pullrequests_tasks(workspace: str, repo_slug: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Create a task on a pull request.

`POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_pullrequests_tasks_by_task_id(workspace: str, repo_slug: str, pull_request_id: int, task_id: int) -> Any`

Delete a task on a pull request.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pullrequests_tasks_by_task_id(workspace: str, repo_slug: str, pull_request_id: int, task_id: int) -> Any`

Get a task on a pull request.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_repositories_pullrequests_tasks_by_task_id(workspace: str, repo_slug: str, pull_request_id: int, task_id: int, body: dict[str, typing.Any]) -> Any`

Update a task on a pull request.

`PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_repositories_pullrequests_properties_by_property_name(workspace: str, repo_slug: str, pullrequest_id: str, app_key: str, property_name: str, body: dict[str, typing.Any]) -> Any`

Update a pull request application property. Deprecated.

`PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_repositories_pullrequests_properties_by_property_name(workspace: str, repo_slug: str, pullrequest_id: str, app_key: str, property_name: str) -> Any`

Delete a pull request application property. Deprecated.

`DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_pullrequests_properties_by_property_name(workspace: str, repo_slug: str, pullrequest_id: str, app_key: str, property_name: str) -> Any`

Get a pull request application property. Deprecated.

`GET /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_refs(workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None) -> Any`

List branches and tags.

`GET /repositories/{workspace}/{repo_slug}/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_refs_branches(workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None) -> Any`

List open branches.

`GET /repositories/{workspace}/{repo_slug}/refs/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_refs_branches(workspace: str, repo_slug: str) -> Any`

Create a branch.

`POST /repositories/{workspace}/{repo_slug}/refs/branches`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_refs_branches_by_name(workspace: str, repo_slug: str, name: str) -> Any`

Delete a branch.

`DELETE /repositories/{workspace}/{repo_slug}/refs/branches/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_refs_branches_by_name(workspace: str, repo_slug: str, name: str) -> Any`

Get a branch.

`GET /repositories/{workspace}/{repo_slug}/refs/branches/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_refs_tags(workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None) -> Any`

List tags.

`GET /repositories/{workspace}/{repo_slug}/refs/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_refs_tags(workspace: str, repo_slug: str, body: dict[str, typing.Any]) -> Any`

Create a tag.

`POST /repositories/{workspace}/{repo_slug}/refs/tags`

- Flags: neither
- A step that uses it is safe: no

### `delete_repositories_refs_tags_by_name(workspace: str, repo_slug: str, name: str) -> Any`

Delete a tag.

`DELETE /repositories/{workspace}/{repo_slug}/refs/tags/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_repositories_refs_tags_by_name(workspace: str, repo_slug: str, name: str) -> Any`

Get a tag.

`GET /repositories/{workspace}/{repo_slug}/refs/tags/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_src(workspace: str, repo_slug: str, format: str | None = None) -> Any`

Get the root directory of the main branch.

`GET /repositories/{workspace}/{repo_slug}/src`

- Flags: read-only
- A step that uses it is safe: yes

### `post_repositories_src(workspace: str, repo_slug: str, message: str | None = None, author: str | None = None, parents: str | None = None, files: str | None = None, branch: str | None = None) -> Any`

Create a commit by uploading a file.

`POST /repositories/{workspace}/{repo_slug}/src`

- Flags: neither
- A step that uses it is safe: no

### `get_repositories_src_by_path(workspace: str, repo_slug: str, commit: str, path: str, format: str | None = None, q: str | None = None, sort: str | None = None, max_depth: int | None = None) -> Any`

Get file or directory contents.

`GET /repositories/{workspace}/{repo_slug}/src/{commit}/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_repositories_watchers(workspace: str, repo_slug: str) -> Any`

List repositories watchers.

`GET /repositories/{workspace}/{repo_slug}/watchers`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippets(body: dict[str, typing.Any]) -> Any`

Create a snippet.

`POST /snippets`

- Flags: neither
- A step that uses it is safe: no

### `get_snippets_by_workspace(workspace: str, role: str | None = None) -> Any`

List snippets in a workspace.

`GET /snippets/{workspace}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippets_by_workspace(workspace: str, body: dict[str, typing.Any]) -> Any`

Create a snippet for a workspace.

`POST /snippets/{workspace}`

- Flags: neither
- A step that uses it is safe: no

### `delete_snippets_by_encoded_id(workspace: str, encoded_id: str) -> Any`

Delete a snippet.

`DELETE /snippets/{workspace}/{encoded_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_by_encoded_id(workspace: str, encoded_id: str) -> Any`

Get a snippet.

`GET /snippets/{workspace}/{encoded_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_snippets_by_encoded_id(workspace: str, encoded_id: str) -> Any`

Update a snippet.

`PUT /snippets/{workspace}/{encoded_id}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_snippets_comments(workspace: str, encoded_id: str) -> Any`

List comments on a snippet.

`GET /snippets/{workspace}/{encoded_id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippets_comments(workspace: str, encoded_id: str, body: dict[str, typing.Any]) -> Any`

Create a comment on a snippet.

`POST /snippets/{workspace}/{encoded_id}/comments`

- Flags: neither
- A step that uses it is safe: no

### `delete_snippets_comments_by_comment_id(workspace: str, encoded_id: str, comment_id: int) -> Any`

Delete a comment on a snippet.

`DELETE /snippets/{workspace}/{encoded_id}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_comments_by_comment_id(workspace: str, encoded_id: str, comment_id: int) -> Any`

Get a comment on a snippet.

`GET /snippets/{workspace}/{encoded_id}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_snippets_comments_by_comment_id(workspace: str, encoded_id: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a comment on a snippet.

`PUT /snippets/{workspace}/{encoded_id}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_commits(workspace: str, encoded_id: str) -> Any`

List snippet changes.

`GET /snippets/{workspace}/{encoded_id}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_commits_by_revision(workspace: str, encoded_id: str, revision: str) -> Any`

Get a previous snippet change.

`GET /snippets/{workspace}/{encoded_id}/commits/{revision}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_by_workspace_by_encoded_id_files_by_path(workspace: str, encoded_id: str, path: str) -> Any`

Get a snippet's raw file at HEAD.

`GET /snippets/{workspace}/{encoded_id}/files/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_snippets_watch(workspace: str, encoded_id: str) -> Any`

Stop watching a snippet.

`DELETE /snippets/{workspace}/{encoded_id}/watch`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_watch(workspace: str, encoded_id: str) -> Any`

Check if the current user is watching a snippet.

`GET /snippets/{workspace}/{encoded_id}/watch`

- Flags: read-only
- A step that uses it is safe: yes

### `put_snippets_watch(workspace: str, encoded_id: str) -> Any`

Watch a snippet.

`PUT /snippets/{workspace}/{encoded_id}/watch`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_watchers(workspace: str, encoded_id: str) -> Any`

List users watching a snippet. Deprecated.

`GET /snippets/{workspace}/{encoded_id}/watchers`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_snippets_by_node_id(workspace: str, encoded_id: str, node_id: str) -> Any`

Delete a previous revision of a snippet.

`DELETE /snippets/{workspace}/{encoded_id}/{node_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_by_node_id(workspace: str, encoded_id: str, node_id: str) -> Any`

Get a previous revision of a snippet.

`GET /snippets/{workspace}/{encoded_id}/{node_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_snippets_by_node_id(workspace: str, encoded_id: str, node_id: str) -> Any`

Update a previous revision of a snippet.

`PUT /snippets/{workspace}/{encoded_id}/{node_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path(workspace: str, encoded_id: str, node_id: str, path: str) -> Any`

Get a snippet's raw file.

`GET /snippets/{workspace}/{encoded_id}/{node_id}/files/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_diff(workspace: str, encoded_id: str, revision: str, path: str | None = None) -> Any`

Get snippet changes between versions.

`GET /snippets/{workspace}/{encoded_id}/{revision}/diff`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_patch(workspace: str, encoded_id: str, revision: str) -> Any`

Get snippet patch between versions.

`GET /snippets/{workspace}/{encoded_id}/{revision}/patch`

- Flags: read-only
- A step that uses it is safe: yes

### `get_teams_pipelines_config_variables(username: str) -> Any`

List variables for an account. Deprecated.

`GET /teams/{username}/pipelines_config/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_teams_pipelines_config_variables(username: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a variable for a user. Deprecated.

`POST /teams/{username}/pipelines_config/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_teams_pipelines_config_variables_by_variable_uuid(username: str, variable_uuid: str) -> Any`

Get a variable for a team. Deprecated.

`GET /teams/{username}/pipelines_config/variables/{variable_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_teams_pipelines_config_variables_by_variable_uuid(username: str, variable_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a variable for a team. Deprecated.

`PUT /teams/{username}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_teams_pipelines_config_variables_by_variable_uuid(username: str, variable_uuid: str) -> Any`

Delete a variable for a team. Deprecated.

`DELETE /teams/{username}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user() -> Any`

Get current user.

`GET /user`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_emails() -> Any`

List email addresses for current user.

`GET /user/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_emails_by_email(email: str) -> Any`

Get an email address for current user.

`GET /user/emails/{email}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_workspaces(sort: str | None = None, administrator: bool | None = None) -> Any`

List workspaces for the current user.

`GET /user/workspaces`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_workspaces_permission(workspace: str) -> Any`

Get user permission on a workspace.

`GET /user/workspaces/{workspace}/permission`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_workspaces_permissions_repositories(workspace: str, q: str | None = None, sort: str | None = None) -> Any`

List repository permissions in a workspace for a user.

`GET /user/workspaces/{workspace}/permissions/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_by_selected_user(selected_user: str) -> Any`

Get a user.

`GET /users/{selected_user}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_gpg_keys(selected_user: str) -> Any`

List GPG keys.

`GET /users/{selected_user}/gpg-keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_gpg_keys(selected_user: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a new GPG key.

`POST /users/{selected_user}/gpg-keys`

- Flags: neither
- A step that uses it is safe: no

### `delete_users_gpg_keys_by_fingerprint(selected_user: str, fingerprint: str) -> Any`

Delete a GPG key.

`DELETE /users/{selected_user}/gpg-keys/{fingerprint}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_users_gpg_keys_by_fingerprint(selected_user: str, fingerprint: str) -> Any`

Get a GPG key.

`GET /users/{selected_user}/gpg-keys/{fingerprint}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_pipelines_config_variables(selected_user: str) -> Any`

List variables for a user. Deprecated.

`GET /users/{selected_user}/pipelines_config/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_pipelines_config_variables(selected_user: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a variable for a user. Deprecated.

`POST /users/{selected_user}/pipelines_config/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_users_pipelines_config_variables_by_variable_uuid(selected_user: str, variable_uuid: str) -> Any`

Get a variable for a user. Deprecated.

`GET /users/{selected_user}/pipelines_config/variables/{variable_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_users_pipelines_config_variables_by_variable_uuid(selected_user: str, variable_uuid: str, body: dict[str, typing.Any]) -> Any`

Update a variable for a user. Deprecated.

`PUT /users/{selected_user}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_users_pipelines_config_variables_by_variable_uuid(selected_user: str, variable_uuid: str) -> Any`

Delete a variable for a user. Deprecated.

`DELETE /users/{selected_user}/pipelines_config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_users_properties_by_property_name(selected_user: str, app_key: str, property_name: str, body: dict[str, typing.Any]) -> Any`

Update a user application property. Deprecated.

`PUT /users/{selected_user}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_users_properties_by_property_name(selected_user: str, app_key: str, property_name: str) -> Any`

Delete a user application property. Deprecated.

`DELETE /users/{selected_user}/properties/{app_key}/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_users_properties_by_property_name(selected_user: str, app_key: str, property_name: str) -> Any`

Get a user application property. Deprecated.

`GET /users/{selected_user}/properties/{app_key}/{property_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_ssh_keys(selected_user: str) -> Any`

List SSH keys.

`GET /users/{selected_user}/ssh-keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_ssh_keys(selected_user: str, expires_on: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Add a new SSH key.

`POST /users/{selected_user}/ssh-keys`

- Flags: neither
- A step that uses it is safe: no

### `delete_users_ssh_keys_by_key_id(selected_user: str, key_id: str) -> Any`

Delete a SSH key.

`DELETE /users/{selected_user}/ssh-keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_users_ssh_keys_by_key_id(selected_user: str, key_id: str) -> Any`

Get a SSH key.

`GET /users/{selected_user}/ssh-keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_users_ssh_keys_by_key_id(selected_user: str, key_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a SSH key.

`PUT /users/{selected_user}/ssh-keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_by_workspace(workspace: str) -> Any`

Get a workspace.

`GET /workspaces/{workspace}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_codesearch(workspace: str) -> Any`

Search code in a workspace.

`POST /workspaces/{workspace}/codesearch`

- Flags: neither
- A step that uses it is safe: no

### `get_workspaces_hooks(workspace: str) -> Any`

List webhooks for a workspace.

`GET /workspaces/{workspace}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_hooks(workspace: str) -> Any`

Create a webhook for a workspace.

`POST /workspaces/{workspace}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `get_workspaces_hooks_by_uid(workspace: str, uid: str) -> Any`

Get a webhook for a workspace.

`GET /workspaces/{workspace}/hooks/{uid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_hooks_by_uid(workspace: str, uid: str) -> Any`

Update a webhook for a workspace.

`PUT /workspaces/{workspace}/hooks/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workspaces_hooks_by_uid(workspace: str, uid: str) -> Any`

Delete a webhook for a workspace.

`DELETE /workspaces/{workspace}/hooks/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_members(workspace: str) -> Any`

List users in a workspace.

`GET /workspaces/{workspace}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_members_by_member(workspace: str, member: str) -> Any`

Get user membership for a workspace.

`GET /workspaces/{workspace}/members/{member}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_permissions(workspace: str, q: str | None = None) -> Any`

List user permissions in a workspace.

`GET /workspaces/{workspace}/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_permissions_repositories(workspace: str, q: str | None = None, sort: str | None = None) -> Any`

List all repository permissions for a workspace.

`GET /workspaces/{workspace}/permissions/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_permissions_repositories_by_repo_slug(workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None) -> Any`

List a repository permissions for a workspace.

`GET /workspaces/{workspace}/permissions/repositories/{repo_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_pipelines_config_identity_oidc_well_known_openid_configuration(workspace: str) -> Any`

Get OpenID configuration for OIDC in Pipelines.

`GET /workspaces/{workspace}/pipelines-config/identity/oidc/.well-known/openid-configuration`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_pipelines_config_identity_oidc_keys_json(workspace: str) -> Any`

Get keys for OIDC in Pipelines.

`GET /workspaces/{workspace}/pipelines-config/identity/oidc/keys.json`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_pipelines_config_runners(workspace: str) -> Any`

Get workspace runners.

`GET /workspaces/{workspace}/pipelines-config/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_pipelines_config_runners(workspace: str) -> Any`

Create workspace runner.

`POST /workspaces/{workspace}/pipelines-config/runners`

- Flags: neither
- A step that uses it is safe: no

### `get_workspaces_pipelines_config_runners_by_runner_uuid(workspace: str, runner_uuid: str) -> Any`

Get workspace runner.

`GET /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_pipelines_config_runners_by_runner_uuid(workspace: str, runner_uuid: str) -> Any`

Update workspace runner.

`PUT /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workspaces_pipelines_config_runners_by_runner_uuid(workspace: str, runner_uuid: str) -> Any`

Delete workspace runner.

`DELETE /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_pipelines_config_variables(workspace: str) -> Any`

List variables for a workspace.

`GET /workspaces/{workspace}/pipelines-config/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_pipelines_config_variables(workspace: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a variable for a workspace.

`POST /workspaces/{workspace}/pipelines-config/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_workspaces_pipelines_config_variables_by_variable_uuid(workspace: str, variable_uuid: str) -> Any`

Get variable for a workspace.

`GET /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_pipelines_config_variables_by_variable_uuid(workspace: str, variable_uuid: str, body: dict[str, typing.Any]) -> Any`

Update variable for a workspace.

`PUT /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workspaces_pipelines_config_variables_by_variable_uuid(workspace: str, variable_uuid: str) -> Any`

Delete a variable for a workspace.

`DELETE /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects(workspace: str) -> Any`

List projects in a workspace.

`GET /workspaces/{workspace}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_projects(workspace: str, body: dict[str, typing.Any]) -> Any`

Create a project in a workspace.

`POST /workspaces/{workspace}/projects`

- Flags: neither
- A step that uses it is safe: no

### `delete_workspaces_projects_by_project_key(workspace: str, project_key: str) -> Any`

Delete a project for a workspace.

`DELETE /workspaces/{workspace}/projects/{project_key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_by_project_key(workspace: str, project_key: str) -> Any`

Get a project for a workspace.

`GET /workspaces/{workspace}/projects/{project_key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_projects_by_project_key(workspace: str, project_key: str, body: dict[str, typing.Any]) -> Any`

Update a project for a workspace.

`PUT /workspaces/{workspace}/projects/{project_key}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_workspaces_projects_branching_model(workspace: str, project_key: str) -> Any`

Get the branching model for a project.

`GET /workspaces/{workspace}/projects/{project_key}/branching-model`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_projects_branching_model_settings(workspace: str, project_key: str) -> Any`

Get the branching model config for a project.

`GET /workspaces/{workspace}/projects/{project_key}/branching-model/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_projects_branching_model_settings(workspace: str, project_key: str) -> Any`

Update the branching model config for a project.

`PUT /workspaces/{workspace}/projects/{project_key}/branching-model/settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_default_reviewers(workspace: str, project_key: str) -> Any`

List the default reviewers in a project.

`GET /workspaces/{workspace}/projects/{project_key}/default-reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_workspaces_projects_default_reviewers_by_selected_user(workspace: str, project_key: str, selected_user: str) -> Any`

Remove the specific user from the project's default reviewers.

`DELETE /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_default_reviewers_by_selected_user(workspace: str, project_key: str, selected_user: str) -> Any`

Get a default reviewer.

`GET /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_projects_default_reviewers_by_selected_user(workspace: str, project_key: str, selected_user: str) -> Any`

Add the specific user as a default reviewer for the project.

`PUT /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_deploy_keys(workspace: str, project_key: str) -> Any`

List project deploy keys.

`GET /workspaces/{workspace}/projects/{project_key}/deploy-keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_workspaces_projects_deploy_keys(workspace: str, project_key: str) -> Any`

Create a project deploy key.

`POST /workspaces/{workspace}/projects/{project_key}/deploy-keys`

- Flags: neither
- A step that uses it is safe: no

### `delete_workspaces_projects_deploy_keys_by_key_id(workspace: str, project_key: str, key_id: str) -> Any`

Delete a deploy key from a project.

`DELETE /workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_deploy_keys_by_key_id(workspace: str, project_key: str, key_id: str) -> Any`

Get a project deploy key.

`GET /workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_projects_permissions_config_groups(workspace: str, project_key: str) -> Any`

List explicit group permissions for a project.

`GET /workspaces/{workspace}/projects/{project_key}/permissions-config/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_workspaces_projects_permissions_config_groups_by_group_slug(workspace: str, project_key: str, group_slug: str) -> Any`

Delete an explicit group permission for a project.

`DELETE /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_permissions_config_groups_by_group_slug(workspace: str, project_key: str, group_slug: str) -> Any`

Get an explicit group permission for a project.

`GET /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_projects_permissions_config_groups_by_group_slug(workspace: str, project_key: str, group_slug: str, body: dict[str, typing.Any]) -> Any`

Update an explicit group permission for a project.

`PUT /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_permissions_config_users(workspace: str, project_key: str) -> Any`

List explicit user permissions for a project.

`GET /workspaces/{workspace}/projects/{project_key}/permissions-config/users`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_workspaces_projects_permissions_config_users_by_selected_user_id(workspace: str, project_key: str, selected_user_id: str) -> Any`

Delete an explicit user permission for a project.

`DELETE /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_projects_permissions_config_users_by_selected_user_id(workspace: str, project_key: str, selected_user_id: str) -> Any`

Get an explicit user permission for a project.

`GET /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_workspaces_projects_permissions_config_users_by_selected_user_id(workspace: str, project_key: str, selected_user_id: str, body: dict[str, typing.Any]) -> Any`

Update an explicit user permission for a project.

`PUT /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workspaces_pullrequests_by_selected_user(workspace: str, selected_user: str, state: str | None = None) -> Any`

List workspace pull requests for a user.

`GET /workspaces/{workspace}/pullrequests/{selected_user}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workspaces_settings_gpg_public_key(workspace: str) -> Any`

Get the workspace system GPG public key(s).

`GET /workspaces/{workspace}/settings/gpg/public-key`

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

### `BitbucketApi`

Calls Bitbucket Cloud.

```toml
[drivers.bitbucket]
use = "skein_drivers_bitbucket.driver:BitbucketApi"
```

Install: `uv add "skein-drivers-bitbucket @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/bitbucket"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://api.bitbucket.org/2.0" | no | The address of the API of Bitbucket Cloud. | `base_url` | `SKEIN_DRIVERS__BITBUCKET__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__BITBUCKET__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__BITBUCKET__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__BITBUCKET__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__BITBUCKET__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer (an access token of a repository, project or workspace, or an OAuth token), basic (email and API token) or none. | `auth` | `SKEIN_DRIVERS__BITBUCKET__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__BITBUCKET__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__BITBUCKET__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-bitbucket/0.1.0" | no | The name Bitbucket sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__BITBUCKET__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__BITBUCKET__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__BITBUCKET__MAX_PAGES` |
| `email` | str | "" | no | The account of an API token. Needed with auth basic. | `email` | `SKEIN_DRIVERS__BITBUCKET__EMAIL` |

### `ScriptedBitbucket`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.bitbucket]
use = "skein_drivers_bitbucket.driver:ScriptedBitbucket"
```

Install: `uv add "skein-drivers-bitbucket @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/bitbucket"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Bitbucket.
# Real ones are in <capability>.json.
answers:
  delete_addon: null
  put_addon: null
  get_addon_client_key: null
  get_hook_events: {}
  get_hook_events_by_subject_type: {}
  get_repositories_by_workspace: {}
  delete_repositories_by_repo_slug: null
  get_repositories_by_repo_slug: {}
  post_repositories_by_repo_slug: {}
  put_repositories_by_repo_slug: {}
  get_repositories_branch_restrictions: {}
  post_repositories_branch_restrictions: {}
  delete_repositories_branch_restrictions_by_id: null
  get_repositories_branch_restrictions_by_id: {}
  put_repositories_branch_restrictions_by_id: {}
  get_repositories_branching_model: {}
  get_repositories_branching_model_settings: {}
  put_repositories_branching_model_settings: {}
  get_repositories_commit_by_commit: {}
  delete_repositories_commit_approve: null
  post_repositories_commit_approve: {}
  get_repositories_commit_comments: {}
  post_repositories_commit_comments: null
  delete_repositories_commit_comments_by_comment_id: null
  get_repositories_commit_comments_by_comment_id: {}
  put_repositories_commit_comments_by_comment_id: null
  put_repositories_commit_properties_by_property_name: null
  delete_repositories_commit_properties_by_property_name: null
  get_repositories_commit_properties_by_property_name: {}
  get_repositories_commit_pullrequests: {}
  get_repositories_commit_reports: {}
  put_repositories_commit_reports_by_report_id: {}
  get_repositories_commit_reports_by_report_id: {}
  delete_repositories_commit_reports_by_report_id: null
  get_repositories_commit_reports_annotations: {}
  post_repositories_commit_reports_annotations: []
  get_repositories_commit_reports_annotations_by_annotation_id: {}
  put_repositories_commit_reports_annotations_by_annotation_id: {}
  delete_repositories_commit_reports_annotations_by_annotation_id: null
  get_repositories_commit_statuses: {}
  post_repositories_commit_statuses_build: {}
  get_repositories_commit_statuses_build_by_key: {}
  put_repositories_commit_statuses_build_by_key: {}
  get_repositories_commits: {}
  post_repositories_commits: {}
  get_repositories_commits_by_revision: {}
  post_repositories_commits_by_revision: {}
  get_repositories_default_reviewers: {}
  delete_repositories_default_reviewers_by_target_username: null
  get_repositories_default_reviewers_by_target_username: {}
  put_repositories_default_reviewers_by_target_username: {}
  get_repositories_deploy_keys: {}
  post_repositories_deploy_keys: {}
  delete_repositories_deploy_keys_by_key_id: null
  get_repositories_deploy_keys_by_key_id: {}
  put_repositories_deploy_keys_by_key_id: {}
  get_repositories_deployments: {}
  get_repositories_deployments_by_deployment_uuid: {}
  get_repositories_deployments_config_environments_variables: {}
  post_repositories_deployments_config_environments_variables: {}
  put_repositories_deployments_config_environments_variables_by_variable_uuid: {}
  delete_repositories_deployments_config_environments_variables_by_variable_uuid: null
  get_repositories_diff_by_spec: null
  get_repositories_diffstat_by_spec: {}
  get_repositories_downloads: null
  post_repositories_downloads: null
  delete_repositories_downloads_by_filename: null
  get_repositories_downloads_by_filename: null
  get_repositories_effective_branching_model: {}
  get_repositories_effective_default_reviewers: {}
  get_repositories_environments: {}
  post_repositories_environments: {}
  get_repositories_environments_by_environment_uuid: {}
  delete_repositories_environments_by_environment_uuid: null
  post_repositories_environments_changes: null
  get_repositories_file_conflicts_by_spec: {}
  get_repositories_filehistory_by_path: {}
  get_repositories_forks: {}
  post_repositories_forks: {}
  get_repositories_hooks: {}
  post_repositories_hooks: {}
  get_repositories_hooks_by_uid: {}
  put_repositories_hooks_by_uid: {}
  delete_repositories_hooks_by_uid: null
  get_repositories_merge_base_by_revspec: {}
  get_repositories_merge_queues: {}
  get_repositories_merge_queues_by_merge_queue_uuid: {}
  get_repositories_merge_queues_queue: {}
  get_repositories_merge_queues_queue_by_pullrequest_id: {}
  delete_repositories_merge_queues_queue_by_pullrequest_id: null
  get_repositories_override_settings: {}
  put_repositories_override_settings: null
  get_repositories_patch_by_spec: null
  get_repositories_permissions_config_groups: {}
  delete_repositories_permissions_config_groups_by_group_slug: null
  get_repositories_permissions_config_groups_by_group_slug: {}
  put_repositories_permissions_config_groups_by_group_slug: {}
  get_repositories_permissions_config_users: {}
  delete_repositories_permissions_config_users_by_selected_user_id: null
  get_repositories_permissions_config_users_by_selected_user_id: {}
  put_repositories_permissions_config_users_by_selected_user_id: {}
  get_repositories_pipelines: {}
  post_repositories_pipelines: {}
  get_repositories_pipelines_config_caches: {}
  delete_repositories_pipelines_config_caches: null
  delete_repositories_pipelines_config_caches_by_cache_uuid: null
  get_repositories_pipelines_config_caches_content_uri: {}
  get_repositories_pipelines_config_runners: {}
  post_repositories_pipelines_config_runners: {}
  get_repositories_pipelines_config_runners_by_runner_uuid: {}
  put_repositories_pipelines_config_runners_by_runner_uuid: {}
  delete_repositories_pipelines_config_runners_by_runner_uuid: null
  get_repositories_pipelines_by_pipeline_uuid: {}
  get_repositories_pipelines_steps: {}
  get_repositories_pipelines_steps_by_step_uuid: {}
  get_repositories_pipelines_steps_log: null
  get_repositories_pipelines_steps_logs_by_log_uuid: null
  post_repositories_pipelines_steps_start: null
  get_repositories_pipelines_steps_test_reports: null
  get_repositories_pipelines_steps_test_reports_test_cases: null
  get_repositories_pipelines_steps_test_reports_test_cases_test_case_reasons: null
  post_repositories_pipelines_stop_pipeline: null
  get_repositories_pipelines_config: {}
  put_repositories_pipelines_config: {}
  put_repositories_pipelines_config_build_number: {}
  post_repositories_pipelines_config_schedules: {}
  get_repositories_pipelines_config_schedules: {}
  get_repositories_pipelines_config_schedules_by_schedule_uuid: {}
  put_repositories_pipelines_config_schedules_by_schedule_uuid: {}
  delete_repositories_pipelines_config_schedules_by_schedule_uuid: null
  get_repositories_pipelines_config_schedules_executions: {}
  get_repositories_pipelines_config_ssh_key_pair: {}
  put_repositories_pipelines_config_ssh_key_pair: {}
  delete_repositories_pipelines_config_ssh_key_pair: null
  get_repositories_pipelines_config_ssh_known_hosts: {}
  post_repositories_pipelines_config_ssh_known_hosts: {}
  get_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid: {}
  put_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid: {}
  delete_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid: null
  get_repositories_pipelines_config_variables: {}
  post_repositories_pipelines_config_variables: {}
  get_repositories_pipelines_config_variables_by_variable_uuid: {}
  put_repositories_pipelines_config_variables_by_variable_uuid: {}
  delete_repositories_pipelines_config_variables_by_variable_uuid: null
  put_repositories_properties_by_property_name: null
  delete_repositories_properties_by_property_name: null
  get_repositories_properties_by_property_name: {}
  get_repositories_pullrequests: {}
  post_repositories_pullrequests: {}
  get_repositories_by_workspace_by_repo_slug_pullrequests_activity: null
  get_repositories_pullrequests_by_pull_request_id: {}
  put_repositories_pullrequests_by_pull_request_id: {}
  get_repositories_by_workspace_by_repo_slug_pullrequests_by_pull_request_id_activity: null
  delete_repositories_pullrequests_approve: null
  post_repositories_pullrequests_approve: {}
  get_repositories_pullrequests_comments: {}
  post_repositories_pullrequests_comments: {}
  delete_repositories_pullrequests_comments_by_comment_id: null
  get_repositories_pullrequests_comments_by_comment_id: {}
  put_repositories_pullrequests_comments_by_comment_id: {}
  delete_repositories_pullrequests_comments_resolve: null
  post_repositories_pullrequests_comments_resolve: {}
  get_repositories_pullrequests_commits: null
  get_repositories_pullrequests_conflicts: null
  post_repositories_pullrequests_decline: {}
  get_repositories_pullrequests_diff: null
  get_repositories_pullrequests_diffstat: null
  post_repositories_pullrequests_merge: {}
  get_repositories_pullrequests_merge_task_status_by_task_id: null
  get_repositories_pullrequests_mergeability_checks: {}
  get_repositories_pullrequests_patch: null
  delete_repositories_pullrequests_request_changes: null
  post_repositories_pullrequests_request_changes: {}
  get_repositories_pullrequests_statuses: {}
  get_repositories_pullrequests_tasks: {}
  post_repositories_pullrequests_tasks: {}
  delete_repositories_pullrequests_tasks_by_task_id: null
  get_repositories_pullrequests_tasks_by_task_id: {}
  put_repositories_pullrequests_tasks_by_task_id: {}
  put_repositories_pullrequests_properties_by_property_name: null
  delete_repositories_pullrequests_properties_by_property_name: null
  get_repositories_pullrequests_properties_by_property_name: {}
  get_repositories_refs: {}
  get_repositories_refs_branches: {}
  post_repositories_refs_branches: {}
  delete_repositories_refs_branches_by_name: null
  get_repositories_refs_branches_by_name: {}
  get_repositories_refs_tags: {}
  post_repositories_refs_tags: {}
  delete_repositories_refs_tags_by_name: null
  get_repositories_refs_tags_by_name: {}
  get_repositories_src: {}
  post_repositories_src: null
  get_repositories_src_by_path: {}
  get_repositories_watchers: {}
  post_snippets: {}
  get_snippets_by_workspace: {}
  post_snippets_by_workspace: {}
  delete_snippets_by_encoded_id: null
  get_snippets_by_encoded_id: {}
  put_snippets_by_encoded_id: {}
  get_snippets_comments: {}
  post_snippets_comments: {}
  delete_snippets_comments_by_comment_id: null
  get_snippets_comments_by_comment_id: {}
  put_snippets_comments_by_comment_id: {}
  get_snippets_commits: {}
  get_snippets_commits_by_revision: {}
  get_snippets_by_workspace_by_encoded_id_files_by_path: null
  delete_snippets_watch: null
  get_snippets_watch: null
  put_snippets_watch: null
  get_snippets_watchers: {}
  delete_snippets_by_node_id: null
  get_snippets_by_node_id: {}
  put_snippets_by_node_id: {}
  get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path: null
  get_snippets_diff: null
  get_snippets_patch: null
  get_teams_pipelines_config_variables: {}
  post_teams_pipelines_config_variables: {}
  get_teams_pipelines_config_variables_by_variable_uuid: {}
  put_teams_pipelines_config_variables_by_variable_uuid: {}
  delete_teams_pipelines_config_variables_by_variable_uuid: null
  get_user: {}
  get_user_emails: null
  get_user_emails_by_email: null
  get_user_workspaces: {}
  get_user_workspaces_permission: {}
  get_user_workspaces_permissions_repositories: {}
  get_users_by_selected_user: {}
  get_users_gpg_keys: {}
  post_users_gpg_keys: {}
  delete_users_gpg_keys_by_fingerprint: null
  get_users_gpg_keys_by_fingerprint: {}
  get_users_pipelines_config_variables: {}
  post_users_pipelines_config_variables: {}
  get_users_pipelines_config_variables_by_variable_uuid: {}
  put_users_pipelines_config_variables_by_variable_uuid: {}
  delete_users_pipelines_config_variables_by_variable_uuid: null
  put_users_properties_by_property_name: null
  delete_users_properties_by_property_name: null
  get_users_properties_by_property_name: {}
  get_users_ssh_keys: {}
  post_users_ssh_keys: {}
  delete_users_ssh_keys_by_key_id: null
  get_users_ssh_keys_by_key_id: {}
  put_users_ssh_keys_by_key_id: {}
  get_workspaces_by_workspace: {}
  post_workspaces_codesearch: null
  get_workspaces_hooks: {}
  post_workspaces_hooks: {}
  get_workspaces_hooks_by_uid: {}
  put_workspaces_hooks_by_uid: {}
  delete_workspaces_hooks_by_uid: null
  get_workspaces_members: {}
  get_workspaces_members_by_member: {}
  get_workspaces_permissions: {}
  get_workspaces_permissions_repositories: {}
  get_workspaces_permissions_repositories_by_repo_slug: {}
  get_workspaces_pipelines_config_identity_oidc_well_known_openid_configuration: null
  get_workspaces_pipelines_config_identity_oidc_keys_json: null
  get_workspaces_pipelines_config_runners: {}
  post_workspaces_pipelines_config_runners: {}
  get_workspaces_pipelines_config_runners_by_runner_uuid: {}
  put_workspaces_pipelines_config_runners_by_runner_uuid: {}
  delete_workspaces_pipelines_config_runners_by_runner_uuid: null
  get_workspaces_pipelines_config_variables: {}
  post_workspaces_pipelines_config_variables: {}
  get_workspaces_pipelines_config_variables_by_variable_uuid: {}
  put_workspaces_pipelines_config_variables_by_variable_uuid: {}
  delete_workspaces_pipelines_config_variables_by_variable_uuid: null
  get_workspaces_projects: {}
  post_workspaces_projects: {}
  delete_workspaces_projects_by_project_key: null
  get_workspaces_projects_by_project_key: {}
  put_workspaces_projects_by_project_key: {}
  get_workspaces_projects_branching_model: {}
  get_workspaces_projects_branching_model_settings: {}
  put_workspaces_projects_branching_model_settings: {}
  get_workspaces_projects_default_reviewers: {}
  delete_workspaces_projects_default_reviewers_by_selected_user: null
  get_workspaces_projects_default_reviewers_by_selected_user: {}
  put_workspaces_projects_default_reviewers_by_selected_user: {}
  get_workspaces_projects_deploy_keys: {}
  post_workspaces_projects_deploy_keys: {}
  delete_workspaces_projects_deploy_keys_by_key_id: null
  get_workspaces_projects_deploy_keys_by_key_id: {}
  get_workspaces_projects_permissions_config_groups: {}
  delete_workspaces_projects_permissions_config_groups_by_group_slug: null
  get_workspaces_projects_permissions_config_groups_by_group_slug: {}
  put_workspaces_projects_permissions_config_groups_by_group_slug: {}
  get_workspaces_projects_permissions_config_users: {}
  delete_workspaces_projects_permissions_config_users_by_selected_user_id: null
  get_workspaces_projects_permissions_config_users_by_selected_user_id: {}
  put_workspaces_projects_permissions_config_users_by_selected_user_id: {}
  get_workspaces_pullrequests_by_selected_user: {}
  get_workspaces_settings_gpg_public_key: null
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
