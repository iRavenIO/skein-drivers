"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Bitbucket(Driver):
    """Bitbucket API, version 2.0.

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
    """

    server: ClassVar[str] = "https://api.bitbucket.org/2.0"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "delete_addon": {"method": "DELETE", "path": "/addon"},
        "put_addon": {"method": "PUT", "path": "/addon", "unsafe": True},
        "get_addon_client_key": {
            "method": "GET",
            "path": "/addon/{addon_key}/client-key",
            "params": {"addon_key": "path addon_key"},
        },
        "get_hook_events": {"method": "GET", "path": "/hook_events"},
        "get_hook_events_by_subject_type": {
            "method": "GET",
            "path": "/hook_events/{subject_type}",
            "params": {"subject_type": "path subject_type"},
        },
        "get_repositories_by_workspace": {
            "method": "GET",
            "path": "/repositories/{workspace}",
            "params": {
                "workspace": "path workspace",
                "role": "query role",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "delete_repositories_by_repo_slug": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "redirect_to": "query redirect_to",
            },
        },
        "get_repositories_by_repo_slug": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_by_repo_slug": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "put_repositories_by_repo_slug": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
            "unsafe": True,
        },
        "get_repositories_branch_restrictions": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/branch-restrictions",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "kind": "query kind",
                "pattern": "query pattern",
            },
        },
        "post_repositories_branch_restrictions": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/branch-restrictions",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "delete_repositories_branch_restrictions_by_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/branch-restrictions/{id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "id": "path id",
            },
        },
        "get_repositories_branch_restrictions_by_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/branch-restrictions/{id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "id": "path id",
            },
        },
        "put_repositories_branch_restrictions_by_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/branch-restrictions/{id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "id": "path id",
            },
            "body": "application/json",
        },
        "get_repositories_branching_model": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/branching-model",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_branching_model_settings": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/branching-model/settings",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "put_repositories_branching_model_settings": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/branching-model/settings",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_commit_by_commit": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
        },
        "delete_repositories_commit_approve": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/approve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
        },
        "post_repositories_commit_approve": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/approve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
        },
        "get_repositories_commit_comments": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/comments",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "post_repositories_commit_comments": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/comments",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
            "body": "application/json",
        },
        "delete_repositories_commit_comments_by_comment_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "comment_id": "path comment_id",
            },
        },
        "get_repositories_commit_comments_by_comment_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "comment_id": "path comment_id",
            },
        },
        "put_repositories_commit_comments_by_comment_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "comment_id": "path comment_id",
            },
            "body": "application/json",
        },
        "put_repositories_commit_properties_by_property_name": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
            "body": "application/json",
        },
        "delete_repositories_commit_properties_by_property_name": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_commit_properties_by_property_name": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_commit_pullrequests": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/pullrequests",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "page": "query page",
                "pagelen": "query pagelen",
            },
        },
        "get_repositories_commit_reports": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
        },
        "put_repositories_commit_reports_by_report_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
            },
            "body": "application/json",
        },
        "get_repositories_commit_reports_by_report_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
            },
        },
        "delete_repositories_commit_reports_by_report_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
            },
        },
        "get_repositories_commit_reports_annotations": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
            },
        },
        "post_repositories_commit_reports_annotations": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
            },
            "body": "application/json",
        },
        "get_repositories_commit_reports_annotations_by_annotation_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
                "annotation_id": "path annotationId",
            },
        },
        "put_repositories_commit_reports_annotations_by_annotation_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
                "annotation_id": "path annotationId",
            },
            "body": "application/json",
        },
        "delete_repositories_commit_reports_annotations_by_annotation_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "report_id": "path reportId",
                "annotation_id": "path annotationId",
            },
        },
        "get_repositories_commit_statuses": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/statuses",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "refname": "query refname",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "post_repositories_commit_statuses_build": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
            },
            "body": "application/json",
        },
        "get_repositories_commit_statuses_build_by_key": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "key": "path key",
            },
        },
        "put_repositories_commit_statuses_build_by_key": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "key": "path key",
            },
            "body": "application/json",
        },
        "get_repositories_commits": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commits",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_commits": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commits",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_commits_by_revision": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/commits/{revision}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "revision": "path revision",
            },
        },
        "post_repositories_commits_by_revision": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/commits/{revision}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "revision": "path revision",
            },
        },
        "get_repositories_default_reviewers": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/default-reviewers",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_default_reviewers_by_target_username": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "target_username": "path target_username",
            },
        },
        "get_repositories_default_reviewers_by_target_username": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "target_username": "path target_username",
            },
        },
        "put_repositories_default_reviewers_by_target_username": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "target_username": "path target_username",
            },
        },
        "get_repositories_deploy_keys": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/deploy-keys",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_deploy_keys": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/deploy-keys",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_deploy_keys_by_key_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "key_id": "path key_id",
            },
        },
        "get_repositories_deploy_keys_by_key_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "key_id": "path key_id",
            },
        },
        "put_repositories_deploy_keys_by_key_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "key_id": "path key_id",
            },
        },
        "get_repositories_deployments": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/deployments",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_deployments_by_deployment_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/deployments/{deployment_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "deployment_uuid": "path deployment_uuid",
            },
        },
        "get_repositories_deployments_config_environments_variables": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
            },
        },
        "post_repositories_deployments_config_environments_variables": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
            },
            "body": "application/json",
        },
        "put_repositories_deployments_config_environments_variables_by_variable_uuid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
                "variable_uuid": "path variable_uuid",
            },
            "body": "application/json",
        },
        "delete_repositories_deployments_config_environments_variables_by_variable_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
                "variable_uuid": "path variable_uuid",
            },
        },
        "get_repositories_diff_by_spec": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/diff/{spec}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "spec": "path spec",
                "context": "query context",
                "path": "query path",
                "ignore_whitespace": "query ignore_whitespace",
                "binary": "query binary",
                "renames": "query renames",
                "merge": "query merge",
                "topic": "query topic",
            },
        },
        "get_repositories_diffstat_by_spec": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/diffstat/{spec}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "spec": "path spec",
                "ignore_whitespace": "query ignore_whitespace",
                "merge": "query merge",
                "path": "query path",
                "renames": "query renames",
                "topic": "query topic",
            },
        },
        "get_repositories_downloads": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/downloads",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_downloads": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/downloads",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_downloads_by_filename": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/downloads/{filename}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "filename": "path filename",
            },
        },
        "get_repositories_downloads_by_filename": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/downloads/{filename}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "filename": "path filename",
            },
        },
        "get_repositories_effective_branching_model": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/effective-branching-model",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_effective_default_reviewers": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/effective-default-reviewers",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_environments": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/environments",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_environments": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/environments",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_environments_by_environment_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/environments/{environment_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
            },
        },
        "delete_repositories_environments_by_environment_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/environments/{environment_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
            },
        },
        "post_repositories_environments_changes": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/environments/{environment_uuid}/changes",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "environment_uuid": "path environment_uuid",
            },
        },
        "get_repositories_file_conflicts_by_spec": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/file-conflicts/{spec}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "spec": "path spec",
            },
        },
        "get_repositories_filehistory_by_path": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/filehistory/{commit}/{path}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "path": "path path",
                "renames": "query renames",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "get_repositories_forks": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/forks",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "role": "query role",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "post_repositories_forks": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/forks",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_hooks": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/hooks",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_hooks": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/hooks",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_hooks_by_uid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/hooks/{uid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "uid": "path uid",
            },
        },
        "put_repositories_hooks_by_uid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/hooks/{uid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "uid": "path uid",
            },
        },
        "delete_repositories_hooks_by_uid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/hooks/{uid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "uid": "path uid",
            },
        },
        "get_repositories_merge_base_by_revspec": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/merge-base/{revspec}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "revspec": "path revspec",
            },
        },
        "get_repositories_merge_queues": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/merge-queues",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "target_branch": "query target_branch",
                "page": "query page",
                "pagelen": "query pagelen",
            },
        },
        "get_repositories_merge_queues_by_merge_queue_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "merge_queue_uuid": "path merge_queue_uuid",
            },
        },
        "get_repositories_merge_queues_queue": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "merge_queue_uuid": "path merge_queue_uuid",
                "page": "query page",
                "pagelen": "query pagelen",
            },
        },
        "get_repositories_merge_queues_queue_by_pullrequest_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "merge_queue_uuid": "path merge_queue_uuid",
                "pullrequest_id": "path pullrequest_id",
            },
        },
        "delete_repositories_merge_queues_queue_by_pullrequest_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "merge_queue_uuid": "path merge_queue_uuid",
                "pullrequest_id": "path pullrequest_id",
            },
        },
        "get_repositories_override_settings": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/override-settings",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "put_repositories_override_settings": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/override-settings",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_patch_by_spec": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/patch/{spec}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "spec": "path spec",
            },
        },
        "get_repositories_permissions_config_groups": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/groups",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_permissions_config_groups_by_group_slug": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "group_slug": "path group_slug",
            },
        },
        "get_repositories_permissions_config_groups_by_group_slug": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "group_slug": "path group_slug",
            },
        },
        "put_repositories_permissions_config_groups_by_group_slug": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "group_slug": "path group_slug",
            },
            "body": "application/json",
        },
        "get_repositories_permissions_config_users": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/users",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_permissions_config_users_by_selected_user_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "selected_user_id": "path selected_user_id",
            },
        },
        "get_repositories_permissions_config_users_by_selected_user_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "selected_user_id": "path selected_user_id",
            },
        },
        "put_repositories_permissions_config_users_by_selected_user_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "selected_user_id": "path selected_user_id",
            },
            "body": "application/json",
        },
        "get_repositories_pipelines": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "creator_uuid": "query creator.uuid",
                "target_ref_type": "query target.ref_type",
                "target_ref_name": "query target.ref_name",
                "target_branch": "query target.branch",
                "target_commit_hash": "query target.commit.hash",
                "target_selector_pattern": "query target.selector.pattern",
                "target_selector_type": "query target.selector.type",
                "created_on": "query created_on",
                "trigger_type": "query trigger_type",
                "status": "query status",
                "sort": "query sort",
                "page": "query page",
                "pagelen": "query pagelen",
            },
        },
        "post_repositories_pipelines": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "merge_defaults": "query merge_defaults",
                "target_branch_to_create": "query target_branch_to_create",
            },
            "body": "application/json",
        },
        "get_repositories_pipelines_config_caches": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/caches",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_pipelines_config_caches": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/caches",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "name": "query name",
            },
            "unsafe": True,
        },
        "delete_repositories_pipelines_config_caches_by_cache_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "cache_uuid": "path cache_uuid",
            },
        },
        "get_repositories_pipelines_config_caches_content_uri": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}/content-uri",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "cache_uuid": "path cache_uuid",
            },
        },
        "get_repositories_pipelines_config_runners": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/runners",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_pipelines_config_runners": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/runners",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_pipelines_config_runners_by_runner_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "runner_uuid": "path runner_uuid",
            },
        },
        "put_repositories_pipelines_config_runners_by_runner_uuid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "runner_uuid": "path runner_uuid",
            },
        },
        "delete_repositories_pipelines_config_runners_by_runner_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "runner_uuid": "path runner_uuid",
            },
        },
        "get_repositories_pipelines_by_pipeline_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
            },
        },
        "get_repositories_pipelines_steps": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
            },
        },
        "get_repositories_pipelines_steps_by_step_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
            },
        },
        "get_repositories_pipelines_steps_log": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/log",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
            },
        },
        "get_repositories_pipelines_steps_logs_by_log_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/logs/{log_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
                "log_uuid": "path log_uuid",
            },
        },
        "post_repositories_pipelines_steps_start": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/start",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
            },
        },
        "get_repositories_pipelines_steps_test_reports": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
            },
        },
        "get_repositories_pipelines_steps_test_reports_test_cases": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
            },
        },
        "get_repositories_pipelines_steps_test_reports_test_cases_test_case_reasons": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases/{test_case_uuid}/test_case_reasons",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
                "step_uuid": "path step_uuid",
                "test_case_uuid": "path test_case_uuid",
            },
        },
        "post_repositories_pipelines_stop_pipeline": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/stopPipeline",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pipeline_uuid": "path pipeline_uuid",
            },
        },
        "get_repositories_pipelines_config": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "put_repositories_pipelines_config": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "put_repositories_pipelines_config_build_number": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/build_number",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "post_repositories_pipelines_config_schedules": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_pipelines_config_schedules": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_pipelines_config_schedules_by_schedule_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "schedule_uuid": "path schedule_uuid",
            },
        },
        "put_repositories_pipelines_config_schedules_by_schedule_uuid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "schedule_uuid": "path schedule_uuid",
            },
            "body": "application/json",
        },
        "delete_repositories_pipelines_config_schedules_by_schedule_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "schedule_uuid": "path schedule_uuid",
            },
        },
        "get_repositories_pipelines_config_schedules_executions": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}/executions",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "schedule_uuid": "path schedule_uuid",
            },
        },
        "get_repositories_pipelines_config_ssh_key_pair": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "put_repositories_pipelines_config_ssh_key_pair": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "delete_repositories_pipelines_config_ssh_key_pair": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_pipelines_config_ssh_known_hosts": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_pipelines_config_ssh_known_hosts": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "known_host_uuid": "path known_host_uuid",
            },
        },
        "put_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "known_host_uuid": "path known_host_uuid",
            },
            "body": "application/json",
        },
        "delete_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "known_host_uuid": "path known_host_uuid",
            },
        },
        "get_repositories_pipelines_config_variables": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/variables",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_repositories_pipelines_config_variables": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/variables",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_pipelines_config_variables_by_variable_uuid": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "variable_uuid": "path variable_uuid",
            },
        },
        "put_repositories_pipelines_config_variables_by_variable_uuid": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "variable_uuid": "path variable_uuid",
            },
            "body": "application/json",
        },
        "delete_repositories_pipelines_config_variables_by_variable_uuid": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "variable_uuid": "path variable_uuid",
            },
        },
        "put_repositories_properties_by_property_name": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
            "body": "application/json",
        },
        "delete_repositories_properties_by_property_name": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_properties_by_property_name": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_pullrequests": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "state": "query state",
            },
        },
        "post_repositories_pullrequests": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "get_repositories_by_workspace_by_repo_slug_pullrequests_activity": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/activity",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "get_repositories_pullrequests_by_pull_request_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "put_repositories_pullrequests_by_pull_request_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
            "body": "application/json",
        },
        "get_repositories_by_workspace_by_repo_slug_pullrequests_by_pull_request_id_activity": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/activity",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "delete_repositories_pullrequests_approve": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "post_repositories_pullrequests_approve": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "get_repositories_pullrequests_comments": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "post_repositories_pullrequests_comments": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
            "body": "application/json",
        },
        "delete_repositories_pullrequests_comments_by_comment_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "comment_id": "path comment_id",
            },
        },
        "get_repositories_pullrequests_comments_by_comment_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "comment_id": "path comment_id",
            },
        },
        "put_repositories_pullrequests_comments_by_comment_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "comment_id": "path comment_id",
            },
            "body": "application/json",
        },
        "delete_repositories_pullrequests_comments_resolve": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "comment_id": "path comment_id",
            },
        },
        "post_repositories_pullrequests_comments_resolve": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "comment_id": "path comment_id",
            },
        },
        "get_repositories_pullrequests_commits": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/commits",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "get_repositories_pullrequests_conflicts": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/conflicts",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "post_repositories_pullrequests_decline": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/decline",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "get_repositories_pullrequests_diff": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diff",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "get_repositories_pullrequests_diffstat": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diffstat",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "post_repositories_pullrequests_merge": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "async_": "query async",
            },
            "body": "application/json",
        },
        "get_repositories_pullrequests_merge_task_status_by_task_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge/task-status/{task_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "task_id": "path task_id",
            },
        },
        "get_repositories_pullrequests_mergeability_checks": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/mergeability/checks",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "q": "query q",
            },
        },
        "get_repositories_pullrequests_patch": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/patch",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "delete_repositories_pullrequests_request_changes": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "post_repositories_pullrequests_request_changes": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
        },
        "get_repositories_pullrequests_statuses": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/statuses",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "get_repositories_pullrequests_tasks": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "q": "query q",
                "sort": "query sort",
                "pagelen": "query pagelen",
            },
        },
        "post_repositories_pullrequests_tasks": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
            },
            "body": "application/json",
        },
        "delete_repositories_pullrequests_tasks_by_task_id": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "task_id": "path task_id",
            },
        },
        "get_repositories_pullrequests_tasks_by_task_id": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "task_id": "path task_id",
            },
        },
        "put_repositories_pullrequests_tasks_by_task_id": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pull_request_id": "path pull_request_id",
                "task_id": "path task_id",
            },
            "body": "application/json",
        },
        "put_repositories_pullrequests_properties_by_property_name": {
            "method": "PUT",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pullrequest_id": "path pullrequest_id",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
            "body": "application/json",
        },
        "delete_repositories_pullrequests_properties_by_property_name": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pullrequest_id": "path pullrequest_id",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_pullrequests_properties_by_property_name": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "pullrequest_id": "path pullrequest_id",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_repositories_refs": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/refs",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "get_repositories_refs_branches": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/refs/branches",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "post_repositories_refs_branches": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/refs/branches",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "delete_repositories_refs_branches_by_name": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/refs/branches/{name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "name": "path name",
            },
        },
        "get_repositories_refs_branches_by_name": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/refs/branches/{name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "name": "path name",
            },
        },
        "get_repositories_refs_tags": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/refs/tags",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "post_repositories_refs_tags": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/refs/tags",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
            "body": "application/json",
        },
        "delete_repositories_refs_tags_by_name": {
            "method": "DELETE",
            "path": "/repositories/{workspace}/{repo_slug}/refs/tags/{name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "name": "path name",
            },
        },
        "get_repositories_refs_tags_by_name": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/refs/tags/{name}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "name": "path name",
            },
        },
        "get_repositories_src": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/src",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "format": "query format",
            },
        },
        "post_repositories_src": {
            "method": "POST",
            "path": "/repositories/{workspace}/{repo_slug}/src",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "message": "query message",
                "author": "query author",
                "parents": "query parents",
                "files": "query files",
                "branch": "query branch",
            },
        },
        "get_repositories_src_by_path": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/src/{commit}/{path}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "commit": "path commit",
                "path": "path path",
                "format": "query format",
                "q": "query q",
                "sort": "query sort",
                "max_depth": "query max_depth",
            },
        },
        "get_repositories_watchers": {
            "method": "GET",
            "path": "/repositories/{workspace}/{repo_slug}/watchers",
            "params": {"workspace": "path workspace", "repo_slug": "path repo_slug"},
        },
        "post_snippets": {"method": "POST", "path": "/snippets", "body": "application/json"},
        "get_snippets_by_workspace": {
            "method": "GET",
            "path": "/snippets/{workspace}",
            "params": {"workspace": "path workspace", "role": "query role"},
        },
        "post_snippets_by_workspace": {
            "method": "POST",
            "path": "/snippets/{workspace}",
            "params": {"workspace": "path workspace"},
            "body": "application/json",
        },
        "delete_snippets_by_encoded_id": {
            "method": "DELETE",
            "path": "/snippets/{workspace}/{encoded_id}",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "get_snippets_by_encoded_id": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "put_snippets_by_encoded_id": {
            "method": "PUT",
            "path": "/snippets/{workspace}/{encoded_id}",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
            "unsafe": True,
        },
        "get_snippets_comments": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/comments",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "post_snippets_comments": {
            "method": "POST",
            "path": "/snippets/{workspace}/{encoded_id}/comments",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
            "body": "application/json",
        },
        "delete_snippets_comments_by_comment_id": {
            "method": "DELETE",
            "path": "/snippets/{workspace}/{encoded_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "comment_id": "path comment_id",
            },
        },
        "get_snippets_comments_by_comment_id": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "comment_id": "path comment_id",
            },
        },
        "put_snippets_comments_by_comment_id": {
            "method": "PUT",
            "path": "/snippets/{workspace}/{encoded_id}/comments/{comment_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "comment_id": "path comment_id",
            },
            "body": "application/json",
        },
        "get_snippets_commits": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/commits",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "get_snippets_commits_by_revision": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/commits/{revision}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "revision": "path revision",
            },
        },
        "get_snippets_by_workspace_by_encoded_id_files_by_path": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/files/{path}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "path": "path path",
            },
        },
        "delete_snippets_watch": {
            "method": "DELETE",
            "path": "/snippets/{workspace}/{encoded_id}/watch",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "get_snippets_watch": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/watch",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "put_snippets_watch": {
            "method": "PUT",
            "path": "/snippets/{workspace}/{encoded_id}/watch",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "get_snippets_watchers": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/watchers",
            "params": {"workspace": "path workspace", "encoded_id": "path encoded_id"},
        },
        "delete_snippets_by_node_id": {
            "method": "DELETE",
            "path": "/snippets/{workspace}/{encoded_id}/{node_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "node_id": "path node_id",
            },
        },
        "get_snippets_by_node_id": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/{node_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "node_id": "path node_id",
            },
        },
        "put_snippets_by_node_id": {
            "method": "PUT",
            "path": "/snippets/{workspace}/{encoded_id}/{node_id}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "node_id": "path node_id",
            },
        },
        "get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/{node_id}/files/{path}",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "node_id": "path node_id",
                "path": "path path",
            },
        },
        "get_snippets_diff": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/{revision}/diff",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "revision": "path revision",
                "path": "query path",
            },
        },
        "get_snippets_patch": {
            "method": "GET",
            "path": "/snippets/{workspace}/{encoded_id}/{revision}/patch",
            "params": {
                "workspace": "path workspace",
                "encoded_id": "path encoded_id",
                "revision": "path revision",
            },
        },
        "get_teams_pipelines_config_variables": {
            "method": "GET",
            "path": "/teams/{username}/pipelines_config/variables",
            "params": {"username": "path username"},
        },
        "post_teams_pipelines_config_variables": {
            "method": "POST",
            "path": "/teams/{username}/pipelines_config/variables",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "get_teams_pipelines_config_variables_by_variable_uuid": {
            "method": "GET",
            "path": "/teams/{username}/pipelines_config/variables/{variable_uuid}",
            "params": {"username": "path username", "variable_uuid": "path variable_uuid"},
        },
        "put_teams_pipelines_config_variables_by_variable_uuid": {
            "method": "PUT",
            "path": "/teams/{username}/pipelines_config/variables/{variable_uuid}",
            "params": {"username": "path username", "variable_uuid": "path variable_uuid"},
            "body": "application/json",
        },
        "delete_teams_pipelines_config_variables_by_variable_uuid": {
            "method": "DELETE",
            "path": "/teams/{username}/pipelines_config/variables/{variable_uuid}",
            "params": {"username": "path username", "variable_uuid": "path variable_uuid"},
        },
        "get_user": {"method": "GET", "path": "/user"},
        "get_user_emails": {"method": "GET", "path": "/user/emails"},
        "get_user_emails_by_email": {
            "method": "GET",
            "path": "/user/emails/{email}",
            "params": {"email": "path email"},
        },
        "get_user_workspaces": {
            "method": "GET",
            "path": "/user/workspaces",
            "params": {"sort": "query sort", "administrator": "query administrator"},
        },
        "get_user_workspaces_permission": {
            "method": "GET",
            "path": "/user/workspaces/{workspace}/permission",
            "params": {"workspace": "path workspace"},
        },
        "get_user_workspaces_permissions_repositories": {
            "method": "GET",
            "path": "/user/workspaces/{workspace}/permissions/repositories",
            "params": {"workspace": "path workspace", "q": "query q", "sort": "query sort"},
        },
        "get_users_by_selected_user": {
            "method": "GET",
            "path": "/users/{selected_user}",
            "params": {"selected_user": "path selected_user"},
        },
        "get_users_gpg_keys": {
            "method": "GET",
            "path": "/users/{selected_user}/gpg-keys",
            "params": {"selected_user": "path selected_user"},
        },
        "post_users_gpg_keys": {
            "method": "POST",
            "path": "/users/{selected_user}/gpg-keys",
            "params": {"selected_user": "path selected_user"},
            "body": "application/json",
        },
        "delete_users_gpg_keys_by_fingerprint": {
            "method": "DELETE",
            "path": "/users/{selected_user}/gpg-keys/{fingerprint}",
            "params": {"selected_user": "path selected_user", "fingerprint": "path fingerprint"},
        },
        "get_users_gpg_keys_by_fingerprint": {
            "method": "GET",
            "path": "/users/{selected_user}/gpg-keys/{fingerprint}",
            "params": {"selected_user": "path selected_user", "fingerprint": "path fingerprint"},
        },
        "get_users_pipelines_config_variables": {
            "method": "GET",
            "path": "/users/{selected_user}/pipelines_config/variables",
            "params": {"selected_user": "path selected_user"},
        },
        "post_users_pipelines_config_variables": {
            "method": "POST",
            "path": "/users/{selected_user}/pipelines_config/variables",
            "params": {"selected_user": "path selected_user"},
            "body": "application/json",
        },
        "get_users_pipelines_config_variables_by_variable_uuid": {
            "method": "GET",
            "path": "/users/{selected_user}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "selected_user": "path selected_user",
                "variable_uuid": "path variable_uuid",
            },
        },
        "put_users_pipelines_config_variables_by_variable_uuid": {
            "method": "PUT",
            "path": "/users/{selected_user}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "selected_user": "path selected_user",
                "variable_uuid": "path variable_uuid",
            },
            "body": "application/json",
        },
        "delete_users_pipelines_config_variables_by_variable_uuid": {
            "method": "DELETE",
            "path": "/users/{selected_user}/pipelines_config/variables/{variable_uuid}",
            "params": {
                "selected_user": "path selected_user",
                "variable_uuid": "path variable_uuid",
            },
        },
        "put_users_properties_by_property_name": {
            "method": "PUT",
            "path": "/users/{selected_user}/properties/{app_key}/{property_name}",
            "params": {
                "selected_user": "path selected_user",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
            "body": "application/json",
        },
        "delete_users_properties_by_property_name": {
            "method": "DELETE",
            "path": "/users/{selected_user}/properties/{app_key}/{property_name}",
            "params": {
                "selected_user": "path selected_user",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_users_properties_by_property_name": {
            "method": "GET",
            "path": "/users/{selected_user}/properties/{app_key}/{property_name}",
            "params": {
                "selected_user": "path selected_user",
                "app_key": "path app_key",
                "property_name": "path property_name",
            },
        },
        "get_users_ssh_keys": {
            "method": "GET",
            "path": "/users/{selected_user}/ssh-keys",
            "params": {"selected_user": "path selected_user"},
        },
        "post_users_ssh_keys": {
            "method": "POST",
            "path": "/users/{selected_user}/ssh-keys",
            "params": {"selected_user": "path selected_user", "expires_on": "query expires_on"},
            "body": "application/json",
        },
        "delete_users_ssh_keys_by_key_id": {
            "method": "DELETE",
            "path": "/users/{selected_user}/ssh-keys/{key_id}",
            "params": {"selected_user": "path selected_user", "key_id": "path key_id"},
        },
        "get_users_ssh_keys_by_key_id": {
            "method": "GET",
            "path": "/users/{selected_user}/ssh-keys/{key_id}",
            "params": {"selected_user": "path selected_user", "key_id": "path key_id"},
        },
        "put_users_ssh_keys_by_key_id": {
            "method": "PUT",
            "path": "/users/{selected_user}/ssh-keys/{key_id}",
            "params": {"selected_user": "path selected_user", "key_id": "path key_id"},
            "body": "application/json",
        },
        "get_workspaces_by_workspace": {
            "method": "GET",
            "path": "/workspaces/{workspace}",
            "params": {"workspace": "path workspace"},
        },
        "post_workspaces_codesearch": {
            "method": "POST",
            "path": "/workspaces/{workspace}/codesearch",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_hooks": {
            "method": "GET",
            "path": "/workspaces/{workspace}/hooks",
            "params": {"workspace": "path workspace"},
        },
        "post_workspaces_hooks": {
            "method": "POST",
            "path": "/workspaces/{workspace}/hooks",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_hooks_by_uid": {
            "method": "GET",
            "path": "/workspaces/{workspace}/hooks/{uid}",
            "params": {"workspace": "path workspace", "uid": "path uid"},
        },
        "put_workspaces_hooks_by_uid": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/hooks/{uid}",
            "params": {"workspace": "path workspace", "uid": "path uid"},
        },
        "delete_workspaces_hooks_by_uid": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/hooks/{uid}",
            "params": {"workspace": "path workspace", "uid": "path uid"},
        },
        "get_workspaces_members": {
            "method": "GET",
            "path": "/workspaces/{workspace}/members",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_members_by_member": {
            "method": "GET",
            "path": "/workspaces/{workspace}/members/{member}",
            "params": {"workspace": "path workspace", "member": "path member"},
        },
        "get_workspaces_permissions": {
            "method": "GET",
            "path": "/workspaces/{workspace}/permissions",
            "params": {"workspace": "path workspace", "q": "query q"},
        },
        "get_workspaces_permissions_repositories": {
            "method": "GET",
            "path": "/workspaces/{workspace}/permissions/repositories",
            "params": {"workspace": "path workspace", "q": "query q", "sort": "query sort"},
        },
        "get_workspaces_permissions_repositories_by_repo_slug": {
            "method": "GET",
            "path": "/workspaces/{workspace}/permissions/repositories/{repo_slug}",
            "params": {
                "workspace": "path workspace",
                "repo_slug": "path repo_slug",
                "q": "query q",
                "sort": "query sort",
            },
        },
        "get_workspaces_pipelines_config_identity_oidc_well_known_openid_configuration": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/identity/oidc/.well-known/openid-configuration",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_pipelines_config_identity_oidc_keys_json": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/identity/oidc/keys.json",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_pipelines_config_runners": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/runners",
            "params": {"workspace": "path workspace"},
        },
        "post_workspaces_pipelines_config_runners": {
            "method": "POST",
            "path": "/workspaces/{workspace}/pipelines-config/runners",
            "params": {"workspace": "path workspace"},
        },
        "get_workspaces_pipelines_config_runners_by_runner_uuid": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/runners/{runner_uuid}",
            "params": {"workspace": "path workspace", "runner_uuid": "path runner_uuid"},
        },
        "put_workspaces_pipelines_config_runners_by_runner_uuid": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/pipelines-config/runners/{runner_uuid}",
            "params": {"workspace": "path workspace", "runner_uuid": "path runner_uuid"},
        },
        "delete_workspaces_pipelines_config_runners_by_runner_uuid": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/pipelines-config/runners/{runner_uuid}",
            "params": {"workspace": "path workspace", "runner_uuid": "path runner_uuid"},
        },
        "get_workspaces_pipelines_config_variables": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/variables",
            "params": {"workspace": "path workspace"},
        },
        "post_workspaces_pipelines_config_variables": {
            "method": "POST",
            "path": "/workspaces/{workspace}/pipelines-config/variables",
            "params": {"workspace": "path workspace"},
            "body": "application/json",
        },
        "get_workspaces_pipelines_config_variables_by_variable_uuid": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pipelines-config/variables/{variable_uuid}",
            "params": {"workspace": "path workspace", "variable_uuid": "path variable_uuid"},
        },
        "put_workspaces_pipelines_config_variables_by_variable_uuid": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/pipelines-config/variables/{variable_uuid}",
            "params": {"workspace": "path workspace", "variable_uuid": "path variable_uuid"},
            "body": "application/json",
        },
        "delete_workspaces_pipelines_config_variables_by_variable_uuid": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/pipelines-config/variables/{variable_uuid}",
            "params": {"workspace": "path workspace", "variable_uuid": "path variable_uuid"},
        },
        "get_workspaces_projects": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects",
            "params": {"workspace": "path workspace"},
        },
        "post_workspaces_projects": {
            "method": "POST",
            "path": "/workspaces/{workspace}/projects",
            "params": {"workspace": "path workspace"},
            "body": "application/json",
        },
        "delete_workspaces_projects_by_project_key": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/projects/{project_key}",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "get_workspaces_projects_by_project_key": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "put_workspaces_projects_by_project_key": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/projects/{project_key}",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
            "body": "application/json",
            "unsafe": True,
        },
        "get_workspaces_projects_branching_model": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/branching-model",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "get_workspaces_projects_branching_model_settings": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/branching-model/settings",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "put_workspaces_projects_branching_model_settings": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/projects/{project_key}/branching-model/settings",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "get_workspaces_projects_default_reviewers": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/default-reviewers",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "delete_workspaces_projects_default_reviewers_by_selected_user": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user": "path selected_user",
            },
        },
        "get_workspaces_projects_default_reviewers_by_selected_user": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user": "path selected_user",
            },
        },
        "put_workspaces_projects_default_reviewers_by_selected_user": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user": "path selected_user",
            },
        },
        "get_workspaces_projects_deploy_keys": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/deploy-keys",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "post_workspaces_projects_deploy_keys": {
            "method": "POST",
            "path": "/workspaces/{workspace}/projects/{project_key}/deploy-keys",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "delete_workspaces_projects_deploy_keys_by_key_id": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "key_id": "path key_id",
            },
        },
        "get_workspaces_projects_deploy_keys_by_key_id": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "key_id": "path key_id",
            },
        },
        "get_workspaces_projects_permissions_config_groups": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/groups",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "delete_workspaces_projects_permissions_config_groups_by_group_slug": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "group_slug": "path group_slug",
            },
        },
        "get_workspaces_projects_permissions_config_groups_by_group_slug": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "group_slug": "path group_slug",
            },
        },
        "put_workspaces_projects_permissions_config_groups_by_group_slug": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "group_slug": "path group_slug",
            },
            "body": "application/json",
        },
        "get_workspaces_projects_permissions_config_users": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/users",
            "params": {"workspace": "path workspace", "project_key": "path project_key"},
        },
        "delete_workspaces_projects_permissions_config_users_by_selected_user_id": {
            "method": "DELETE",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user_id": "path selected_user_id",
            },
        },
        "get_workspaces_projects_permissions_config_users_by_selected_user_id": {
            "method": "GET",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user_id": "path selected_user_id",
            },
        },
        "put_workspaces_projects_permissions_config_users_by_selected_user_id": {
            "method": "PUT",
            "path": "/workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}",
            "params": {
                "workspace": "path workspace",
                "project_key": "path project_key",
                "selected_user_id": "path selected_user_id",
            },
            "body": "application/json",
        },
        "get_workspaces_pullrequests_by_selected_user": {
            "method": "GET",
            "path": "/workspaces/{workspace}/pullrequests/{selected_user}",
            "params": {
                "workspace": "path workspace",
                "selected_user": "path selected_user",
                "state": "query state",
            },
        },
        "get_workspaces_settings_gpg_public_key": {
            "method": "GET",
            "path": "/workspaces/{workspace}/settings/gpg/public-key",
            "params": {"workspace": "path workspace"},
        },
    }

    @capability(idempotent=True)
    def delete_addon(self) -> Any:
        """Delete an app.

        `DELETE /addon`
        """
        raise NotImplementedError

    @capability()
    def put_addon(self) -> Any:
        """Update an installed app.

        `PUT /addon`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_addon_client_key(self, addon_key: str) -> Any:
        """Get the client key of a Connect addon.

        `GET /addon/{addon_key}/client-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_hook_events(self) -> Any:
        """Get a webhook resource.

        `GET /hook_events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_hook_events_by_subject_type(self, subject_type: str) -> Any:
        """List subscribable webhook types.

        `GET /hook_events/{subject_type}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_by_workspace(
        self, workspace: str, role: str | None = None, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List repositories in a workspace.

        `GET /repositories/{workspace}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_by_repo_slug(
        self, workspace: str, repo_slug: str, redirect_to: str | None = None
    ) -> Any:
        """Delete a repository.

        `DELETE /repositories/{workspace}/{repo_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_by_repo_slug(self, workspace: str, repo_slug: str) -> Any:
        """Get a repository.

        `GET /repositories/{workspace}/{repo_slug}`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_by_repo_slug(
        self, workspace: str, repo_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a repository.

        `POST /repositories/{workspace}/{repo_slug}`
        """
        raise NotImplementedError

    @capability()
    def put_repositories_by_repo_slug(
        self, workspace: str, repo_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a repository.

        `PUT /repositories/{workspace}/{repo_slug}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_branch_restrictions(
        self, workspace: str, repo_slug: str, kind: str | None = None, pattern: str | None = None
    ) -> Any:
        """List branch restrictions.

        `GET /repositories/{workspace}/{repo_slug}/branch-restrictions`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_branch_restrictions(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a branch restriction rule.

        `POST /repositories/{workspace}/{repo_slug}/branch-restrictions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_branch_restrictions_by_id(
        self, workspace: str, repo_slug: str, id: str
    ) -> Any:
        """Delete a branch restriction rule.

        `DELETE /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_branch_restrictions_by_id(
        self, workspace: str, repo_slug: str, id: str
    ) -> Any:
        """Get a branch restriction rule.

        `GET /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_branch_restrictions_by_id(
        self, workspace: str, repo_slug: str, id: str, body: dict[str, Any]
    ) -> Any:
        """Update a branch restriction rule.

        `PUT /repositories/{workspace}/{repo_slug}/branch-restrictions/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_branching_model(self, workspace: str, repo_slug: str) -> Any:
        """Get the branching model for a repository.

        `GET /repositories/{workspace}/{repo_slug}/branching-model`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_branching_model_settings(self, workspace: str, repo_slug: str) -> Any:
        """Get the branching model config for a repository.

        `GET /repositories/{workspace}/{repo_slug}/branching-model/settings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_branching_model_settings(self, workspace: str, repo_slug: str) -> Any:
        """Update the branching model config for a repository.

        `PUT /repositories/{workspace}/{repo_slug}/branching-model/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_by_commit(self, workspace: str, repo_slug: str, commit: str) -> Any:
        """Get a commit.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_commit_approve(
        self, workspace: str, repo_slug: str, commit: str
    ) -> Any:
        """Unapprove a commit.

        `DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/approve`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commit_approve(self, workspace: str, repo_slug: str, commit: str) -> Any:
        """Approve a commit.

        `POST /repositories/{workspace}/{repo_slug}/commit/{commit}/approve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_comments(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        q: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List a commit's comments.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/comments`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commit_comments(
        self, workspace: str, repo_slug: str, commit: str, body: dict[str, Any]
    ) -> Any:
        """Create comment for a commit.

        `POST /repositories/{workspace}/{repo_slug}/commit/{commit}/comments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_commit_comments_by_comment_id(
        self, workspace: str, repo_slug: str, commit: str, comment_id: int
    ) -> Any:
        """Delete a commit comment.

        `DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_comments_by_comment_id(
        self, workspace: str, repo_slug: str, commit: str, comment_id: int
    ) -> Any:
        """Get a commit comment.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_commit_comments_by_comment_id(
        self, workspace: str, repo_slug: str, commit: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a commit comment.

        `PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_commit_properties_by_property_name(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        app_key: str,
        property_name: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a commit application property. Deprecated.

        `PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_commit_properties_by_property_name(
        self, workspace: str, repo_slug: str, commit: str, app_key: str, property_name: str
    ) -> Any:
        """Delete a commit application property. Deprecated.

        `DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_properties_by_property_name(
        self, workspace: str, repo_slug: str, commit: str, app_key: str, property_name: str
    ) -> Any:
        """Get a commit application property. Deprecated.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_pullrequests(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        page: int | None = None,
        pagelen: int | None = None,
    ) -> Any:
        """List pull requests that contain a commit.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/pullrequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_reports(self, workspace: str, repo_slug: str, commit: str) -> Any:
        """List reports.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_commit_reports_by_report_id(
        self, workspace: str, repo_slug: str, commit: str, report_id: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a report.

        `PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_reports_by_report_id(
        self, workspace: str, repo_slug: str, commit: str, report_id: str
    ) -> Any:
        """Get a report.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_commit_reports_by_report_id(
        self, workspace: str, repo_slug: str, commit: str, report_id: str
    ) -> Any:
        """Delete a report.

        `DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_reports_annotations(
        self, workspace: str, repo_slug: str, commit: str, report_id: str
    ) -> Any:
        """List annotations.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commit_reports_annotations(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        report_id: str,
        body: list[dict[str, Any]],
    ) -> Any:
        """Bulk create or update annotations.

        `POST /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_reports_annotations_by_annotation_id(
        self, workspace: str, repo_slug: str, commit: str, report_id: str, annotation_id: str
    ) -> Any:
        """Get an annotation.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_commit_reports_annotations_by_annotation_id(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        report_id: str,
        annotation_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Create or update an annotation.

        `PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_commit_reports_annotations_by_annotation_id(
        self, workspace: str, repo_slug: str, commit: str, report_id: str, annotation_id: str
    ) -> Any:
        """Delete an annotation.

        `DELETE /repositories/{workspace}/{repo_slug}/commit/{commit}/reports/{reportId}/annotations/{annotationId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_statuses(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        refname: str | None = None,
        q: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List commit statuses for a commit.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commit_statuses_build(
        self, workspace: str, repo_slug: str, commit: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a build status for a commit.

        `POST /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commit_statuses_build_by_key(
        self, workspace: str, repo_slug: str, commit: str, key: str
    ) -> Any:
        """Get a build status for a commit.

        `GET /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_commit_statuses_build_by_key(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        key: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a build status for a commit.

        `PUT /repositories/{workspace}/{repo_slug}/commit/{commit}/statuses/build/{key}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commits(self, workspace: str, repo_slug: str) -> Any:
        """List commits.

        `GET /repositories/{workspace}/{repo_slug}/commits`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commits(self, workspace: str, repo_slug: str) -> Any:
        """List commits with include/exclude.

        `POST /repositories/{workspace}/{repo_slug}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_commits_by_revision(
        self, workspace: str, repo_slug: str, revision: str
    ) -> Any:
        """List commits for revision.

        `GET /repositories/{workspace}/{repo_slug}/commits/{revision}`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_commits_by_revision(
        self, workspace: str, repo_slug: str, revision: str
    ) -> Any:
        """List commits for revision using include/exclude.

        `POST /repositories/{workspace}/{repo_slug}/commits/{revision}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_default_reviewers(self, workspace: str, repo_slug: str) -> Any:
        """List default reviewers.

        `GET /repositories/{workspace}/{repo_slug}/default-reviewers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_default_reviewers_by_target_username(
        self, workspace: str, repo_slug: str, target_username: str
    ) -> Any:
        """Remove a user from the default reviewers.

        `DELETE /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_default_reviewers_by_target_username(
        self, workspace: str, repo_slug: str, target_username: str
    ) -> Any:
        """Get a default reviewer.

        `GET /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_default_reviewers_by_target_username(
        self, workspace: str, repo_slug: str, target_username: str
    ) -> Any:
        """Add a user to the default reviewers.

        `PUT /repositories/{workspace}/{repo_slug}/default-reviewers/{target_username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_deploy_keys(self, workspace: str, repo_slug: str) -> Any:
        """List repository deploy keys.

        `GET /repositories/{workspace}/{repo_slug}/deploy-keys`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_deploy_keys(self, workspace: str, repo_slug: str) -> Any:
        """Add a repository deploy key.

        `POST /repositories/{workspace}/{repo_slug}/deploy-keys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_deploy_keys_by_key_id(
        self, workspace: str, repo_slug: str, key_id: str
    ) -> Any:
        """Delete a repository deploy key.

        `DELETE /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_deploy_keys_by_key_id(
        self, workspace: str, repo_slug: str, key_id: str
    ) -> Any:
        """Get a repository deploy key.

        `GET /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_deploy_keys_by_key_id(
        self, workspace: str, repo_slug: str, key_id: str
    ) -> Any:
        """Update a repository deploy key.

        `PUT /repositories/{workspace}/{repo_slug}/deploy-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_deployments(self, workspace: str, repo_slug: str) -> Any:
        """List deployments.

        `GET /repositories/{workspace}/{repo_slug}/deployments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_deployments_by_deployment_uuid(
        self, workspace: str, repo_slug: str, deployment_uuid: str
    ) -> Any:
        """Get a deployment.

        `GET /repositories/{workspace}/{repo_slug}/deployments/{deployment_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_deployments_config_environments_variables(
        self, workspace: str, repo_slug: str, environment_uuid: str
    ) -> Any:
        """List variables for an environment.

        `GET /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_deployments_config_environments_variables(
        self, workspace: str, repo_slug: str, environment_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Create a variable for an environment.

        `POST /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_deployments_config_environments_variables_by_variable_uuid(
        self,
        workspace: str,
        repo_slug: str,
        environment_uuid: str,
        variable_uuid: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a variable for an environment.

        `PUT /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_deployments_config_environments_variables_by_variable_uuid(
        self, workspace: str, repo_slug: str, environment_uuid: str, variable_uuid: str
    ) -> Any:
        """Delete a variable for an environment.

        `DELETE /repositories/{workspace}/{repo_slug}/deployments_config/environments/{environment_uuid}/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_diff_by_spec(
        self,
        workspace: str,
        repo_slug: str,
        spec: str,
        context: int | None = None,
        path: str | None = None,
        ignore_whitespace: bool | None = None,
        binary: bool | None = None,
        renames: bool | None = None,
        merge: bool | None = None,
        topic: bool | None = None,
    ) -> Any:
        """Compare two commits.

        `GET /repositories/{workspace}/{repo_slug}/diff/{spec}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_diffstat_by_spec(
        self,
        workspace: str,
        repo_slug: str,
        spec: str,
        ignore_whitespace: bool | None = None,
        merge: bool | None = None,
        path: str | None = None,
        renames: bool | None = None,
        topic: bool | None = None,
    ) -> Any:
        """Compare two commit diff stats.

        `GET /repositories/{workspace}/{repo_slug}/diffstat/{spec}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_downloads(self, workspace: str, repo_slug: str) -> Any:
        """List download artifacts.

        `GET /repositories/{workspace}/{repo_slug}/downloads`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_downloads(self, workspace: str, repo_slug: str) -> Any:
        """Upload a download artifact.

        `POST /repositories/{workspace}/{repo_slug}/downloads`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_downloads_by_filename(
        self, workspace: str, repo_slug: str, filename: str
    ) -> Any:
        """Delete a download artifact.

        `DELETE /repositories/{workspace}/{repo_slug}/downloads/{filename}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_downloads_by_filename(
        self, workspace: str, repo_slug: str, filename: str
    ) -> Any:
        """Get a download artifact link.

        `GET /repositories/{workspace}/{repo_slug}/downloads/{filename}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_effective_branching_model(self, workspace: str, repo_slug: str) -> Any:
        """Get the effective, or currently applied, branching model for a repository.

        `GET /repositories/{workspace}/{repo_slug}/effective-branching-model`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_effective_default_reviewers(self, workspace: str, repo_slug: str) -> Any:
        """List effective default reviewers.

        `GET /repositories/{workspace}/{repo_slug}/effective-default-reviewers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_environments(self, workspace: str, repo_slug: str) -> Any:
        """List environments.

        `GET /repositories/{workspace}/{repo_slug}/environments`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_environments(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an environment.

        `POST /repositories/{workspace}/{repo_slug}/environments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_environments_by_environment_uuid(
        self, workspace: str, repo_slug: str, environment_uuid: str
    ) -> Any:
        """Get an environment.

        `GET /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_environments_by_environment_uuid(
        self, workspace: str, repo_slug: str, environment_uuid: str
    ) -> Any:
        """Delete an environment.

        `DELETE /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_environments_changes(
        self, workspace: str, repo_slug: str, environment_uuid: str
    ) -> Any:
        """Update an environment.

        `POST /repositories/{workspace}/{repo_slug}/environments/{environment_uuid}/changes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_file_conflicts_by_spec(
        self, workspace: str, repo_slug: str, spec: str
    ) -> Any:
        """Get file conflicts for a commit spec.

        `GET /repositories/{workspace}/{repo_slug}/file-conflicts/{spec}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_filehistory_by_path(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        path: str,
        renames: str | None = None,
        q: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List commits that modified a file.

        `GET /repositories/{workspace}/{repo_slug}/filehistory/{commit}/{path}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_forks(
        self,
        workspace: str,
        repo_slug: str,
        role: str | None = None,
        q: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List repository forks.

        `GET /repositories/{workspace}/{repo_slug}/forks`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_forks(
        self, workspace: str, repo_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Fork a repository.

        `POST /repositories/{workspace}/{repo_slug}/forks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_hooks(self, workspace: str, repo_slug: str) -> Any:
        """List webhooks for a repository.

        `GET /repositories/{workspace}/{repo_slug}/hooks`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_hooks(self, workspace: str, repo_slug: str) -> Any:
        """Create a webhook for a repository.

        `POST /repositories/{workspace}/{repo_slug}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_hooks_by_uid(self, workspace: str, repo_slug: str, uid: str) -> Any:
        """Get a webhook for a repository.

        `GET /repositories/{workspace}/{repo_slug}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_hooks_by_uid(self, workspace: str, repo_slug: str, uid: str) -> Any:
        """Update a webhook for a repository.

        `PUT /repositories/{workspace}/{repo_slug}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_hooks_by_uid(self, workspace: str, repo_slug: str, uid: str) -> Any:
        """Delete a webhook for a repository.

        `DELETE /repositories/{workspace}/{repo_slug}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_merge_base_by_revspec(
        self, workspace: str, repo_slug: str, revspec: str
    ) -> Any:
        """Get the common ancestor between two commits.

        `GET /repositories/{workspace}/{repo_slug}/merge-base/{revspec}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_merge_queues(
        self,
        workspace: str,
        repo_slug: str,
        target_branch: str | None = None,
        page: int | None = None,
        pagelen: int | None = None,
    ) -> Any:
        """List merge queues.

        `GET /repositories/{workspace}/{repo_slug}/merge-queues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_merge_queues_by_merge_queue_uuid(
        self, workspace: str, repo_slug: str, merge_queue_uuid: str
    ) -> Any:
        """Get a merge queue.

        `GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_merge_queues_queue(
        self,
        workspace: str,
        repo_slug: str,
        merge_queue_uuid: str,
        page: int | None = None,
        pagelen: int | None = None,
    ) -> Any:
        """List pullrequests in a merge queue.

        `GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_merge_queues_queue_by_pullrequest_id(
        self, workspace: str, repo_slug: str, merge_queue_uuid: str, pullrequest_id: int
    ) -> Any:
        """Get a pullrequest in a merge queue.

        `GET /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_merge_queues_queue_by_pullrequest_id(
        self, workspace: str, repo_slug: str, merge_queue_uuid: str, pullrequest_id: int
    ) -> Any:
        """Remove a pullrequest from a merge queue.

        `DELETE /repositories/{workspace}/{repo_slug}/merge-queues/{merge_queue_uuid}/queue/{pullrequest_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_override_settings(self, workspace: str, repo_slug: str) -> Any:
        """Retrieve the inheritance state for repository settings.

        `GET /repositories/{workspace}/{repo_slug}/override-settings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_override_settings(self, workspace: str, repo_slug: str) -> Any:
        """Set the inheritance state for repository settings.

        `PUT /repositories/{workspace}/{repo_slug}/override-settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_patch_by_spec(self, workspace: str, repo_slug: str, spec: str) -> Any:
        """Get a patch for two commits.

        `GET /repositories/{workspace}/{repo_slug}/patch/{spec}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_permissions_config_groups(self, workspace: str, repo_slug: str) -> Any:
        """List explicit group permissions for a repository.

        `GET /repositories/{workspace}/{repo_slug}/permissions-config/groups`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_permissions_config_groups_by_group_slug(
        self, workspace: str, repo_slug: str, group_slug: str
    ) -> Any:
        """Delete an explicit group permission for a repository.

        `DELETE /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_permissions_config_groups_by_group_slug(
        self, workspace: str, repo_slug: str, group_slug: str
    ) -> Any:
        """Get an explicit group permission for a repository.

        `GET /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_permissions_config_groups_by_group_slug(
        self, workspace: str, repo_slug: str, group_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update an explicit group permission for a repository.

        `PUT /repositories/{workspace}/{repo_slug}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_permissions_config_users(self, workspace: str, repo_slug: str) -> Any:
        """List explicit user permissions for a repository.

        `GET /repositories/{workspace}/{repo_slug}/permissions-config/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_permissions_config_users_by_selected_user_id(
        self, workspace: str, repo_slug: str, selected_user_id: str
    ) -> Any:
        """Delete an explicit user permission for a repository.

        `DELETE /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_permissions_config_users_by_selected_user_id(
        self, workspace: str, repo_slug: str, selected_user_id: str
    ) -> Any:
        """Get an explicit user permission for a repository.

        `GET /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_permissions_config_users_by_selected_user_id(
        self, workspace: str, repo_slug: str, selected_user_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an explicit user permission for a repository.

        `PUT /repositories/{workspace}/{repo_slug}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines(
        self,
        workspace: str,
        repo_slug: str,
        creator_uuid: str | None = None,
        target_ref_type: str | None = None,
        target_ref_name: str | None = None,
        target_branch: str | None = None,
        target_commit_hash: str | None = None,
        target_selector_pattern: str | None = None,
        target_selector_type: str | None = None,
        created_on: str | None = None,
        trigger_type: str | None = None,
        status: str | None = None,
        sort: str | None = None,
        page: int | None = None,
        pagelen: int | None = None,
    ) -> Any:
        """List pipelines.

        `GET /repositories/{workspace}/{repo_slug}/pipelines`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines(
        self,
        workspace: str,
        repo_slug: str,
        body: dict[str, Any],
        merge_defaults: bool | None = None,
        target_branch_to_create: str | None = None,
    ) -> Any:
        """Run a pipeline.

        `POST /repositories/{workspace}/{repo_slug}/pipelines`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_caches(self, workspace: str, repo_slug: str) -> Any:
        """List caches.

        `GET /repositories/{workspace}/{repo_slug}/pipelines-config/caches`
        """
        raise NotImplementedError

    @capability()
    def delete_repositories_pipelines_config_caches(
        self, workspace: str, repo_slug: str, name: str
    ) -> Any:
        """Delete caches.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/caches`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_caches_by_cache_uuid(
        self, workspace: str, repo_slug: str, cache_uuid: str
    ) -> Any:
        """Delete a cache.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_caches_content_uri(
        self, workspace: str, repo_slug: str, cache_uuid: str
    ) -> Any:
        """Get cache content URI.

        `GET /repositories/{workspace}/{repo_slug}/pipelines-config/caches/{cache_uuid}/content-uri`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_runners(self, workspace: str, repo_slug: str) -> Any:
        """Get repository runners.

        `GET /repositories/{workspace}/{repo_slug}/pipelines-config/runners`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_config_runners(self, workspace: str, repo_slug: str) -> Any:
        """Create repository runner.

        `POST /repositories/{workspace}/{repo_slug}/pipelines-config/runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, repo_slug: str, runner_uuid: str
    ) -> Any:
        """Get repository runner.

        `GET /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, repo_slug: str, runner_uuid: str
    ) -> Any:
        """Update repository runner.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, repo_slug: str, runner_uuid: str
    ) -> Any:
        """Delete repository runner.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_by_pipeline_uuid(
        self, workspace: str, repo_slug: str, pipeline_uuid: str
    ) -> Any:
        """Get a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps(
        self, workspace: str, repo_slug: str, pipeline_uuid: str
    ) -> Any:
        """List steps for a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_by_step_uuid(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str
    ) -> Any:
        """Get a step of a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_log(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str
    ) -> Any:
        """Get log file for a step.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/log`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_logs_by_log_uuid(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str, log_uuid: str
    ) -> Any:
        """Get the logs for the build container or a service container for a given step of a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/logs/{log_uuid}`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_steps_start(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str
    ) -> Any:
        """Resume a pipeline step.

        `POST /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/start`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_test_reports(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str
    ) -> Any:
        """Get a summary of test reports for a given step of a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_test_reports_test_cases(
        self, workspace: str, repo_slug: str, pipeline_uuid: str, step_uuid: str
    ) -> Any:
        """Get test cases for a given step of a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_steps_test_reports_test_cases_test_case_reasons(
        self,
        workspace: str,
        repo_slug: str,
        pipeline_uuid: str,
        step_uuid: str,
        test_case_uuid: str,
    ) -> Any:
        """Get test case reasons (output) for a given test case in a step of a pipeline.

        `GET /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/steps/{step_uuid}/test_reports/test_cases/{test_case_uuid}/test_case_reasons`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_stop_pipeline(
        self, workspace: str, repo_slug: str, pipeline_uuid: str
    ) -> Any:
        """Stop a pipeline.

        `POST /repositories/{workspace}/{repo_slug}/pipelines/{pipeline_uuid}/stopPipeline`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config(self, workspace: str, repo_slug: str) -> Any:
        """Get configuration.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update configuration.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_build_number(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update the next build number.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config/build_number`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_config_schedules(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a schedule.

        `POST /repositories/{workspace}/{repo_slug}/pipelines_config/schedules`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_schedules(self, workspace: str, repo_slug: str) -> Any:
        """List schedules.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_schedules_by_schedule_uuid(
        self, workspace: str, repo_slug: str, schedule_uuid: str
    ) -> Any:
        """Get a schedule.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_schedules_by_schedule_uuid(
        self, workspace: str, repo_slug: str, schedule_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update a schedule.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_schedules_by_schedule_uuid(
        self, workspace: str, repo_slug: str, schedule_uuid: str
    ) -> Any:
        """Delete a schedule.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_schedules_executions(
        self, workspace: str, repo_slug: str, schedule_uuid: str
    ) -> Any:
        """List executions of a schedule.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/schedules/{schedule_uuid}/executions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_ssh_key_pair(self, workspace: str, repo_slug: str) -> Any:
        """Get SSH key pair.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_ssh_key_pair(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update SSH key pair.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_ssh_key_pair(
        self, workspace: str, repo_slug: str
    ) -> Any:
        """Delete SSH key pair.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/key_pair`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_ssh_known_hosts(
        self, workspace: str, repo_slug: str
    ) -> Any:
        """List known hosts.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_config_ssh_known_hosts(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a known host.

        `POST /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(
        self, workspace: str, repo_slug: str, known_host_uuid: str
    ) -> Any:
        """Get a known host.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(
        self, workspace: str, repo_slug: str, known_host_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update a known host.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_ssh_known_hosts_by_known_host_uuid(
        self, workspace: str, repo_slug: str, known_host_uuid: str
    ) -> Any:
        """Delete a known host.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/ssh/known_hosts/{known_host_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_variables(self, workspace: str, repo_slug: str) -> Any:
        """List variables for a repository.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pipelines_config_variables(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a variable for a repository.

        `POST /repositories/{workspace}/{repo_slug}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, repo_slug: str, variable_uuid: str
    ) -> Any:
        """Get a variable for a repository.

        `GET /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, repo_slug: str, variable_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update a variable for a repository.

        `PUT /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, repo_slug: str, variable_uuid: str
    ) -> Any:
        """Delete a variable for a repository.

        `DELETE /repositories/{workspace}/{repo_slug}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_properties_by_property_name(
        self, workspace: str, repo_slug: str, app_key: str, property_name: str, body: dict[str, Any]
    ) -> Any:
        """Update a repository application property. Deprecated.

        `PUT /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_properties_by_property_name(
        self, workspace: str, repo_slug: str, app_key: str, property_name: str
    ) -> Any:
        """Delete a repository application property. Deprecated.

        `DELETE /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_properties_by_property_name(
        self, workspace: str, repo_slug: str, app_key: str, property_name: str
    ) -> Any:
        """Get a repository application property. Deprecated.

        `GET /repositories/{workspace}/{repo_slug}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests(
        self, workspace: str, repo_slug: str, state: str | None = None
    ) -> Any:
        """List pull requests.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests(
        self, workspace: str, repo_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_by_workspace_by_repo_slug_pullrequests_activity(
        self, workspace: str, repo_slug: str
    ) -> Any:
        """List a pull request activity log.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/activity`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_by_pull_request_id(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Get a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pullrequests_by_pull_request_id(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a pull request.

        `PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_by_workspace_by_repo_slug_pullrequests_by_pull_request_id_activity(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """List a pull request activity log.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/activity`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_approve(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Unapprove a pull request.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_approve(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Approve a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/approve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_comments(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """List comments on a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_comments(
        self, workspace: str, repo_slug: str, pull_request_id: int, body: dict[str, Any]
    ) -> Any:
        """Create a comment on a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_comments_by_comment_id(
        self, workspace: str, repo_slug: str, pull_request_id: int, comment_id: int
    ) -> Any:
        """Delete a comment on a pull request.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_comments_by_comment_id(
        self, workspace: str, repo_slug: str, pull_request_id: int, comment_id: int
    ) -> Any:
        """Get a comment on a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pullrequests_comments_by_comment_id(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        comment_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a comment on a pull request.

        `PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_comments_resolve(
        self, workspace: str, repo_slug: str, pull_request_id: int, comment_id: int
    ) -> Any:
        """Reopen a comment thread.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_comments_resolve(
        self, workspace: str, repo_slug: str, pull_request_id: int, comment_id: int
    ) -> Any:
        """Resolve a comment thread.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/comments/{comment_id}/resolve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_commits(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """List commits on a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_conflicts(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Get file conflicts for a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/conflicts`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_decline(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Decline a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/decline`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_diff(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """List changes in a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diff`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_diffstat(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Get the diff stat for a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/diffstat`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_merge(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        async_: bool | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Merge a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_merge_task_status_by_task_id(
        self, workspace: str, repo_slug: str, pull_request_id: int, task_id: str
    ) -> Any:
        """Get the merge task status for a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/merge/task-status/{task_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_mergeability_checks(
        self, workspace: str, repo_slug: str, pull_request_id: int, q: str | None = None
    ) -> Any:
        """List pull request mergeability checks.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/mergeability/checks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_patch(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Get the patch for a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/patch`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_request_changes(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Remove change request for a pull request.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_request_changes(
        self, workspace: str, repo_slug: str, pull_request_id: int
    ) -> Any:
        """Request changes for a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/request-changes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_statuses(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        q: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List commit statuses for a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_tasks(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        q: str | None = None,
        sort: str | None = None,
        pagelen: int | None = None,
    ) -> Any:
        """List tasks on a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_pullrequests_tasks(
        self, workspace: str, repo_slug: str, pull_request_id: int, body: dict[str, Any]
    ) -> Any:
        """Create a task on a pull request.

        `POST /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_tasks_by_task_id(
        self, workspace: str, repo_slug: str, pull_request_id: int, task_id: int
    ) -> Any:
        """Delete a task on a pull request.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_tasks_by_task_id(
        self, workspace: str, repo_slug: str, pull_request_id: int, task_id: int
    ) -> Any:
        """Get a task on a pull request.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pullrequests_tasks_by_task_id(
        self,
        workspace: str,
        repo_slug: str,
        pull_request_id: int,
        task_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a task on a pull request.

        `PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pull_request_id}/tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_repositories_pullrequests_properties_by_property_name(
        self,
        workspace: str,
        repo_slug: str,
        pullrequest_id: str,
        app_key: str,
        property_name: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a pull request application property. Deprecated.

        `PUT /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_pullrequests_properties_by_property_name(
        self, workspace: str, repo_slug: str, pullrequest_id: str, app_key: str, property_name: str
    ) -> Any:
        """Delete a pull request application property. Deprecated.

        `DELETE /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_pullrequests_properties_by_property_name(
        self, workspace: str, repo_slug: str, pullrequest_id: str, app_key: str, property_name: str
    ) -> Any:
        """Get a pull request application property. Deprecated.

        `GET /repositories/{workspace}/{repo_slug}/pullrequests/{pullrequest_id}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_refs(
        self, workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List branches and tags.

        `GET /repositories/{workspace}/{repo_slug}/refs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_refs_branches(
        self, workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List open branches.

        `GET /repositories/{workspace}/{repo_slug}/refs/branches`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_refs_branches(self, workspace: str, repo_slug: str) -> Any:
        """Create a branch.

        `POST /repositories/{workspace}/{repo_slug}/refs/branches`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_refs_branches_by_name(
        self, workspace: str, repo_slug: str, name: str
    ) -> Any:
        """Delete a branch.

        `DELETE /repositories/{workspace}/{repo_slug}/refs/branches/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_refs_branches_by_name(
        self, workspace: str, repo_slug: str, name: str
    ) -> Any:
        """Get a branch.

        `GET /repositories/{workspace}/{repo_slug}/refs/branches/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_refs_tags(
        self, workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List tags.

        `GET /repositories/{workspace}/{repo_slug}/refs/tags`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_refs_tags(
        self, workspace: str, repo_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a tag.

        `POST /repositories/{workspace}/{repo_slug}/refs/tags`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_repositories_refs_tags_by_name(
        self, workspace: str, repo_slug: str, name: str
    ) -> Any:
        """Delete a tag.

        `DELETE /repositories/{workspace}/{repo_slug}/refs/tags/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_refs_tags_by_name(self, workspace: str, repo_slug: str, name: str) -> Any:
        """Get a tag.

        `GET /repositories/{workspace}/{repo_slug}/refs/tags/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_src(
        self, workspace: str, repo_slug: str, format: str | None = None
    ) -> Any:
        """Get the root directory of the main branch.

        `GET /repositories/{workspace}/{repo_slug}/src`
        """
        raise NotImplementedError

    @capability()
    def post_repositories_src(
        self,
        workspace: str,
        repo_slug: str,
        message: str | None = None,
        author: str | None = None,
        parents: str | None = None,
        files: str | None = None,
        branch: str | None = None,
    ) -> Any:
        """Create a commit by uploading a file.

        `POST /repositories/{workspace}/{repo_slug}/src`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_src_by_path(
        self,
        workspace: str,
        repo_slug: str,
        commit: str,
        path: str,
        format: str | None = None,
        q: str | None = None,
        sort: str | None = None,
        max_depth: int | None = None,
    ) -> Any:
        """Get file or directory contents.

        `GET /repositories/{workspace}/{repo_slug}/src/{commit}/{path}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories_watchers(self, workspace: str, repo_slug: str) -> Any:
        """List repositories watchers.

        `GET /repositories/{workspace}/{repo_slug}/watchers`
        """
        raise NotImplementedError

    @capability()
    def post_snippets(self, body: dict[str, Any]) -> Any:
        """Create a snippet.

        `POST /snippets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_by_workspace(self, workspace: str, role: str | None = None) -> Any:
        """List snippets in a workspace.

        `GET /snippets/{workspace}`
        """
        raise NotImplementedError

    @capability()
    def post_snippets_by_workspace(self, workspace: str, body: dict[str, Any]) -> Any:
        """Create a snippet for a workspace.

        `POST /snippets/{workspace}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_snippets_by_encoded_id(self, workspace: str, encoded_id: str) -> Any:
        """Delete a snippet.

        `DELETE /snippets/{workspace}/{encoded_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_by_encoded_id(self, workspace: str, encoded_id: str) -> Any:
        """Get a snippet.

        `GET /snippets/{workspace}/{encoded_id}`
        """
        raise NotImplementedError

    @capability()
    def put_snippets_by_encoded_id(self, workspace: str, encoded_id: str) -> Any:
        """Update a snippet.

        `PUT /snippets/{workspace}/{encoded_id}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_comments(self, workspace: str, encoded_id: str) -> Any:
        """List comments on a snippet.

        `GET /snippets/{workspace}/{encoded_id}/comments`
        """
        raise NotImplementedError

    @capability()
    def post_snippets_comments(self, workspace: str, encoded_id: str, body: dict[str, Any]) -> Any:
        """Create a comment on a snippet.

        `POST /snippets/{workspace}/{encoded_id}/comments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_snippets_comments_by_comment_id(
        self, workspace: str, encoded_id: str, comment_id: int
    ) -> Any:
        """Delete a comment on a snippet.

        `DELETE /snippets/{workspace}/{encoded_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_comments_by_comment_id(
        self, workspace: str, encoded_id: str, comment_id: int
    ) -> Any:
        """Get a comment on a snippet.

        `GET /snippets/{workspace}/{encoded_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_snippets_comments_by_comment_id(
        self, workspace: str, encoded_id: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a comment on a snippet.

        `PUT /snippets/{workspace}/{encoded_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_commits(self, workspace: str, encoded_id: str) -> Any:
        """List snippet changes.

        `GET /snippets/{workspace}/{encoded_id}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_commits_by_revision(
        self, workspace: str, encoded_id: str, revision: str
    ) -> Any:
        """Get a previous snippet change.

        `GET /snippets/{workspace}/{encoded_id}/commits/{revision}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_by_workspace_by_encoded_id_files_by_path(
        self, workspace: str, encoded_id: str, path: str
    ) -> Any:
        """Get a snippet's raw file at HEAD.

        `GET /snippets/{workspace}/{encoded_id}/files/{path}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_snippets_watch(self, workspace: str, encoded_id: str) -> Any:
        """Stop watching a snippet.

        `DELETE /snippets/{workspace}/{encoded_id}/watch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_watch(self, workspace: str, encoded_id: str) -> Any:
        """Check if the current user is watching a snippet.

        `GET /snippets/{workspace}/{encoded_id}/watch`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_snippets_watch(self, workspace: str, encoded_id: str) -> Any:
        """Watch a snippet.

        `PUT /snippets/{workspace}/{encoded_id}/watch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_watchers(self, workspace: str, encoded_id: str) -> Any:
        """List users watching a snippet. Deprecated.

        `GET /snippets/{workspace}/{encoded_id}/watchers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_snippets_by_node_id(self, workspace: str, encoded_id: str, node_id: str) -> Any:
        """Delete a previous revision of a snippet.

        `DELETE /snippets/{workspace}/{encoded_id}/{node_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_by_node_id(self, workspace: str, encoded_id: str, node_id: str) -> Any:
        """Get a previous revision of a snippet.

        `GET /snippets/{workspace}/{encoded_id}/{node_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_snippets_by_node_id(self, workspace: str, encoded_id: str, node_id: str) -> Any:
        """Update a previous revision of a snippet.

        `PUT /snippets/{workspace}/{encoded_id}/{node_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_by_workspace_by_encoded_id_by_node_id_files_by_path(
        self, workspace: str, encoded_id: str, node_id: str, path: str
    ) -> Any:
        """Get a snippet's raw file.

        `GET /snippets/{workspace}/{encoded_id}/{node_id}/files/{path}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_diff(
        self, workspace: str, encoded_id: str, revision: str, path: str | None = None
    ) -> Any:
        """Get snippet changes between versions.

        `GET /snippets/{workspace}/{encoded_id}/{revision}/diff`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_snippets_patch(self, workspace: str, encoded_id: str, revision: str) -> Any:
        """Get snippet patch between versions.

        `GET /snippets/{workspace}/{encoded_id}/{revision}/patch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_teams_pipelines_config_variables(self, username: str) -> Any:
        """List variables for an account. Deprecated.

        `GET /teams/{username}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability()
    def post_teams_pipelines_config_variables(
        self, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a variable for a user. Deprecated.

        `POST /teams/{username}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_teams_pipelines_config_variables_by_variable_uuid(
        self, username: str, variable_uuid: str
    ) -> Any:
        """Get a variable for a team. Deprecated.

        `GET /teams/{username}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_teams_pipelines_config_variables_by_variable_uuid(
        self, username: str, variable_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update a variable for a team. Deprecated.

        `PUT /teams/{username}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_teams_pipelines_config_variables_by_variable_uuid(
        self, username: str, variable_uuid: str
    ) -> Any:
        """Delete a variable for a team. Deprecated.

        `DELETE /teams/{username}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user(self) -> Any:
        """Get current user.

        `GET /user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_emails(self) -> Any:
        """List email addresses for current user.

        `GET /user/emails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_emails_by_email(self, email: str) -> Any:
        """Get an email address for current user.

        `GET /user/emails/{email}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_workspaces(
        self, sort: str | None = None, administrator: bool | None = None
    ) -> Any:
        """List workspaces for the current user.

        `GET /user/workspaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_workspaces_permission(self, workspace: str) -> Any:
        """Get user permission on a workspace.

        `GET /user/workspaces/{workspace}/permission`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_workspaces_permissions_repositories(
        self, workspace: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List repository permissions in a workspace for a user.

        `GET /user/workspaces/{workspace}/permissions/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_by_selected_user(self, selected_user: str) -> Any:
        """Get a user.

        `GET /users/{selected_user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_gpg_keys(self, selected_user: str) -> Any:
        """List GPG keys.

        `GET /users/{selected_user}/gpg-keys`
        """
        raise NotImplementedError

    @capability()
    def post_users_gpg_keys(self, selected_user: str, body: dict[str, Any] | None = None) -> Any:
        """Add a new GPG key.

        `POST /users/{selected_user}/gpg-keys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_users_gpg_keys_by_fingerprint(self, selected_user: str, fingerprint: str) -> Any:
        """Delete a GPG key.

        `DELETE /users/{selected_user}/gpg-keys/{fingerprint}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_gpg_keys_by_fingerprint(self, selected_user: str, fingerprint: str) -> Any:
        """Get a GPG key.

        `GET /users/{selected_user}/gpg-keys/{fingerprint}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_pipelines_config_variables(self, selected_user: str) -> Any:
        """List variables for a user. Deprecated.

        `GET /users/{selected_user}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability()
    def post_users_pipelines_config_variables(
        self, selected_user: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a variable for a user. Deprecated.

        `POST /users/{selected_user}/pipelines_config/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_pipelines_config_variables_by_variable_uuid(
        self, selected_user: str, variable_uuid: str
    ) -> Any:
        """Get a variable for a user. Deprecated.

        `GET /users/{selected_user}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_users_pipelines_config_variables_by_variable_uuid(
        self, selected_user: str, variable_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update a variable for a user. Deprecated.

        `PUT /users/{selected_user}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_users_pipelines_config_variables_by_variable_uuid(
        self, selected_user: str, variable_uuid: str
    ) -> Any:
        """Delete a variable for a user. Deprecated.

        `DELETE /users/{selected_user}/pipelines_config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_users_properties_by_property_name(
        self, selected_user: str, app_key: str, property_name: str, body: dict[str, Any]
    ) -> Any:
        """Update a user application property. Deprecated.

        `PUT /users/{selected_user}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_users_properties_by_property_name(
        self, selected_user: str, app_key: str, property_name: str
    ) -> Any:
        """Delete a user application property. Deprecated.

        `DELETE /users/{selected_user}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_properties_by_property_name(
        self, selected_user: str, app_key: str, property_name: str
    ) -> Any:
        """Get a user application property. Deprecated.

        `GET /users/{selected_user}/properties/{app_key}/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_ssh_keys(self, selected_user: str) -> Any:
        """List SSH keys.

        `GET /users/{selected_user}/ssh-keys`
        """
        raise NotImplementedError

    @capability()
    def post_users_ssh_keys(
        self, selected_user: str, expires_on: str | None = None, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a new SSH key.

        `POST /users/{selected_user}/ssh-keys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_users_ssh_keys_by_key_id(self, selected_user: str, key_id: str) -> Any:
        """Delete a SSH key.

        `DELETE /users/{selected_user}/ssh-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_ssh_keys_by_key_id(self, selected_user: str, key_id: str) -> Any:
        """Get a SSH key.

        `GET /users/{selected_user}/ssh-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_users_ssh_keys_by_key_id(
        self, selected_user: str, key_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a SSH key.

        `PUT /users/{selected_user}/ssh-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_by_workspace(self, workspace: str) -> Any:
        """Get a workspace.

        `GET /workspaces/{workspace}`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_codesearch(self, workspace: str) -> Any:
        """Search code in a workspace.

        `POST /workspaces/{workspace}/codesearch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_hooks(self, workspace: str) -> Any:
        """List webhooks for a workspace.

        `GET /workspaces/{workspace}/hooks`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_hooks(self, workspace: str) -> Any:
        """Create a webhook for a workspace.

        `POST /workspaces/{workspace}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_hooks_by_uid(self, workspace: str, uid: str) -> Any:
        """Get a webhook for a workspace.

        `GET /workspaces/{workspace}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_hooks_by_uid(self, workspace: str, uid: str) -> Any:
        """Update a webhook for a workspace.

        `PUT /workspaces/{workspace}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_hooks_by_uid(self, workspace: str, uid: str) -> Any:
        """Delete a webhook for a workspace.

        `DELETE /workspaces/{workspace}/hooks/{uid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_members(self, workspace: str) -> Any:
        """List users in a workspace.

        `GET /workspaces/{workspace}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_members_by_member(self, workspace: str, member: str) -> Any:
        """Get user membership for a workspace.

        `GET /workspaces/{workspace}/members/{member}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_permissions(self, workspace: str, q: str | None = None) -> Any:
        """List user permissions in a workspace.

        `GET /workspaces/{workspace}/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_permissions_repositories(
        self, workspace: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List all repository permissions for a workspace.

        `GET /workspaces/{workspace}/permissions/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_permissions_repositories_by_repo_slug(
        self, workspace: str, repo_slug: str, q: str | None = None, sort: str | None = None
    ) -> Any:
        """List a repository permissions for a workspace.

        `GET /workspaces/{workspace}/permissions/repositories/{repo_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_identity_oidc_well_known_openid_configuration(
        self, workspace: str
    ) -> Any:
        """Get OpenID configuration for OIDC in Pipelines.

        `GET /workspaces/{workspace}/pipelines-config/identity/oidc/.well-known/openid-configuration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_identity_oidc_keys_json(self, workspace: str) -> Any:
        """Get keys for OIDC in Pipelines.

        `GET /workspaces/{workspace}/pipelines-config/identity/oidc/keys.json`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_runners(self, workspace: str) -> Any:
        """Get workspace runners.

        `GET /workspaces/{workspace}/pipelines-config/runners`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_pipelines_config_runners(self, workspace: str) -> Any:
        """Create workspace runner.

        `POST /workspaces/{workspace}/pipelines-config/runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, runner_uuid: str
    ) -> Any:
        """Get workspace runner.

        `GET /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, runner_uuid: str
    ) -> Any:
        """Update workspace runner.

        `PUT /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_pipelines_config_runners_by_runner_uuid(
        self, workspace: str, runner_uuid: str
    ) -> Any:
        """Delete workspace runner.

        `DELETE /workspaces/{workspace}/pipelines-config/runners/{runner_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_variables(self, workspace: str) -> Any:
        """List variables for a workspace.

        `GET /workspaces/{workspace}/pipelines-config/variables`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_pipelines_config_variables(
        self, workspace: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a variable for a workspace.

        `POST /workspaces/{workspace}/pipelines-config/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, variable_uuid: str
    ) -> Any:
        """Get variable for a workspace.

        `GET /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, variable_uuid: str, body: dict[str, Any]
    ) -> Any:
        """Update variable for a workspace.

        `PUT /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_pipelines_config_variables_by_variable_uuid(
        self, workspace: str, variable_uuid: str
    ) -> Any:
        """Delete a variable for a workspace.

        `DELETE /workspaces/{workspace}/pipelines-config/variables/{variable_uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects(self, workspace: str) -> Any:
        """List projects in a workspace.

        `GET /workspaces/{workspace}/projects`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_projects(self, workspace: str, body: dict[str, Any]) -> Any:
        """Create a project in a workspace.

        `POST /workspaces/{workspace}/projects`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_projects_by_project_key(self, workspace: str, project_key: str) -> Any:
        """Delete a project for a workspace.

        `DELETE /workspaces/{workspace}/projects/{project_key}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_by_project_key(self, workspace: str, project_key: str) -> Any:
        """Get a project for a workspace.

        `GET /workspaces/{workspace}/projects/{project_key}`
        """
        raise NotImplementedError

    @capability()
    def put_workspaces_projects_by_project_key(
        self, workspace: str, project_key: str, body: dict[str, Any]
    ) -> Any:
        """Update a project for a workspace.

        `PUT /workspaces/{workspace}/projects/{project_key}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_branching_model(self, workspace: str, project_key: str) -> Any:
        """Get the branching model for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/branching-model`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_branching_model_settings(
        self, workspace: str, project_key: str
    ) -> Any:
        """Get the branching model config for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/branching-model/settings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_projects_branching_model_settings(
        self, workspace: str, project_key: str
    ) -> Any:
        """Update the branching model config for a project.

        `PUT /workspaces/{workspace}/projects/{project_key}/branching-model/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_default_reviewers(self, workspace: str, project_key: str) -> Any:
        """List the default reviewers in a project.

        `GET /workspaces/{workspace}/projects/{project_key}/default-reviewers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_projects_default_reviewers_by_selected_user(
        self, workspace: str, project_key: str, selected_user: str
    ) -> Any:
        """Remove the specific user from the project's default reviewers.

        `DELETE /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_default_reviewers_by_selected_user(
        self, workspace: str, project_key: str, selected_user: str
    ) -> Any:
        """Get a default reviewer.

        `GET /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_projects_default_reviewers_by_selected_user(
        self, workspace: str, project_key: str, selected_user: str
    ) -> Any:
        """Add the specific user as a default reviewer for the project.

        `PUT /workspaces/{workspace}/projects/{project_key}/default-reviewers/{selected_user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_deploy_keys(self, workspace: str, project_key: str) -> Any:
        """List project deploy keys.

        `GET /workspaces/{workspace}/projects/{project_key}/deploy-keys`
        """
        raise NotImplementedError

    @capability()
    def post_workspaces_projects_deploy_keys(self, workspace: str, project_key: str) -> Any:
        """Create a project deploy key.

        `POST /workspaces/{workspace}/projects/{project_key}/deploy-keys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_projects_deploy_keys_by_key_id(
        self, workspace: str, project_key: str, key_id: str
    ) -> Any:
        """Delete a deploy key from a project.

        `DELETE /workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_deploy_keys_by_key_id(
        self, workspace: str, project_key: str, key_id: str
    ) -> Any:
        """Get a project deploy key.

        `GET /workspaces/{workspace}/projects/{project_key}/deploy-keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_permissions_config_groups(
        self, workspace: str, project_key: str
    ) -> Any:
        """List explicit group permissions for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/permissions-config/groups`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_projects_permissions_config_groups_by_group_slug(
        self, workspace: str, project_key: str, group_slug: str
    ) -> Any:
        """Delete an explicit group permission for a project.

        `DELETE /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_permissions_config_groups_by_group_slug(
        self, workspace: str, project_key: str, group_slug: str
    ) -> Any:
        """Get an explicit group permission for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_projects_permissions_config_groups_by_group_slug(
        self, workspace: str, project_key: str, group_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update an explicit group permission for a project.

        `PUT /workspaces/{workspace}/projects/{project_key}/permissions-config/groups/{group_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_permissions_config_users(
        self, workspace: str, project_key: str
    ) -> Any:
        """List explicit user permissions for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/permissions-config/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workspaces_projects_permissions_config_users_by_selected_user_id(
        self, workspace: str, project_key: str, selected_user_id: str
    ) -> Any:
        """Delete an explicit user permission for a project.

        `DELETE /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_projects_permissions_config_users_by_selected_user_id(
        self, workspace: str, project_key: str, selected_user_id: str
    ) -> Any:
        """Get an explicit user permission for a project.

        `GET /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_workspaces_projects_permissions_config_users_by_selected_user_id(
        self, workspace: str, project_key: str, selected_user_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an explicit user permission for a project.

        `PUT /workspaces/{workspace}/projects/{project_key}/permissions-config/users/{selected_user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_pullrequests_by_selected_user(
        self, workspace: str, selected_user: str, state: str | None = None
    ) -> Any:
        """List workspace pull requests for a user.

        `GET /workspaces/{workspace}/pullrequests/{selected_user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workspaces_settings_gpg_public_key(self, workspace: str) -> Any:
        """Get the workspace system GPG public key(s).

        `GET /workspaces/{workspace}/settings/gpg/public-key`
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
