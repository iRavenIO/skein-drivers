"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class GitHub(Driver):
    """GitHub v3 REST API, version 1.1.4.

    1307 operations, by tag, and a raw call for each method, and GraphQL:

    - meta: meta_root, meta_get, meta_get_octocat, meta_get_all_versions, meta_get_zen
    - security-advisories: security_advisories_list_global_advisories,
      security_advisories_get_global_advisory,
      security_advisories_list_org_repository_advisories,
      security_advisories_list_repository_advisories,
      security_advisories_create_repository_advisory,
      security_advisories_create_private_vulnerability_report,
      security_advisories_get_repository_advisory,
      security_advisories_update_repository_advisory,
      security_advisories_list_repository_advisory_comments,
      security_advisories_create_repository_advisory_comment,
      security_advisories_get_repository_advisory_comment,
      security_advisories_update_repository_advisory_comment,
      security_advisories_create_repository_advisory_cve_request,
      security_advisories_create_fork
    - agent-automations: agent_automations_list_automations,
      agent_automations_list_repo_automation_tags,
      agent_automations_create_repo_automation_tag,
      agent_automations_get_repo_automation_tag,
      agent_automations_update_repo_automation_tag,
      agent_automations_delete_repo_automation_tag, agent_automations_list_repo_automations,
      agent_automations_create_repo_automation,
      agent_automations_list_available_repo_automation_tools,
      agent_automations_list_available_repo_automation_triggers,
      agent_automations_get_repo_automation_configuration,
      agent_automations_get_repo_automation, agent_automations_edit_repo_automation,
      agent_automations_delete_repo_automation, agent_automations_list_automation_revisions,
      agent_automations_get_automation_revision, agent_automations_attach_automation_tag,
      agent_automations_detach_automation_tag, agent_automations_list_repo_automation_tasks,
      agent_automations_create_repo_automation_task
    - agent-merge: agent_merge_get_agent_merge_enrollment,
      agent_merge_put_agent_merge_enrollment, agent_merge_delete_agent_merge_enrollment
    - agent-tasks: agent_tasks_list_tasks_for_repo, agent_tasks_create_task_in_repo,
      agent_tasks_get_task_by_repo_and_id, agent_tasks_list_tasks,
      agent_tasks_get_task_by_id
    - apps: apps_get_authenticated, apps_create_from_manifest,
      apps_get_webhook_config_for_app, apps_update_webhook_config_for_app,
      apps_list_webhook_deliveries, apps_get_webhook_delivery,
      apps_redeliver_webhook_delivery,
      apps_list_installation_requests_for_authenticated_app, apps_list_installations,
      apps_get_installation, apps_delete_installation,
      apps_create_installation_access_token, apps_suspend_installation,
      apps_unsuspend_installation, apps_delete_authorization, apps_check_token,
      apps_reset_token, apps_delete_token, apps_scope_token, apps_get_by_slug,
      apps_list_repos_accessible_to_installation, apps_revoke_installation_access_token,
      apps_get_subscription_plan_for_account, apps_list_plans, apps_list_accounts_for_plan,
      apps_get_subscription_plan_for_account_stubbed, apps_list_plans_stubbed,
      apps_list_accounts_for_plan_stubbed, apps_get_org_installation,
      apps_get_repo_installation, apps_list_installations_for_authenticated_user,
      apps_list_installation_repos_for_authenticated_user,
      apps_add_repo_to_installation_for_authenticated_user,
      apps_remove_repo_from_installation_for_authenticated_user,
      apps_list_subscriptions_for_authenticated_user,
      apps_list_subscriptions_for_authenticated_user_stubbed, apps_get_user_installation
    - classroom: classroom_get_an_assignment,
      classroom_list_accepted_assignments_for_an_assignment,
      classroom_get_assignment_grades, classroom_list_classrooms, classroom_get_a_classroom,
      classroom_list_assignments_for_a_classroom
    - codes-of-conduct: codes_of_conduct_get_all_codes_of_conduct,
      codes_of_conduct_get_conduct_code
    - credentials: credentials_revoke
    - emojis: emojis_get
    - actions: actions_get_actions_cache_retention_limit_for_enterprise,
      actions_set_actions_cache_retention_limit_for_enterprise,
      actions_get_actions_cache_storage_limit_for_enterprise,
      actions_set_actions_cache_storage_limit_for_enterprise,
      actions_get_actions_cache_retention_limit_for_organization,
      actions_set_actions_cache_retention_limit_for_organization,
      actions_get_actions_cache_storage_limit_for_organization,
      actions_set_actions_cache_storage_limit_for_organization,
      actions_get_actions_cache_usage_for_org,
      actions_get_actions_cache_usage_by_repo_for_org, actions_list_hosted_runners_for_org,
      actions_create_hosted_runner_for_org, actions_list_custom_images_for_org,
      actions_get_custom_image_for_org, actions_delete_custom_image_from_org,
      actions_list_custom_image_versions_for_org, actions_get_custom_image_version_for_org,
      actions_delete_custom_image_version_from_org,
      actions_get_hosted_runners_github_owned_images_for_org,
      actions_get_hosted_runners_partner_images_for_org,
      actions_get_hosted_runners_limits_for_org,
      actions_get_hosted_runners_machine_specs_for_org,
      actions_get_hosted_runners_platforms_for_org, actions_get_hosted_runner_for_org,
      actions_update_hosted_runner_for_org, actions_delete_hosted_runner_for_org,
      actions_get_github_actions_permissions_organization,
      actions_set_github_actions_permissions_organization,
      actions_get_artifact_and_log_retention_settings_organization,
      actions_set_artifact_and_log_retention_settings_organization,
      actions_get_fork_pr_contributor_approval_permissions_organization,
      actions_set_fork_pr_contributor_approval_permissions_organization,
      actions_get_private_repo_fork_pr_workflows_settings_organization,
      actions_set_private_repo_fork_pr_workflows_settings_organization,
      actions_list_selected_repositories_enabled_github_actions_organization,
      actions_set_selected_repositories_enabled_github_actions_organization,
      actions_enable_selected_repository_github_actions_organization,
      actions_disable_selected_repository_github_actions_organization,
      actions_get_allowed_actions_organization, actions_set_allowed_actions_organization,
      actions_get_self_hosted_runners_permissions_organization,
      actions_set_self_hosted_runners_permissions_organization,
      actions_list_selected_repositories_self_hosted_runners_organization,
      actions_set_selected_repositories_self_hosted_runners_organization,
      actions_enable_selected_repository_self_hosted_runners_organization,
      actions_disable_selected_repository_self_hosted_runners_organization,
      actions_get_github_actions_default_workflow_permissions_organization,
      actions_set_github_actions_default_workflow_permissions_organization,
      actions_get_org_actions_policies, actions_create_org_actions_policy,
      actions_get_org_actions_policy, actions_update_org_actions_policy,
      actions_delete_org_actions_policy, actions_list_self_hosted_runner_groups_for_org,
      actions_create_self_hosted_runner_group_for_org,
      actions_get_self_hosted_runner_group_for_org,
      actions_update_self_hosted_runner_group_for_org,
      actions_delete_self_hosted_runner_group_from_org,
      actions_list_github_hosted_runners_in_group_for_org,
      actions_list_repo_access_to_self_hosted_runner_group_in_org,
      actions_set_repo_access_to_self_hosted_runner_group_in_org,
      actions_add_repo_access_to_self_hosted_runner_group_in_org,
      actions_remove_repo_access_to_self_hosted_runner_group_in_org,
      actions_list_self_hosted_runners_in_group_for_org,
      actions_set_self_hosted_runners_in_group_for_org,
      actions_add_self_hosted_runner_to_group_for_org,
      actions_remove_self_hosted_runner_from_group_for_org,
      actions_list_self_hosted_runners_for_org,
      actions_get_runner_version_deprecation_for_org,
      actions_list_runner_applications_for_org, actions_generate_runner_jitconfig_for_org,
      actions_create_registration_token_for_org, actions_create_remove_token_for_org,
      actions_get_self_hosted_runner_for_org, actions_delete_self_hosted_runner_from_org,
      actions_list_labels_for_self_hosted_runner_for_org,
      actions_add_custom_labels_to_self_hosted_runner_for_org,
      actions_set_custom_labels_for_self_hosted_runner_for_org,
      actions_remove_all_custom_labels_from_self_hosted_runner_for_org,
      actions_remove_custom_label_from_self_hosted_runner_for_org, actions_list_org_secrets,
      actions_get_org_public_key, actions_get_org_secret,
      actions_create_or_update_org_secret, actions_delete_org_secret,
      actions_list_selected_repos_for_org_secret, actions_set_selected_repos_for_org_secret,
      actions_add_selected_repo_to_org_secret, actions_remove_selected_repo_from_org_secret,
      actions_list_org_variables, actions_create_org_variable, actions_get_org_variable,
      actions_update_org_variable, actions_delete_org_variable,
      actions_list_selected_repos_for_org_variable,
      actions_set_selected_repos_for_org_variable,
      actions_add_selected_repo_to_org_variable,
      actions_remove_selected_repo_from_org_variable, actions_list_artifacts_for_repo,
      actions_get_artifact, actions_delete_artifact, actions_download_artifact,
      actions_get_actions_cache_retention_limit_for_repository,
      actions_set_actions_cache_retention_limit_for_repository,
      actions_get_actions_cache_storage_limit_for_repository,
      actions_set_actions_cache_storage_limit_for_repository,
      actions_get_actions_cache_usage, actions_get_actions_cache_list,
      actions_delete_actions_cache_by_key, actions_delete_actions_cache_by_id,
      actions_list_concurrency_groups_for_repository,
      actions_get_concurrency_group_for_repository, actions_get_job_for_workflow_run,
      actions_download_job_logs_for_workflow_run, actions_re_run_job_for_workflow_run,
      actions_download_step_logs_for_workflow_run_job,
      actions_get_custom_oidc_sub_claim_for_repo,
      actions_set_custom_oidc_sub_claim_for_repo, actions_list_repo_organization_secrets,
      actions_list_repo_organization_variables,
      actions_get_github_actions_permissions_repository,
      actions_set_github_actions_permissions_repository,
      actions_get_workflow_access_to_repository, actions_set_workflow_access_to_repository,
      actions_get_artifact_and_log_retention_settings_repository,
      actions_set_artifact_and_log_retention_settings_repository,
      actions_get_fork_pr_contributor_approval_permissions_repository,
      actions_set_fork_pr_contributor_approval_permissions_repository,
      actions_get_private_repo_fork_pr_workflows_settings_repository,
      actions_set_private_repo_fork_pr_workflows_settings_repository,
      actions_get_allowed_actions_repository, actions_set_allowed_actions_repository,
      actions_get_github_actions_default_workflow_permissions_repository,
      actions_set_github_actions_default_workflow_permissions_repository,
      actions_get_repo_actions_policies, actions_create_repo_actions_policy,
      actions_get_repo_actions_policy, actions_update_repo_actions_policy,
      actions_delete_repo_actions_policy, actions_list_self_hosted_runners_for_repo,
      actions_get_runner_version_deprecation_for_repo,
      actions_list_runner_applications_for_repo, actions_generate_runner_jitconfig_for_repo,
      actions_create_registration_token_for_repo, actions_create_remove_token_for_repo,
      actions_get_self_hosted_runner_for_repo, actions_delete_self_hosted_runner_from_repo,
      actions_list_labels_for_self_hosted_runner_for_repo,
      actions_add_custom_labels_to_self_hosted_runner_for_repo,
      actions_set_custom_labels_for_self_hosted_runner_for_repo,
      actions_remove_all_custom_labels_from_self_hosted_runner_for_repo,
      actions_remove_custom_label_from_self_hosted_runner_for_repo,
      actions_list_workflow_runs_for_repo, actions_get_workflow_run,
      actions_delete_workflow_run, actions_get_reviews_for_run,
      actions_approve_workflow_run, actions_list_workflow_run_artifacts,
      actions_get_workflow_run_attempt, actions_list_jobs_for_workflow_run_attempt,
      actions_download_workflow_run_attempt_logs, actions_cancel_workflow_run,
      actions_list_concurrency_groups_for_workflow_run, actions_review_custom_gates_for_run,
      actions_force_cancel_workflow_run, actions_list_jobs_for_workflow_run,
      actions_download_workflow_run_logs, actions_delete_workflow_run_logs,
      actions_get_pending_deployments_for_run, actions_review_pending_deployments_for_run,
      actions_re_run_workflow, actions_re_run_workflow_failed_jobs,
      actions_get_workflow_run_usage, actions_list_repo_secrets,
      actions_get_repo_public_key, actions_get_repo_secret,
      actions_create_or_update_repo_secret, actions_delete_repo_secret,
      actions_list_repo_variables, actions_create_repo_variable, actions_get_repo_variable,
      actions_update_repo_variable, actions_delete_repo_variable,
      actions_list_repo_workflows, actions_get_workflow, actions_disable_workflow,
      actions_create_workflow_dispatch, actions_enable_workflow, actions_list_workflow_runs,
      actions_get_workflow_usage, actions_list_environment_secrets,
      actions_get_environment_public_key, actions_get_environment_secret,
      actions_create_or_update_environment_secret, actions_delete_environment_secret,
      actions_list_environment_variables, actions_create_environment_variable,
      actions_get_environment_variable, actions_update_environment_variable,
      actions_delete_environment_variable
    - oidc: oidc_list_oidc_custom_property_inclusions_for_enterprise,
      oidc_create_oidc_custom_property_inclusion_for_enterprise,
      oidc_delete_oidc_custom_property_inclusion_for_enterprise,
      oidc_list_oidc_custom_property_inclusions_for_org,
      oidc_create_oidc_custom_property_inclusion_for_org,
      oidc_delete_oidc_custom_property_inclusion_for_org,
      oidc_get_oidc_custom_sub_template_for_org,
      oidc_update_oidc_custom_sub_template_for_org
    - code-security: code_security_get_configurations_for_enterprise,
      code_security_create_configuration_for_enterprise,
      code_security_get_default_configurations_for_enterprise,
      code_security_get_single_configuration_for_enterprise,
      code_security_update_enterprise_configuration,
      code_security_delete_configuration_for_enterprise,
      code_security_attach_enterprise_configuration,
      code_security_set_configuration_as_default_for_enterprise,
      code_security_get_repositories_for_enterprise_configuration,
      code_security_get_configurations_for_org, code_security_create_configuration,
      code_security_get_default_configurations, code_security_detach_configuration,
      code_security_get_configuration, code_security_update_configuration,
      code_security_delete_configuration, code_security_attach_configuration,
      code_security_set_configuration_as_default,
      code_security_get_repositories_for_configuration,
      code_security_get_configuration_for_repository
    - copilot: copilot_copilot_enterprise_one_day_usage_metrics,
      copilot_copilot_enterprise_usage_metrics,
      copilot_copilot_enterprise_repos_one_day_report,
      copilot_copilot_enterprise_user_teams_one_day_report,
      copilot_copilot_users_one_day_usage_metrics, copilot_copilot_users_usage_metrics,
      copilot_get_enterprise_code_review_policy, copilot_set_enterprise_code_review_policy,
      copilot_set_enterprise_coding_agent_policy,
      copilot_add_organizations_to_enterprise_coding_agent_policy,
      copilot_remove_organizations_from_enterprise_coding_agent_policy,
      copilot_set_enterprise_copilot_in_the_cloud_policy,
      copilot_add_organizations_to_enterprise_copilot_in_the_cloud_policy,
      copilot_remove_organizations_from_enterprise_copilot_in_the_cloud_policy,
      copilot_get_copilot_organization_details, copilot_list_copilot_seats,
      copilot_add_copilot_seats_for_teams, copilot_cancel_copilot_seat_assignment_for_teams,
      copilot_add_copilot_seats_for_users, copilot_cancel_copilot_seat_assignment_for_users,
      copilot_get_organization_code_review_runner,
      copilot_set_organization_code_review_runner,
      copilot_get_organization_code_review_settings,
      copilot_update_organization_code_review_settings,
      copilot_get_copilot_coding_agent_permissions_organization,
      copilot_set_copilot_coding_agent_permissions_organization,
      copilot_list_copilot_coding_agent_selected_repositories_for_organization,
      copilot_set_copilot_coding_agent_selected_repositories_for_organization,
      copilot_enable_copilot_coding_agent_for_repository_in_organization,
      copilot_disable_copilot_coding_agent_for_repository_in_organization,
      copilot_copilot_content_exclusion_for_organization,
      copilot_set_copilot_content_exclusion_for_organization,
      copilot_copilot_organization_one_day_usage_metrics,
      copilot_copilot_organization_usage_metrics,
      copilot_copilot_organization_repos_one_day_report,
      copilot_copilot_organization_user_teams_one_day_report,
      copilot_copilot_organization_users_one_day_usage_metrics,
      copilot_copilot_organization_users_usage_metrics,
      copilot_get_organization_code_review_policy,
      copilot_set_organization_code_review_policy,
      copilot_get_copilot_seat_details_for_user, copilot_get_copilot_team_customizations,
      copilot_set_copilot_team_customizations, copilot_delete_copilot_team_customizations,
      copilot_get_copilot_cloud_agent_configuration,
      copilot_get_repository_code_review_settings,
      copilot_update_repository_code_review_settings
    - dependabot: dependabot_list_alerts_for_enterprise,
      dependabot_repository_access_for_enterprise,
      dependabot_update_repository_access_for_enterprise,
      dependabot_set_repository_access_default_level_for_enterprise,
      dependabot_list_alerts_for_org, dependabot_repository_access_for_org,
      dependabot_update_repository_access_for_org,
      dependabot_set_repository_access_default_level, dependabot_list_org_secrets,
      dependabot_get_org_public_key, dependabot_get_org_secret,
      dependabot_create_or_update_org_secret, dependabot_delete_org_secret,
      dependabot_list_selected_repos_for_org_secret,
      dependabot_set_selected_repos_for_org_secret,
      dependabot_add_selected_repo_to_org_secret,
      dependabot_remove_selected_repo_from_org_secret, dependabot_list_alerts_for_repo,
      dependabot_get_alert, dependabot_update_alert,
      dependabot_get_repository_runner_settings, dependabot_set_repository_runner_settings,
      dependabot_list_repo_secrets, dependabot_get_repo_public_key,
      dependabot_get_repo_secret, dependabot_create_or_update_repo_secret,
      dependabot_delete_repo_secret, dependabot_trigger_version_update,
      dependabot_trigger_multi_ecosystem_group_update, dependabot_get_update_job
    - activity: activity_list_public_events, activity_get_feeds,
      activity_list_public_events_for_repo_network,
      activity_list_notifications_for_authenticated_user,
      activity_mark_notifications_as_read, activity_get_thread,
      activity_mark_thread_as_read, activity_mark_thread_as_done,
      activity_get_thread_subscription_for_authenticated_user,
      activity_set_thread_subscription, activity_delete_thread_subscription,
      activity_list_public_org_events, activity_list_repo_events,
      activity_list_repo_notifications_for_authenticated_user,
      activity_mark_repo_notifications_as_read, activity_list_stargazers_for_repo,
      activity_get_stargazer_count_for_repo, activity_get_stargazer_history_for_repo,
      activity_list_watchers_for_repo, activity_get_repo_subscription,
      activity_set_repo_subscription, activity_delete_repo_subscription,
      activity_list_repos_starred_by_authenticated_user,
      activity_check_repo_is_starred_by_authenticated_user,
      activity_star_repo_for_authenticated_user,
      activity_unstar_repo_for_authenticated_user,
      activity_list_watched_repos_for_authenticated_user,
      activity_list_events_for_authenticated_user,
      activity_list_org_events_for_authenticated_user, activity_list_public_events_for_user,
      activity_list_received_events_for_user, activity_list_received_public_events_for_user,
      activity_list_repos_starred_by_user, activity_list_repos_watched_by_user
    - gists: gists_list, gists_create, gists_list_public, gists_list_starred, gists_get,
      gists_update, gists_delete, gists_list_comments, gists_create_comment,
      gists_get_comment, gists_update_comment, gists_delete_comment, gists_list_commits,
      gists_list_forks, gists_fork, gists_check_is_starred, gists_star, gists_unstar,
      gists_get_revision, gists_list_for_user
    - gitignore: gitignore_get_all_templates, gitignore_get_template
    - issues: issues_list, issues_list_for_org, issues_list_assignees,
      issues_check_user_can_be_assigned, issues_list_for_repo, issues_create,
      issues_list_comments_for_repo, issues_get_comment, issues_update_comment,
      issues_delete_comment, issues_pin_comment, issues_unpin_comment,
      issues_list_events_for_repo, issues_get_event, issues_get, issues_update,
      issues_list_issue_artifacts, issues_create_issue_artifact, issues_get_issue_artifact,
      issues_update_issue_artifact, issues_delete_issue_artifact, issues_add_assignees,
      issues_remove_assignees, issues_check_user_can_be_assigned_to_issue,
      issues_list_comments, issues_create_comment, issues_list_dependencies_blocked_by,
      issues_add_blocked_by_dependency, issues_remove_dependency_blocked_by,
      issues_list_dependencies_blocking, issues_list_events,
      issues_list_issue_field_values_for_issue, issues_add_issue_field_values,
      issues_set_issue_field_values, issues_delete_issue_field_value,
      issues_list_labels_on_issue, issues_add_labels, issues_set_labels,
      issues_remove_all_labels, issues_remove_label, issues_lock, issues_unlock,
      issues_get_parent, issues_list_relates_to, issues_add_relates_to,
      issues_remove_relates_to, issues_remove_sub_issue, issues_list_sub_issues,
      issues_add_sub_issue, issues_reprioritize_sub_issue, issues_list_suggestions,
      issues_approve_suggestion, issues_dismiss_suggestion, issues_list_events_for_timeline,
      issues_list_labels_for_repo, issues_create_label, issues_get_label,
      issues_update_label, issues_delete_label, issues_list_milestones,
      issues_create_milestone, issues_get_milestone, issues_update_milestone,
      issues_delete_milestone, issues_list_labels_for_milestone,
      issues_list_for_authenticated_user
    - licenses: licenses_get_all_commonly_used, licenses_get, licenses_get_for_repo
    - markdown: markdown_render, markdown_render_raw
    - orgs: orgs_list, orgs_get, orgs_update, orgs_delete,
      orgs_create_artifact_deployment_record, orgs_set_cluster_deployment_records,
      orgs_create_cluster_deployment_records_job, orgs_get_cluster_deployment_records_job,
      orgs_create_artifact_storage_record, orgs_list_artifact_deployment_records,
      orgs_list_artifact_storage_records, orgs_list_attestations_bulk,
      orgs_delete_attestations_bulk, orgs_delete_attestations_by_subject_digest,
      orgs_list_attestation_repositories, orgs_delete_attestations_by_id,
      orgs_list_attestations, orgs_list_blocked_users, orgs_check_blocked_user,
      orgs_block_user, orgs_unblock_user, orgs_list_failed_invitations, orgs_list_webhooks,
      orgs_create_webhook, orgs_get_webhook, orgs_update_webhook, orgs_delete_webhook,
      orgs_get_webhook_config_for_org, orgs_update_webhook_config_for_org,
      orgs_list_webhook_deliveries, orgs_get_webhook_delivery,
      orgs_redeliver_webhook_delivery, orgs_ping_webhook,
      api_insights_get_route_stats_by_actor, api_insights_get_subject_stats,
      api_insights_get_summary_stats, api_insights_get_summary_stats_by_user,
      api_insights_get_summary_stats_by_actor, api_insights_get_time_stats,
      api_insights_get_time_stats_by_user, api_insights_get_time_stats_by_actor,
      api_insights_get_user_stats, orgs_list_app_installations,
      orgs_list_pending_invitations, orgs_create_invitation, orgs_cancel_invitation,
      orgs_list_invitation_teams, orgs_list_issue_fields, orgs_create_issue_field,
      orgs_update_issue_field, orgs_delete_issue_field, orgs_list_issue_types,
      orgs_create_issue_type, orgs_update_issue_type, orgs_delete_issue_type,
      orgs_list_members, orgs_check_membership_for_user, orgs_remove_member,
      orgs_get_membership_for_user, orgs_set_membership_for_user,
      orgs_remove_membership_for_user, orgs_list_org_roles, orgs_revoke_all_org_roles_team,
      orgs_assign_team_to_org_role, orgs_revoke_org_role_team,
      orgs_revoke_all_org_roles_user, orgs_assign_user_to_org_role,
      orgs_revoke_org_role_user, orgs_get_org_role, orgs_list_org_role_teams,
      orgs_list_org_role_users, orgs_list_outside_collaborators,
      orgs_convert_member_to_outside_collaborator, orgs_remove_outside_collaborator,
      orgs_list_pat_grant_requests, orgs_review_pat_grant_requests_in_bulk,
      orgs_review_pat_grant_request, orgs_list_pat_grant_request_repositories,
      orgs_list_pat_grants, orgs_update_pat_accesses, orgs_update_pat_access,
      orgs_list_pat_grant_repositories,
      orgs_external_properties_for_repos_get_organization_app_installations,
      orgs_external_properties_for_repos_register_organization_app_installation,
      orgs_external_properties_for_repos_get_organization_definitions,
      orgs_external_properties_for_repos_create_or_update_organization_values,
      orgs_external_properties_for_repos_create_or_update_values_for_organization_property,
      orgs_external_properties_for_repos_delete_organization_values,
      orgs_custom_properties_for_repos_get_organization_definitions,
      orgs_custom_properties_for_repos_create_or_update_organization_definitions,
      orgs_custom_properties_for_repos_get_organization_definition,
      orgs_custom_properties_for_repos_create_or_update_organization_definition,
      orgs_custom_properties_for_repos_delete_organization_definition,
      orgs_custom_properties_for_repos_get_organization_values,
      orgs_custom_properties_for_repos_create_or_update_organization_values,
      orgs_list_public_members, orgs_check_public_membership_for_user,
      orgs_set_public_membership_for_authenticated_user,
      orgs_remove_public_membership_for_authenticated_user, orgs_get_org_ruleset_history,
      orgs_get_org_ruleset_version, orgs_list_security_manager_teams,
      orgs_add_security_manager_team, orgs_remove_security_manager_team,
      orgs_get_immutable_releases_settings, orgs_set_immutable_releases_settings,
      orgs_get_immutable_releases_settings_repositories,
      orgs_set_immutable_releases_settings_repositories,
      orgs_enable_selected_repository_immutable_releases_organization,
      orgs_disable_selected_repository_immutable_releases_organization,
      orgs_enable_or_disable_security_product_on_all_org_repos,
      orgs_list_memberships_for_authenticated_user,
      orgs_get_membership_for_authenticated_user,
      orgs_update_membership_for_authenticated_user, orgs_list_for_authenticated_user,
      orgs_list_for_user
    - billing: billing_get_github_billing_ai_credit_usage_report_org,
      billing_get_all_budgets_org, billing_create_organization_budget,
      billing_get_budget_org, billing_update_budget_org, billing_delete_budget_org,
      billing_get_github_billing_premium_request_usage_report_org,
      billing_get_github_billing_usage_report_org,
      billing_get_github_billing_usage_summary_report_org,
      billing_get_github_billing_ai_credit_usage_report_user,
      billing_get_github_billing_premium_request_usage_report_user,
      billing_get_github_billing_usage_report_user,
      billing_get_github_billing_usage_summary_report_user
    - agents: agents_list_org_secrets, agents_get_org_public_key, agents_get_org_secret,
      agents_create_or_update_org_secret, agents_delete_org_secret,
      agents_list_selected_repos_for_org_secret, agents_set_selected_repos_for_org_secret,
      agents_add_selected_repo_to_org_secret, agents_remove_selected_repo_from_org_secret,
      agents_list_org_variables, agents_create_org_variable, agents_get_org_variable,
      agents_update_org_variable, agents_delete_org_variable,
      agents_list_selected_repos_for_org_variable,
      agents_set_selected_repos_for_org_variable, agents_add_selected_repo_to_org_variable,
      agents_remove_selected_repo_from_org_variable, agents_list_repo_organization_secrets,
      agents_list_repo_organization_variables, agents_list_repo_secrets,
      agents_get_repo_public_key, agents_get_repo_secret,
      agents_create_or_update_repo_secret, agents_delete_repo_secret,
      agents_list_repo_variables, agents_create_repo_variable, agents_get_repo_variable,
      agents_update_repo_variable, agents_delete_repo_variable
    - campaigns: campaigns_list_org_campaigns, campaigns_create_campaign,
      campaigns_get_campaign_summary, campaigns_update_campaign, campaigns_delete_campaign
    - code-scanning: code_scanning_get_ai_scan_enablement_for_org,
      code_scanning_update_ai_scan_enablement_for_org, code_scanning_list_alerts_for_org,
      code_scanning_create_agentic_autofix, code_scanning_get_ai_scan_enablement,
      code_scanning_update_ai_scan_enablement, code_scanning_list_alerts_for_repo,
      code_scanning_get_alert, code_scanning_update_alert, code_scanning_get_autofix,
      code_scanning_create_autofix, code_scanning_commit_autofix,
      code_scanning_list_alert_instances, code_scanning_list_recent_analyses,
      code_scanning_get_analysis, code_scanning_delete_analysis,
      code_scanning_list_codeql_databases, code_scanning_get_codeql_database,
      code_scanning_delete_codeql_database, code_scanning_create_variant_analysis,
      code_scanning_get_variant_analysis, code_scanning_get_variant_analysis_repo_task,
      code_scanning_get_default_setup, code_scanning_update_default_setup,
      code_scanning_upload_sarif, code_scanning_get_sarif
    - codespaces: codespaces_list_in_organization, codespaces_set_codespaces_access,
      codespaces_set_codespaces_access_users, codespaces_delete_codespaces_access_users,
      codespaces_list_org_secrets, codespaces_get_org_public_key, codespaces_get_org_secret,
      codespaces_create_or_update_org_secret, codespaces_delete_org_secret,
      codespaces_list_selected_repos_for_org_secret,
      codespaces_set_selected_repos_for_org_secret,
      codespaces_add_selected_repo_to_org_secret,
      codespaces_remove_selected_repo_from_org_secret,
      codespaces_get_codespaces_for_user_in_org, codespaces_delete_from_organization,
      codespaces_stop_in_organization, codespaces_list_in_repository_for_authenticated_user,
      codespaces_create_with_repo_for_authenticated_user,
      codespaces_list_devcontainers_in_repository_for_authenticated_user,
      codespaces_repo_machines_for_authenticated_user,
      codespaces_pre_flight_with_repo_for_authenticated_user,
      codespaces_check_permissions_for_devcontainer, codespaces_list_repo_secrets,
      codespaces_get_repo_public_key, codespaces_get_repo_secret,
      codespaces_create_or_update_repo_secret, codespaces_delete_repo_secret,
      codespaces_create_with_pr_for_authenticated_user,
      codespaces_list_for_authenticated_user, codespaces_create_for_authenticated_user,
      codespaces_list_secrets_for_authenticated_user,
      codespaces_get_public_key_for_authenticated_user,
      codespaces_get_secret_for_authenticated_user,
      codespaces_create_or_update_secret_for_authenticated_user,
      codespaces_delete_secret_for_authenticated_user,
      codespaces_list_repositories_for_secret_for_authenticated_user,
      codespaces_set_repositories_for_secret_for_authenticated_user,
      codespaces_add_repository_for_secret_for_authenticated_user,
      codespaces_remove_repository_for_secret_for_authenticated_user,
      codespaces_get_for_authenticated_user, codespaces_update_for_authenticated_user,
      codespaces_delete_for_authenticated_user, codespaces_export_for_authenticated_user,
      codespaces_get_export_details_for_authenticated_user,
      codespaces_codespace_machines_for_authenticated_user,
      codespaces_publish_for_authenticated_user, codespaces_start_for_authenticated_user,
      codespaces_stop_for_authenticated_user
    - copilot-spaces: copilot_spaces_list_for_org, copilot_spaces_create_for_org,
      copilot_spaces_get_for_org, copilot_spaces_update_for_org,
      copilot_spaces_delete_for_org, copilot_spaces_list_collaborators_for_org,
      copilot_spaces_add_collaborator_for_org, copilot_spaces_update_collaborator_for_org,
      copilot_spaces_remove_collaborator_for_org, copilot_spaces_list_resources_for_org,
      copilot_spaces_create_resource_for_org, copilot_spaces_get_resource_for_org,
      copilot_spaces_update_resource_for_org, copilot_spaces_delete_resource_for_org,
      copilot_spaces_list_for_user, copilot_spaces_create_for_user,
      copilot_spaces_get_for_user, copilot_spaces_update_for_user,
      copilot_spaces_delete_for_user, copilot_spaces_list_collaborators_for_user,
      copilot_spaces_add_collaborator_for_user, copilot_spaces_update_collaborator_for_user,
      copilot_spaces_remove_collaborator_for_user, copilot_spaces_list_resources_for_user,
      copilot_spaces_create_resource_for_user, copilot_spaces_get_resource_for_user,
      copilot_spaces_update_resource_for_user, copilot_spaces_delete_resource_for_user
    - packages: packages_list_docker_migration_conflicting_packages_for_organization,
      packages_list_packages_for_organization, packages_get_package_for_organization,
      packages_delete_package_for_org, packages_restore_package_for_org,
      packages_get_all_package_versions_for_package_owned_by_org,
      packages_get_package_version_for_organization,
      packages_delete_package_version_for_org, packages_restore_package_version_for_org,
      packages_list_docker_migration_conflicting_packages_for_authenticated_user,
      packages_list_packages_for_authenticated_user,
      packages_get_package_for_authenticated_user,
      packages_delete_package_for_authenticated_user,
      packages_restore_package_for_authenticated_user,
      packages_get_all_package_versions_for_package_owned_by_authenticated_user,
      packages_get_package_version_for_authenticated_user,
      packages_delete_package_version_for_authenticated_user,
      packages_restore_package_version_for_authenticated_user,
      packages_list_docker_migration_conflicting_packages_for_user,
      packages_list_packages_for_user, packages_get_package_for_user,
      packages_delete_package_for_user, packages_restore_package_for_user,
      packages_get_all_package_versions_for_package_owned_by_user,
      packages_get_package_version_for_user, packages_delete_package_version_for_user,
      packages_restore_package_version_for_user
    - interactions: interactions_get_restrictions_for_org,
      interactions_set_restrictions_for_org, interactions_remove_restrictions_for_org,
      interactions_get_pull_request_creation_cap_for_org,
      interactions_update_pull_request_creation_cap_for_org,
      interactions_get_restrictions_for_repo, interactions_set_restrictions_for_repo,
      interactions_remove_restrictions_for_repo,
      interactions_get_pull_request_bypass_list_for_repo,
      interactions_set_pull_request_bypass_list_for_repo,
      interactions_remove_pull_request_bypass_list_for_repo,
      interactions_get_pull_request_creation_cap_for_repo,
      interactions_update_pull_request_creation_cap_for_repo,
      interactions_get_restrictions_for_authenticated_user,
      interactions_set_restrictions_for_authenticated_user,
      interactions_remove_restrictions_for_authenticated_user
    - migrations: migrations_list_for_org, migrations_start_for_org,
      migrations_get_status_for_org, migrations_download_archive_for_org,
      migrations_delete_archive_for_org, migrations_unlock_repo_for_org,
      migrations_list_repos_for_org, migrations_get_import_status, migrations_start_import,
      migrations_update_import, migrations_cancel_import, migrations_get_commit_authors,
      migrations_map_commit_author, migrations_get_large_files,
      migrations_set_lfs_preference, migrations_list_for_authenticated_user,
      migrations_start_for_authenticated_user, migrations_get_status_for_authenticated_user,
      migrations_get_archive_for_authenticated_user,
      migrations_delete_archive_for_authenticated_user,
      migrations_unlock_repo_for_authenticated_user,
      migrations_list_repos_for_authenticated_user
    - private-registries: private_registries_list_org_private_registries,
      private_registries_create_org_private_registry, private_registries_get_org_public_key,
      private_registries_get_org_private_registry,
      private_registries_update_org_private_registry,
      private_registries_delete_org_private_registry
    - projects: projects_list_for_org, projects_get_for_org,
      projects_create_draft_item_for_org, projects_list_fields_for_org,
      projects_add_field_for_org, projects_get_field_for_org, projects_list_items_for_org,
      projects_add_item_for_org, projects_get_org_item, projects_update_item_for_org,
      projects_delete_item_for_org, projects_create_view_for_org,
      projects_list_view_items_for_org, projects_create_draft_item_for_authenticated_user,
      projects_create_view_for_user, projects_list_for_user, projects_get_for_user,
      projects_list_fields_for_user, projects_add_field_for_user,
      projects_get_field_for_user, projects_list_items_for_user, projects_add_item_for_user,
      projects_get_user_item, projects_update_item_for_user, projects_delete_item_for_user,
      projects_list_view_items_for_user
    - repos: repos_list_for_org, repos_create_in_org, repos_get_org_rulesets,
      repos_create_org_ruleset, repos_get_org_rule_suites, repos_get_org_rule_suite,
      repos_get_org_ruleset, repos_update_org_ruleset, repos_delete_org_ruleset, repos_get,
      repos_update, repos_delete, repos_list_activities, repos_create_attestation,
      repos_list_attestations, repos_list_autolinks, repos_create_autolink,
      repos_get_autolink, repos_delete_autolink, repos_check_automated_security_fixes,
      repos_enable_automated_security_fixes, repos_disable_automated_security_fixes,
      repos_list_branches, repos_get_branch, repos_get_branch_protection,
      repos_update_branch_protection, repos_delete_branch_protection,
      repos_get_admin_branch_protection, repos_set_admin_branch_protection,
      repos_delete_admin_branch_protection, repos_get_pull_request_review_protection,
      repos_update_pull_request_review_protection,
      repos_delete_pull_request_review_protection, repos_get_commit_signature_protection,
      repos_create_commit_signature_protection, repos_delete_commit_signature_protection,
      repos_get_status_checks_protection, repos_update_status_check_protection,
      repos_remove_status_check_protection, repos_get_all_status_check_contexts,
      repos_add_status_check_contexts, repos_set_status_check_contexts,
      repos_remove_status_check_contexts, repos_get_access_restrictions,
      repos_delete_access_restrictions, repos_get_apps_with_access_to_protected_branch,
      repos_add_app_access_restrictions, repos_set_app_access_restrictions,
      repos_remove_app_access_restrictions, repos_get_teams_with_access_to_protected_branch,
      repos_add_team_access_restrictions, repos_set_team_access_restrictions,
      repos_remove_team_access_restrictions,
      repos_get_users_with_access_to_protected_branch, repos_add_user_access_restrictions,
      repos_set_user_access_restrictions, repos_remove_user_access_restrictions,
      repos_rename_branch, repos_codeowners_errors, repos_list_collaborators,
      repos_check_collaborator, repos_add_collaborator, repos_remove_collaborator,
      repos_get_collaborator_permission_level, repos_list_commit_comments_for_repo,
      repos_get_commit_comment, repos_update_commit_comment, repos_delete_commit_comment,
      repos_list_commits, repos_list_branches_for_head_commit,
      repos_list_comments_for_commit, repos_create_commit_comment,
      repos_list_pull_requests_associated_with_commit, repos_get_commit,
      repos_get_combined_status_for_ref, repos_list_commit_statuses_for_ref,
      repos_get_community_profile_metrics, repos_compare_commits, repos_get_content,
      repos_create_or_update_file_contents, repos_delete_file, repos_list_contributors,
      repos_list_deployments, repos_create_deployment, repos_get_deployment,
      repos_delete_deployment, repos_list_deployment_statuses,
      repos_create_deployment_status, repos_get_deployment_status,
      repos_create_dispatch_event, repos_get_all_environments, repos_get_environment,
      repos_create_or_update_environment, repos_delete_an_environment,
      repos_list_deployment_branch_policies, repos_create_deployment_branch_policy,
      repos_get_deployment_branch_policy, repos_update_deployment_branch_policy,
      repos_delete_deployment_branch_policy, repos_get_all_deployment_protection_rules,
      repos_create_deployment_protection_rule,
      repos_list_custom_deployment_rule_integrations,
      repos_get_custom_deployment_protection_rule, repos_disable_deployment_protection_rule,
      repos_list_forks, repos_create_fork, repos_get_hash_algorithm, repos_list_webhooks,
      repos_create_webhook, repos_get_webhook, repos_update_webhook, repos_delete_webhook,
      repos_get_webhook_config_for_repo, repos_update_webhook_config_for_repo,
      repos_list_webhook_deliveries, repos_get_webhook_delivery,
      repos_redeliver_webhook_delivery, repos_ping_webhook, repos_test_push_webhook,
      repos_check_immutable_releases, repos_enable_immutable_releases,
      repos_disable_immutable_releases, repos_list_invitations, repos_update_invitation,
      repos_delete_invitation, repos_list_issue_types, repos_list_deploy_keys,
      repos_create_deploy_key, repos_get_deploy_key, repos_delete_deploy_key,
      repos_list_languages, repos_merge_upstream, repos_merge, repos_get_pages,
      repos_create_pages_site, repos_update_information_about_pages_site,
      repos_delete_pages_site, repos_list_pages_builds, repos_request_pages_build,
      repos_get_latest_pages_build, repos_get_pages_build, repos_create_pages_deployment,
      repos_get_pages_deployment, repos_cancel_pages_deployment,
      repos_get_pages_health_check, repos_list_planning_statuses,
      repos_check_private_vulnerability_reporting,
      repos_enable_private_vulnerability_reporting,
      repos_disable_private_vulnerability_reporting,
      repos_custom_properties_for_repos_get_repository_values,
      repos_custom_properties_for_repos_create_or_update_repository_values,
      repos_get_readme, repos_get_readme_in_directory, repos_list_releases,
      repos_create_release, repos_get_release_asset, repos_update_release_asset,
      repos_delete_release_asset, repos_generate_release_notes, repos_get_latest_release,
      repos_get_release_by_tag, repos_get_release, repos_update_release,
      repos_delete_release, repos_list_release_assets, repos_upload_release_asset,
      repos_get_branch_rules, repos_get_repo_rulesets, repos_create_repo_ruleset,
      repos_get_repo_rule_suites, repos_get_repo_rule_suite, repos_get_repo_ruleset,
      repos_update_repo_ruleset, repos_delete_repo_ruleset, repos_get_repo_ruleset_history,
      repos_get_repo_ruleset_version, repos_get_code_frequency_stats,
      repos_get_commit_activity_stats, repos_get_contributors_stats,
      repos_get_participation_stats, repos_get_punch_card_stats, repos_create_commit_status,
      repos_list_tags, repos_download_tarball_archive, repos_list_teams,
      repos_get_all_topics, repos_replace_all_topics, repos_get_clones, repos_get_top_paths,
      repos_get_top_referrers, repos_get_views, repos_transfer,
      repos_check_vulnerability_alerts, repos_enable_vulnerability_alerts,
      repos_disable_vulnerability_alerts, repos_download_zipball_archive,
      repos_create_using_template, repos_list_public, repos_list_for_authenticated_user,
      repos_create_for_authenticated_user, repos_list_invitations_for_authenticated_user,
      repos_accept_invitation_for_authenticated_user,
      repos_decline_invitation_for_authenticated_user, repos_list_for_user
    - secret-scanning: secret_scanning_list_alerts_for_org,
      secret_scanning_list_org_custom_patterns,
      secret_scanning_bulk_create_org_custom_patterns,
      secret_scanning_bulk_delete_org_custom_patterns,
      secret_scanning_bulk_dry_run_org_custom_patterns,
      secret_scanning_get_bulk_dry_run_org_custom_patterns,
      secret_scanning_cancel_bulk_dry_run_org_custom_patterns,
      secret_scanning_update_org_custom_pattern, secret_scanning_list_org_pattern_configs,
      secret_scanning_update_org_pattern_configs, secret_scanning_list_alerts_for_repo,
      secret_scanning_get_alert, secret_scanning_update_alert,
      secret_scanning_list_locations_for_alert, secret_scanning_list_repo_custom_patterns,
      secret_scanning_bulk_create_repo_custom_patterns,
      secret_scanning_bulk_delete_repo_custom_patterns,
      secret_scanning_bulk_dry_run_repo_custom_patterns,
      secret_scanning_get_bulk_dry_run_repo_custom_patterns,
      secret_scanning_cancel_bulk_dry_run_repo_custom_patterns,
      secret_scanning_update_repo_custom_pattern,
      secret_scanning_create_push_protection_bypass, secret_scanning_get_scan_history
    - hosted-compute: hosted_compute_list_network_configurations_for_org,
      hosted_compute_create_network_configuration_for_org,
      hosted_compute_get_network_configuration_for_org,
      hosted_compute_update_network_configuration_for_org,
      hosted_compute_delete_network_configuration_from_org,
      hosted_compute_get_network_settings_for_org
    - teams: teams_list, teams_create, teams_get_by_name, teams_update_in_org,
      teams_delete_in_org, teams_list_pending_invitations_in_org, teams_list_members_in_org,
      teams_get_membership_for_user_in_org, teams_add_or_update_membership_for_user_in_org,
      teams_remove_membership_for_user_in_org, teams_list_repos_in_org,
      teams_check_permissions_for_repo_in_org, teams_add_or_update_repo_permissions_in_org,
      teams_remove_repo_in_org, teams_list_child_in_org, teams_get_legacy,
      teams_update_legacy, teams_delete_legacy, teams_list_pending_invitations_legacy,
      teams_list_members_legacy, teams_get_member_legacy, teams_add_member_legacy,
      teams_remove_member_legacy, teams_get_membership_for_user_legacy,
      teams_add_or_update_membership_for_user_legacy,
      teams_remove_membership_for_user_legacy, teams_list_repos_legacy,
      teams_check_permissions_for_repo_legacy, teams_add_or_update_repo_permissions_legacy,
      teams_remove_repo_legacy, teams_list_child_legacy, teams_list_for_authenticated_user
    - rate-limit: rate_limit_get
    - checks: checks_create, checks_get, checks_update, checks_list_annotations,
      checks_rerequest_run, checks_create_suite, checks_set_suites_preferences,
      checks_get_suite, checks_list_for_suite, checks_rerequest_suite, checks_list_for_ref,
      checks_list_suites_for_ref
    - code-quality: code_quality_list_findings_for_repo, code_quality_get_finding,
      code_quality_get_setup, code_quality_update_setup
    - reactions: reactions_list_for_commit_comment, reactions_create_for_commit_comment,
      reactions_delete_for_commit_comment, reactions_list_for_issue_comment,
      reactions_create_for_issue_comment, reactions_delete_for_issue_comment,
      reactions_list_for_issue, reactions_create_for_issue, reactions_delete_for_issue,
      reactions_list_for_pull_request_review_comment,
      reactions_create_for_pull_request_review_comment,
      reactions_delete_for_pull_request_comment, reactions_list_for_release,
      reactions_create_for_release, reactions_delete_for_release
    - dependency-graph: dependency_graph_diff_range, dependency_graph_export_sbom,
      dependency_graph_fetch_sbom_report, dependency_graph_generate_sbom_report,
      dependency_graph_create_repository_snapshot
    - git: git_create_blob, git_get_blob, git_create_commit, git_get_commit,
      git_list_matching_refs, git_get_ref, git_create_ref, git_update_ref, git_delete_ref,
      git_create_tag, git_get_tag, git_create_tree, git_get_tree
    - pulls: pulls_list, pulls_create, pulls_list_review_comments_for_repo,
      pulls_get_review_comment, pulls_update_review_comment, pulls_delete_review_comment,
      pulls_get, pulls_update, pulls_list_pull_request_artifacts,
      pulls_get_pull_request_artifact, pulls_create_or_update_pull_request_artifact,
      pulls_update_pull_request_artifact, pulls_delete_pull_request_artifact,
      pulls_list_review_comments, pulls_create_review_comment,
      pulls_create_reply_for_review_comment, pulls_list_commits,
      pulls_request_copilot_code_review, pulls_list_files, pulls_check_if_merged,
      pulls_merge, pulls_merge_async, pulls_get_merge_async_result,
      pulls_list_requested_reviewers, pulls_request_reviewers,
      pulls_remove_requested_reviewers, pulls_rerequest_reviewers, pulls_list_reviews,
      pulls_create_review, pulls_get_review, pulls_update_review,
      pulls_delete_pending_review, pulls_list_comments_for_review, pulls_dismiss_review,
      pulls_submit_review, pulls_update_branch, pull_request_stacks_list,
      pull_request_stacks_create, pull_request_stacks_get, pull_request_stacks_add,
      pull_request_stacks_unstack
    - search: search_code, search_commits, search_issues_and_pull_requests, search_labels,
      search_repos, search_topics, search_users
    - users: users_get_authenticated, users_update_authenticated,
      users_list_blocked_by_authenticated_user, users_check_blocked, users_block,
      users_unblock, users_set_primary_email_visibility_for_authenticated_user,
      users_list_emails_for_authenticated_user, users_add_email_for_authenticated_user,
      users_delete_email_for_authenticated_user,
      users_list_followers_for_authenticated_user,
      users_list_followed_by_authenticated_user,
      users_check_person_is_followed_by_authenticated, users_follow, users_unfollow,
      users_list_gpg_keys_for_authenticated_user,
      users_create_gpg_key_for_authenticated_user, users_get_gpg_key_for_authenticated_user,
      users_delete_gpg_key_for_authenticated_user,
      users_list_issue_fields_for_authenticated_user,
      users_create_issue_field_for_authenticated_user,
      users_update_issue_field_for_authenticated_user,
      users_delete_issue_field_for_authenticated_user,
      users_list_issue_types_for_authenticated_user,
      users_create_issue_type_for_authenticated_user,
      users_update_issue_type_for_authenticated_user,
      users_delete_issue_type_for_authenticated_user,
      users_list_public_ssh_keys_for_authenticated_user,
      users_create_public_ssh_key_for_authenticated_user,
      users_get_public_ssh_key_for_authenticated_user,
      users_delete_public_ssh_key_for_authenticated_user,
      users_list_public_emails_for_authenticated_user,
      users_list_social_accounts_for_authenticated_user,
      users_add_social_account_for_authenticated_user,
      users_delete_social_account_for_authenticated_user,
      users_list_ssh_signing_keys_for_authenticated_user,
      users_create_ssh_signing_key_for_authenticated_user,
      users_get_ssh_signing_key_for_authenticated_user,
      users_delete_ssh_signing_key_for_authenticated_user, users_get_by_id, users_list,
      users_get_by_username, users_list_attestations_bulk, users_delete_attestations_bulk,
      users_delete_attestations_by_subject_digest, users_delete_attestations_by_id,
      users_list_attestations, users_list_followers_for_user, users_list_following_for_user,
      users_check_following_for_user, users_list_gpg_keys_for_user,
      users_get_context_for_user, users_list_public_keys_for_user,
      users_list_social_accounts_for_user, users_list_ssh_signing_keys_for_user
    """

    server: ClassVar[str] = "https://api.github.com"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "meta_root": {"method": "GET", "path": "/"},
        "security_advisories_list_global_advisories": {
            "method": "GET",
            "path": "/advisories",
            "params": {
                "ghsa_id": "query ghsa_id",
                "type": "query type",
                "cve_id": "query cve_id",
                "ecosystem": "query ecosystem",
                "severity": "query severity",
                "cwes": "query cwes",
                "is_withdrawn": "query is_withdrawn",
                "affects": "query affects",
                "published": "query published",
                "updated": "query updated",
                "modified": "query modified",
                "epss_percentage": "query epss_percentage",
                "epss_percentile": "query epss_percentile",
                "before": "query before",
                "after": "query after",
                "direction": "query direction",
                "per_page": "query per_page",
                "sort": "query sort",
            },
        },
        "security_advisories_get_global_advisory": {
            "method": "GET",
            "path": "/advisories/{ghsa_id}",
            "params": {"ghsa_id": "path ghsa_id"},
        },
        "agent_automations_list_automations": {
            "method": "GET",
            "path": "/agents/automations",
            "params": {"page": "query page", "per_page": "query per_page", "type": "query type"},
        },
        "agent_automations_list_repo_automation_tags": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automation-tags",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "agent_automations_create_repo_automation_tag": {
            "method": "POST",
            "path": "/agents/repos/{owner}/{repo}/automation-tags",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "agent_automations_get_repo_automation_tag": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automation-tags/{tag_id}",
            "params": {"owner": "path owner", "repo": "path repo", "tag_id": "path tag_id"},
        },
        "agent_automations_update_repo_automation_tag": {
            "method": "PATCH",
            "path": "/agents/repos/{owner}/{repo}/automation-tags/{tag_id}",
            "params": {"owner": "path owner", "repo": "path repo", "tag_id": "path tag_id"},
            "body": "application/json",
        },
        "agent_automations_delete_repo_automation_tag": {
            "method": "DELETE",
            "path": "/agents/repos/{owner}/{repo}/automation-tags/{tag_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "tag_id": "path tag_id",
                "expected_tag_version": "query expected_tag_version",
            },
        },
        "agent_automations_list_repo_automations": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "per_page": "query per_page",
                "type": "query type",
                "tag_id": "query tag_id",
                "is_tag_membership_included": "query is_tag_membership_included",
            },
        },
        "agent_automations_create_repo_automation": {
            "method": "POST",
            "path": "/agents/repos/{owner}/{repo}/automations",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "agent_automations_list_available_repo_automation_tools": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/available-tools",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "agent_automations_list_available_repo_automation_triggers": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/available-triggers",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "agent_automations_get_repo_automation_configuration": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/configuration",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "agent_automations_get_repo_automation": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "is_tag_membership_included": "query is_tag_membership_included",
            },
        },
        "agent_automations_edit_repo_automation": {
            "method": "PATCH",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
            },
            "body": "application/json",
        },
        "agent_automations_delete_repo_automation": {
            "method": "DELETE",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
            },
        },
        "agent_automations_list_automation_revisions": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/revisions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "agent_automations_get_automation_revision": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/revisions/{revision_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "revision_id": "path revision_id",
            },
        },
        "agent_automations_attach_automation_tag": {
            "method": "PUT",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "tag_id": "path tag_id",
            },
            "body": "application/json",
        },
        "agent_automations_detach_automation_tag": {
            "method": "DELETE",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "tag_id": "path tag_id",
                "expected_tag_membership_version": "query expected_tag_membership_version",
            },
        },
        "agent_automations_list_repo_automation_tasks": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/tasks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
                "per_page": "query per_page",
                "page": "query page",
                "sort": "query sort",
                "direction": "query direction",
                "state": "query state",
                "is_archived": "query is_archived",
            },
        },
        "agent_automations_create_repo_automation_task": {
            "method": "POST",
            "path": "/agents/repos/{owner}/{repo}/automations/{automation_id}/tasks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "automation_id": "path automation_id",
            },
            "body": "application/json",
        },
        "agent_merge_get_agent_merge_enrollment": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
        },
        "agent_merge_put_agent_merge_enrollment": {
            "method": "PUT",
            "path": "/agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "agent_merge_delete_agent_merge_enrollment": {
            "method": "DELETE",
            "path": "/agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
        },
        "agent_tasks_list_tasks_for_repo": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/tasks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
                "sort": "query sort",
                "direction": "query direction",
                "state": "query state",
                "is_archived": "query is_archived",
                "since": "query since",
                "creator_id": "query creator_id",
            },
        },
        "agent_tasks_create_task_in_repo": {
            "method": "POST",
            "path": "/agents/repos/{owner}/{repo}/tasks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "agent_tasks_get_task_by_repo_and_id": {
            "method": "GET",
            "path": "/agents/repos/{owner}/{repo}/tasks/{task_id}",
            "params": {"owner": "path owner", "repo": "path repo", "task_id": "path task_id"},
        },
        "agent_tasks_list_tasks": {
            "method": "GET",
            "path": "/agents/tasks",
            "params": {
                "per_page": "query per_page",
                "page": "query page",
                "sort": "query sort",
                "direction": "query direction",
                "state": "query state",
                "is_archived": "query is_archived",
                "since": "query since",
            },
        },
        "agent_tasks_get_task_by_id": {
            "method": "GET",
            "path": "/agents/tasks/{task_id}",
            "params": {"task_id": "path task_id"},
        },
        "apps_get_authenticated": {
            "method": "GET",
            "path": "/app",
            "params": {"client_id": "query client_id"},
        },
        "apps_create_from_manifest": {
            "method": "POST",
            "path": "/app-manifests/{code}/conversions",
            "params": {"code": "path code"},
        },
        "apps_get_webhook_config_for_app": {"method": "GET", "path": "/app/hook/config"},
        "apps_update_webhook_config_for_app": {
            "method": "PATCH",
            "path": "/app/hook/config",
            "body": "application/json",
        },
        "apps_list_webhook_deliveries": {
            "method": "GET",
            "path": "/app/hook/deliveries",
            "params": {
                "per_page": "query per_page",
                "cursor": "query cursor",
                "status": "query status",
            },
        },
        "apps_get_webhook_delivery": {
            "method": "GET",
            "path": "/app/hook/deliveries/{delivery_id}",
            "params": {"delivery_id": "path delivery_id"},
        },
        "apps_redeliver_webhook_delivery": {
            "method": "POST",
            "path": "/app/hook/deliveries/{delivery_id}/attempts",
            "params": {"delivery_id": "path delivery_id"},
        },
        "apps_list_installation_requests_for_authenticated_app": {
            "method": "GET",
            "path": "/app/installation-requests",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_list_installations": {
            "method": "GET",
            "path": "/app/installations",
            "params": {
                "per_page": "query per_page",
                "page": "query page",
                "since": "query since",
                "outdated": "query outdated",
            },
        },
        "apps_get_installation": {
            "method": "GET",
            "path": "/app/installations/{installation_id}",
            "params": {"installation_id": "path installation_id"},
        },
        "apps_delete_installation": {
            "method": "DELETE",
            "path": "/app/installations/{installation_id}",
            "params": {"installation_id": "path installation_id"},
        },
        "apps_create_installation_access_token": {
            "method": "POST",
            "path": "/app/installations/{installation_id}/access_tokens",
            "params": {"installation_id": "path installation_id", "client_id": "query client_id"},
            "body": "application/json",
        },
        "apps_suspend_installation": {
            "method": "PUT",
            "path": "/app/installations/{installation_id}/suspended",
            "params": {"installation_id": "path installation_id"},
        },
        "apps_unsuspend_installation": {
            "method": "DELETE",
            "path": "/app/installations/{installation_id}/suspended",
            "params": {"installation_id": "path installation_id"},
        },
        "apps_delete_authorization": {
            "method": "DELETE",
            "path": "/applications/{client_id}/grant",
            "params": {"client_id": "path client_id"},
            "body": "application/json",
        },
        "apps_check_token": {
            "method": "POST",
            "path": "/applications/{client_id}/token",
            "params": {"client_id": "path client_id"},
            "body": "application/json",
        },
        "apps_reset_token": {
            "method": "PATCH",
            "path": "/applications/{client_id}/token",
            "params": {"client_id": "path client_id"},
            "body": "application/json",
        },
        "apps_delete_token": {
            "method": "DELETE",
            "path": "/applications/{client_id}/token",
            "params": {"client_id": "path client_id"},
            "body": "application/json",
        },
        "apps_scope_token": {
            "method": "POST",
            "path": "/applications/{client_id}/token/scoped",
            "params": {"client_id": "path client_id"},
            "body": "application/json",
        },
        "apps_get_by_slug": {
            "method": "GET",
            "path": "/apps/{app_slug}",
            "params": {"app_slug": "path app_slug"},
        },
        "classroom_get_an_assignment": {
            "method": "GET",
            "path": "/assignments/{assignment_id}",
            "params": {"assignment_id": "path assignment_id"},
        },
        "classroom_list_accepted_assignments_for_an_assignment": {
            "method": "GET",
            "path": "/assignments/{assignment_id}/accepted_assignments",
            "params": {"assignment_id": "path assignment_id"},
        },
        "classroom_get_assignment_grades": {
            "method": "GET",
            "path": "/assignments/{assignment_id}/grades",
            "params": {"assignment_id": "path assignment_id"},
        },
        "classroom_list_classrooms": {"method": "GET", "path": "/classrooms"},
        "classroom_get_a_classroom": {
            "method": "GET",
            "path": "/classrooms/{classroom_id}",
            "params": {"classroom_id": "path classroom_id"},
        },
        "classroom_list_assignments_for_a_classroom": {
            "method": "GET",
            "path": "/classrooms/{classroom_id}/assignments",
            "params": {"classroom_id": "path classroom_id"},
        },
        "codes_of_conduct_get_all_codes_of_conduct": {"method": "GET", "path": "/codes_of_conduct"},
        "codes_of_conduct_get_conduct_code": {
            "method": "GET",
            "path": "/codes_of_conduct/{key}",
            "params": {"key": "path key"},
        },
        "credentials_revoke": {
            "method": "POST",
            "path": "/credentials/revoke",
            "body": "application/json",
        },
        "emojis_get": {"method": "GET", "path": "/emojis"},
        "actions_get_actions_cache_retention_limit_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/actions/cache/retention-limit",
            "params": {"enterprise": "path enterprise"},
        },
        "actions_set_actions_cache_retention_limit_for_enterprise": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/actions/cache/retention-limit",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "actions_get_actions_cache_storage_limit_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/actions/cache/storage-limit",
            "params": {"enterprise": "path enterprise"},
        },
        "actions_set_actions_cache_storage_limit_for_enterprise": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/actions/cache/storage-limit",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "oidc_list_oidc_custom_property_inclusions_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/actions/oidc/customization/properties/repo",
            "params": {"enterprise": "path enterprise"},
        },
        "oidc_create_oidc_custom_property_inclusion_for_enterprise": {
            "method": "POST",
            "path": "/enterprises/{enterprise}/actions/oidc/customization/properties/repo",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "oidc_delete_oidc_custom_property_inclusion_for_enterprise": {
            "method": "DELETE",
            "path": "/enterprises/{enterprise}/actions/oidc/customization/properties/repo/{custom_property_name}",
            "params": {
                "enterprise": "path enterprise",
                "custom_property_name": "path custom_property_name",
            },
        },
        "code_security_get_configurations_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/code-security/configurations",
            "params": {
                "enterprise": "path enterprise",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "code_security_create_configuration_for_enterprise": {
            "method": "POST",
            "path": "/enterprises/{enterprise}/code-security/configurations",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "code_security_get_default_configurations_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/code-security/configurations/defaults",
            "params": {"enterprise": "path enterprise"},
        },
        "code_security_get_single_configuration_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
            },
        },
        "code_security_update_enterprise_configuration": {
            "method": "PATCH",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
            },
            "body": "application/json",
        },
        "code_security_delete_configuration_for_enterprise": {
            "method": "DELETE",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
            },
        },
        "code_security_attach_enterprise_configuration": {
            "method": "POST",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}/attach",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
            },
            "body": "application/json",
        },
        "code_security_set_configuration_as_default_for_enterprise": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}/defaults",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
            },
            "body": "application/json",
        },
        "code_security_get_repositories_for_enterprise_configuration": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/code-security/configurations/{configuration_id}/repositories",
            "params": {
                "enterprise": "path enterprise",
                "configuration_id": "path configuration_id",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "status": "query status",
            },
        },
        "copilot_copilot_enterprise_one_day_usage_metrics": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/enterprise-1-day",
            "params": {"enterprise": "path enterprise", "day": "query day"},
        },
        "copilot_copilot_enterprise_usage_metrics": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/enterprise-28-day/latest",
            "params": {"enterprise": "path enterprise"},
        },
        "copilot_copilot_enterprise_repos_one_day_report": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/repos-1-day",
            "params": {"enterprise": "path enterprise", "day": "query day"},
        },
        "copilot_copilot_enterprise_user_teams_one_day_report": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/user-teams-1-day",
            "params": {"enterprise": "path enterprise", "day": "query day"},
        },
        "copilot_copilot_users_one_day_usage_metrics": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/users-1-day",
            "params": {"enterprise": "path enterprise", "day": "query day"},
        },
        "copilot_copilot_users_usage_metrics": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/metrics/reports/users-28-day/latest",
            "params": {"enterprise": "path enterprise"},
        },
        "copilot_get_enterprise_code_review_policy": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/copilot/policies/code-review",
            "params": {"enterprise": "path enterprise"},
        },
        "copilot_set_enterprise_code_review_policy": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/copilot/policies/code-review",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_set_enterprise_coding_agent_policy": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/copilot/policies/coding_agent",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_add_organizations_to_enterprise_coding_agent_policy": {
            "method": "POST",
            "path": "/enterprises/{enterprise}/copilot/policies/coding_agent/organizations",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_remove_organizations_from_enterprise_coding_agent_policy": {
            "method": "DELETE",
            "path": "/enterprises/{enterprise}/copilot/policies/coding_agent/organizations",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_set_enterprise_copilot_in_the_cloud_policy": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_add_organizations_to_enterprise_copilot_in_the_cloud_policy": {
            "method": "POST",
            "path": "/enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "copilot_remove_organizations_from_enterprise_copilot_in_the_cloud_policy": {
            "method": "DELETE",
            "path": "/enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "dependabot_list_alerts_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/dependabot/alerts",
            "params": {
                "enterprise": "path enterprise",
                "classification": "query classification",
                "state": "query state",
                "severity": "query severity",
                "ecosystem": "query ecosystem",
                "package": "query package",
                "epss_percentage": "query epss_percentage",
                "has": "query has",
                "assignee": "query assignee",
                "scope": "query scope",
                "relationship": "query relationship",
                "sort": "query sort",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "dependabot_repository_access_for_enterprise": {
            "method": "GET",
            "path": "/enterprises/{enterprise}/dependabot/repository-access",
            "params": {
                "enterprise": "path enterprise",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "dependabot_update_repository_access_for_enterprise": {
            "method": "PATCH",
            "path": "/enterprises/{enterprise}/dependabot/repository-access",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "dependabot_set_repository_access_default_level_for_enterprise": {
            "method": "PUT",
            "path": "/enterprises/{enterprise}/dependabot/repository-access/default-level",
            "params": {"enterprise": "path enterprise"},
            "body": "application/json",
        },
        "activity_list_public_events": {
            "method": "GET",
            "path": "/events",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "activity_get_feeds": {"method": "GET", "path": "/feeds"},
        "gists_list": {
            "method": "GET",
            "path": "/gists",
            "params": {"since": "query since", "per_page": "query per_page", "page": "query page"},
        },
        "gists_create": {"method": "POST", "path": "/gists", "body": "application/json"},
        "gists_list_public": {
            "method": "GET",
            "path": "/gists/public",
            "params": {"since": "query since", "per_page": "query per_page", "page": "query page"},
        },
        "gists_list_starred": {
            "method": "GET",
            "path": "/gists/starred",
            "params": {"since": "query since", "per_page": "query per_page", "page": "query page"},
        },
        "gists_get": {
            "method": "GET",
            "path": "/gists/{gist_id}",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_update": {
            "method": "PATCH",
            "path": "/gists/{gist_id}",
            "params": {"gist_id": "path gist_id"},
            "body": "application/json",
        },
        "gists_delete": {
            "method": "DELETE",
            "path": "/gists/{gist_id}",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_list_comments": {
            "method": "GET",
            "path": "/gists/{gist_id}/comments",
            "params": {
                "gist_id": "path gist_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "gists_create_comment": {
            "method": "POST",
            "path": "/gists/{gist_id}/comments",
            "params": {"gist_id": "path gist_id"},
            "body": "application/json",
        },
        "gists_get_comment": {
            "method": "GET",
            "path": "/gists/{gist_id}/comments/{comment_id}",
            "params": {"gist_id": "path gist_id", "comment_id": "path comment_id"},
        },
        "gists_update_comment": {
            "method": "PATCH",
            "path": "/gists/{gist_id}/comments/{comment_id}",
            "params": {"gist_id": "path gist_id", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "gists_delete_comment": {
            "method": "DELETE",
            "path": "/gists/{gist_id}/comments/{comment_id}",
            "params": {"gist_id": "path gist_id", "comment_id": "path comment_id"},
        },
        "gists_list_commits": {
            "method": "GET",
            "path": "/gists/{gist_id}/commits",
            "params": {
                "gist_id": "path gist_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "gists_list_forks": {
            "method": "GET",
            "path": "/gists/{gist_id}/forks",
            "params": {
                "gist_id": "path gist_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "gists_fork": {
            "method": "POST",
            "path": "/gists/{gist_id}/forks",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_check_is_starred": {
            "method": "GET",
            "path": "/gists/{gist_id}/star",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_star": {
            "method": "PUT",
            "path": "/gists/{gist_id}/star",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_unstar": {
            "method": "DELETE",
            "path": "/gists/{gist_id}/star",
            "params": {"gist_id": "path gist_id"},
        },
        "gists_get_revision": {
            "method": "GET",
            "path": "/gists/{gist_id}/{sha}",
            "params": {"gist_id": "path gist_id", "sha": "path sha"},
        },
        "gitignore_get_all_templates": {"method": "GET", "path": "/gitignore/templates"},
        "gitignore_get_template": {
            "method": "GET",
            "path": "/gitignore/templates/{name}",
            "params": {"name": "path name"},
        },
        "apps_list_repos_accessible_to_installation": {
            "method": "GET",
            "path": "/installation/repositories",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_revoke_installation_access_token": {
            "method": "DELETE",
            "path": "/installation/token",
        },
        "issues_list": {
            "method": "GET",
            "path": "/issues",
            "params": {
                "filter": "query filter",
                "state": "query state",
                "labels": "query labels",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "collab": "query collab",
                "orgs": "query orgs",
                "owned": "query owned",
                "pulls": "query pulls",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "licenses_get_all_commonly_used": {
            "method": "GET",
            "path": "/licenses",
            "params": {
                "featured": "query featured",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "licenses_get": {
            "method": "GET",
            "path": "/licenses/{license}",
            "params": {"license": "path license"},
        },
        "markdown_render": {"method": "POST", "path": "/markdown", "body": "application/json"},
        "markdown_render_raw": {"method": "POST", "path": "/markdown/raw", "body": "text/plain"},
        "apps_get_subscription_plan_for_account": {
            "method": "GET",
            "path": "/marketplace_listing/accounts/{account_id}",
            "params": {"account_id": "path account_id"},
        },
        "apps_list_plans": {
            "method": "GET",
            "path": "/marketplace_listing/plans",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_list_accounts_for_plan": {
            "method": "GET",
            "path": "/marketplace_listing/plans/{plan_id}/accounts",
            "params": {
                "plan_id": "path plan_id",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "apps_get_subscription_plan_for_account_stubbed": {
            "method": "GET",
            "path": "/marketplace_listing/stubbed/accounts/{account_id}",
            "params": {"account_id": "path account_id"},
        },
        "apps_list_plans_stubbed": {
            "method": "GET",
            "path": "/marketplace_listing/stubbed/plans",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_list_accounts_for_plan_stubbed": {
            "method": "GET",
            "path": "/marketplace_listing/stubbed/plans/{plan_id}/accounts",
            "params": {
                "plan_id": "path plan_id",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "meta_get": {"method": "GET", "path": "/meta"},
        "activity_list_public_events_for_repo_network": {
            "method": "GET",
            "path": "/networks/{owner}/{repo}/events",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_notifications_for_authenticated_user": {
            "method": "GET",
            "path": "/notifications",
            "params": {
                "all": "query all",
                "is_done": "query is_done",
                "participating": "query participating",
                "since": "query since",
                "before": "query before",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "activity_mark_notifications_as_read": {
            "method": "PUT",
            "path": "/notifications",
            "body": "application/json",
            "unsafe": True,
        },
        "activity_get_thread": {
            "method": "GET",
            "path": "/notifications/threads/{thread_id}",
            "params": {"thread_id": "path thread_id"},
        },
        "activity_mark_thread_as_read": {
            "method": "PATCH",
            "path": "/notifications/threads/{thread_id}",
            "params": {"thread_id": "path thread_id"},
        },
        "activity_mark_thread_as_done": {
            "method": "DELETE",
            "path": "/notifications/threads/{thread_id}",
            "params": {"thread_id": "path thread_id"},
        },
        "activity_get_thread_subscription_for_authenticated_user": {
            "method": "GET",
            "path": "/notifications/threads/{thread_id}/subscription",
            "params": {"thread_id": "path thread_id"},
        },
        "activity_set_thread_subscription": {
            "method": "PUT",
            "path": "/notifications/threads/{thread_id}/subscription",
            "params": {"thread_id": "path thread_id"},
            "body": "application/json",
        },
        "activity_delete_thread_subscription": {
            "method": "DELETE",
            "path": "/notifications/threads/{thread_id}/subscription",
            "params": {"thread_id": "path thread_id"},
        },
        "meta_get_octocat": {"method": "GET", "path": "/octocat", "params": {"s": "query s"}},
        "orgs_list": {
            "method": "GET",
            "path": "/organizations",
            "params": {"since": "query since", "per_page": "query per_page"},
        },
        "actions_get_actions_cache_retention_limit_for_organization": {
            "method": "GET",
            "path": "/organizations/{org}/actions/cache/retention-limit",
            "params": {"org": "path org"},
        },
        "actions_set_actions_cache_retention_limit_for_organization": {
            "method": "PUT",
            "path": "/organizations/{org}/actions/cache/retention-limit",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_actions_cache_storage_limit_for_organization": {
            "method": "GET",
            "path": "/organizations/{org}/actions/cache/storage-limit",
            "params": {"org": "path org"},
        },
        "actions_set_actions_cache_storage_limit_for_organization": {
            "method": "PUT",
            "path": "/organizations/{org}/actions/cache/storage-limit",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "billing_get_github_billing_ai_credit_usage_report_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/ai_credit/usage",
            "params": {
                "org": "path org",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "user": "query user",
                "model": "query model",
                "product": "query product",
            },
        },
        "billing_get_all_budgets_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/budgets",
            "params": {
                "org": "path org",
                "page": "query page",
                "per_page": "query per_page",
                "scope": "query scope",
                "user": "query user",
            },
        },
        "billing_create_organization_budget": {
            "method": "POST",
            "path": "/organizations/{org}/settings/billing/budgets",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "billing_get_budget_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/budgets/{budget_id}",
            "params": {"org": "path org", "budget_id": "path budget_id"},
        },
        "billing_update_budget_org": {
            "method": "PATCH",
            "path": "/organizations/{org}/settings/billing/budgets/{budget_id}",
            "params": {"org": "path org", "budget_id": "path budget_id"},
            "body": "application/json",
        },
        "billing_delete_budget_org": {
            "method": "DELETE",
            "path": "/organizations/{org}/settings/billing/budgets/{budget_id}",
            "params": {"org": "path org", "budget_id": "path budget_id"},
        },
        "billing_get_github_billing_premium_request_usage_report_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/premium_request/usage",
            "params": {
                "org": "path org",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "user": "query user",
                "model": "query model",
                "product": "query product",
            },
        },
        "billing_get_github_billing_usage_report_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/usage",
            "params": {
                "org": "path org",
                "year": "query year",
                "month": "query month",
                "day": "query day",
            },
        },
        "billing_get_github_billing_usage_summary_report_org": {
            "method": "GET",
            "path": "/organizations/{org}/settings/billing/usage/summary",
            "params": {
                "org": "path org",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "repository": "query repository",
                "product": "query product",
                "sku": "query sku",
            },
        },
        "orgs_get": {"method": "GET", "path": "/orgs/{org}", "params": {"org": "path org"}},
        "orgs_update": {
            "method": "PATCH",
            "path": "/orgs/{org}",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_delete": {"method": "DELETE", "path": "/orgs/{org}", "params": {"org": "path org"}},
        "actions_get_actions_cache_usage_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/cache/usage",
            "params": {"org": "path org"},
        },
        "actions_get_actions_cache_usage_by_repo_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/cache/usage-by-repository",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_list_hosted_runners_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_create_hosted_runner_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/hosted-runners",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_list_custom_images_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom",
            "params": {"org": "path org"},
        },
        "actions_get_custom_image_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}",
            "params": {"org": "path org", "image_definition_id": "path image_definition_id"},
        },
        "actions_delete_custom_image_from_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}",
            "params": {"org": "path org", "image_definition_id": "path image_definition_id"},
        },
        "actions_list_custom_image_versions_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions",
            "params": {"org": "path org", "image_definition_id": "path image_definition_id"},
        },
        "actions_get_custom_image_version_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}",
            "params": {
                "org": "path org",
                "image_definition_id": "path image_definition_id",
                "version": "path version",
            },
        },
        "actions_delete_custom_image_version_from_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}",
            "params": {
                "org": "path org",
                "image_definition_id": "path image_definition_id",
                "version": "path version",
            },
        },
        "actions_get_hosted_runners_github_owned_images_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/github-owned",
            "params": {"org": "path org"},
        },
        "actions_get_hosted_runners_partner_images_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/images/partner",
            "params": {"org": "path org"},
        },
        "actions_get_hosted_runners_limits_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/limits",
            "params": {"org": "path org"},
        },
        "actions_get_hosted_runners_machine_specs_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/machine-sizes",
            "params": {"org": "path org"},
        },
        "actions_get_hosted_runners_platforms_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/platforms",
            "params": {"org": "path org"},
        },
        "actions_get_hosted_runner_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/hosted-runners/{hosted_runner_id}",
            "params": {"org": "path org", "hosted_runner_id": "path hosted_runner_id"},
        },
        "actions_update_hosted_runner_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/actions/hosted-runners/{hosted_runner_id}",
            "params": {"org": "path org", "hosted_runner_id": "path hosted_runner_id"},
            "body": "application/json",
        },
        "actions_delete_hosted_runner_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/hosted-runners/{hosted_runner_id}",
            "params": {"org": "path org", "hosted_runner_id": "path hosted_runner_id"},
        },
        "oidc_list_oidc_custom_property_inclusions_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/oidc/customization/properties/repo",
            "params": {"org": "path org"},
        },
        "oidc_create_oidc_custom_property_inclusion_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/oidc/customization/properties/repo",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "oidc_delete_oidc_custom_property_inclusion_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/oidc/customization/properties/repo/{custom_property_name}",
            "params": {"org": "path org", "custom_property_name": "path custom_property_name"},
        },
        "oidc_get_oidc_custom_sub_template_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/oidc/customization/sub",
            "params": {"org": "path org"},
        },
        "oidc_update_oidc_custom_sub_template_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/oidc/customization/sub",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_github_actions_permissions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions",
            "params": {"org": "path org"},
        },
        "actions_set_github_actions_permissions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_artifact_and_log_retention_settings_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/artifact-and-log-retention",
            "params": {"org": "path org"},
        },
        "actions_set_artifact_and_log_retention_settings_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/artifact-and-log-retention",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_fork_pr_contributor_approval_permissions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/fork-pr-contributor-approval",
            "params": {"org": "path org"},
        },
        "actions_set_fork_pr_contributor_approval_permissions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/fork-pr-contributor-approval",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_private_repo_fork_pr_workflows_settings_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/fork-pr-workflows-private-repos",
            "params": {"org": "path org"},
        },
        "actions_set_private_repo_fork_pr_workflows_settings_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/fork-pr-workflows-private-repos",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_list_selected_repositories_enabled_github_actions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/repositories",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_set_selected_repositories_enabled_github_actions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/repositories",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_enable_selected_repository_github_actions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "actions_disable_selected_repository_github_actions_organization": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/permissions/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "actions_get_allowed_actions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/selected-actions",
            "params": {"org": "path org"},
        },
        "actions_set_allowed_actions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/selected-actions",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_self_hosted_runners_permissions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners",
            "params": {"org": "path org"},
        },
        "actions_set_self_hosted_runners_permissions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_list_selected_repositories_self_hosted_runners_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners/repositories",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_set_selected_repositories_self_hosted_runners_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners/repositories",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_enable_selected_repository_self_hosted_runners_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "actions_disable_selected_repository_self_hosted_runners_organization": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "actions_get_github_actions_default_workflow_permissions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/actions/permissions/workflow",
            "params": {"org": "path org"},
        },
        "actions_set_github_actions_default_workflow_permissions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/permissions/workflow",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_org_actions_policies": {
            "method": "GET",
            "path": "/orgs/{org}/actions/policies",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "has_parents": "query has_parents",
            },
        },
        "actions_create_org_actions_policy": {
            "method": "POST",
            "path": "/orgs/{org}/actions/policies",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_org_actions_policy": {
            "method": "GET",
            "path": "/orgs/{org}/actions/policies/{policy_id}",
            "params": {"org": "path org", "policy_id": "path policy_id"},
        },
        "actions_update_org_actions_policy": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/policies/{policy_id}",
            "params": {"org": "path org", "policy_id": "path policy_id"},
            "body": "application/json",
        },
        "actions_delete_org_actions_policy": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/policies/{policy_id}",
            "params": {"org": "path org", "policy_id": "path policy_id"},
        },
        "actions_list_self_hosted_runner_groups_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runner-groups",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "visible_to_repository": "query visible_to_repository",
            },
        },
        "actions_create_self_hosted_runner_group_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runner-groups",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_self_hosted_runner_group_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}",
            "params": {"org": "path org", "runner_group_id": "path runner_group_id"},
        },
        "actions_update_self_hosted_runner_group_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}",
            "params": {"org": "path org", "runner_group_id": "path runner_group_id"},
            "body": "application/json",
        },
        "actions_delete_self_hosted_runner_group_from_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}",
            "params": {"org": "path org", "runner_group_id": "path runner_group_id"},
        },
        "actions_list_github_hosted_runners_in_group_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/hosted-runners",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_list_repo_access_to_self_hosted_runner_group_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/repositories",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "actions_set_repo_access_to_self_hosted_runner_group_in_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/repositories",
            "params": {"org": "path org", "runner_group_id": "path runner_group_id"},
            "body": "application/json",
        },
        "actions_add_repo_access_to_self_hosted_runner_group_in_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "repository_id": "path repository_id",
            },
        },
        "actions_remove_repo_access_to_self_hosted_runner_group_in_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "repository_id": "path repository_id",
            },
        },
        "actions_list_self_hosted_runners_in_group_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/runners",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_set_self_hosted_runners_in_group_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/runners",
            "params": {"org": "path org", "runner_group_id": "path runner_group_id"},
            "body": "application/json",
        },
        "actions_add_self_hosted_runner_to_group_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "runner_id": "path runner_id",
            },
        },
        "actions_remove_self_hosted_runner_from_group_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}",
            "params": {
                "org": "path org",
                "runner_group_id": "path runner_group_id",
                "runner_id": "path runner_id",
            },
        },
        "actions_list_self_hosted_runners_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners",
            "params": {
                "org": "path org",
                "name": "query name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_get_runner_version_deprecation_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners/deprecations/{version}",
            "params": {"org": "path org", "version": "path version"},
        },
        "actions_list_runner_applications_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners/downloads",
            "params": {"org": "path org"},
        },
        "actions_generate_runner_jitconfig_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runners/generate-jitconfig",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_create_registration_token_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runners/registration-token",
            "params": {"org": "path org"},
        },
        "actions_create_remove_token_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runners/remove-token",
            "params": {"org": "path org"},
        },
        "actions_get_self_hosted_runner_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners/{runner_id}",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "actions_delete_self_hosted_runner_from_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runners/{runner_id}",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "actions_list_labels_for_self_hosted_runner_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/actions/runners/{runner_id}/labels",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "actions_add_custom_labels_to_self_hosted_runner_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/actions/runners/{runner_id}/labels",
            "params": {"org": "path org", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "actions_set_custom_labels_for_self_hosted_runner_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/runners/{runner_id}/labels",
            "params": {"org": "path org", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "actions_remove_all_custom_labels_from_self_hosted_runner_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runners/{runner_id}/labels",
            "params": {"org": "path org", "runner_id": "path runner_id"},
        },
        "actions_remove_custom_label_from_self_hosted_runner_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/runners/{runner_id}/labels/{name}",
            "params": {"org": "path org", "runner_id": "path runner_id", "name": "path name"},
        },
        "actions_list_org_secrets": {
            "method": "GET",
            "path": "/orgs/{org}/actions/secrets",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_get_org_public_key": {
            "method": "GET",
            "path": "/orgs/{org}/actions/secrets/public-key",
            "params": {"org": "path org"},
        },
        "actions_get_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/actions/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "actions_create_or_update_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "actions_delete_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "actions_list_selected_repos_for_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/actions/secrets/{secret_name}/repositories",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "actions_set_selected_repos_for_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/secrets/{secret_name}/repositories",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "actions_add_selected_repo_to_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "actions_remove_selected_repo_from_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "actions_list_org_variables": {
            "method": "GET",
            "path": "/orgs/{org}/actions/variables",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "actions_create_org_variable": {
            "method": "POST",
            "path": "/orgs/{org}/actions/variables",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "actions_get_org_variable": {
            "method": "GET",
            "path": "/orgs/{org}/actions/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
        },
        "actions_update_org_variable": {
            "method": "PATCH",
            "path": "/orgs/{org}/actions/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
            "body": "application/json",
        },
        "actions_delete_org_variable": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
        },
        "actions_list_selected_repos_for_org_variable": {
            "method": "GET",
            "path": "/orgs/{org}/actions/variables/{name}/repositories",
            "params": {
                "org": "path org",
                "name": "path name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "actions_set_selected_repos_for_org_variable": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/variables/{name}/repositories",
            "params": {"org": "path org", "name": "path name"},
            "body": "application/json",
        },
        "actions_add_selected_repo_to_org_variable": {
            "method": "PUT",
            "path": "/orgs/{org}/actions/variables/{name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "name": "path name",
                "repository_id": "path repository_id",
            },
        },
        "actions_remove_selected_repo_from_org_variable": {
            "method": "DELETE",
            "path": "/orgs/{org}/actions/variables/{name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "name": "path name",
                "repository_id": "path repository_id",
            },
        },
        "agents_list_org_secrets": {
            "method": "GET",
            "path": "/orgs/{org}/agents/secrets",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "agents_get_org_public_key": {
            "method": "GET",
            "path": "/orgs/{org}/agents/secrets/public-key",
            "params": {"org": "path org"},
        },
        "agents_get_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/agents/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "agents_create_or_update_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/agents/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "agents_delete_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/agents/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "agents_list_selected_repos_for_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/agents/secrets/{secret_name}/repositories",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "agents_set_selected_repos_for_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/agents/secrets/{secret_name}/repositories",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "agents_add_selected_repo_to_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "agents_remove_selected_repo_from_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "agents_list_org_variables": {
            "method": "GET",
            "path": "/orgs/{org}/agents/variables",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "agents_create_org_variable": {
            "method": "POST",
            "path": "/orgs/{org}/agents/variables",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "agents_get_org_variable": {
            "method": "GET",
            "path": "/orgs/{org}/agents/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
        },
        "agents_update_org_variable": {
            "method": "PATCH",
            "path": "/orgs/{org}/agents/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
            "body": "application/json",
        },
        "agents_delete_org_variable": {
            "method": "DELETE",
            "path": "/orgs/{org}/agents/variables/{name}",
            "params": {"org": "path org", "name": "path name"},
        },
        "agents_list_selected_repos_for_org_variable": {
            "method": "GET",
            "path": "/orgs/{org}/agents/variables/{name}/repositories",
            "params": {
                "org": "path org",
                "name": "path name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "agents_set_selected_repos_for_org_variable": {
            "method": "PUT",
            "path": "/orgs/{org}/agents/variables/{name}/repositories",
            "params": {"org": "path org", "name": "path name"},
            "body": "application/json",
        },
        "agents_add_selected_repo_to_org_variable": {
            "method": "PUT",
            "path": "/orgs/{org}/agents/variables/{name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "name": "path name",
                "repository_id": "path repository_id",
            },
        },
        "agents_remove_selected_repo_from_org_variable": {
            "method": "DELETE",
            "path": "/orgs/{org}/agents/variables/{name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "name": "path name",
                "repository_id": "path repository_id",
            },
        },
        "orgs_create_artifact_deployment_record": {
            "method": "POST",
            "path": "/orgs/{org}/artifacts/metadata/deployment-record",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_set_cluster_deployment_records": {
            "method": "POST",
            "path": "/orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}",
            "params": {"org": "path org", "cluster": "path cluster"},
            "body": "application/json",
        },
        "orgs_create_cluster_deployment_records_job": {
            "method": "POST",
            "path": "/orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs",
            "params": {"org": "path org", "cluster": "path cluster"},
            "body": "application/json",
        },
        "orgs_get_cluster_deployment_records_job": {
            "method": "GET",
            "path": "/orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs/{job_id}",
            "params": {"org": "path org", "cluster": "path cluster", "job_id": "path job_id"},
        },
        "orgs_create_artifact_storage_record": {
            "method": "POST",
            "path": "/orgs/{org}/artifacts/metadata/storage-record",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_list_artifact_deployment_records": {
            "method": "GET",
            "path": "/orgs/{org}/artifacts/{subject_digest}/metadata/deployment-records",
            "params": {"org": "path org", "subject_digest": "path subject_digest"},
        },
        "orgs_list_artifact_storage_records": {
            "method": "GET",
            "path": "/orgs/{org}/artifacts/{subject_digest}/metadata/storage-records",
            "params": {"org": "path org", "subject_digest": "path subject_digest"},
        },
        "orgs_list_attestations_bulk": {
            "method": "POST",
            "path": "/orgs/{org}/attestations/bulk-list",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
            "body": "application/json",
        },
        "orgs_delete_attestations_bulk": {
            "method": "POST",
            "path": "/orgs/{org}/attestations/delete-request",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_delete_attestations_by_subject_digest": {
            "method": "DELETE",
            "path": "/orgs/{org}/attestations/digest/{subject_digest}",
            "params": {"org": "path org", "subject_digest": "path subject_digest"},
        },
        "orgs_list_attestation_repositories": {
            "method": "GET",
            "path": "/orgs/{org}/attestations/repositories",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "predicate_type": "query predicate_type",
            },
        },
        "orgs_delete_attestations_by_id": {
            "method": "DELETE",
            "path": "/orgs/{org}/attestations/{attestation_id}",
            "params": {"org": "path org", "attestation_id": "path attestation_id"},
        },
        "orgs_list_attestations": {
            "method": "GET",
            "path": "/orgs/{org}/attestations/{subject_digest}",
            "params": {
                "org": "path org",
                "subject_digest": "path subject_digest",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "predicate_type": "query predicate_type",
            },
        },
        "orgs_list_blocked_users": {
            "method": "GET",
            "path": "/orgs/{org}/blocks",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_check_blocked_user": {
            "method": "GET",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_block_user": {
            "method": "PUT",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_unblock_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/blocks/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "campaigns_list_org_campaigns": {
            "method": "GET",
            "path": "/orgs/{org}/campaigns",
            "params": {
                "org": "path org",
                "page": "query page",
                "per_page": "query per_page",
                "direction": "query direction",
                "state": "query state",
                "sort": "query sort",
            },
        },
        "campaigns_create_campaign": {
            "method": "POST",
            "path": "/orgs/{org}/campaigns",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "campaigns_get_campaign_summary": {
            "method": "GET",
            "path": "/orgs/{org}/campaigns/{campaign_number}",
            "params": {"org": "path org", "campaign_number": "path campaign_number"},
        },
        "campaigns_update_campaign": {
            "method": "PATCH",
            "path": "/orgs/{org}/campaigns/{campaign_number}",
            "params": {"org": "path org", "campaign_number": "path campaign_number"},
            "body": "application/json",
        },
        "campaigns_delete_campaign": {
            "method": "DELETE",
            "path": "/orgs/{org}/campaigns/{campaign_number}",
            "params": {"org": "path org", "campaign_number": "path campaign_number"},
        },
        "code_scanning_get_ai_scan_enablement_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/code-scanning/ai-scan",
            "params": {"org": "path org"},
        },
        "code_scanning_update_ai_scan_enablement_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/code-scanning/ai-scan",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "code_scanning_list_alerts_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/code-scanning/alerts",
            "params": {
                "org": "path org",
                "tool_name": "query tool_name",
                "tool_guid": "query tool_guid",
                "before": "query before",
                "after": "query after",
                "page": "query page",
                "per_page": "query per_page",
                "direction": "query direction",
                "state": "query state",
                "sort": "query sort",
                "severity": "query severity",
                "assignees": "query assignees",
            },
        },
        "code_security_get_configurations_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/code-security/configurations",
            "params": {
                "org": "path org",
                "target_type": "query target_type",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "code_security_create_configuration": {
            "method": "POST",
            "path": "/orgs/{org}/code-security/configurations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "code_security_get_default_configurations": {
            "method": "GET",
            "path": "/orgs/{org}/code-security/configurations/defaults",
            "params": {"org": "path org"},
        },
        "code_security_detach_configuration": {
            "method": "DELETE",
            "path": "/orgs/{org}/code-security/configurations/detach",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "code_security_get_configuration": {
            "method": "GET",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}",
            "params": {"org": "path org", "configuration_id": "path configuration_id"},
        },
        "code_security_update_configuration": {
            "method": "PATCH",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}",
            "params": {"org": "path org", "configuration_id": "path configuration_id"},
            "body": "application/json",
        },
        "code_security_delete_configuration": {
            "method": "DELETE",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}",
            "params": {"org": "path org", "configuration_id": "path configuration_id"},
        },
        "code_security_attach_configuration": {
            "method": "POST",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}/attach",
            "params": {"org": "path org", "configuration_id": "path configuration_id"},
            "body": "application/json",
        },
        "code_security_set_configuration_as_default": {
            "method": "PUT",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}/defaults",
            "params": {"org": "path org", "configuration_id": "path configuration_id"},
            "body": "application/json",
        },
        "code_security_get_repositories_for_configuration": {
            "method": "GET",
            "path": "/orgs/{org}/code-security/configurations/{configuration_id}/repositories",
            "params": {
                "org": "path org",
                "configuration_id": "path configuration_id",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "status": "query status",
            },
        },
        "codespaces_list_in_organization": {
            "method": "GET",
            "path": "/orgs/{org}/codespaces",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "codespaces_set_codespaces_access": {
            "method": "PUT",
            "path": "/orgs/{org}/codespaces/access",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "codespaces_set_codespaces_access_users": {
            "method": "POST",
            "path": "/orgs/{org}/codespaces/access/selected_users",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "codespaces_delete_codespaces_access_users": {
            "method": "DELETE",
            "path": "/orgs/{org}/codespaces/access/selected_users",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "codespaces_list_org_secrets": {
            "method": "GET",
            "path": "/orgs/{org}/codespaces/secrets",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "codespaces_get_org_public_key": {
            "method": "GET",
            "path": "/orgs/{org}/codespaces/secrets/public-key",
            "params": {"org": "path org"},
        },
        "codespaces_get_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "codespaces_create_or_update_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "codespaces_delete_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "codespaces_list_selected_repos_for_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}/repositories",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "codespaces_set_selected_repos_for_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}/repositories",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "codespaces_add_selected_repo_to_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "codespaces_remove_selected_repo_from_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "copilot_spaces_list_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/copilot-spaces",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "copilot_spaces_create_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/copilot-spaces",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_spaces_get_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/copilot-spaces/{space_number}",
            "params": {"org": "path org", "space_number": "path space_number"},
        },
        "copilot_spaces_update_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot-spaces/{space_number}",
            "params": {"org": "path org", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_delete_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot-spaces/{space_number}",
            "params": {"org": "path org", "space_number": "path space_number"},
        },
        "copilot_spaces_list_collaborators_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/collaborators",
            "params": {"org": "path org", "space_number": "path space_number"},
        },
        "copilot_spaces_add_collaborator_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/collaborators",
            "params": {"org": "path org", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_update_collaborator_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}",
            "params": {
                "org": "path org",
                "space_number": "path space_number",
                "actor_type": "path actor_type",
                "actor_identifier": "path actor_identifier",
            },
            "body": "application/json",
        },
        "copilot_spaces_remove_collaborator_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}",
            "params": {
                "org": "path org",
                "space_number": "path space_number",
                "actor_type": "path actor_type",
                "actor_identifier": "path actor_identifier",
            },
        },
        "copilot_spaces_list_resources_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/resources",
            "params": {"org": "path org", "space_number": "path space_number"},
        },
        "copilot_spaces_create_resource_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/resources",
            "params": {"org": "path org", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_get_resource_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "org": "path org",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
        },
        "copilot_spaces_update_resource_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "org": "path org",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
            "body": "application/json",
        },
        "copilot_spaces_delete_resource_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "org": "path org",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
        },
        "copilot_get_copilot_organization_details": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/billing",
            "params": {"org": "path org"},
        },
        "copilot_list_copilot_seats": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/billing/seats",
            "params": {"org": "path org", "page": "query page", "per_page": "query per_page"},
        },
        "copilot_add_copilot_seats_for_teams": {
            "method": "POST",
            "path": "/orgs/{org}/copilot/billing/selected_teams",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_cancel_copilot_seat_assignment_for_teams": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot/billing/selected_teams",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_add_copilot_seats_for_users": {
            "method": "POST",
            "path": "/orgs/{org}/copilot/billing/selected_users",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_cancel_copilot_seat_assignment_for_users": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot/billing/selected_users",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_get_organization_code_review_runner": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/code-review/runner",
            "params": {"org": "path org"},
        },
        "copilot_set_organization_code_review_runner": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/code-review/runner",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_get_organization_code_review_settings": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/code-review/settings",
            "params": {"org": "path org"},
        },
        "copilot_update_organization_code_review_settings": {
            "method": "PATCH",
            "path": "/orgs/{org}/copilot/code-review/settings",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_get_copilot_coding_agent_permissions_organization": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/coding-agent/permissions",
            "params": {"org": "path org"},
        },
        "copilot_set_copilot_coding_agent_permissions_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/coding-agent/permissions",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_list_copilot_coding_agent_selected_repositories_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/coding-agent/permissions/repositories",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "copilot_set_copilot_coding_agent_selected_repositories_for_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/coding-agent/permissions/repositories",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_enable_copilot_coding_agent_for_repository_in_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "copilot_disable_copilot_coding_agent_for_repository_in_organization": {
            "method": "DELETE",
            "path": "/orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "copilot_copilot_content_exclusion_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/content_exclusion",
            "params": {"org": "path org"},
        },
        "copilot_set_copilot_content_exclusion_for_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/content_exclusion",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "copilot_copilot_organization_one_day_usage_metrics": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/organization-1-day",
            "params": {"org": "path org", "day": "query day"},
        },
        "copilot_copilot_organization_usage_metrics": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/organization-28-day/latest",
            "params": {"org": "path org"},
        },
        "copilot_copilot_organization_repos_one_day_report": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/repos-1-day",
            "params": {"org": "path org", "day": "query day"},
        },
        "copilot_copilot_organization_user_teams_one_day_report": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/user-teams-1-day",
            "params": {"org": "path org", "day": "query day"},
        },
        "copilot_copilot_organization_users_one_day_usage_metrics": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/users-1-day",
            "params": {"org": "path org", "day": "query day"},
        },
        "copilot_copilot_organization_users_usage_metrics": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/metrics/reports/users-28-day/latest",
            "params": {"org": "path org"},
        },
        "copilot_get_organization_code_review_policy": {
            "method": "GET",
            "path": "/orgs/{org}/copilot/policies/code-review",
            "params": {"org": "path org"},
        },
        "copilot_set_organization_code_review_policy": {
            "method": "PUT",
            "path": "/orgs/{org}/copilot/policies/code-review",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "dependabot_list_alerts_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/alerts",
            "params": {
                "org": "path org",
                "classification": "query classification",
                "state": "query state",
                "severity": "query severity",
                "ecosystem": "query ecosystem",
                "package": "query package",
                "epss_percentage": "query epss_percentage",
                "artifact_registry_url": "query artifact_registry_url",
                "artifact_registry": "query artifact_registry",
                "has": "query has",
                "assignee": "query assignee",
                "runtime_risk": "query runtime_risk",
                "scope": "query scope",
                "relationship": "query relationship",
                "sort": "query sort",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "dependabot_repository_access_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/repository-access",
            "params": {"org": "path org", "page": "query page", "per_page": "query per_page"},
        },
        "dependabot_update_repository_access_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/dependabot/repository-access",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "dependabot_set_repository_access_default_level": {
            "method": "PUT",
            "path": "/orgs/{org}/dependabot/repository-access/default-level",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "dependabot_list_org_secrets": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/secrets",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "dependabot_get_org_public_key": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/secrets/public-key",
            "params": {"org": "path org"},
        },
        "dependabot_get_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "dependabot_create_or_update_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "dependabot_delete_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "dependabot_list_selected_repos_for_org_secret": {
            "method": "GET",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}/repositories",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "dependabot_set_selected_repos_for_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}/repositories",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "dependabot_add_selected_repo_to_org_secret": {
            "method": "PUT",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "dependabot_remove_selected_repo_from_org_secret": {
            "method": "DELETE",
            "path": "/orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}",
            "params": {
                "org": "path org",
                "secret_name": "path secret_name",
                "repository_id": "path repository_id",
            },
        },
        "packages_list_docker_migration_conflicting_packages_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/docker/conflicts",
            "params": {"org": "path org"},
        },
        "activity_list_public_org_events": {
            "method": "GET",
            "path": "/orgs/{org}/events",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_list_failed_invitations": {
            "method": "GET",
            "path": "/orgs/{org}/failed_invitations",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_list_webhooks": {
            "method": "GET",
            "path": "/orgs/{org}/hooks",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_create_webhook": {
            "method": "POST",
            "path": "/orgs/{org}/hooks",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_get_webhook": {
            "method": "GET",
            "path": "/orgs/{org}/hooks/{hook_id}",
            "params": {"org": "path org", "hook_id": "path hook_id"},
        },
        "orgs_update_webhook": {
            "method": "PATCH",
            "path": "/orgs/{org}/hooks/{hook_id}",
            "params": {"org": "path org", "hook_id": "path hook_id"},
            "body": "application/json",
        },
        "orgs_delete_webhook": {
            "method": "DELETE",
            "path": "/orgs/{org}/hooks/{hook_id}",
            "params": {"org": "path org", "hook_id": "path hook_id"},
        },
        "orgs_get_webhook_config_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/hooks/{hook_id}/config",
            "params": {"org": "path org", "hook_id": "path hook_id"},
        },
        "orgs_update_webhook_config_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/hooks/{hook_id}/config",
            "params": {"org": "path org", "hook_id": "path hook_id"},
            "body": "application/json",
        },
        "orgs_list_webhook_deliveries": {
            "method": "GET",
            "path": "/orgs/{org}/hooks/{hook_id}/deliveries",
            "params": {
                "org": "path org",
                "hook_id": "path hook_id",
                "per_page": "query per_page",
                "cursor": "query cursor",
                "status": "query status",
            },
        },
        "orgs_get_webhook_delivery": {
            "method": "GET",
            "path": "/orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}",
            "params": {
                "org": "path org",
                "hook_id": "path hook_id",
                "delivery_id": "path delivery_id",
            },
        },
        "orgs_redeliver_webhook_delivery": {
            "method": "POST",
            "path": "/orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}/attempts",
            "params": {
                "org": "path org",
                "hook_id": "path hook_id",
                "delivery_id": "path delivery_id",
            },
        },
        "orgs_ping_webhook": {
            "method": "POST",
            "path": "/orgs/{org}/hooks/{hook_id}/pings",
            "params": {"org": "path org", "hook_id": "path hook_id"},
        },
        "api_insights_get_route_stats_by_actor": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/route-stats/{actor_type}/{actor_id}",
            "params": {
                "org": "path org",
                "actor_type": "path actor_type",
                "actor_id": "path actor_id",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
                "page": "query page",
                "per_page": "query per_page",
                "direction": "query direction",
                "sort": "query sort",
                "api_route_substring": "query api_route_substring",
            },
        },
        "api_insights_get_subject_stats": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/subject-stats",
            "params": {
                "org": "path org",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
                "page": "query page",
                "per_page": "query per_page",
                "direction": "query direction",
                "sort": "query sort",
                "subject_name_substring": "query subject_name_substring",
            },
        },
        "api_insights_get_summary_stats": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/summary-stats",
            "params": {
                "org": "path org",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_summary_stats_by_user": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/summary-stats/users/{user_id}",
            "params": {
                "org": "path org",
                "user_id": "path user_id",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_summary_stats_by_actor": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/summary-stats/{actor_type}/{actor_id}",
            "params": {
                "org": "path org",
                "actor_type": "path actor_type",
                "actor_id": "path actor_id",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_time_stats": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/time-stats",
            "params": {
                "org": "path org",
                "min_timestamp": "query min_timestamp",
                "timestamp_increment": "query timestamp_increment",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_time_stats_by_user": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/time-stats/users/{user_id}",
            "params": {
                "org": "path org",
                "user_id": "path user_id",
                "min_timestamp": "query min_timestamp",
                "timestamp_increment": "query timestamp_increment",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_time_stats_by_actor": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/time-stats/{actor_type}/{actor_id}",
            "params": {
                "org": "path org",
                "actor_type": "path actor_type",
                "actor_id": "path actor_id",
                "min_timestamp": "query min_timestamp",
                "timestamp_increment": "query timestamp_increment",
                "max_timestamp": "query max_timestamp",
            },
        },
        "api_insights_get_user_stats": {
            "method": "GET",
            "path": "/orgs/{org}/insights/api/user-stats/{user_id}",
            "params": {
                "org": "path org",
                "user_id": "path user_id",
                "min_timestamp": "query min_timestamp",
                "max_timestamp": "query max_timestamp",
                "page": "query page",
                "per_page": "query per_page",
                "direction": "query direction",
                "sort": "query sort",
                "actor_name_substring": "query actor_name_substring",
            },
        },
        "apps_get_org_installation": {
            "method": "GET",
            "path": "/orgs/{org}/installation",
            "params": {"org": "path org", "client_id": "query client_id"},
        },
        "orgs_list_app_installations": {
            "method": "GET",
            "path": "/orgs/{org}/installations",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "interactions_get_restrictions_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/interaction-limits",
            "params": {"org": "path org"},
        },
        "interactions_set_restrictions_for_org": {
            "method": "PUT",
            "path": "/orgs/{org}/interaction-limits",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "interactions_remove_restrictions_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/interaction-limits",
            "params": {"org": "path org"},
        },
        "interactions_get_pull_request_creation_cap_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/interaction-limits/pulls/creation-cap",
            "params": {"org": "path org"},
        },
        "interactions_update_pull_request_creation_cap_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/interaction-limits/pulls/creation-cap",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_list_pending_invitations": {
            "method": "GET",
            "path": "/orgs/{org}/invitations",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "role": "query role",
                "invitation_source": "query invitation_source",
            },
        },
        "orgs_create_invitation": {
            "method": "POST",
            "path": "/orgs/{org}/invitations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_cancel_invitation": {
            "method": "DELETE",
            "path": "/orgs/{org}/invitations/{invitation_id}",
            "params": {"org": "path org", "invitation_id": "path invitation_id"},
        },
        "orgs_list_invitation_teams": {
            "method": "GET",
            "path": "/orgs/{org}/invitations/{invitation_id}/teams",
            "params": {
                "org": "path org",
                "invitation_id": "path invitation_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_issue_fields": {
            "method": "GET",
            "path": "/orgs/{org}/issue-fields",
            "params": {"org": "path org"},
        },
        "orgs_create_issue_field": {
            "method": "POST",
            "path": "/orgs/{org}/issue-fields",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_update_issue_field": {
            "method": "PATCH",
            "path": "/orgs/{org}/issue-fields/{issue_field_id}",
            "params": {"org": "path org", "issue_field_id": "path issue_field_id"},
            "body": "application/json",
        },
        "orgs_delete_issue_field": {
            "method": "DELETE",
            "path": "/orgs/{org}/issue-fields/{issue_field_id}",
            "params": {"org": "path org", "issue_field_id": "path issue_field_id"},
        },
        "orgs_list_issue_types": {
            "method": "GET",
            "path": "/orgs/{org}/issue-types",
            "params": {"org": "path org"},
        },
        "orgs_create_issue_type": {
            "method": "POST",
            "path": "/orgs/{org}/issue-types",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_update_issue_type": {
            "method": "PUT",
            "path": "/orgs/{org}/issue-types/{issue_type_id}",
            "params": {"org": "path org", "issue_type_id": "path issue_type_id"},
            "body": "application/json",
        },
        "orgs_delete_issue_type": {
            "method": "DELETE",
            "path": "/orgs/{org}/issue-types/{issue_type_id}",
            "params": {"org": "path org", "issue_type_id": "path issue_type_id"},
        },
        "issues_list_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/issues",
            "params": {
                "org": "path org",
                "filter": "query filter",
                "state": "query state",
                "labels": "query labels",
                "type": "query type",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_members": {
            "method": "GET",
            "path": "/orgs/{org}/members",
            "params": {
                "org": "path org",
                "filter": "query filter",
                "role": "query role",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_check_membership_for_user": {
            "method": "GET",
            "path": "/orgs/{org}/members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_remove_member": {
            "method": "DELETE",
            "path": "/orgs/{org}/members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "codespaces_get_codespaces_for_user_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/members/{username}/codespaces",
            "params": {
                "org": "path org",
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "codespaces_delete_from_organization": {
            "method": "DELETE",
            "path": "/orgs/{org}/members/{username}/codespaces/{codespace_name}",
            "params": {
                "org": "path org",
                "username": "path username",
                "codespace_name": "path codespace_name",
            },
        },
        "codespaces_stop_in_organization": {
            "method": "POST",
            "path": "/orgs/{org}/members/{username}/codespaces/{codespace_name}/stop",
            "params": {
                "org": "path org",
                "username": "path username",
                "codespace_name": "path codespace_name",
            },
        },
        "copilot_get_copilot_seat_details_for_user": {
            "method": "GET",
            "path": "/orgs/{org}/members/{username}/copilot",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_get_membership_for_user": {
            "method": "GET",
            "path": "/orgs/{org}/memberships/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_set_membership_for_user": {
            "method": "PUT",
            "path": "/orgs/{org}/memberships/{username}",
            "params": {"org": "path org", "username": "path username"},
            "body": "application/json",
        },
        "orgs_remove_membership_for_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/memberships/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "migrations_list_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/migrations",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "exclude": "query exclude",
            },
        },
        "migrations_start_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/migrations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "migrations_get_status_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/migrations/{migration_id}",
            "params": {
                "org": "path org",
                "migration_id": "path migration_id",
                "exclude": "query exclude",
            },
        },
        "migrations_download_archive_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/migrations/{migration_id}/archive",
            "params": {"org": "path org", "migration_id": "path migration_id"},
        },
        "migrations_delete_archive_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/migrations/{migration_id}/archive",
            "params": {"org": "path org", "migration_id": "path migration_id"},
        },
        "migrations_unlock_repo_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/migrations/{migration_id}/repos/{repo_name}/lock",
            "params": {
                "org": "path org",
                "migration_id": "path migration_id",
                "repo_name": "path repo_name",
            },
        },
        "migrations_list_repos_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/migrations/{migration_id}/repositories",
            "params": {
                "org": "path org",
                "migration_id": "path migration_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_org_roles": {
            "method": "GET",
            "path": "/orgs/{org}/organization-roles",
            "params": {"org": "path org"},
        },
        "orgs_revoke_all_org_roles_team": {
            "method": "DELETE",
            "path": "/orgs/{org}/organization-roles/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "orgs_assign_team_to_org_role": {
            "method": "PUT",
            "path": "/orgs/{org}/organization-roles/teams/{team_slug}/{role_id}",
            "params": {"org": "path org", "team_slug": "path team_slug", "role_id": "path role_id"},
        },
        "orgs_revoke_org_role_team": {
            "method": "DELETE",
            "path": "/orgs/{org}/organization-roles/teams/{team_slug}/{role_id}",
            "params": {"org": "path org", "team_slug": "path team_slug", "role_id": "path role_id"},
        },
        "orgs_revoke_all_org_roles_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/organization-roles/users/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_assign_user_to_org_role": {
            "method": "PUT",
            "path": "/orgs/{org}/organization-roles/users/{username}/{role_id}",
            "params": {"org": "path org", "username": "path username", "role_id": "path role_id"},
        },
        "orgs_revoke_org_role_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/organization-roles/users/{username}/{role_id}",
            "params": {"org": "path org", "username": "path username", "role_id": "path role_id"},
        },
        "orgs_get_org_role": {
            "method": "GET",
            "path": "/orgs/{org}/organization-roles/{role_id}",
            "params": {"org": "path org", "role_id": "path role_id"},
        },
        "orgs_list_org_role_teams": {
            "method": "GET",
            "path": "/orgs/{org}/organization-roles/{role_id}/teams",
            "params": {
                "org": "path org",
                "role_id": "path role_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_org_role_users": {
            "method": "GET",
            "path": "/orgs/{org}/organization-roles/{role_id}/users",
            "params": {
                "org": "path org",
                "role_id": "path role_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_outside_collaborators": {
            "method": "GET",
            "path": "/orgs/{org}/outside_collaborators",
            "params": {
                "org": "path org",
                "filter": "query filter",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_convert_member_to_outside_collaborator": {
            "method": "PUT",
            "path": "/orgs/{org}/outside_collaborators/{username}",
            "params": {"org": "path org", "username": "path username"},
            "body": "application/json",
        },
        "orgs_remove_outside_collaborator": {
            "method": "DELETE",
            "path": "/orgs/{org}/outside_collaborators/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "packages_list_packages_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/packages",
            "params": {
                "org": "path org",
                "package_type": "query package_type",
                "visibility": "query visibility",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "packages_get_package_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
            },
        },
        "packages_delete_package_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
            },
        },
        "packages_restore_package_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}/restore",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "token": "query token",
            },
        },
        "packages_get_all_package_versions_for_package_owned_by_org": {
            "method": "GET",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}/versions",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "page": "query page",
                "per_page": "query per_page",
                "state": "query state",
            },
        },
        "packages_get_package_version_for_organization": {
            "method": "GET",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_delete_package_version_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_restore_package_version_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore",
            "params": {
                "org": "path org",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "orgs_list_pat_grant_requests": {
            "method": "GET",
            "path": "/orgs/{org}/personal-access-token-requests",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "sort": "query sort",
                "direction": "query direction",
                "owner": "query owner",
                "repository": "query repository",
                "permission": "query permission",
                "last_used_before": "query last_used_before",
                "last_used_after": "query last_used_after",
                "token_id": "query token_id",
            },
        },
        "orgs_review_pat_grant_requests_in_bulk": {
            "method": "POST",
            "path": "/orgs/{org}/personal-access-token-requests",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_review_pat_grant_request": {
            "method": "POST",
            "path": "/orgs/{org}/personal-access-token-requests/{pat_request_id}",
            "params": {"org": "path org", "pat_request_id": "path pat_request_id"},
            "body": "application/json",
        },
        "orgs_list_pat_grant_request_repositories": {
            "method": "GET",
            "path": "/orgs/{org}/personal-access-token-requests/{pat_request_id}/repositories",
            "params": {
                "org": "path org",
                "pat_request_id": "path pat_request_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_pat_grants": {
            "method": "GET",
            "path": "/orgs/{org}/personal-access-tokens",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "sort": "query sort",
                "direction": "query direction",
                "owner": "query owner",
                "repository": "query repository",
                "permission": "query permission",
                "last_used_before": "query last_used_before",
                "last_used_after": "query last_used_after",
                "token_id": "query token_id",
            },
        },
        "orgs_update_pat_accesses": {
            "method": "POST",
            "path": "/orgs/{org}/personal-access-tokens",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_update_pat_access": {
            "method": "POST",
            "path": "/orgs/{org}/personal-access-tokens/{pat_id}",
            "params": {"org": "path org", "pat_id": "path pat_id"},
            "body": "application/json",
        },
        "orgs_list_pat_grant_repositories": {
            "method": "GET",
            "path": "/orgs/{org}/personal-access-tokens/{pat_id}/repositories",
            "params": {
                "org": "path org",
                "pat_id": "path pat_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "private_registries_list_org_private_registries": {
            "method": "GET",
            "path": "/orgs/{org}/private-registries",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "private_registries_create_org_private_registry": {
            "method": "POST",
            "path": "/orgs/{org}/private-registries",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "private_registries_get_org_public_key": {
            "method": "GET",
            "path": "/orgs/{org}/private-registries/public-key",
            "params": {"org": "path org"},
        },
        "private_registries_get_org_private_registry": {
            "method": "GET",
            "path": "/orgs/{org}/private-registries/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "private_registries_update_org_private_registry": {
            "method": "PATCH",
            "path": "/orgs/{org}/private-registries/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
            "body": "application/json",
        },
        "private_registries_delete_org_private_registry": {
            "method": "DELETE",
            "path": "/orgs/{org}/private-registries/{secret_name}",
            "params": {"org": "path org", "secret_name": "path secret_name"},
        },
        "projects_list_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2",
            "params": {
                "org": "path org",
                "q": "query q",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "projects_get_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}",
            "params": {"org": "path org", "project_number": "path project_number"},
        },
        "projects_create_draft_item_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/projectsV2/{project_number}/drafts",
            "params": {"org": "path org", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_list_fields_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}/fields",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "projects_add_field_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/projectsV2/{project_number}/fields",
            "params": {"org": "path org", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_get_field_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}/fields/{field_id}",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "field_id": "path field_id",
            },
        },
        "projects_list_items_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}/items",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "q": "query q",
                "fields": "query fields",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "projects_add_item_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/projectsV2/{project_number}/items",
            "params": {"org": "path org", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_get_org_item": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "item_id": "path item_id",
                "fields": "query fields",
            },
        },
        "projects_update_item_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "item_id": "path item_id",
            },
            "body": "application/json",
        },
        "projects_delete_item_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "item_id": "path item_id",
            },
        },
        "projects_create_view_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/projectsV2/{project_number}/views",
            "params": {"org": "path org", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_list_view_items_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/projectsV2/{project_number}/views/{view_number}/items",
            "params": {
                "org": "path org",
                "project_number": "path project_number",
                "view_number": "path view_number",
                "fields": "query fields",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "orgs_external_properties_for_repos_get_organization_app_installations": {
            "method": "GET",
            "path": "/orgs/{org}/properties/installations",
            "params": {"org": "path org"},
        },
        "orgs_external_properties_for_repos_register_organization_app_installation": {
            "method": "POST",
            "path": "/orgs/{org}/properties/installations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_external_properties_for_repos_get_organization_definitions": {
            "method": "GET",
            "path": "/orgs/{org}/properties/installations/schema",
            "params": {"org": "path org"},
        },
        "orgs_external_properties_for_repos_create_or_update_organization_values": {
            "method": "PATCH",
            "path": "/orgs/{org}/properties/installations/values",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_external_properties_for_repos_create_or_update_values_for_organization_property": {
            "method": "PATCH",
            "path": "/orgs/{org}/properties/installations/values/{property_name}",
            "params": {"org": "path org", "property_name": "path property_name"},
            "body": "application/json",
        },
        "orgs_external_properties_for_repos_delete_organization_values": {
            "method": "DELETE",
            "path": "/orgs/{org}/properties/installations/values/{property_name}",
            "params": {"org": "path org", "property_name": "path property_name"},
        },
        "orgs_custom_properties_for_repos_get_organization_definitions": {
            "method": "GET",
            "path": "/orgs/{org}/properties/schema",
            "params": {"org": "path org"},
        },
        "orgs_custom_properties_for_repos_create_or_update_organization_definitions": {
            "method": "PATCH",
            "path": "/orgs/{org}/properties/schema",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_custom_properties_for_repos_get_organization_definition": {
            "method": "GET",
            "path": "/orgs/{org}/properties/schema/{custom_property_name}",
            "params": {"org": "path org", "custom_property_name": "path custom_property_name"},
        },
        "orgs_custom_properties_for_repos_create_or_update_organization_definition": {
            "method": "PUT",
            "path": "/orgs/{org}/properties/schema/{custom_property_name}",
            "params": {"org": "path org", "custom_property_name": "path custom_property_name"},
            "body": "application/json",
        },
        "orgs_custom_properties_for_repos_delete_organization_definition": {
            "method": "DELETE",
            "path": "/orgs/{org}/properties/schema/{custom_property_name}",
            "params": {"org": "path org", "custom_property_name": "path custom_property_name"},
        },
        "orgs_custom_properties_for_repos_get_organization_values": {
            "method": "GET",
            "path": "/orgs/{org}/properties/values",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "repository_query": "query repository_query",
            },
        },
        "orgs_custom_properties_for_repos_create_or_update_organization_values": {
            "method": "PATCH",
            "path": "/orgs/{org}/properties/values",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_list_public_members": {
            "method": "GET",
            "path": "/orgs/{org}/public_members",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_check_public_membership_for_user": {
            "method": "GET",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_set_public_membership_for_authenticated_user": {
            "method": "PUT",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "orgs_remove_public_membership_for_authenticated_user": {
            "method": "DELETE",
            "path": "/orgs/{org}/public_members/{username}",
            "params": {"org": "path org", "username": "path username"},
        },
        "repos_list_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/repos",
            "params": {
                "org": "path org",
                "type": "query type",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_in_org": {
            "method": "POST",
            "path": "/orgs/{org}/repos",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "repos_get_org_rulesets": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "targets": "query targets",
            },
        },
        "repos_create_org_ruleset": {
            "method": "POST",
            "path": "/orgs/{org}/rulesets",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "repos_get_org_rule_suites": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets/rule-suites",
            "params": {
                "org": "path org",
                "ref": "query ref",
                "repository_name": "query repository_name",
                "time_period": "query time_period",
                "actor_name": "query actor_name",
                "rule_suite_result": "query rule_suite_result",
                "evaluate_status": "query evaluate_status",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_org_rule_suite": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets/rule-suites/{rule_suite_id}",
            "params": {
                "org": "path org",
                "rule_suite_id": "path rule_suite_id",
                "include_metadata": "query include_metadata",
            },
        },
        "repos_get_org_ruleset": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets/{ruleset_id}",
            "params": {"org": "path org", "ruleset_id": "path ruleset_id"},
        },
        "repos_update_org_ruleset": {
            "method": "PUT",
            "path": "/orgs/{org}/rulesets/{ruleset_id}",
            "params": {"org": "path org", "ruleset_id": "path ruleset_id"},
            "body": "application/json",
        },
        "repos_delete_org_ruleset": {
            "method": "DELETE",
            "path": "/orgs/{org}/rulesets/{ruleset_id}",
            "params": {"org": "path org", "ruleset_id": "path ruleset_id"},
        },
        "orgs_get_org_ruleset_history": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets/{ruleset_id}/history",
            "params": {
                "org": "path org",
                "ruleset_id": "path ruleset_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_get_org_ruleset_version": {
            "method": "GET",
            "path": "/orgs/{org}/rulesets/{ruleset_id}/history/{version_id}",
            "params": {
                "org": "path org",
                "ruleset_id": "path ruleset_id",
                "version_id": "path version_id",
            },
        },
        "secret_scanning_list_alerts_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/secret-scanning/alerts",
            "params": {
                "org": "path org",
                "state": "query state",
                "secret_type": "query secret_type",
                "exclude_secret_types": "query exclude_secret_types",
                "exclude_providers": "query exclude_providers",
                "providers": "query providers",
                "resolution": "query resolution",
                "assignee": "query assignee",
                "sort": "query sort",
                "direction": "query direction",
                "page": "query page",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "validity": "query validity",
                "is_publicly_leaked": "query is_publicly_leaked",
                "is_multi_repo": "query is_multi_repo",
                "hide_secret": "query hide_secret",
                "is_bypassed": "query is_bypassed",
                "included_metadata": "query included_metadata",
                "owner_email_hash": "query owner_email_hash",
            },
        },
        "secret_scanning_list_org_custom_patterns": {
            "method": "GET",
            "path": "/orgs/{org}/secret-scanning/custom-patterns",
            "params": {
                "org": "path org",
                "state": "query state",
                "push_protection": "query push_protection",
                "dry_run_status": "query dry_run_status",
                "sort": "query sort",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
            },
        },
        "secret_scanning_bulk_create_org_custom_patterns": {
            "method": "POST",
            "path": "/orgs/{org}/secret-scanning/custom-patterns",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "secret_scanning_bulk_delete_org_custom_patterns": {
            "method": "DELETE",
            "path": "/orgs/{org}/secret-scanning/custom-patterns",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "secret_scanning_bulk_dry_run_org_custom_patterns": {
            "method": "POST",
            "path": "/orgs/{org}/secret-scanning/custom-patterns/dry-runs",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "secret_scanning_get_bulk_dry_run_org_custom_patterns": {
            "method": "GET",
            "path": "/orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}",
            "params": {"org": "path org", "dry_run_id": "path dry_run_id"},
        },
        "secret_scanning_cancel_bulk_dry_run_org_custom_patterns": {
            "method": "DELETE",
            "path": "/orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}",
            "params": {"org": "path org", "dry_run_id": "path dry_run_id"},
        },
        "secret_scanning_update_org_custom_pattern": {
            "method": "PATCH",
            "path": "/orgs/{org}/secret-scanning/custom-patterns/{pattern_id}",
            "params": {"org": "path org", "pattern_id": "path pattern_id"},
            "body": "application/json",
        },
        "secret_scanning_list_org_pattern_configs": {
            "method": "GET",
            "path": "/orgs/{org}/secret-scanning/pattern-configurations",
            "params": {"org": "path org"},
        },
        "secret_scanning_update_org_pattern_configs": {
            "method": "PATCH",
            "path": "/orgs/{org}/secret-scanning/pattern-configurations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "security_advisories_list_org_repository_advisories": {
            "method": "GET",
            "path": "/orgs/{org}/security-advisories",
            "params": {
                "org": "path org",
                "direction": "query direction",
                "sort": "query sort",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
                "state": "query state",
            },
        },
        "orgs_list_security_manager_teams": {
            "method": "GET",
            "path": "/orgs/{org}/security-managers",
            "params": {"org": "path org"},
        },
        "orgs_add_security_manager_team": {
            "method": "PUT",
            "path": "/orgs/{org}/security-managers/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "orgs_remove_security_manager_team": {
            "method": "DELETE",
            "path": "/orgs/{org}/security-managers/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "orgs_get_immutable_releases_settings": {
            "method": "GET",
            "path": "/orgs/{org}/settings/immutable-releases",
            "params": {"org": "path org"},
        },
        "orgs_set_immutable_releases_settings": {
            "method": "PUT",
            "path": "/orgs/{org}/settings/immutable-releases",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_get_immutable_releases_settings_repositories": {
            "method": "GET",
            "path": "/orgs/{org}/settings/immutable-releases/repositories",
            "params": {"org": "path org", "page": "query page", "per_page": "query per_page"},
        },
        "orgs_set_immutable_releases_settings_repositories": {
            "method": "PUT",
            "path": "/orgs/{org}/settings/immutable-releases/repositories",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "orgs_enable_selected_repository_immutable_releases_organization": {
            "method": "PUT",
            "path": "/orgs/{org}/settings/immutable-releases/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "orgs_disable_selected_repository_immutable_releases_organization": {
            "method": "DELETE",
            "path": "/orgs/{org}/settings/immutable-releases/repositories/{repository_id}",
            "params": {"org": "path org", "repository_id": "path repository_id"},
        },
        "hosted_compute_list_network_configurations_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/settings/network-configurations",
            "params": {"org": "path org", "per_page": "query per_page", "page": "query page"},
        },
        "hosted_compute_create_network_configuration_for_org": {
            "method": "POST",
            "path": "/orgs/{org}/settings/network-configurations",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "hosted_compute_get_network_configuration_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/settings/network-configurations/{network_configuration_id}",
            "params": {
                "org": "path org",
                "network_configuration_id": "path network_configuration_id",
            },
        },
        "hosted_compute_update_network_configuration_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/settings/network-configurations/{network_configuration_id}",
            "params": {
                "org": "path org",
                "network_configuration_id": "path network_configuration_id",
            },
            "body": "application/json",
        },
        "hosted_compute_delete_network_configuration_from_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/settings/network-configurations/{network_configuration_id}",
            "params": {
                "org": "path org",
                "network_configuration_id": "path network_configuration_id",
            },
        },
        "hosted_compute_get_network_settings_for_org": {
            "method": "GET",
            "path": "/orgs/{org}/settings/network-settings/{network_settings_id}",
            "params": {"org": "path org", "network_settings_id": "path network_settings_id"},
        },
        "teams_list": {
            "method": "GET",
            "path": "/orgs/{org}/teams",
            "params": {
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
                "team_type": "query team_type",
            },
        },
        "teams_create": {
            "method": "POST",
            "path": "/orgs/{org}/teams",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "teams_get_by_name": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "teams_update_in_org": {
            "method": "PATCH",
            "path": "/orgs/{org}/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
            "body": "application/json",
        },
        "teams_delete_in_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/teams/{team_slug}",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "copilot_get_copilot_team_customizations": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/copilot/customizations",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "copilot_set_copilot_team_customizations": {
            "method": "PUT",
            "path": "/orgs/{org}/teams/{team_slug}/copilot/customizations",
            "params": {"org": "path org", "team_slug": "path team_slug"},
            "body": "application/json",
        },
        "copilot_delete_copilot_team_customizations": {
            "method": "DELETE",
            "path": "/orgs/{org}/teams/{team_slug}/copilot/customizations",
            "params": {"org": "path org", "team_slug": "path team_slug"},
        },
        "teams_list_pending_invitations_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/invitations",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_list_members_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/members",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "role": "query role",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_get_membership_for_user_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/memberships/{username}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "username": "path username",
            },
        },
        "teams_add_or_update_membership_for_user_in_org": {
            "method": "PUT",
            "path": "/orgs/{org}/teams/{team_slug}/memberships/{username}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "username": "path username",
            },
            "body": "application/json",
        },
        "teams_remove_membership_for_user_in_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/teams/{team_slug}/memberships/{username}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "username": "path username",
            },
        },
        "teams_list_repos_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/repos",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_check_permissions_for_repo_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "owner": "path owner",
                "repo": "path repo",
            },
        },
        "teams_add_or_update_repo_permissions_in_org": {
            "method": "PUT",
            "path": "/orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "owner": "path owner",
                "repo": "path repo",
            },
            "body": "application/json",
        },
        "teams_remove_repo_in_org": {
            "method": "DELETE",
            "path": "/orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "owner": "path owner",
                "repo": "path repo",
            },
        },
        "teams_list_child_in_org": {
            "method": "GET",
            "path": "/orgs/{org}/teams/{team_slug}/teams",
            "params": {
                "org": "path org",
                "team_slug": "path team_slug",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_enable_or_disable_security_product_on_all_org_repos": {
            "method": "POST",
            "path": "/orgs/{org}/{security_product}/{enablement}",
            "params": {
                "org": "path org",
                "security_product": "path security_product",
                "enablement": "path enablement",
            },
            "body": "application/json",
        },
        "rate_limit_get": {"method": "GET", "path": "/rate_limit"},
        "repos_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_update": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_delete": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_list_artifacts_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
                "name": "query name",
            },
        },
        "actions_get_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
            },
        },
        "actions_delete_artifact": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
            },
        },
        "actions_download_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/artifacts/{artifact_id}/{archive_format}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "artifact_id": "path artifact_id",
                "archive_format": "path archive_format",
            },
        },
        "actions_get_actions_cache_retention_limit_for_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/cache/retention-limit",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_actions_cache_retention_limit_for_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/cache/retention-limit",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_actions_cache_storage_limit_for_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/cache/storage-limit",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_actions_cache_storage_limit_for_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/cache/storage-limit",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_actions_cache_usage": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/cache/usage",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_get_actions_cache_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/caches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
                "ref": "query ref",
                "key": "query key",
                "sort": "query sort",
                "direction": "query direction",
            },
        },
        "actions_delete_actions_cache_by_key": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/caches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "key": "query key",
                "ref": "query ref",
            },
        },
        "actions_delete_actions_cache_by_id": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/caches/{cache_id}",
            "params": {"owner": "path owner", "repo": "path repo", "cache_id": "path cache_id"},
        },
        "actions_list_concurrency_groups_for_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/concurrency_groups",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "after": "query after",
            },
        },
        "actions_get_concurrency_group_for_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/concurrency_groups/{concurrency_group_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "concurrency_group_name": "path concurrency_group_name",
                "ahead_of_run": "query ahead_of_run",
                "ahead_of_job": "query ahead_of_job",
            },
        },
        "actions_get_job_for_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}",
            "params": {"owner": "path owner", "repo": "path repo", "job_id": "path job_id"},
        },
        "actions_download_job_logs_for_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}/logs",
            "params": {"owner": "path owner", "repo": "path repo", "job_id": "path job_id"},
        },
        "actions_re_run_job_for_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}/rerun",
            "params": {"owner": "path owner", "repo": "path repo", "job_id": "path job_id"},
            "body": "application/json",
        },
        "actions_download_step_logs_for_workflow_run_job": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/jobs/{job_id}/steps/{step_number}/logs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "job_id": "path job_id",
                "step_number": "path step_number",
            },
        },
        "actions_get_custom_oidc_sub_claim_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/oidc/customization/sub",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_custom_oidc_sub_claim_for_repo": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/oidc/customization/sub",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_list_repo_organization_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/organization-secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_list_repo_organization_variables": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/organization-variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_get_github_actions_permissions_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_github_actions_permissions_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_workflow_access_to_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/access",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_workflow_access_to_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/access",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_artifact_and_log_retention_settings_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_artifact_and_log_retention_settings_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_fork_pr_contributor_approval_permissions_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_fork_pr_contributor_approval_permissions_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_private_repo_fork_pr_workflows_settings_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_private_repo_fork_pr_workflows_settings_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_allowed_actions_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/selected-actions",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_allowed_actions_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/selected-actions",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_github_actions_default_workflow_permissions_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/permissions/workflow",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_set_github_actions_default_workflow_permissions_repository": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/permissions/workflow",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_repo_actions_policies": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/policies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
                "has_parents": "query has_parents",
            },
        },
        "actions_create_repo_actions_policy": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/policies",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_repo_actions_policy": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/policies/{policy_id}",
            "params": {"owner": "path owner", "repo": "path repo", "policy_id": "path policy_id"},
        },
        "actions_update_repo_actions_policy": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/policies/{policy_id}",
            "params": {"owner": "path owner", "repo": "path repo", "policy_id": "path policy_id"},
            "body": "application/json",
        },
        "actions_delete_repo_actions_policy": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/policies/{policy_id}",
            "params": {"owner": "path owner", "repo": "path repo", "policy_id": "path policy_id"},
        },
        "actions_list_self_hosted_runners_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "name": "query name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_get_runner_version_deprecation_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners/deprecations/{version}",
            "params": {"owner": "path owner", "repo": "path repo", "version": "path version"},
        },
        "actions_list_runner_applications_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners/downloads",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_generate_runner_jitconfig_for_repo": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runners/generate-jitconfig",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_create_registration_token_for_repo": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runners/registration-token",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_create_remove_token_for_repo": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runners/remove-token",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_get_self_hosted_runner_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "actions_delete_self_hosted_runner_from_repo": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "actions_list_labels_for_self_hosted_runner_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "actions_add_custom_labels_to_self_hosted_runner_for_repo": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "actions_set_custom_labels_for_self_hosted_runner_for_repo": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
            "body": "application/json",
        },
        "actions_remove_all_custom_labels_from_self_hosted_runner_for_repo": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}/labels",
            "params": {"owner": "path owner", "repo": "path repo", "runner_id": "path runner_id"},
        },
        "actions_remove_custom_label_from_self_hosted_runner_for_repo": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runners/{runner_id}/labels/{name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "runner_id": "path runner_id",
                "name": "path name",
            },
        },
        "actions_list_workflow_runs_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "actor": "query actor",
                "branch": "query branch",
                "event": "query event",
                "status": "query status",
                "per_page": "query per_page",
                "page": "query page",
                "created": "query created",
                "exclude_pull_requests": "query exclude_pull_requests",
                "check_suite_id": "query check_suite_id",
                "head_sha": "query head_sha",
            },
        },
        "actions_get_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "exclude_pull_requests": "query exclude_pull_requests",
            },
        },
        "actions_delete_workflow_run": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_get_reviews_for_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/approvals",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_approve_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/approve",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_list_workflow_run_artifacts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "per_page": "query per_page",
                "page": "query page",
                "name": "query name",
                "direction": "query direction",
            },
        },
        "actions_get_workflow_run_attempt": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "attempt_number": "path attempt_number",
                "exclude_pull_requests": "query exclude_pull_requests",
            },
        },
        "actions_list_jobs_for_workflow_run_attempt": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/jobs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "attempt_number": "path attempt_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_download_workflow_run_attempt_logs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/logs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "attempt_number": "path attempt_number",
            },
        },
        "actions_cancel_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/cancel",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_list_concurrency_groups_for_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/concurrency_groups",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "actions_review_custom_gates_for_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/deployment_protection_rule",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
            "body": "application/json",
        },
        "actions_force_cancel_workflow_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/force-cancel",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_list_jobs_for_workflow_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/jobs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "run_id": "path run_id",
                "filter": "query filter",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_download_workflow_run_logs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/logs",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_delete_workflow_run_logs": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/logs",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_get_pending_deployments_for_run": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_review_pending_deployments_for_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
            "body": "application/json",
        },
        "actions_re_run_workflow": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/rerun",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
            "body": "application/json",
        },
        "actions_re_run_workflow_failed_jobs": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/rerun-failed-jobs",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
            "body": "application/json",
        },
        "actions_get_workflow_run_usage": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/runs/{run_id}/timing",
            "params": {"owner": "path owner", "repo": "path repo", "run_id": "path run_id"},
        },
        "actions_list_repo_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_get_repo_public_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/secrets/public-key",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "actions_get_repo_secret": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "actions_create_or_update_repo_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/actions/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
            "body": "application/json",
        },
        "actions_delete_repo_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "actions_list_repo_variables": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_create_repo_variable": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/variables",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "actions_get_repo_variable": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "actions_update_repo_variable": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/actions/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
            "body": "application/json",
        },
        "actions_delete_repo_variable": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/actions/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "actions_list_repo_workflows": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/workflows",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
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
        "actions_create_workflow_dispatch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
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
                "actor": "query actor",
                "branch": "query branch",
                "event": "query event",
                "status": "query status",
                "per_page": "query per_page",
                "page": "query page",
                "created": "query created",
                "exclude_pull_requests": "query exclude_pull_requests",
                "check_suite_id": "query check_suite_id",
                "head_sha": "query head_sha",
            },
        },
        "actions_get_workflow_usage": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/actions/workflows/{workflow_id}/timing",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "workflow_id": "path workflow_id",
            },
        },
        "repos_list_activities": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/activity",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "direction": "query direction",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "ref": "query ref",
                "actor": "query actor",
                "time_period": "query time_period",
                "activity_type": "query activity_type",
            },
        },
        "agents_list_repo_organization_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/organization-secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "agents_list_repo_organization_variables": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/organization-variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "agents_list_repo_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "agents_get_repo_public_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/secrets/public-key",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "agents_get_repo_secret": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "agents_create_or_update_repo_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/agents/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
            "body": "application/json",
        },
        "agents_delete_repo_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/agents/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "agents_list_repo_variables": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "agents_create_repo_variable": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/agents/variables",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "agents_get_repo_variable": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/agents/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "agents_update_repo_variable": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/agents/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
            "body": "application/json",
        },
        "agents_delete_repo_variable": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/agents/variables/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "issues_list_assignees": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/assignees",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_check_user_can_be_assigned": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/assignees/{assignee}",
            "params": {"owner": "path owner", "repo": "path repo", "assignee": "path assignee"},
        },
        "repos_create_attestation": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/attestations",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_list_attestations": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/attestations/{subject_digest}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "subject_digest": "path subject_digest",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "predicate_type": "query predicate_type",
            },
        },
        "repos_list_autolinks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/autolinks",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_create_autolink": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/autolinks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_autolink": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/autolinks/{autolink_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "autolink_id": "path autolink_id",
            },
        },
        "repos_delete_autolink": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/autolinks/{autolink_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "autolink_id": "path autolink_id",
            },
        },
        "repos_check_automated_security_fixes": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/automated-security-fixes",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_enable_automated_security_fixes": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/automated-security-fixes",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_disable_automated_security_fixes": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/automated-security-fixes",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_list_branches": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "protected": "query protected",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_branch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_branch_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_update_branch_protection": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_delete_branch_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_admin_branch_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_set_admin_branch_protection": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_delete_admin_branch_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_pull_request_review_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_update_pull_request_review_protection": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_delete_pull_request_review_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_commit_signature_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_signatures",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_create_commit_signature_protection": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_signatures",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_delete_commit_signature_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_signatures",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_status_checks_protection": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_update_status_check_protection": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_remove_status_check_protection": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_all_status_check_contexts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_add_status_check_contexts": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_set_status_check_contexts": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_remove_status_check_contexts": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_get_access_restrictions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_delete_access_restrictions": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_get_apps_with_access_to_protected_branch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_add_app_access_restrictions": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_set_app_access_restrictions": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_remove_app_access_restrictions": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_get_teams_with_access_to_protected_branch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_add_team_access_restrictions": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_set_team_access_restrictions": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_remove_team_access_restrictions": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_get_users_with_access_to_protected_branch": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
        },
        "repos_add_user_access_restrictions": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_set_user_access_restrictions": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_remove_user_access_restrictions": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "repos_rename_branch": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/branches/{branch}/rename",
            "params": {"owner": "path owner", "repo": "path repo", "branch": "path branch"},
            "body": "application/json",
        },
        "checks_create": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/check-runs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "checks_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/check-runs/{check_run_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_run_id": "path check_run_id",
            },
        },
        "checks_update": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/check-runs/{check_run_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_run_id": "path check_run_id",
            },
            "body": "application/json",
        },
        "checks_list_annotations": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/check-runs/{check_run_id}/annotations",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_run_id": "path check_run_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "checks_rerequest_run": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/check-runs/{check_run_id}/rerequest",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_run_id": "path check_run_id",
            },
        },
        "checks_create_suite": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/check-suites",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "checks_set_suites_preferences": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/check-suites/preferences",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "checks_get_suite": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/check-suites/{check_suite_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_suite_id": "path check_suite_id",
            },
        },
        "checks_list_for_suite": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/check-suites/{check_suite_id}/check-runs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_suite_id": "path check_suite_id",
                "check_name": "query check_name",
                "status": "query status",
                "filter": "query filter",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "checks_rerequest_suite": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/check-suites/{check_suite_id}/rerequest",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "check_suite_id": "path check_suite_id",
            },
        },
        "code_quality_list_findings_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-quality/findings",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
                "state": "query state",
            },
        },
        "code_quality_get_finding": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-quality/findings/{finding_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "finding_number": "path finding_number",
            },
        },
        "code_quality_get_setup": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-quality/setup",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "code_quality_update_setup": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/code-quality/setup",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_create_agentic_autofix": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/code-scanning/agentic-autofixes",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_get_ai_scan_enablement": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/ai-scan",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "code_scanning_update_ai_scan_enablement": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/code-scanning/ai-scan",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_list_alerts_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "tool_name": "query tool_name",
                "tool_guid": "query tool_guid",
                "page": "query page",
                "per_page": "query per_page",
                "ref": "query ref",
                "pr": "query pr",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
                "sort": "query sort",
                "state": "query state",
                "severity": "query severity",
                "assignees": "query assignees",
            },
        },
        "code_scanning_get_alert": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
        },
        "code_scanning_update_alert": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
            "body": "application/json",
        },
        "code_scanning_get_autofix": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
        },
        "code_scanning_create_autofix": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
        },
        "code_scanning_commit_autofix": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix/commits",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
            "body": "application/json",
        },
        "code_scanning_list_alert_instances": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
                "page": "query page",
                "per_page": "query per_page",
                "ref": "query ref",
                "pr": "query pr",
            },
        },
        "code_scanning_list_recent_analyses": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/analyses",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "tool_name": "query tool_name",
                "tool_guid": "query tool_guid",
                "page": "query page",
                "per_page": "query per_page",
                "pr": "query pr",
                "ref": "query ref",
                "sarif_id": "query sarif_id",
                "direction": "query direction",
                "sort": "query sort",
            },
        },
        "code_scanning_get_analysis": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "analysis_id": "path analysis_id",
            },
        },
        "code_scanning_delete_analysis": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "analysis_id": "path analysis_id",
                "confirm_delete": "query confirm_delete",
            },
        },
        "code_scanning_list_codeql_databases": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/databases",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "code_scanning_get_codeql_database": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/databases/{language}",
            "params": {"owner": "path owner", "repo": "path repo", "language": "path language"},
        },
        "code_scanning_delete_codeql_database": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/databases/{language}",
            "params": {"owner": "path owner", "repo": "path repo", "language": "path language"},
        },
        "code_scanning_create_variant_analysis": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/variant-analyses",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_get_variant_analysis": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "codeql_variant_analysis_id": "path codeql_variant_analysis_id",
            },
        },
        "code_scanning_get_variant_analysis_repo_task": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}/repos/{repo_owner}/{repo_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "codeql_variant_analysis_id": "path codeql_variant_analysis_id",
                "repo_owner": "path repo_owner",
                "repo_name": "path repo_name",
            },
        },
        "code_scanning_get_default_setup": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/default-setup",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "code_scanning_update_default_setup": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/code-scanning/default-setup",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_upload_sarif": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/code-scanning/sarifs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "code_scanning_get_sarif": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-scanning/sarifs/{sarif_id}",
            "params": {"owner": "path owner", "repo": "path repo", "sarif_id": "path sarif_id"},
        },
        "code_security_get_configuration_for_repository": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/code-security-configuration",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_codeowners_errors": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codeowners/errors",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "query ref"},
        },
        "codespaces_list_in_repository_for_authenticated_user": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "codespaces_create_with_repo_for_authenticated_user": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/codespaces",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "codespaces_list_devcontainers_in_repository_for_authenticated_user": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/devcontainers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "codespaces_repo_machines_for_authenticated_user": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/machines",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "location": "query location",
                "client_ip": "query client_ip",
                "ref": "query ref",
            },
        },
        "codespaces_pre_flight_with_repo_for_authenticated_user": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/new",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "query ref",
                "client_ip": "query client_ip",
            },
        },
        "codespaces_check_permissions_for_devcontainer": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/permissions_check",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "query ref",
                "devcontainer_path": "query devcontainer_path",
            },
        },
        "codespaces_list_repo_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "codespaces_get_repo_public_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/secrets/public-key",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "codespaces_get_repo_secret": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/codespaces/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "codespaces_create_or_update_repo_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/codespaces/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
            "body": "application/json",
        },
        "codespaces_delete_repo_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/codespaces/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "repos_list_collaborators": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "affiliation": "query affiliation",
                "permission": "query permission",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_check_collaborator": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators/{username}",
            "params": {"owner": "path owner", "repo": "path repo", "username": "path username"},
        },
        "repos_add_collaborator": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/collaborators/{username}",
            "params": {"owner": "path owner", "repo": "path repo", "username": "path username"},
            "body": "application/json",
        },
        "repos_remove_collaborator": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/collaborators/{username}",
            "params": {"owner": "path owner", "repo": "path repo", "username": "path username"},
        },
        "repos_get_collaborator_permission_level": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/collaborators/{username}/permission",
            "params": {"owner": "path owner", "repo": "path repo", "username": "path username"},
        },
        "repos_list_commit_comments_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_commit_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "repos_update_commit_comment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "repos_delete_commit_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "reactions_list_for_commit_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "content": "query content",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "reactions_create_for_commit_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "reactions_delete_for_commit_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/comments/{comment_id}/reactions/{reaction_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "reaction_id": "path reaction_id",
            },
        },
        "repos_list_commits": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "query sha",
                "path": "query path",
                "author": "query author",
                "committer": "query committer",
                "since": "query since",
                "until": "query until",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_list_branches_for_head_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{commit_sha}/branches-where-head",
            "params": {"owner": "path owner", "repo": "path repo", "commit_sha": "path commit_sha"},
        },
        "repos_list_comments_for_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{commit_sha}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "commit_sha": "path commit_sha",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_commit_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/commits/{commit_sha}/comments",
            "params": {"owner": "path owner", "repo": "path repo", "commit_sha": "path commit_sha"},
            "body": "application/json",
        },
        "repos_list_pull_requests_associated_with_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{commit_sha}/pulls",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "commit_sha": "path commit_sha",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "checks_list_for_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/check-runs",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "check_name": "query check_name",
                "status": "query status",
                "filter": "query filter",
                "per_page": "query per_page",
                "page": "query page",
                "app_id": "query app_id",
            },
        },
        "checks_list_suites_for_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/check-suites",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "app_id": "query app_id",
                "check_name": "query check_name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_combined_status_for_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/status",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_list_commit_statuses_for_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/commits/{ref}/statuses",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "path ref",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_community_profile_metrics": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/community/profile",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_compare_commits": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/compare/{basehead}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "basehead": "path basehead",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "repos_get_content": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/contents/{path}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "path": "path path",
                "ref": "query ref",
            },
            "body": "application/json",
        },
        "repos_create_or_update_file_contents": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/contents/{path}",
            "params": {"owner": "path owner", "repo": "path repo", "path": "path path"},
            "body": "application/json",
        },
        "repos_delete_file": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/contents/{path}",
            "params": {"owner": "path owner", "repo": "path repo", "path": "path path"},
            "body": "application/json",
        },
        "repos_list_contributors": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/contributors",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "anon": "query anon",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "copilot_get_copilot_cloud_agent_configuration": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/copilot/cloud-agent/configuration",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "copilot_get_repository_code_review_settings": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/copilot/code-review/settings",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "copilot_update_repository_code_review_settings": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/copilot/code-review/settings",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "dependabot_list_alerts_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/alerts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "classification": "query classification",
                "state": "query state",
                "severity": "query severity",
                "ecosystem": "query ecosystem",
                "package": "query package",
                "manifest": "query manifest",
                "epss_percentage": "query epss_percentage",
                "has": "query has",
                "assignee": "query assignee",
                "scope": "query scope",
                "relationship": "query relationship",
                "sort": "query sort",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "dependabot_get_alert": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
        },
        "dependabot_update_alert": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/dependabot/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
            "body": "application/json",
        },
        "dependabot_get_repository_runner_settings": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/runner-settings",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "dependabot_set_repository_runner_settings": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/dependabot/runner-settings",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "dependabot_list_repo_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "dependabot_get_repo_public_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/secrets/public-key",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "dependabot_get_repo_secret": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "dependabot_create_or_update_repo_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/dependabot/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
            "body": "application/json",
        },
        "dependabot_delete_repo_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/dependabot/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "secret_name": "path secret_name",
            },
        },
        "dependabot_trigger_version_update": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/dependabot/updates",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "dependabot_trigger_multi_ecosystem_group_update": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/dependabot/updates/multi-ecosystem-groups/{group_name}",
            "params": {"owner": "path owner", "repo": "path repo", "group_name": "path group_name"},
        },
        "dependabot_get_update_job": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependabot/updates/{update_job_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "update_job_id": "path update_job_id",
            },
        },
        "dependency_graph_diff_range": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependency-graph/compare/{basehead}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "basehead": "path basehead",
                "name": "query name",
            },
        },
        "dependency_graph_export_sbom": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependency-graph/sbom",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "dependency_graph_fetch_sbom_report": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependency-graph/sbom/fetch-report/{sbom_uuid}",
            "params": {"owner": "path owner", "repo": "path repo", "sbom_uuid": "path sbom_uuid"},
        },
        "dependency_graph_generate_sbom_report": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/dependency-graph/sbom/generate-report",
            "params": {"owner": "path owner", "repo": "path repo"},
            "unsafe": True,
        },
        "dependency_graph_create_repository_snapshot": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/dependency-graph/snapshots",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_list_deployments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/deployments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sha": "query sha",
                "ref": "query ref",
                "task": "query task",
                "environment": "query environment",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_deployment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/deployments",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_deployment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/deployments/{deployment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "deployment_id": "path deployment_id",
            },
        },
        "repos_delete_deployment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/deployments/{deployment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "deployment_id": "path deployment_id",
            },
        },
        "repos_list_deployment_statuses": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/deployments/{deployment_id}/statuses",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "deployment_id": "path deployment_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_deployment_status": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/deployments/{deployment_id}/statuses",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "deployment_id": "path deployment_id",
            },
            "body": "application/json",
        },
        "repos_get_deployment_status": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/deployments/{deployment_id}/statuses/{status_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "deployment_id": "path deployment_id",
                "status_id": "path status_id",
            },
        },
        "repos_create_dispatch_event": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/dispatches",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_all_environments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_environment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
        },
        "repos_create_or_update_environment": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
            "body": "application/json",
        },
        "repos_delete_an_environment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
        },
        "repos_list_deployment_branch_policies": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_deployment_branch_policy": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
            "body": "application/json",
        },
        "repos_get_deployment_branch_policy": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "branch_policy_id": "path branch_policy_id",
            },
        },
        "repos_update_deployment_branch_policy": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "branch_policy_id": "path branch_policy_id",
            },
            "body": "application/json",
        },
        "repos_delete_deployment_branch_policy": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "branch_policy_id": "path branch_policy_id",
            },
        },
        "repos_get_all_deployment_protection_rules": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
        },
        "repos_create_deployment_protection_rule": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
            "body": "application/json",
        },
        "repos_list_custom_deployment_rule_integrations": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/apps",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "repos_get_custom_deployment_protection_rule": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "protection_rule_id": "path protection_rule_id",
            },
        },
        "repos_disable_deployment_protection_rule": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "protection_rule_id": "path protection_rule_id",
            },
        },
        "actions_list_environment_secrets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/secrets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_get_environment_public_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/secrets/public-key",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
        },
        "actions_get_environment_secret": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "secret_name": "path secret_name",
            },
        },
        "actions_create_or_update_environment_secret": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "secret_name": "path secret_name",
            },
            "body": "application/json",
        },
        "actions_delete_environment_secret": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "secret_name": "path secret_name",
            },
        },
        "actions_list_environment_variables": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "actions_create_environment_variable": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/variables",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
            },
            "body": "application/json",
        },
        "actions_get_environment_variable": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/variables/{name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "name": "path name",
            },
        },
        "actions_update_environment_variable": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/variables/{name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "name": "path name",
            },
            "body": "application/json",
        },
        "actions_delete_environment_variable": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/environments/{environment_name}/variables/{name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "environment_name": "path environment_name",
                "name": "path name",
            },
        },
        "activity_list_repo_events": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/events",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_list_forks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/forks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sort": "query sort",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_fork": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/forks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_create_blob": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/git/blobs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_get_blob": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/blobs/{file_sha}",
            "params": {"owner": "path owner", "repo": "path repo", "file_sha": "path file_sha"},
        },
        "git_create_commit": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/git/commits",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_get_commit": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/commits/{commit_sha}",
            "params": {"owner": "path owner", "repo": "path repo", "commit_sha": "path commit_sha"},
        },
        "git_list_matching_refs": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/matching-refs/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "git_get_ref": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/ref/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "git_create_ref": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/git/refs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_update_ref": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/git/refs/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
            "body": "application/json",
        },
        "git_delete_ref": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/git/refs/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "git_create_tag": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/git/tags",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_get_tag": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/tags/{tag_sha}",
            "params": {"owner": "path owner", "repo": "path repo", "tag_sha": "path tag_sha"},
        },
        "git_create_tree": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/git/trees",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "git_get_tree": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/git/trees/{tree_sha}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "tree_sha": "path tree_sha",
                "recursive": "query recursive",
            },
        },
        "repos_get_hash_algorithm": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hash-algorithm",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_list_webhooks": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_webhook": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_webhook": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
        },
        "repos_update_webhook": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
            "body": "application/json",
        },
        "repos_delete_webhook": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
        },
        "repos_get_webhook_config_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/config",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
        },
        "repos_update_webhook_config_for_repo": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/config",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
            "body": "application/json",
        },
        "repos_list_webhook_deliveries": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/deliveries",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "hook_id": "path hook_id",
                "per_page": "query per_page",
                "cursor": "query cursor",
                "status": "query status",
            },
        },
        "repos_get_webhook_delivery": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "hook_id": "path hook_id",
                "delivery_id": "path delivery_id",
            },
        },
        "repos_redeliver_webhook_delivery": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}/attempts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "hook_id": "path hook_id",
                "delivery_id": "path delivery_id",
            },
        },
        "repos_ping_webhook": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/pings",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
        },
        "repos_test_push_webhook": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/hooks/{hook_id}/tests",
            "params": {"owner": "path owner", "repo": "path repo", "hook_id": "path hook_id"},
        },
        "repos_check_immutable_releases": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/immutable-releases",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_enable_immutable_releases": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/immutable-releases",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_disable_immutable_releases": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/immutable-releases",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "migrations_get_import_status": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/import",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "migrations_start_import": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/import",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
            "unsafe": True,
        },
        "migrations_update_import": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/import",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "migrations_cancel_import": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/import",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "migrations_get_commit_authors": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/import/authors",
            "params": {"owner": "path owner", "repo": "path repo", "since": "query since"},
        },
        "migrations_map_commit_author": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/import/authors/{author_id}",
            "params": {"owner": "path owner", "repo": "path repo", "author_id": "path author_id"},
            "body": "application/json",
        },
        "migrations_get_large_files": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/import/large_files",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "migrations_set_lfs_preference": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/import/lfs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "apps_get_repo_installation": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/installation",
            "params": {"owner": "path owner", "repo": "path repo", "client_id": "query client_id"},
        },
        "interactions_get_restrictions_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/interaction-limits",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "interactions_set_restrictions_for_repo": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/interaction-limits",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "interactions_remove_restrictions_for_repo": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/interaction-limits",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "interactions_get_pull_request_bypass_list_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/interaction-limits/pulls/bypass-list",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "interactions_set_pull_request_bypass_list_for_repo": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/interaction-limits/pulls/bypass-list",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "interactions_remove_pull_request_bypass_list_for_repo": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/interaction-limits/pulls/bypass-list",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "interactions_get_pull_request_creation_cap_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/interaction-limits/pulls/creation-cap",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "interactions_update_pull_request_creation_cap_for_repo": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/interaction-limits/pulls/creation-cap",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_list_invitations": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/invitations",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_update_invitation": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/invitations/{invitation_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "invitation_id": "path invitation_id",
            },
            "body": "application/json",
        },
        "repos_delete_invitation": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/invitations/{invitation_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "invitation_id": "path invitation_id",
            },
        },
        "repos_list_issue_types": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issue-types",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "issues_list_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "milestone": "query milestone",
                "state": "query state",
                "assignee": "query assignee",
                "type": "query type",
                "creator": "query creator",
                "mentioned": "query mentioned",
                "issue_field_values": "query issue_field_values",
                "labels": "query labels",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_create": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issues_list_comments_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_get_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "issues_update_comment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "issues_delete_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "issues_pin_comment": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}/pin",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "issues_unpin_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}/pin",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "reactions_list_for_issue_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "content": "query content",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "reactions_create_for_issue_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "reactions_delete_for_issue_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/comments/{comment_id}/reactions/{reaction_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "reaction_id": "path reaction_id",
            },
        },
        "issues_list_events_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/events",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_get_event": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/events/{event_id}",
            "params": {"owner": "path owner", "repo": "path repo", "event_id": "path event_id"},
        },
        "issues_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
        },
        "issues_update": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_list_issue_artifacts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "type": "query type",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_create_issue_artifact": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_get_issue_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "artifact_number": "path artifact_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_update_issue_artifact": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "artifact_number": "path artifact_number",
            },
            "body": "application/json",
        },
        "issues_delete_issue_artifact": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "artifact_number": "path artifact_number",
            },
        },
        "issues_add_assignees": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/assignees",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_remove_assignees": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/assignees",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_check_user_can_be_assigned_to_issue": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/assignees/{assignee}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "assignee": "path assignee",
            },
        },
        "issues_list_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_create_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_list_dependencies_blocked_by": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_add_blocked_by_dependency": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_remove_dependency_blocked_by": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by/{issue_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "issue_id": "path issue_id",
            },
        },
        "issues_list_dependencies_blocking": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocking",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_list_events": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/events",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_list_issue_field_values_for_issue": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/issue-field-values",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_add_issue_field_values": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/issue-field-values",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_set_issue_field_values": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/issue-field-values",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_delete_issue_field_value": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/issue-field-values/{issue_field_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "issue_field_id": "path issue_field_id",
            },
        },
        "issues_list_labels_on_issue": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_add_labels": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_set_labels": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_remove_all_labels": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
        },
        "issues_remove_label": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/labels/{name}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "name": "path name",
            },
        },
        "issues_lock": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/lock",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_unlock": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/lock",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
        },
        "issues_get_parent": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/parent",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
        },
        "reactions_list_for_issue": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "content": "query content",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "reactions_create_for_issue": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "reactions_delete_for_issue": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/reactions/{reaction_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "reaction_id": "path reaction_id",
            },
        },
        "issues_list_relates_to": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/relates_to",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_add_relates_to": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/relates_to",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_remove_relates_to": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/relates_to/{issue_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "issue_id": "path issue_id",
            },
        },
        "issues_remove_sub_issue": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/sub_issue",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_list_sub_issues": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/sub_issues",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_add_sub_issue": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/sub_issues",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_reprioritize_sub_issue": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
            },
            "body": "application/json",
        },
        "issues_list_suggestions": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/suggestions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "state": "query state",
                "action": "query action",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_approve_suggestion": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/approve",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "suggestion_id": "path suggestion_id",
            },
        },
        "issues_dismiss_suggestion": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/dismiss",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "suggestion_id": "path suggestion_id",
            },
        },
        "issues_list_events_for_timeline": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/issues/{issue_number}/timeline",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "issue_number": "path issue_number",
                "per_page": "query per_page",
                "page": "query page",
                "exclude": "query exclude",
            },
        },
        "repos_list_deploy_keys": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/keys",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_deploy_key": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/keys",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_deploy_key": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/keys/{key_id}",
            "params": {"owner": "path owner", "repo": "path repo", "key_id": "path key_id"},
        },
        "repos_delete_deploy_key": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/keys/{key_id}",
            "params": {"owner": "path owner", "repo": "path repo", "key_id": "path key_id"},
        },
        "issues_list_labels_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_create_label": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/labels",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issues_get_label": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/labels/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "issues_update_label": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/labels/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
            "body": "application/json",
        },
        "issues_delete_label": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/labels/{name}",
            "params": {"owner": "path owner", "repo": "path repo", "name": "path name"},
        },
        "repos_list_languages": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/languages",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "licenses_get_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/license",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "query ref"},
        },
        "repos_merge_upstream": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/merge-upstream",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_merge": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/merges",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issues_list_milestones": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/milestones",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "issues_create_milestone": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/milestones",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "issues_get_milestone": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/milestones/{milestone_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "milestone_number": "path milestone_number",
            },
        },
        "issues_update_milestone": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/milestones/{milestone_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "milestone_number": "path milestone_number",
            },
            "body": "application/json",
        },
        "issues_delete_milestone": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/milestones/{milestone_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "milestone_number": "path milestone_number",
            },
        },
        "issues_list_labels_for_milestone": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/milestones/{milestone_number}/labels",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "milestone_number": "path milestone_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_repo_notifications_for_authenticated_user": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/notifications",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "all": "query all",
                "is_done": "query is_done",
                "participating": "query participating",
                "since": "query since",
                "before": "query before",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_mark_repo_notifications_as_read": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/notifications",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
            "unsafe": True,
        },
        "repos_get_pages": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_create_pages_site": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pages",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_update_information_about_pages_site": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pages",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_delete_pages_site": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pages",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_list_pages_builds": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages/builds",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_request_pages_build": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pages/builds",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_latest_pages_build": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages/builds/latest",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_pages_build": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages/builds/{build_id}",
            "params": {"owner": "path owner", "repo": "path repo", "build_id": "path build_id"},
        },
        "repos_create_pages_deployment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pages/deployments",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_pages_deployment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pages_deployment_id": "path pages_deployment_id",
            },
        },
        "repos_cancel_pages_deployment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}/cancel",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pages_deployment_id": "path pages_deployment_id",
            },
        },
        "repos_get_pages_health_check": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pages/health",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_list_planning_statuses": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/planning-statuses",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_check_private_vulnerability_reporting": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/private-vulnerability-reporting",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_enable_private_vulnerability_reporting": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/private-vulnerability-reporting",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_disable_private_vulnerability_reporting": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/private-vulnerability-reporting",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_custom_properties_for_repos_get_repository_values": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/properties/values",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_custom_properties_for_repos_create_or_update_repository_values": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/properties/values",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "pulls_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "head": "query head",
                "base": "query base",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_create": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "pulls_list_review_comments_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_get_review_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "pulls_update_review_comment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "pulls_delete_review_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
        },
        "reactions_list_for_pull_request_review_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "content": "query content",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "reactions_create_for_pull_request_review_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "comment_id": "path comment_id"},
            "body": "application/json",
        },
        "reactions_delete_for_pull_request_comment": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions/{reaction_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "comment_id": "path comment_id",
                "reaction_id": "path reaction_id",
            },
        },
        "pulls_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
        },
        "pulls_update": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_list_pull_request_artifacts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/artifacts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "commit_oid": "query commit_oid",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "pulls_get_pull_request_artifact": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "identifier": "path identifier",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "pulls_create_or_update_pull_request_artifact": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "identifier": "path identifier",
            },
            "body": "application/json",
        },
        "pulls_update_pull_request_artifact": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "identifier": "path identifier",
            },
            "body": "application/json",
        },
        "pulls_delete_pull_request_artifact": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "identifier": "path identifier",
            },
        },
        "codespaces_create_with_pr_for_authenticated_user": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/codespaces",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_list_review_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_create_review_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_create_reply_for_review_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "comment_id": "path comment_id",
            },
            "body": "application/json",
        },
        "pulls_list_commits": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/commits",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_request_copilot_code_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/copilot-code-review",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_list_files": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/files",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_check_if_merged": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/merge",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
        },
        "pulls_merge": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/merge",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_merge_async": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/merge-async",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_get_merge_async_result": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/merge-async/{uuid}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "uuid": "path uuid",
            },
        },
        "pulls_list_requested_reviewers": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
        },
        "pulls_request_reviewers": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_remove_requested_reviewers": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_rerequest_reviewers": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers/rerequest",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_list_reviews": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_create_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
        },
        "pulls_get_review": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
            },
        },
        "pulls_update_review": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
            },
            "body": "application/json",
        },
        "pulls_delete_pending_review": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
            },
        },
        "pulls_list_comments_for_review": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pulls_dismiss_review": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/dismissals",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
            },
            "body": "application/json",
        },
        "pulls_submit_review": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
                "review_id": "path review_id",
            },
            "body": "application/json",
        },
        "pulls_update_branch": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/pulls/{pull_number}/update-branch",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_number": "path pull_number",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "repos_get_readme": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/readme",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "query ref"},
        },
        "repos_get_readme_in_directory": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/readme/{dir}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "dir": "path dir",
                "ref": "query ref",
            },
        },
        "repos_list_releases": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_create_release": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_release_asset": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/assets/{asset_id}",
            "params": {"owner": "path owner", "repo": "path repo", "asset_id": "path asset_id"},
        },
        "repos_update_release_asset": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/releases/assets/{asset_id}",
            "params": {"owner": "path owner", "repo": "path repo", "asset_id": "path asset_id"},
            "body": "application/json",
        },
        "repos_delete_release_asset": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/assets/{asset_id}",
            "params": {"owner": "path owner", "repo": "path repo", "asset_id": "path asset_id"},
        },
        "repos_generate_release_notes": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases/generate-notes",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_latest_release": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/latest",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_release_by_tag": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/tags/{tag}",
            "params": {"owner": "path owner", "repo": "path repo", "tag": "path tag"},
        },
        "repos_get_release": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{release_id}",
            "params": {"owner": "path owner", "repo": "path repo", "release_id": "path release_id"},
        },
        "repos_update_release": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/releases/{release_id}",
            "params": {"owner": "path owner", "repo": "path repo", "release_id": "path release_id"},
            "body": "application/json",
        },
        "repos_delete_release": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/{release_id}",
            "params": {"owner": "path owner", "repo": "path repo", "release_id": "path release_id"},
        },
        "repos_list_release_assets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{release_id}/assets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "release_id": "path release_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_upload_release_asset": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases/{release_id}/assets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "release_id": "path release_id",
                "name": "query name",
                "label": "query label",
            },
            "body": "application/octet-stream",
            "server": "https://uploads.github.com",
        },
        "reactions_list_for_release": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/releases/{release_id}/reactions",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "release_id": "path release_id",
                "content": "query content",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "reactions_create_for_release": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/releases/{release_id}/reactions",
            "params": {"owner": "path owner", "repo": "path repo", "release_id": "path release_id"},
            "body": "application/json",
        },
        "reactions_delete_for_release": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/releases/{release_id}/reactions/{reaction_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "release_id": "path release_id",
                "reaction_id": "path reaction_id",
            },
        },
        "repos_get_branch_rules": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rules/branches/{branch}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "branch": "path branch",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_repo_rulesets": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
                "includes_parents": "query includes_parents",
                "targets": "query targets",
            },
        },
        "repos_create_repo_ruleset": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/rulesets",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_repo_rule_suites": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets/rule-suites",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ref": "query ref",
                "time_period": "query time_period",
                "actor_name": "query actor_name",
                "rule_suite_result": "query rule_suite_result",
                "evaluate_status": "query evaluate_status",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_repo_rule_suite": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets/rule-suites/{rule_suite_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "rule_suite_id": "path rule_suite_id",
                "include_metadata": "query include_metadata",
            },
        },
        "repos_get_repo_ruleset": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets/{ruleset_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ruleset_id": "path ruleset_id",
                "includes_parents": "query includes_parents",
            },
        },
        "repos_update_repo_ruleset": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/rulesets/{ruleset_id}",
            "params": {"owner": "path owner", "repo": "path repo", "ruleset_id": "path ruleset_id"},
            "body": "application/json",
        },
        "repos_delete_repo_ruleset": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/rulesets/{ruleset_id}",
            "params": {"owner": "path owner", "repo": "path repo", "ruleset_id": "path ruleset_id"},
        },
        "repos_get_repo_ruleset_history": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets/{ruleset_id}/history",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ruleset_id": "path ruleset_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_repo_ruleset_version": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/rulesets/{ruleset_id}/history/{version_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ruleset_id": "path ruleset_id",
                "version_id": "path version_id",
            },
        },
        "secret_scanning_list_alerts_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/alerts",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "secret_type": "query secret_type",
                "exclude_secret_types": "query exclude_secret_types",
                "exclude_providers": "query exclude_providers",
                "providers": "query providers",
                "resolution": "query resolution",
                "assignee": "query assignee",
                "sort": "query sort",
                "direction": "query direction",
                "page": "query page",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "validity": "query validity",
                "is_publicly_leaked": "query is_publicly_leaked",
                "is_multi_repo": "query is_multi_repo",
                "hide_secret": "query hide_secret",
                "is_bypassed": "query is_bypassed",
                "included_metadata": "query included_metadata",
                "owner_email_hash": "query owner_email_hash",
            },
        },
        "secret_scanning_get_alert": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
                "hide_secret": "query hide_secret",
            },
        },
        "secret_scanning_update_alert": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
            },
            "body": "application/json",
        },
        "secret_scanning_list_locations_for_alert": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}/locations",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "alert_number": "path alert_number",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "secret_scanning_list_repo_custom_patterns": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "state": "query state",
                "push_protection": "query push_protection",
                "dry_run_status": "query dry_run_status",
                "sort": "query sort",
                "direction": "query direction",
                "before": "query before",
                "after": "query after",
            },
        },
        "secret_scanning_bulk_create_repo_custom_patterns": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "secret_scanning_bulk_delete_repo_custom_patterns": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "secret_scanning_bulk_dry_run_repo_custom_patterns": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "secret_scanning_get_bulk_dry_run_repo_custom_patterns": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}",
            "params": {"owner": "path owner", "repo": "path repo", "dry_run_id": "path dry_run_id"},
        },
        "secret_scanning_cancel_bulk_dry_run_repo_custom_patterns": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}",
            "params": {"owner": "path owner", "repo": "path repo", "dry_run_id": "path dry_run_id"},
        },
        "secret_scanning_update_repo_custom_pattern": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/secret-scanning/custom-patterns/{pattern_id}",
            "params": {"owner": "path owner", "repo": "path repo", "pattern_id": "path pattern_id"},
            "body": "application/json",
        },
        "secret_scanning_create_push_protection_bypass": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/secret-scanning/push-protection-bypasses",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "secret_scanning_get_scan_history": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/secret-scanning/scan-history",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "security_advisories_list_repository_advisories": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/security-advisories",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "direction": "query direction",
                "sort": "query sort",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
                "state": "query state",
            },
        },
        "security_advisories_create_repository_advisory": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/security-advisories",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "security_advisories_create_private_vulnerability_report": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/security-advisories/reports",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "security_advisories_get_repository_advisory": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}",
            "params": {"owner": "path owner", "repo": "path repo", "ghsa_id": "path ghsa_id"},
        },
        "security_advisories_update_repository_advisory": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}",
            "params": {"owner": "path owner", "repo": "path repo", "ghsa_id": "path ghsa_id"},
            "body": "application/json",
        },
        "security_advisories_list_repository_advisory_comments": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ghsa_id": "path ghsa_id",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "security_advisories_create_repository_advisory_comment": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments",
            "params": {"owner": "path owner", "repo": "path repo", "ghsa_id": "path ghsa_id"},
            "body": "application/json",
        },
        "security_advisories_get_repository_advisory_comment": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ghsa_id": "path ghsa_id",
                "comment_id": "path comment_id",
            },
        },
        "security_advisories_update_repository_advisory_comment": {
            "method": "PATCH",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "ghsa_id": "path ghsa_id",
                "comment_id": "path comment_id",
            },
            "body": "application/json",
        },
        "security_advisories_create_repository_advisory_cve_request": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/cve",
            "params": {"owner": "path owner", "repo": "path repo", "ghsa_id": "path ghsa_id"},
        },
        "security_advisories_create_fork": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/security-advisories/{ghsa_id}/forks",
            "params": {"owner": "path owner", "repo": "path repo", "ghsa_id": "path ghsa_id"},
        },
        "pull_request_stacks_list": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stacks",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "pull_request": "query pull_request",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "pull_request_stacks_create": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/stacks",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "pull_request_stacks_get": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stacks/{stack_number}",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "stack_number": "path stack_number",
            },
        },
        "pull_request_stacks_add": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/stacks/{stack_number}/add",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "stack_number": "path stack_number",
            },
            "body": "application/json",
        },
        "pull_request_stacks_unstack": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/stacks/{stack_number}/unstack",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "stack_number": "path stack_number",
            },
        },
        "activity_list_stargazers_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stargazers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_get_stargazer_count_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stargazers/count",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "activity_get_stargazer_history_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stargazers/history",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_code_frequency_stats": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stats/code_frequency",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_commit_activity_stats": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stats/commit_activity",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_contributors_stats": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stats/contributors",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_participation_stats": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stats/participation",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_punch_card_stats": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/stats/punch_card",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_create_commit_status": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/statuses/{sha}",
            "params": {"owner": "path owner", "repo": "path repo", "sha": "path sha"},
            "body": "application/json",
        },
        "activity_list_watchers_for_repo": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/subscribers",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_get_repo_subscription": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "activity_set_repo_subscription": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "activity_delete_repo_subscription": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/subscription",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_list_tags": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tags",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_download_tarball_archive": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/tarball/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "repos_list_teams": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/teams",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_get_all_topics": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/topics",
            "params": {
                "owner": "path owner",
                "repo": "path repo",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "repos_replace_all_topics": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/topics",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_get_clones": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/traffic/clones",
            "params": {"owner": "path owner", "repo": "path repo", "per": "query per"},
        },
        "repos_get_top_paths": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/traffic/popular/paths",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_top_referrers": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/traffic/popular/referrers",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_get_views": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/traffic/views",
            "params": {"owner": "path owner", "repo": "path repo", "per": "query per"},
        },
        "repos_transfer": {
            "method": "POST",
            "path": "/repos/{owner}/{repo}/transfer",
            "params": {"owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "repos_check_vulnerability_alerts": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/vulnerability-alerts",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_enable_vulnerability_alerts": {
            "method": "PUT",
            "path": "/repos/{owner}/{repo}/vulnerability-alerts",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_disable_vulnerability_alerts": {
            "method": "DELETE",
            "path": "/repos/{owner}/{repo}/vulnerability-alerts",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "repos_download_zipball_archive": {
            "method": "GET",
            "path": "/repos/{owner}/{repo}/zipball/{ref}",
            "params": {"owner": "path owner", "repo": "path repo", "ref": "path ref"},
        },
        "repos_create_using_template": {
            "method": "POST",
            "path": "/repos/{template_owner}/{template_repo}/generate",
            "params": {
                "template_owner": "path template_owner",
                "template_repo": "path template_repo",
            },
            "body": "application/json",
        },
        "repos_list_public": {
            "method": "GET",
            "path": "/repositories",
            "params": {"since": "query since"},
        },
        "search_code": {
            "method": "GET",
            "path": "/search/code",
            "params": {
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "search_commits": {
            "method": "GET",
            "path": "/search/commits",
            "params": {
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "search_issues_and_pull_requests": {
            "method": "GET",
            "path": "/search/issues",
            "params": {
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
                "advanced_search": "query advanced_search",
                "search_type": "query search_type",
            },
        },
        "search_labels": {
            "method": "GET",
            "path": "/search/labels",
            "params": {
                "repository_id": "query repository_id",
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "search_repos": {
            "method": "GET",
            "path": "/search/repositories",
            "params": {
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "search_topics": {
            "method": "GET",
            "path": "/search/topics",
            "params": {"q": "query q", "per_page": "query per_page", "page": "query page"},
        },
        "search_users": {
            "method": "GET",
            "path": "/search/users",
            "params": {
                "q": "query q",
                "sort": "query sort",
                "order": "query order",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_get_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}",
            "params": {"team_id": "path team_id"},
        },
        "teams_update_legacy": {
            "method": "PATCH",
            "path": "/teams/{team_id}",
            "params": {"team_id": "path team_id"},
            "body": "application/json",
        },
        "teams_delete_legacy": {
            "method": "DELETE",
            "path": "/teams/{team_id}",
            "params": {"team_id": "path team_id"},
        },
        "teams_list_pending_invitations_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/invitations",
            "params": {
                "team_id": "path team_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_list_members_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/members",
            "params": {
                "team_id": "path team_id",
                "role": "query role",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_get_member_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/members/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
        },
        "teams_add_member_legacy": {
            "method": "PUT",
            "path": "/teams/{team_id}/members/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
        },
        "teams_remove_member_legacy": {
            "method": "DELETE",
            "path": "/teams/{team_id}/members/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
        },
        "teams_get_membership_for_user_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/memberships/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
        },
        "teams_add_or_update_membership_for_user_legacy": {
            "method": "PUT",
            "path": "/teams/{team_id}/memberships/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
            "body": "application/json",
        },
        "teams_remove_membership_for_user_legacy": {
            "method": "DELETE",
            "path": "/teams/{team_id}/memberships/{username}",
            "params": {"team_id": "path team_id", "username": "path username"},
        },
        "teams_list_repos_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/repos",
            "params": {
                "team_id": "path team_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "teams_check_permissions_for_repo_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/repos/{owner}/{repo}",
            "params": {"team_id": "path team_id", "owner": "path owner", "repo": "path repo"},
        },
        "teams_add_or_update_repo_permissions_legacy": {
            "method": "PUT",
            "path": "/teams/{team_id}/repos/{owner}/{repo}",
            "params": {"team_id": "path team_id", "owner": "path owner", "repo": "path repo"},
            "body": "application/json",
        },
        "teams_remove_repo_legacy": {
            "method": "DELETE",
            "path": "/teams/{team_id}/repos/{owner}/{repo}",
            "params": {"team_id": "path team_id", "owner": "path owner", "repo": "path repo"},
        },
        "teams_list_child_legacy": {
            "method": "GET",
            "path": "/teams/{team_id}/teams",
            "params": {
                "team_id": "path team_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_get_authenticated": {"method": "GET", "path": "/user"},
        "users_update_authenticated": {
            "method": "PATCH",
            "path": "/user",
            "body": "application/json",
        },
        "users_list_blocked_by_authenticated_user": {
            "method": "GET",
            "path": "/user/blocks",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_check_blocked": {
            "method": "GET",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username"},
        },
        "users_block": {
            "method": "PUT",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username"},
        },
        "users_unblock": {
            "method": "DELETE",
            "path": "/user/blocks/{username}",
            "params": {"username": "path username"},
        },
        "codespaces_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces",
            "params": {
                "per_page": "query per_page",
                "page": "query page",
                "repository_id": "query repository_id",
            },
        },
        "codespaces_create_for_authenticated_user": {
            "method": "POST",
            "path": "/user/codespaces",
            "body": "application/json",
        },
        "codespaces_list_secrets_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/secrets",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "codespaces_get_public_key_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/secrets/public-key",
        },
        "codespaces_get_secret_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/secrets/{secret_name}",
            "params": {"secret_name": "path secret_name"},
        },
        "codespaces_create_or_update_secret_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/codespaces/secrets/{secret_name}",
            "params": {"secret_name": "path secret_name"},
            "body": "application/json",
        },
        "codespaces_delete_secret_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/codespaces/secrets/{secret_name}",
            "params": {"secret_name": "path secret_name"},
        },
        "codespaces_list_repositories_for_secret_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/secrets/{secret_name}/repositories",
            "params": {"secret_name": "path secret_name"},
        },
        "codespaces_set_repositories_for_secret_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/codespaces/secrets/{secret_name}/repositories",
            "params": {"secret_name": "path secret_name"},
            "body": "application/json",
        },
        "codespaces_add_repository_for_secret_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/codespaces/secrets/{secret_name}/repositories/{repository_id}",
            "params": {"secret_name": "path secret_name", "repository_id": "path repository_id"},
        },
        "codespaces_remove_repository_for_secret_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/codespaces/secrets/{secret_name}/repositories/{repository_id}",
            "params": {"secret_name": "path secret_name", "repository_id": "path repository_id"},
        },
        "codespaces_get_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/{codespace_name}",
            "params": {"codespace_name": "path codespace_name"},
        },
        "codespaces_update_for_authenticated_user": {
            "method": "PATCH",
            "path": "/user/codespaces/{codespace_name}",
            "params": {"codespace_name": "path codespace_name"},
            "body": "application/json",
        },
        "codespaces_delete_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/codespaces/{codespace_name}",
            "params": {"codespace_name": "path codespace_name"},
        },
        "codespaces_export_for_authenticated_user": {
            "method": "POST",
            "path": "/user/codespaces/{codespace_name}/exports",
            "params": {"codespace_name": "path codespace_name"},
        },
        "codespaces_get_export_details_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/{codespace_name}/exports/{export_id}",
            "params": {"codespace_name": "path codespace_name", "export_id": "path export_id"},
        },
        "codespaces_codespace_machines_for_authenticated_user": {
            "method": "GET",
            "path": "/user/codespaces/{codespace_name}/machines",
            "params": {"codespace_name": "path codespace_name"},
        },
        "codespaces_publish_for_authenticated_user": {
            "method": "POST",
            "path": "/user/codespaces/{codespace_name}/publish",
            "params": {"codespace_name": "path codespace_name"},
            "body": "application/json",
        },
        "codespaces_start_for_authenticated_user": {
            "method": "POST",
            "path": "/user/codespaces/{codespace_name}/start",
            "params": {"codespace_name": "path codespace_name"},
        },
        "codespaces_stop_for_authenticated_user": {
            "method": "POST",
            "path": "/user/codespaces/{codespace_name}/stop",
            "params": {"codespace_name": "path codespace_name"},
        },
        "packages_list_docker_migration_conflicting_packages_for_authenticated_user": {
            "method": "GET",
            "path": "/user/docker/conflicts",
        },
        "users_set_primary_email_visibility_for_authenticated_user": {
            "method": "PATCH",
            "path": "/user/email/visibility",
            "body": "application/json",
        },
        "users_list_emails_for_authenticated_user": {
            "method": "GET",
            "path": "/user/emails",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_add_email_for_authenticated_user": {
            "method": "POST",
            "path": "/user/emails",
            "body": "application/json",
        },
        "users_delete_email_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/emails",
            "body": "application/json",
        },
        "users_list_followers_for_authenticated_user": {
            "method": "GET",
            "path": "/user/followers",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_list_followed_by_authenticated_user": {
            "method": "GET",
            "path": "/user/following",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_check_person_is_followed_by_authenticated": {
            "method": "GET",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "users_follow": {
            "method": "PUT",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "users_unfollow": {
            "method": "DELETE",
            "path": "/user/following/{username}",
            "params": {"username": "path username"},
        },
        "users_list_gpg_keys_for_authenticated_user": {
            "method": "GET",
            "path": "/user/gpg_keys",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_create_gpg_key_for_authenticated_user": {
            "method": "POST",
            "path": "/user/gpg_keys",
            "body": "application/json",
        },
        "users_get_gpg_key_for_authenticated_user": {
            "method": "GET",
            "path": "/user/gpg_keys/{gpg_key_id}",
            "params": {"gpg_key_id": "path gpg_key_id"},
        },
        "users_delete_gpg_key_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/gpg_keys/{gpg_key_id}",
            "params": {"gpg_key_id": "path gpg_key_id"},
        },
        "apps_list_installations_for_authenticated_user": {
            "method": "GET",
            "path": "/user/installations",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_list_installation_repos_for_authenticated_user": {
            "method": "GET",
            "path": "/user/installations/{installation_id}/repositories",
            "params": {
                "installation_id": "path installation_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "apps_add_repo_to_installation_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/installations/{installation_id}/repositories/{repository_id}",
            "params": {
                "installation_id": "path installation_id",
                "repository_id": "path repository_id",
            },
        },
        "apps_remove_repo_from_installation_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/installations/{installation_id}/repositories/{repository_id}",
            "params": {
                "installation_id": "path installation_id",
                "repository_id": "path repository_id",
            },
        },
        "interactions_get_restrictions_for_authenticated_user": {
            "method": "GET",
            "path": "/user/interaction-limits",
        },
        "interactions_set_restrictions_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/interaction-limits",
            "body": "application/json",
        },
        "interactions_remove_restrictions_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/interaction-limits",
        },
        "users_list_issue_fields_for_authenticated_user": {
            "method": "GET",
            "path": "/user/issue-fields",
        },
        "users_create_issue_field_for_authenticated_user": {
            "method": "POST",
            "path": "/user/issue-fields",
            "body": "application/json",
        },
        "users_update_issue_field_for_authenticated_user": {
            "method": "PATCH",
            "path": "/user/issue-fields/{issue_field_id}",
            "params": {"issue_field_id": "path issue_field_id"},
            "body": "application/json",
        },
        "users_delete_issue_field_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/issue-fields/{issue_field_id}",
            "params": {"issue_field_id": "path issue_field_id"},
        },
        "users_list_issue_types_for_authenticated_user": {
            "method": "GET",
            "path": "/user/issue-types",
        },
        "users_create_issue_type_for_authenticated_user": {
            "method": "POST",
            "path": "/user/issue-types",
            "body": "application/json",
        },
        "users_update_issue_type_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/issue-types/{issue_type_id}",
            "params": {"issue_type_id": "path issue_type_id"},
            "body": "application/json",
        },
        "users_delete_issue_type_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/issue-types/{issue_type_id}",
            "params": {"issue_type_id": "path issue_type_id"},
        },
        "issues_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/issues",
            "params": {
                "filter": "query filter",
                "state": "query state",
                "labels": "query labels",
                "sort": "query sort",
                "direction": "query direction",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_list_public_ssh_keys_for_authenticated_user": {
            "method": "GET",
            "path": "/user/keys",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_create_public_ssh_key_for_authenticated_user": {
            "method": "POST",
            "path": "/user/keys",
            "body": "application/json",
        },
        "users_get_public_ssh_key_for_authenticated_user": {
            "method": "GET",
            "path": "/user/keys/{key_id}",
            "params": {"key_id": "path key_id"},
        },
        "users_delete_public_ssh_key_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/keys/{key_id}",
            "params": {"key_id": "path key_id"},
        },
        "apps_list_subscriptions_for_authenticated_user": {
            "method": "GET",
            "path": "/user/marketplace_purchases",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "apps_list_subscriptions_for_authenticated_user_stubbed": {
            "method": "GET",
            "path": "/user/marketplace_purchases/stubbed",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "orgs_list_memberships_for_authenticated_user": {
            "method": "GET",
            "path": "/user/memberships/orgs",
            "params": {"state": "query state", "per_page": "query per_page", "page": "query page"},
        },
        "orgs_get_membership_for_authenticated_user": {
            "method": "GET",
            "path": "/user/memberships/orgs/{org}",
            "params": {"org": "path org"},
        },
        "orgs_update_membership_for_authenticated_user": {
            "method": "PATCH",
            "path": "/user/memberships/orgs/{org}",
            "params": {"org": "path org"},
            "body": "application/json",
        },
        "migrations_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/migrations",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "migrations_start_for_authenticated_user": {
            "method": "POST",
            "path": "/user/migrations",
            "body": "application/json",
        },
        "migrations_get_status_for_authenticated_user": {
            "method": "GET",
            "path": "/user/migrations/{migration_id}",
            "params": {"migration_id": "path migration_id", "exclude": "query exclude"},
        },
        "migrations_get_archive_for_authenticated_user": {
            "method": "GET",
            "path": "/user/migrations/{migration_id}/archive",
            "params": {"migration_id": "path migration_id"},
        },
        "migrations_delete_archive_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/migrations/{migration_id}/archive",
            "params": {"migration_id": "path migration_id"},
        },
        "migrations_unlock_repo_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/migrations/{migration_id}/repos/{repo_name}/lock",
            "params": {"migration_id": "path migration_id", "repo_name": "path repo_name"},
        },
        "migrations_list_repos_for_authenticated_user": {
            "method": "GET",
            "path": "/user/migrations/{migration_id}/repositories",
            "params": {
                "migration_id": "path migration_id",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/orgs",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "packages_list_packages_for_authenticated_user": {
            "method": "GET",
            "path": "/user/packages",
            "params": {
                "package_type": "query package_type",
                "visibility": "query visibility",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "packages_get_package_for_authenticated_user": {
            "method": "GET",
            "path": "/user/packages/{package_type}/{package_name}",
            "params": {"package_type": "path package_type", "package_name": "path package_name"},
        },
        "packages_delete_package_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/packages/{package_type}/{package_name}",
            "params": {"package_type": "path package_type", "package_name": "path package_name"},
        },
        "packages_restore_package_for_authenticated_user": {
            "method": "POST",
            "path": "/user/packages/{package_type}/{package_name}/restore",
            "params": {
                "package_type": "path package_type",
                "package_name": "path package_name",
                "token": "query token",
            },
        },
        "packages_get_all_package_versions_for_package_owned_by_authenticated_user": {
            "method": "GET",
            "path": "/user/packages/{package_type}/{package_name}/versions",
            "params": {
                "package_type": "path package_type",
                "package_name": "path package_name",
                "page": "query page",
                "per_page": "query per_page",
                "state": "query state",
            },
        },
        "packages_get_package_version_for_authenticated_user": {
            "method": "GET",
            "path": "/user/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_delete_package_version_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_restore_package_version_for_authenticated_user": {
            "method": "POST",
            "path": "/user/packages/{package_type}/{package_name}/versions/{package_version_id}/restore",
            "params": {
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "users_list_public_emails_for_authenticated_user": {
            "method": "GET",
            "path": "/user/public_emails",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "repos_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/repos",
            "params": {
                "visibility": "query visibility",
                "affiliation": "query affiliation",
                "type": "query type",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
                "since": "query since",
                "before": "query before",
            },
        },
        "repos_create_for_authenticated_user": {
            "method": "POST",
            "path": "/user/repos",
            "body": "application/json",
        },
        "repos_list_invitations_for_authenticated_user": {
            "method": "GET",
            "path": "/user/repository_invitations",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "repos_accept_invitation_for_authenticated_user": {
            "method": "PATCH",
            "path": "/user/repository_invitations/{invitation_id}",
            "params": {"invitation_id": "path invitation_id"},
        },
        "repos_decline_invitation_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/repository_invitations/{invitation_id}",
            "params": {"invitation_id": "path invitation_id"},
        },
        "users_list_social_accounts_for_authenticated_user": {
            "method": "GET",
            "path": "/user/social_accounts",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_add_social_account_for_authenticated_user": {
            "method": "POST",
            "path": "/user/social_accounts",
            "body": "application/json",
        },
        "users_delete_social_account_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/social_accounts",
            "body": "application/json",
        },
        "users_list_ssh_signing_keys_for_authenticated_user": {
            "method": "GET",
            "path": "/user/ssh_signing_keys",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_create_ssh_signing_key_for_authenticated_user": {
            "method": "POST",
            "path": "/user/ssh_signing_keys",
            "body": "application/json",
        },
        "users_get_ssh_signing_key_for_authenticated_user": {
            "method": "GET",
            "path": "/user/ssh_signing_keys/{ssh_signing_key_id}",
            "params": {"ssh_signing_key_id": "path ssh_signing_key_id"},
        },
        "users_delete_ssh_signing_key_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/ssh_signing_keys/{ssh_signing_key_id}",
            "params": {"ssh_signing_key_id": "path ssh_signing_key_id"},
        },
        "activity_list_repos_starred_by_authenticated_user": {
            "method": "GET",
            "path": "/user/starred",
            "params": {
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_check_repo_is_starred_by_authenticated_user": {
            "method": "GET",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "activity_star_repo_for_authenticated_user": {
            "method": "PUT",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "activity_unstar_repo_for_authenticated_user": {
            "method": "DELETE",
            "path": "/user/starred/{owner}/{repo}",
            "params": {"owner": "path owner", "repo": "path repo"},
        },
        "activity_list_watched_repos_for_authenticated_user": {
            "method": "GET",
            "path": "/user/subscriptions",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "teams_list_for_authenticated_user": {
            "method": "GET",
            "path": "/user/teams",
            "params": {"per_page": "query per_page", "page": "query page"},
        },
        "users_get_by_id": {
            "method": "GET",
            "path": "/user/{account_id}",
            "params": {"account_id": "path account_id"},
        },
        "projects_create_draft_item_for_authenticated_user": {
            "method": "POST",
            "path": "/user/{user_id}/projectsV2/{project_number}/drafts",
            "params": {"user_id": "path user_id", "project_number": "path project_number"},
            "body": "application/json",
        },
        "users_list": {
            "method": "GET",
            "path": "/users",
            "params": {"since": "query since", "per_page": "query per_page"},
        },
        "projects_create_view_for_user": {
            "method": "POST",
            "path": "/users/{user_id}/projectsV2/{project_number}/views",
            "params": {"user_id": "path user_id", "project_number": "path project_number"},
            "body": "application/json",
        },
        "users_get_by_username": {
            "method": "GET",
            "path": "/users/{username}",
            "params": {"username": "path username"},
        },
        "users_list_attestations_bulk": {
            "method": "POST",
            "path": "/users/{username}/attestations/bulk-list",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
            "body": "application/json",
        },
        "users_delete_attestations_bulk": {
            "method": "POST",
            "path": "/users/{username}/attestations/delete-request",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "users_delete_attestations_by_subject_digest": {
            "method": "DELETE",
            "path": "/users/{username}/attestations/digest/{subject_digest}",
            "params": {"username": "path username", "subject_digest": "path subject_digest"},
        },
        "users_delete_attestations_by_id": {
            "method": "DELETE",
            "path": "/users/{username}/attestations/{attestation_id}",
            "params": {"username": "path username", "attestation_id": "path attestation_id"},
        },
        "users_list_attestations": {
            "method": "GET",
            "path": "/users/{username}/attestations/{subject_digest}",
            "params": {
                "username": "path username",
                "subject_digest": "path subject_digest",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
                "predicate_type": "query predicate_type",
            },
        },
        "copilot_spaces_list_for_user": {
            "method": "GET",
            "path": "/users/{username}/copilot-spaces",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "copilot_spaces_create_for_user": {
            "method": "POST",
            "path": "/users/{username}/copilot-spaces",
            "params": {"username": "path username"},
            "body": "application/json",
        },
        "copilot_spaces_get_for_user": {
            "method": "GET",
            "path": "/users/{username}/copilot-spaces/{space_number}",
            "params": {"username": "path username", "space_number": "path space_number"},
        },
        "copilot_spaces_update_for_user": {
            "method": "PUT",
            "path": "/users/{username}/copilot-spaces/{space_number}",
            "params": {"username": "path username", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_delete_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/copilot-spaces/{space_number}",
            "params": {"username": "path username", "space_number": "path space_number"},
        },
        "copilot_spaces_list_collaborators_for_user": {
            "method": "GET",
            "path": "/users/{username}/copilot-spaces/{space_number}/collaborators",
            "params": {"username": "path username", "space_number": "path space_number"},
        },
        "copilot_spaces_add_collaborator_for_user": {
            "method": "POST",
            "path": "/users/{username}/copilot-spaces/{space_number}/collaborators",
            "params": {"username": "path username", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_update_collaborator_for_user": {
            "method": "PUT",
            "path": "/users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}",
            "params": {
                "username": "path username",
                "space_number": "path space_number",
                "actor_type": "path actor_type",
                "actor_identifier": "path actor_identifier",
            },
            "body": "application/json",
        },
        "copilot_spaces_remove_collaborator_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}",
            "params": {
                "username": "path username",
                "space_number": "path space_number",
                "actor_type": "path actor_type",
                "actor_identifier": "path actor_identifier",
            },
        },
        "copilot_spaces_list_resources_for_user": {
            "method": "GET",
            "path": "/users/{username}/copilot-spaces/{space_number}/resources",
            "params": {"username": "path username", "space_number": "path space_number"},
        },
        "copilot_spaces_create_resource_for_user": {
            "method": "POST",
            "path": "/users/{username}/copilot-spaces/{space_number}/resources",
            "params": {"username": "path username", "space_number": "path space_number"},
            "body": "application/json",
        },
        "copilot_spaces_get_resource_for_user": {
            "method": "GET",
            "path": "/users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "username": "path username",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
        },
        "copilot_spaces_update_resource_for_user": {
            "method": "PUT",
            "path": "/users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "username": "path username",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
            "body": "application/json",
        },
        "copilot_spaces_delete_resource_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}",
            "params": {
                "username": "path username",
                "space_number": "path space_number",
                "space_resource_id": "path space_resource_id",
            },
        },
        "packages_list_docker_migration_conflicting_packages_for_user": {
            "method": "GET",
            "path": "/users/{username}/docker/conflicts",
            "params": {"username": "path username"},
        },
        "activity_list_events_for_authenticated_user": {
            "method": "GET",
            "path": "/users/{username}/events",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_org_events_for_authenticated_user": {
            "method": "GET",
            "path": "/users/{username}/events/orgs/{org}",
            "params": {
                "username": "path username",
                "org": "path org",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_public_events_for_user": {
            "method": "GET",
            "path": "/users/{username}/events/public",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_list_followers_for_user": {
            "method": "GET",
            "path": "/users/{username}/followers",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_list_following_for_user": {
            "method": "GET",
            "path": "/users/{username}/following",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_check_following_for_user": {
            "method": "GET",
            "path": "/users/{username}/following/{target_user}",
            "params": {"username": "path username", "target_user": "path target_user"},
        },
        "gists_list_for_user": {
            "method": "GET",
            "path": "/users/{username}/gists",
            "params": {
                "username": "path username",
                "since": "query since",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_list_gpg_keys_for_user": {
            "method": "GET",
            "path": "/users/{username}/gpg_keys",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_get_context_for_user": {
            "method": "GET",
            "path": "/users/{username}/hovercard",
            "params": {
                "username": "path username",
                "subject_type": "query subject_type",
                "subject_id": "query subject_id",
            },
        },
        "apps_get_user_installation": {
            "method": "GET",
            "path": "/users/{username}/installation",
            "params": {"username": "path username", "client_id": "query client_id"},
        },
        "users_list_public_keys_for_user": {
            "method": "GET",
            "path": "/users/{username}/keys",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "orgs_list_for_user": {
            "method": "GET",
            "path": "/users/{username}/orgs",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "packages_list_packages_for_user": {
            "method": "GET",
            "path": "/users/{username}/packages",
            "params": {
                "username": "path username",
                "package_type": "query package_type",
                "visibility": "query visibility",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "packages_get_package_for_user": {
            "method": "GET",
            "path": "/users/{username}/packages/{package_type}/{package_name}",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
            },
        },
        "packages_delete_package_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/packages/{package_type}/{package_name}",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
            },
        },
        "packages_restore_package_for_user": {
            "method": "POST",
            "path": "/users/{username}/packages/{package_type}/{package_name}/restore",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "token": "query token",
            },
        },
        "packages_get_all_package_versions_for_package_owned_by_user": {
            "method": "GET",
            "path": "/users/{username}/packages/{package_type}/{package_name}/versions",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
            },
        },
        "packages_get_package_version_for_user": {
            "method": "GET",
            "path": "/users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_delete_package_version_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "packages_restore_package_version_for_user": {
            "method": "POST",
            "path": "/users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore",
            "params": {
                "username": "path username",
                "package_type": "path package_type",
                "package_name": "path package_name",
                "package_version_id": "path package_version_id",
            },
        },
        "projects_list_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2",
            "params": {
                "username": "path username",
                "q": "query q",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "projects_get_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}",
            "params": {"username": "path username", "project_number": "path project_number"},
        },
        "projects_list_fields_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}/fields",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "per_page": "query per_page",
                "before": "query before",
                "after": "query after",
            },
        },
        "projects_add_field_for_user": {
            "method": "POST",
            "path": "/users/{username}/projectsV2/{project_number}/fields",
            "params": {"username": "path username", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_get_field_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}/fields/{field_id}",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "field_id": "path field_id",
            },
        },
        "projects_list_items_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}/items",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
                "q": "query q",
                "fields": "query fields",
            },
        },
        "projects_add_item_for_user": {
            "method": "POST",
            "path": "/users/{username}/projectsV2/{project_number}/items",
            "params": {"username": "path username", "project_number": "path project_number"},
            "body": "application/json",
        },
        "projects_get_user_item": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "item_id": "path item_id",
                "fields": "query fields",
            },
        },
        "projects_update_item_for_user": {
            "method": "PATCH",
            "path": "/users/{username}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "item_id": "path item_id",
            },
            "body": "application/json",
        },
        "projects_delete_item_for_user": {
            "method": "DELETE",
            "path": "/users/{username}/projectsV2/{project_number}/items/{item_id}",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "item_id": "path item_id",
            },
        },
        "projects_list_view_items_for_user": {
            "method": "GET",
            "path": "/users/{username}/projectsV2/{project_number}/views/{view_number}/items",
            "params": {
                "username": "path username",
                "project_number": "path project_number",
                "view_number": "path view_number",
                "fields": "query fields",
                "before": "query before",
                "after": "query after",
                "per_page": "query per_page",
            },
        },
        "activity_list_received_events_for_user": {
            "method": "GET",
            "path": "/users/{username}/received_events",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_received_public_events_for_user": {
            "method": "GET",
            "path": "/users/{username}/received_events/public",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "repos_list_for_user": {
            "method": "GET",
            "path": "/users/{username}/repos",
            "params": {
                "username": "path username",
                "type": "query type",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "billing_get_github_billing_ai_credit_usage_report_user": {
            "method": "GET",
            "path": "/users/{username}/settings/billing/ai_credit/usage",
            "params": {
                "username": "path username",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "model": "query model",
                "product": "query product",
            },
        },
        "billing_get_github_billing_premium_request_usage_report_user": {
            "method": "GET",
            "path": "/users/{username}/settings/billing/premium_request/usage",
            "params": {
                "username": "path username",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "model": "query model",
                "product": "query product",
            },
        },
        "billing_get_github_billing_usage_report_user": {
            "method": "GET",
            "path": "/users/{username}/settings/billing/usage",
            "params": {
                "username": "path username",
                "year": "query year",
                "month": "query month",
                "day": "query day",
            },
        },
        "billing_get_github_billing_usage_summary_report_user": {
            "method": "GET",
            "path": "/users/{username}/settings/billing/usage/summary",
            "params": {
                "username": "path username",
                "year": "query year",
                "month": "query month",
                "day": "query day",
                "repository": "query repository",
                "product": "query product",
                "sku": "query sku",
            },
        },
        "users_list_social_accounts_for_user": {
            "method": "GET",
            "path": "/users/{username}/social_accounts",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "users_list_ssh_signing_keys_for_user": {
            "method": "GET",
            "path": "/users/{username}/ssh_signing_keys",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_repos_starred_by_user": {
            "method": "GET",
            "path": "/users/{username}/starred",
            "params": {
                "username": "path username",
                "sort": "query sort",
                "direction": "query direction",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "activity_list_repos_watched_by_user": {
            "method": "GET",
            "path": "/users/{username}/subscriptions",
            "params": {
                "username": "path username",
                "per_page": "query per_page",
                "page": "query page",
            },
        },
        "meta_get_all_versions": {"method": "GET", "path": "/versions"},
        "meta_get_zen": {"method": "GET", "path": "/zen"},
    }

    graphql_path: ClassVar[str] = "/graphql"

    @capability(read_only=True)
    def meta_root(self) -> Any:
        """GitHub API Root.

        `GET /`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_list_global_advisories(
        self,
        ghsa_id: str | None = None,
        type: str | None = None,
        cve_id: str | None = None,
        ecosystem: str | None = None,
        severity: str | None = None,
        cwes: str | list[str] | None = None,
        is_withdrawn: bool | None = None,
        affects: str | list[str] | None = None,
        published: str | None = None,
        updated: str | None = None,
        modified: str | None = None,
        epss_percentage: str | None = None,
        epss_percentile: str | None = None,
        before: str | None = None,
        after: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        sort: str | None = None,
    ) -> Any:
        """List global security advisories.

        `GET /advisories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_get_global_advisory(self, ghsa_id: str) -> Any:
        """Get a global security advisory.

        `GET /advisories/{ghsa_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_automations(
        self, page: int | None = None, per_page: int | None = None, type: str | None = None
    ) -> Any:
        """List automations for user.

        `GET /agents/automations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_repo_automation_tags(
        self, owner: str, repo: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List automation tags in a repository.

        `GET /agents/repos/{owner}/{repo}/automation-tags`
        """
        raise NotImplementedError

    @capability()
    def agent_automations_create_repo_automation_tag(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create an automation tag in a repository.

        `POST /agents/repos/{owner}/{repo}/automation-tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_get_repo_automation_tag(self, owner: str, repo: str, tag_id: str) -> Any:
        """Get an automation tag in a repository.

        `GET /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`
        """
        raise NotImplementedError

    @capability()
    def agent_automations_update_repo_automation_tag(
        self, owner: str, repo: str, tag_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an automation tag in a repository.

        `PATCH /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_automations_delete_repo_automation_tag(
        self, owner: str, repo: str, tag_id: str, expected_tag_version: str
    ) -> Any:
        """Delete an automation tag in a repository.

        `DELETE /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_repo_automations(
        self,
        owner: str,
        repo: str,
        page: int | None = None,
        per_page: int | None = None,
        type: str | None = None,
        tag_id: str | None = None,
        is_tag_membership_included: bool | None = None,
    ) -> Any:
        """List automations for a repository.

        `GET /agents/repos/{owner}/{repo}/automations`
        """
        raise NotImplementedError

    @capability()
    def agent_automations_create_repo_automation(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create an automation for a repository.

        `POST /agents/repos/{owner}/{repo}/automations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_available_repo_automation_tools(self, owner: str, repo: str) -> Any:
        """List available automation tools for a repository.

        `GET /agents/repos/{owner}/{repo}/automations/available-tools`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_available_repo_automation_triggers(
        self, owner: str, repo: str
    ) -> Any:
        """List available automation triggers for a repository.

        `GET /agents/repos/{owner}/{repo}/automations/available-triggers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_get_repo_automation_configuration(self, owner: str, repo: str) -> Any:
        """Get repository automation configuration.

        `GET /agents/repos/{owner}/{repo}/automations/configuration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_get_repo_automation(
        self,
        owner: str,
        repo: str,
        automation_id: str,
        is_tag_membership_included: bool | None = None,
    ) -> Any:
        """Get an automation.

        `GET /agents/repos/{owner}/{repo}/automations/{automation_id}`
        """
        raise NotImplementedError

    @capability()
    def agent_automations_edit_repo_automation(
        self, owner: str, repo: str, automation_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an automation.

        `PATCH /agents/repos/{owner}/{repo}/automations/{automation_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_automations_delete_repo_automation(
        self, owner: str, repo: str, automation_id: str
    ) -> Any:
        """Delete an automation.

        `DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_automation_revisions(
        self,
        owner: str,
        repo: str,
        automation_id: str,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List revisions for an automation.

        `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_get_automation_revision(
        self, owner: str, repo: str, automation_id: str, revision_id: str
    ) -> Any:
        """Get an automation revision.

        `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions/{revision_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_automations_attach_automation_tag(
        self, owner: str, repo: str, automation_id: str, tag_id: str, body: dict[str, Any]
    ) -> Any:
        """Attach an automation tag.

        `PUT /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_automations_detach_automation_tag(
        self,
        owner: str,
        repo: str,
        automation_id: str,
        tag_id: str,
        expected_tag_membership_version: str,
    ) -> Any:
        """Detach an automation tag.

        `DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_automations_list_repo_automation_tasks(
        self,
        owner: str,
        repo: str,
        automation_id: str,
        per_page: int | None = None,
        page: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        state: str | None = None,
        is_archived: bool | None = None,
    ) -> Any:
        """List tasks for an automation in a repository.

        `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks`
        """
        raise NotImplementedError

    @capability()
    def agent_automations_create_repo_automation_task(
        self, owner: str, repo: str, automation_id: str, body: dict[str, Any]
    ) -> Any:
        """Run an automation.

        `POST /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_merge_get_agent_merge_enrollment(
        self, owner: str, repo: str, pull_number: int
    ) -> Any:
        """Get Agent Merge configuration for a pull request.

        `GET /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_merge_put_agent_merge_enrollment(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any]
    ) -> Any:
        """Update Agent Merge configuration for a pull request.

        `PUT /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agent_merge_delete_agent_merge_enrollment(
        self, owner: str, repo: str, pull_number: int
    ) -> Any:
        """Disable Agent Merge for a pull request.

        `DELETE /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_tasks_list_tasks_for_repo(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        page: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        state: str | None = None,
        is_archived: bool | None = None,
        since: str | None = None,
        creator_id: list[int] | None = None,
    ) -> Any:
        """List tasks for repository.

        `GET /agents/repos/{owner}/{repo}/tasks`
        """
        raise NotImplementedError

    @capability()
    def agent_tasks_create_task_in_repo(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Start a task.

        `POST /agents/repos/{owner}/{repo}/tasks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_tasks_get_task_by_repo_and_id(self, owner: str, repo: str, task_id: str) -> Any:
        """Get a task by repo.

        `GET /agents/repos/{owner}/{repo}/tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_tasks_list_tasks(
        self,
        per_page: int | None = None,
        page: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        state: str | None = None,
        is_archived: bool | None = None,
        since: str | None = None,
    ) -> Any:
        """List tasks.

        `GET /agents/tasks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agent_tasks_get_task_by_id(self, task_id: str) -> Any:
        """Get a task by ID.

        `GET /agents/tasks/{task_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_authenticated(self, client_id: str | None = None) -> Any:
        """Get the authenticated app.

        `GET /app`
        """
        raise NotImplementedError

    @capability()
    def apps_create_from_manifest(self, code: str) -> Any:
        """Create a GitHub App from a manifest.

        `POST /app-manifests/{code}/conversions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_webhook_config_for_app(self) -> Any:
        """Get a webhook configuration for an app.

        `GET /app/hook/config`
        """
        raise NotImplementedError

    @capability()
    def apps_update_webhook_config_for_app(self, body: dict[str, Any]) -> Any:
        """Update a webhook configuration for an app.

        `PATCH /app/hook/config`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_webhook_deliveries(
        self, per_page: int | None = None, cursor: str | None = None, status: str | None = None
    ) -> Any:
        """List deliveries for an app webhook.

        `GET /app/hook/deliveries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_webhook_delivery(self, delivery_id: int) -> Any:
        """Get a delivery for an app webhook.

        `GET /app/hook/deliveries/{delivery_id}`
        """
        raise NotImplementedError

    @capability()
    def apps_redeliver_webhook_delivery(self, delivery_id: int) -> Any:
        """Redeliver a delivery for an app webhook.

        `POST /app/hook/deliveries/{delivery_id}/attempts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_installation_requests_for_authenticated_app(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List installation requests for the authenticated app.

        `GET /app/installation-requests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_installations(
        self,
        per_page: int | None = None,
        page: int | None = None,
        since: str | None = None,
        outdated: str | None = None,
    ) -> Any:
        """List installations for the authenticated app.

        `GET /app/installations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_installation(self, installation_id: int) -> Any:
        """Get an installation for the authenticated app.

        `GET /app/installations/{installation_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_delete_installation(self, installation_id: int) -> Any:
        """Delete an installation for the authenticated app.

        `DELETE /app/installations/{installation_id}`
        """
        raise NotImplementedError

    @capability()
    def apps_create_installation_access_token(
        self, installation_id: int, client_id: str | None = None, body: dict[str, Any] | None = None
    ) -> Any:
        """Create an installation access token for an app.

        `POST /app/installations/{installation_id}/access_tokens`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_suspend_installation(self, installation_id: int) -> Any:
        """Suspend an app installation.

        `PUT /app/installations/{installation_id}/suspended`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_unsuspend_installation(self, installation_id: int) -> Any:
        """Unsuspend an app installation.

        `DELETE /app/installations/{installation_id}/suspended`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_delete_authorization(self, client_id: str, body: dict[str, Any]) -> Any:
        """Delete an app authorization.

        `DELETE /applications/{client_id}/grant`
        """
        raise NotImplementedError

    @capability()
    def apps_check_token(self, client_id: str, body: dict[str, Any]) -> Any:
        """Check a token.

        `POST /applications/{client_id}/token`
        """
        raise NotImplementedError

    @capability()
    def apps_reset_token(self, client_id: str, body: dict[str, Any]) -> Any:
        """Reset a token.

        `PATCH /applications/{client_id}/token`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_delete_token(self, client_id: str, body: dict[str, Any]) -> Any:
        """Delete an app token.

        `DELETE /applications/{client_id}/token`
        """
        raise NotImplementedError

    @capability()
    def apps_scope_token(self, client_id: str, body: dict[str, Any]) -> Any:
        """Create a scoped access token.

        `POST /applications/{client_id}/token/scoped`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_by_slug(self, app_slug: str) -> Any:
        """Get an app.

        `GET /apps/{app_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_get_an_assignment(self, assignment_id: int) -> Any:
        """Closed - Get an assignment. Deprecated.

        `GET /assignments/{assignment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_list_accepted_assignments_for_an_assignment(self, assignment_id: int) -> Any:
        """Closed - List accepted assignments for an assignment. Deprecated.

        `GET /assignments/{assignment_id}/accepted_assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_get_assignment_grades(self, assignment_id: int) -> Any:
        """Closed - Get assignment grades. Deprecated.

        `GET /assignments/{assignment_id}/grades`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_list_classrooms(self) -> Any:
        """Closed - List classrooms. Deprecated.

        `GET /classrooms`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_get_a_classroom(self, classroom_id: int) -> Any:
        """Closed - Get a classroom. Deprecated.

        `GET /classrooms/{classroom_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classroom_list_assignments_for_a_classroom(self, classroom_id: int) -> Any:
        """Closed - List assignments for a classroom. Deprecated.

        `GET /classrooms/{classroom_id}/assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codes_of_conduct_get_all_codes_of_conduct(self) -> Any:
        """Get all codes of conduct.

        `GET /codes_of_conduct`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codes_of_conduct_get_conduct_code(self, key: str) -> Any:
        """Get a code of conduct.

        `GET /codes_of_conduct/{key}`
        """
        raise NotImplementedError

    @capability()
    def credentials_revoke(self, body: dict[str, Any]) -> Any:
        """Revoke a list of credentials.

        `POST /credentials/revoke`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def emojis_get(self) -> Any:
        """Get emojis.

        `GET /emojis`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_retention_limit_for_enterprise(self, enterprise: str) -> Any:
        """Get GitHub Actions cache retention limit for an enterprise.

        `GET /enterprises/{enterprise}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_retention_limit_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache retention limit for an enterprise.

        `PUT /enterprises/{enterprise}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_storage_limit_for_enterprise(self, enterprise: str) -> Any:
        """Get GitHub Actions cache storage limit for an enterprise.

        `GET /enterprises/{enterprise}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_storage_limit_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache storage limit for an enterprise.

        `PUT /enterprises/{enterprise}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def oidc_list_oidc_custom_property_inclusions_for_enterprise(self, enterprise: str) -> Any:
        """List OIDC custom property inclusions for an enterprise.

        `GET /enterprises/{enterprise}/actions/oidc/customization/properties/repo`
        """
        raise NotImplementedError

    @capability()
    def oidc_create_oidc_custom_property_inclusion_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Create an OIDC custom property inclusion for an enterprise.

        `POST /enterprises/{enterprise}/actions/oidc/customization/properties/repo`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def oidc_delete_oidc_custom_property_inclusion_for_enterprise(
        self, enterprise: str, custom_property_name: str
    ) -> Any:
        """Delete an OIDC custom property inclusion for an enterprise.

        `DELETE /enterprises/{enterprise}/actions/oidc/customization/properties/repo/{custom_property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_configurations_for_enterprise(
        self,
        enterprise: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """Get code security configurations for an enterprise.

        `GET /enterprises/{enterprise}/code-security/configurations`
        """
        raise NotImplementedError

    @capability()
    def code_security_create_configuration_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Create a code security configuration for an enterprise.

        `POST /enterprises/{enterprise}/code-security/configurations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_default_configurations_for_enterprise(self, enterprise: str) -> Any:
        """Get default code security configurations for an enterprise.

        `GET /enterprises/{enterprise}/code-security/configurations/defaults`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_single_configuration_for_enterprise(
        self, enterprise: str, configuration_id: int
    ) -> Any:
        """Retrieve a code security configuration of an enterprise.

        `GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability()
    def code_security_update_enterprise_configuration(
        self, enterprise: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a custom code security configuration for an enterprise.

        `PATCH /enterprises/{enterprise}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_security_delete_configuration_for_enterprise(
        self, enterprise: str, configuration_id: int
    ) -> Any:
        """Delete a code security configuration for an enterprise.

        `DELETE /enterprises/{enterprise}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability()
    def code_security_attach_enterprise_configuration(
        self, enterprise: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Attach an enterprise configuration to repositories.

        `POST /enterprises/{enterprise}/code-security/configurations/{configuration_id}/attach`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_security_set_configuration_as_default_for_enterprise(
        self, enterprise: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Set a code security configuration as a default for an enterprise.

        `PUT /enterprises/{enterprise}/code-security/configurations/{configuration_id}/defaults`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_repositories_for_enterprise_configuration(
        self,
        enterprise: str,
        configuration_id: int,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        status: str | None = None,
    ) -> Any:
        """Get repositories associated with an enterprise code security configuration.

        `GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_enterprise_one_day_usage_metrics(self, enterprise: str, day: str) -> Any:
        """Get Copilot enterprise usage metrics for a specific day.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_enterprise_usage_metrics(self, enterprise: str) -> Any:
        """Get Copilot enterprise usage metrics.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-28-day/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_enterprise_repos_one_day_report(self, enterprise: str, day: str) -> Any:
        """Get Copilot enterprise repository report for a specific day.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/repos-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_enterprise_user_teams_one_day_report(
        self, enterprise: str, day: str
    ) -> Any:
        """Get Copilot enterprise user-teams report for a specific day.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/user-teams-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_users_one_day_usage_metrics(self, enterprise: str, day: str) -> Any:
        """Get Copilot users usage metrics for a specific day.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/users-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_users_usage_metrics(self, enterprise: str) -> Any:
        """Get Copilot users usage metrics.

        `GET /enterprises/{enterprise}/copilot/metrics/reports/users-28-day/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_enterprise_code_review_policy(self, enterprise: str) -> Any:
        """Get the Copilot code review policy for an enterprise.

        `GET /enterprises/{enterprise}/copilot/policies/code-review`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_enterprise_code_review_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set the Copilot code review policy for an enterprise.

        `PUT /enterprises/{enterprise}/copilot/policies/code-review`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_enterprise_coding_agent_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set the coding agent policy for an enterprise.

        `PUT /enterprises/{enterprise}/copilot/policies/coding_agent`
        """
        raise NotImplementedError

    @capability()
    def copilot_add_organizations_to_enterprise_coding_agent_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Add organizations to the enterprise coding agent policy.

        `POST /enterprises/{enterprise}/copilot/policies/coding_agent/organizations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_remove_organizations_from_enterprise_coding_agent_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Remove organizations from the enterprise coding agent policy.

        `DELETE /enterprises/{enterprise}/copilot/policies/coding_agent/organizations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_enterprise_copilot_in_the_cloud_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set the Copilot in the cloud policy for an enterprise.

        `PUT /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud`
        """
        raise NotImplementedError

    @capability()
    def copilot_add_organizations_to_enterprise_copilot_in_the_cloud_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Add organizations to the enterprise Copilot in the cloud policy.

        `POST /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_remove_organizations_from_enterprise_copilot_in_the_cloud_policy(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Remove organizations from the enterprise Copilot in the cloud policy.

        `DELETE /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_alerts_for_enterprise(
        self,
        enterprise: str,
        classification: str | None = None,
        state: str | None = None,
        severity: str | None = None,
        ecosystem: str | None = None,
        package: str | None = None,
        epss_percentage: str | None = None,
        has: str | list[str] | None = None,
        assignee: str | None = None,
        scope: str | None = None,
        relationship: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Dependabot alerts for an enterprise.

        `GET /enterprises/{enterprise}/dependabot/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_repository_access_for_enterprise(
        self, enterprise: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """Lists the repositories Dependabot can access in an enterprise.

        `GET /enterprises/{enterprise}/dependabot/repository-access`
        """
        raise NotImplementedError

    @capability()
    def dependabot_update_repository_access_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Updates Dependabot's repository access list for an enterprise.

        `PATCH /enterprises/{enterprise}/dependabot/repository-access`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_set_repository_access_default_level_for_enterprise(
        self, enterprise: str, body: dict[str, Any]
    ) -> Any:
        """Set the default repository access level for Dependabot in an enterprise.

        `PUT /enterprises/{enterprise}/dependabot/repository-access/default-level`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_public_events(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public events.

        `GET /events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_feeds(self) -> Any:
        """Get feeds.

        `GET /feeds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list(
        self, since: str | None = None, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List gists for the authenticated user.

        `GET /gists`
        """
        raise NotImplementedError

    @capability()
    def gists_create(self, body: dict[str, Any]) -> Any:
        """Create a gist.

        `POST /gists`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_public(
        self, since: str | None = None, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public gists.

        `GET /gists/public`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_starred(
        self, since: str | None = None, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List starred gists.

        `GET /gists/starred`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_get(self, gist_id: str) -> Any:
        """Get a gist.

        `GET /gists/{gist_id}`
        """
        raise NotImplementedError

    @capability()
    def gists_update(self, gist_id: str, body: dict[str, Any]) -> Any:
        """Update a gist.

        `PATCH /gists/{gist_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def gists_delete(self, gist_id: str) -> Any:
        """Delete a gist.

        `DELETE /gists/{gist_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_comments(
        self, gist_id: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List gist comments.

        `GET /gists/{gist_id}/comments`
        """
        raise NotImplementedError

    @capability()
    def gists_create_comment(self, gist_id: str, body: dict[str, Any]) -> Any:
        """Create a gist comment.

        `POST /gists/{gist_id}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_get_comment(self, gist_id: str, comment_id: int) -> Any:
        """Get a gist comment.

        `GET /gists/{gist_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def gists_update_comment(self, gist_id: str, comment_id: int, body: dict[str, Any]) -> Any:
        """Update a gist comment.

        `PATCH /gists/{gist_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def gists_delete_comment(self, gist_id: str, comment_id: int) -> Any:
        """Delete a gist comment.

        `DELETE /gists/{gist_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_commits(
        self, gist_id: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List gist commits.

        `GET /gists/{gist_id}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_forks(
        self, gist_id: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List gist forks.

        `GET /gists/{gist_id}/forks`
        """
        raise NotImplementedError

    @capability()
    def gists_fork(self, gist_id: str) -> Any:
        """Fork a gist.

        `POST /gists/{gist_id}/forks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_check_is_starred(self, gist_id: str) -> Any:
        """Check if a gist is starred.

        `GET /gists/{gist_id}/star`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def gists_star(self, gist_id: str) -> Any:
        """Star a gist.

        `PUT /gists/{gist_id}/star`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def gists_unstar(self, gist_id: str) -> Any:
        """Unstar a gist.

        `DELETE /gists/{gist_id}/star`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_get_revision(self, gist_id: str, sha: str) -> Any:
        """Get a gist revision.

        `GET /gists/{gist_id}/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gitignore_get_all_templates(self) -> Any:
        """Get all gitignore templates.

        `GET /gitignore/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gitignore_get_template(self, name: str) -> Any:
        """Get a gitignore template.

        `GET /gitignore/templates/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_repos_accessible_to_installation(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories accessible to the app installation.

        `GET /installation/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_revoke_installation_access_token(self) -> Any:
        """Revoke an installation access token.

        `DELETE /installation/token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list(
        self,
        filter: str | None = None,
        state: str | None = None,
        labels: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        collab: bool | None = None,
        orgs: bool | None = None,
        owned: bool | None = None,
        pulls: bool | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issues assigned to the authenticated user.

        `GET /issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def licenses_get_all_commonly_used(
        self, featured: bool | None = None, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """Get all commonly used licenses.

        `GET /licenses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def licenses_get(self, license: str) -> Any:
        """Get a license.

        `GET /licenses/{license}`
        """
        raise NotImplementedError

    @capability()
    def markdown_render(self, body: dict[str, Any]) -> Any:
        """Render a Markdown document.

        `POST /markdown`
        """
        raise NotImplementedError

    @capability()
    def markdown_render_raw(self, body: bytes | str | None = None) -> Any:
        """Render a Markdown document in raw mode.

        `POST /markdown/raw`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_subscription_plan_for_account(self, account_id: int) -> Any:
        """Get a subscription plan for an account.

        `GET /marketplace_listing/accounts/{account_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_plans(self, per_page: int | None = None, page: int | None = None) -> Any:
        """List plans.

        `GET /marketplace_listing/plans`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_accounts_for_plan(
        self,
        plan_id: int,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List accounts for a plan.

        `GET /marketplace_listing/plans/{plan_id}/accounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_subscription_plan_for_account_stubbed(self, account_id: int) -> Any:
        """Get a subscription plan for an account (stubbed).

        `GET /marketplace_listing/stubbed/accounts/{account_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_plans_stubbed(self, per_page: int | None = None, page: int | None = None) -> Any:
        """List plans (stubbed).

        `GET /marketplace_listing/stubbed/plans`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_accounts_for_plan_stubbed(
        self,
        plan_id: int,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List accounts for a plan (stubbed).

        `GET /marketplace_listing/stubbed/plans/{plan_id}/accounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def meta_get(self) -> Any:
        """Get GitHub meta information.

        `GET /meta`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_public_events_for_repo_network(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public events for a network of repositories.

        `GET /networks/{owner}/{repo}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_notifications_for_authenticated_user(
        self,
        all: bool | None = None,
        is_done: bool | None = None,
        participating: bool | None = None,
        since: str | None = None,
        before: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List notifications for the authenticated user.

        `GET /notifications`
        """
        raise NotImplementedError

    @capability()
    def activity_mark_notifications_as_read(self, body: dict[str, Any] | None = None) -> Any:
        """Mark notifications as read.

        `PUT /notifications`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_thread(self, thread_id: int) -> Any:
        """Get a thread.

        `GET /notifications/threads/{thread_id}`
        """
        raise NotImplementedError

    @capability()
    def activity_mark_thread_as_read(self, thread_id: int) -> Any:
        """Mark a thread as read.

        `PATCH /notifications/threads/{thread_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_mark_thread_as_done(self, thread_id: int) -> Any:
        """Mark a thread as done.

        `DELETE /notifications/threads/{thread_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_thread_subscription_for_authenticated_user(self, thread_id: int) -> Any:
        """Get a thread subscription for the authenticated user.

        `GET /notifications/threads/{thread_id}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_set_thread_subscription(
        self, thread_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Set a thread subscription.

        `PUT /notifications/threads/{thread_id}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_delete_thread_subscription(self, thread_id: int) -> Any:
        """Delete a thread subscription.

        `DELETE /notifications/threads/{thread_id}/subscription`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def meta_get_octocat(self, s: str | None = None) -> Any:
        """Get Octocat.

        `GET /octocat`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list(self, since: int | None = None, per_page: int | None = None) -> Any:
        """List organizations.

        `GET /organizations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_retention_limit_for_organization(self, org: str) -> Any:
        """Get GitHub Actions cache retention limit for an organization.

        `GET /organizations/{org}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_retention_limit_for_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache retention limit for an organization.

        `PUT /organizations/{org}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_storage_limit_for_organization(self, org: str) -> Any:
        """Get GitHub Actions cache storage limit for an organization.

        `GET /organizations/{org}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_storage_limit_for_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache storage limit for an organization.

        `PUT /organizations/{org}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_ai_credit_usage_report_org(
        self,
        org: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        user: str | None = None,
        model: str | None = None,
        product: str | None = None,
    ) -> Any:
        """Get billing AI credit usage report for an organization.

        `GET /organizations/{org}/settings/billing/ai_credit/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_all_budgets_org(
        self,
        org: str,
        page: int | None = None,
        per_page: int | None = None,
        scope: str | None = None,
        user: str | None = None,
    ) -> Any:
        """Get all budgets for an organization.

        `GET /organizations/{org}/settings/billing/budgets`
        """
        raise NotImplementedError

    @capability()
    def billing_create_organization_budget(
        self, org: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a budget for an organization.

        `POST /organizations/{org}/settings/billing/budgets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_budget_org(self, org: str, budget_id: str) -> Any:
        """Get a budget by ID for an organization.

        `GET /organizations/{org}/settings/billing/budgets/{budget_id}`
        """
        raise NotImplementedError

    @capability()
    def billing_update_budget_org(self, org: str, budget_id: str, body: dict[str, Any]) -> Any:
        """Update a budget for an organization.

        `PATCH /organizations/{org}/settings/billing/budgets/{budget_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def billing_delete_budget_org(self, org: str, budget_id: str) -> Any:
        """Delete a budget for an organization.

        `DELETE /organizations/{org}/settings/billing/budgets/{budget_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_premium_request_usage_report_org(
        self,
        org: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        user: str | None = None,
        model: str | None = None,
        product: str | None = None,
    ) -> Any:
        """Get billing premium request usage report for an organization.

        `GET /organizations/{org}/settings/billing/premium_request/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_usage_report_org(
        self, org: str, year: int | None = None, month: int | None = None, day: int | None = None
    ) -> Any:
        """Get billing usage report for an organization.

        `GET /organizations/{org}/settings/billing/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_usage_summary_report_org(
        self,
        org: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        repository: str | None = None,
        product: str | None = None,
        sku: str | None = None,
    ) -> Any:
        """Get billing usage summary for an organization.

        `GET /organizations/{org}/settings/billing/usage/summary`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get(self, org: str) -> Any:
        """Get an organization.

        `GET /orgs/{org}`
        """
        raise NotImplementedError

    @capability()
    def orgs_update(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Update an organization.

        `PATCH /orgs/{org}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete(self, org: str) -> Any:
        """Delete an organization.

        `DELETE /orgs/{org}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_usage_for_org(self, org: str) -> Any:
        """Get GitHub Actions cache usage for an organization.

        `GET /orgs/{org}/actions/cache/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_usage_by_repo_for_org(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories with GitHub Actions cache usage for an organization.

        `GET /orgs/{org}/actions/cache/usage-by-repository`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_hosted_runners_for_org(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List GitHub-hosted runners for an organization.

        `GET /orgs/{org}/actions/hosted-runners`
        """
        raise NotImplementedError

    @capability()
    def actions_create_hosted_runner_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Create a GitHub-hosted runner for an organization.

        `POST /orgs/{org}/actions/hosted-runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_custom_images_for_org(self, org: str) -> Any:
        """List custom images for an organization.

        `GET /orgs/{org}/actions/hosted-runners/images/custom`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_custom_image_for_org(self, org: str, image_definition_id: int) -> Any:
        """Get a custom image definition for GitHub Actions Hosted Runners.

        `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_custom_image_from_org(self, org: str, image_definition_id: int) -> Any:
        """Delete a custom image from the organization.

        `DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_custom_image_versions_for_org(self, org: str, image_definition_id: int) -> Any:
        """List image versions of a custom image for an organization.

        `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_custom_image_version_for_org(
        self, org: str, image_definition_id: int, version: str
    ) -> Any:
        """Get an image version of a custom image for GitHub Actions Hosted Runners.

        `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_custom_image_version_from_org(
        self, org: str, image_definition_id: int, version: str
    ) -> Any:
        """Delete an image version of custom image from the organization.

        `DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runners_github_owned_images_for_org(self, org: str) -> Any:
        """Get GitHub-owned images for GitHub-hosted runners in an organization.

        `GET /orgs/{org}/actions/hosted-runners/images/github-owned`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runners_partner_images_for_org(self, org: str) -> Any:
        """Get partner images for GitHub-hosted runners in an organization.

        `GET /orgs/{org}/actions/hosted-runners/images/partner`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runners_limits_for_org(self, org: str) -> Any:
        """Get limits on GitHub-hosted runners for an organization.

        `GET /orgs/{org}/actions/hosted-runners/limits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runners_machine_specs_for_org(self, org: str) -> Any:
        """Get GitHub-hosted runners machine specs for an organization.

        `GET /orgs/{org}/actions/hosted-runners/machine-sizes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runners_platforms_for_org(self, org: str) -> Any:
        """Get platforms for GitHub-hosted runners in an organization.

        `GET /orgs/{org}/actions/hosted-runners/platforms`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_hosted_runner_for_org(self, org: str, hosted_runner_id: int) -> Any:
        """Get a GitHub-hosted runner for an organization.

        `GET /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`
        """
        raise NotImplementedError

    @capability()
    def actions_update_hosted_runner_for_org(
        self, org: str, hosted_runner_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a GitHub-hosted runner for an organization.

        `PATCH /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_hosted_runner_for_org(self, org: str, hosted_runner_id: int) -> Any:
        """Delete a GitHub-hosted runner for an organization.

        `DELETE /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def oidc_list_oidc_custom_property_inclusions_for_org(self, org: str) -> Any:
        """List OIDC custom property inclusions for an organization.

        `GET /orgs/{org}/actions/oidc/customization/properties/repo`
        """
        raise NotImplementedError

    @capability()
    def oidc_create_oidc_custom_property_inclusion_for_org(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create an OIDC custom property inclusion for an organization.

        `POST /orgs/{org}/actions/oidc/customization/properties/repo`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def oidc_delete_oidc_custom_property_inclusion_for_org(
        self, org: str, custom_property_name: str
    ) -> Any:
        """Delete an OIDC custom property inclusion for an organization.

        `DELETE /orgs/{org}/actions/oidc/customization/properties/repo/{custom_property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def oidc_get_oidc_custom_sub_template_for_org(self, org: str) -> Any:
        """Get the customization template for an OIDC subject claim for an organization.

        `GET /orgs/{org}/actions/oidc/customization/sub`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def oidc_update_oidc_custom_sub_template_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Set the customization template for an OIDC subject claim for an organization.

        `PUT /orgs/{org}/actions/oidc/customization/sub`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_github_actions_permissions_organization(self, org: str) -> Any:
        """Get GitHub Actions permissions for an organization.

        `GET /orgs/{org}/actions/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_github_actions_permissions_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions permissions for an organization.

        `PUT /orgs/{org}/actions/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_artifact_and_log_retention_settings_organization(self, org: str) -> Any:
        """Get artifact and log retention settings for an organization.

        `GET /orgs/{org}/actions/permissions/artifact-and-log-retention`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_artifact_and_log_retention_settings_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set artifact and log retention settings for an organization.

        `PUT /orgs/{org}/actions/permissions/artifact-and-log-retention`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_fork_pr_contributor_approval_permissions_organization(self, org: str) -> Any:
        """Get fork PR contributor approval permissions for an organization.

        `GET /orgs/{org}/actions/permissions/fork-pr-contributor-approval`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_fork_pr_contributor_approval_permissions_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set fork PR contributor approval permissions for an organization.

        `PUT /orgs/{org}/actions/permissions/fork-pr-contributor-approval`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_private_repo_fork_pr_workflows_settings_organization(self, org: str) -> Any:
        """Get private repo fork PR workflow settings for an organization.

        `GET /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_private_repo_fork_pr_workflows_settings_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set private repo fork PR workflow settings for an organization.

        `PUT /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_selected_repositories_enabled_github_actions_organization(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List selected repositories enabled for GitHub Actions in an organization.

        `GET /orgs/{org}/actions/permissions/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_selected_repositories_enabled_github_actions_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories enabled for GitHub Actions in an organization.

        `PUT /orgs/{org}/actions/permissions/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_enable_selected_repository_github_actions_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Enable a selected repository for GitHub Actions in an organization.

        `PUT /orgs/{org}/actions/permissions/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_disable_selected_repository_github_actions_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Disable a selected repository for GitHub Actions in an organization.

        `DELETE /orgs/{org}/actions/permissions/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_allowed_actions_organization(self, org: str) -> Any:
        """Get allowed actions and reusable workflows for an organization.

        `GET /orgs/{org}/actions/permissions/selected-actions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_allowed_actions_organization(
        self, org: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Set allowed actions and reusable workflows for an organization.

        `PUT /orgs/{org}/actions/permissions/selected-actions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_self_hosted_runners_permissions_organization(self, org: str) -> Any:
        """Get self-hosted runners settings for an organization.

        `GET /orgs/{org}/actions/permissions/self-hosted-runners`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_self_hosted_runners_permissions_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set self-hosted runners settings for an organization.

        `PUT /orgs/{org}/actions/permissions/self-hosted-runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_selected_repositories_self_hosted_runners_organization(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories allowed to use self-hosted runners in an organization.

        `GET /orgs/{org}/actions/permissions/self-hosted-runners/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_selected_repositories_self_hosted_runners_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set repositories allowed to use self-hosted runners in an organization.

        `PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_enable_selected_repository_self_hosted_runners_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Add a repository to the list of repositories allowed to use self-hosted runners in an organization.

        `PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_disable_selected_repository_self_hosted_runners_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Remove a repository from the list of repositories allowed to use self-hosted runners in an organization.

        `DELETE /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_github_actions_default_workflow_permissions_organization(self, org: str) -> Any:
        """Get default workflow permissions for an organization.

        `GET /orgs/{org}/actions/permissions/workflow`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_github_actions_default_workflow_permissions_organization(
        self, org: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Set default workflow permissions for an organization.

        `PUT /orgs/{org}/actions/permissions/workflow`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_org_actions_policies(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        has_parents: bool | None = None,
    ) -> Any:
        """List organization Actions policies.

        `GET /orgs/{org}/actions/policies`
        """
        raise NotImplementedError

    @capability()
    def actions_create_org_actions_policy(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization Actions policy.

        `POST /orgs/{org}/actions/policies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_org_actions_policy(self, org: str, policy_id: int) -> Any:
        """Get an organization Actions policy.

        `GET /orgs/{org}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_update_org_actions_policy(
        self, org: str, policy_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an organization Actions policy.

        `PUT /orgs/{org}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_org_actions_policy(self, org: str, policy_id: int) -> Any:
        """Delete an organization Actions policy.

        `DELETE /orgs/{org}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_self_hosted_runner_groups_for_org(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        visible_to_repository: str | None = None,
    ) -> Any:
        """List self-hosted runner groups for an organization.

        `GET /orgs/{org}/actions/runner-groups`
        """
        raise NotImplementedError

    @capability()
    def actions_create_self_hosted_runner_group_for_org(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create a self-hosted runner group for an organization.

        `POST /orgs/{org}/actions/runner-groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_self_hosted_runner_group_for_org(self, org: str, runner_group_id: int) -> Any:
        """Get a self-hosted runner group for an organization.

        `GET /orgs/{org}/actions/runner-groups/{runner_group_id}`
        """
        raise NotImplementedError

    @capability()
    def actions_update_self_hosted_runner_group_for_org(
        self, org: str, runner_group_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a self-hosted runner group for an organization.

        `PATCH /orgs/{org}/actions/runner-groups/{runner_group_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_self_hosted_runner_group_from_org(
        self, org: str, runner_group_id: int
    ) -> Any:
        """Delete a self-hosted runner group from an organization.

        `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_github_hosted_runners_in_group_for_org(
        self, org: str, runner_group_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List GitHub-hosted runners in a group for an organization.

        `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/hosted-runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_access_to_self_hosted_runner_group_in_org(
        self, org: str, runner_group_id: int, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List repository access to a self-hosted runner group in an organization.

        `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_repo_access_to_self_hosted_runner_group_in_org(
        self, org: str, runner_group_id: int, body: dict[str, Any]
    ) -> Any:
        """Set repository access for a self-hosted runner group in an organization.

        `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_add_repo_access_to_self_hosted_runner_group_in_org(
        self, org: str, runner_group_id: int, repository_id: int
    ) -> Any:
        """Add repository access to a self-hosted runner group in an organization.

        `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_repo_access_to_self_hosted_runner_group_in_org(
        self, org: str, runner_group_id: int, repository_id: int
    ) -> Any:
        """Remove repository access to a self-hosted runner group in an organization.

        `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_self_hosted_runners_in_group_for_org(
        self, org: str, runner_group_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List self-hosted runners in a group for an organization.

        `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/runners`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_self_hosted_runners_in_group_for_org(
        self, org: str, runner_group_id: int, body: dict[str, Any]
    ) -> Any:
        """Set self-hosted runners in a group for an organization.

        `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_add_self_hosted_runner_to_group_for_org(
        self, org: str, runner_group_id: int, runner_id: int
    ) -> Any:
        """Add a self-hosted runner to a group for an organization.

        `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_self_hosted_runner_from_group_for_org(
        self, org: str, runner_group_id: int, runner_id: int
    ) -> Any:
        """Remove a self-hosted runner from a group for an organization.

        `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_self_hosted_runners_for_org(
        self,
        org: str,
        name: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List self-hosted runners for an organization.

        `GET /orgs/{org}/actions/runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_runner_version_deprecation_for_org(self, org: str, version: str) -> Any:
        """Get runner version end-of-life schedule for an organization.

        `GET /orgs/{org}/actions/runners/deprecations/{version}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_runner_applications_for_org(self, org: str) -> Any:
        """List runner applications for an organization.

        `GET /orgs/{org}/actions/runners/downloads`
        """
        raise NotImplementedError

    @capability()
    def actions_generate_runner_jitconfig_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Create configuration for a just-in-time runner for an organization.

        `POST /orgs/{org}/actions/runners/generate-jitconfig`
        """
        raise NotImplementedError

    @capability()
    def actions_create_registration_token_for_org(self, org: str) -> Any:
        """Create a registration token for an organization.

        `POST /orgs/{org}/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability()
    def actions_create_remove_token_for_org(self, org: str) -> Any:
        """Create a remove token for an organization.

        `POST /orgs/{org}/actions/runners/remove-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_self_hosted_runner_for_org(self, org: str, runner_id: int) -> Any:
        """Get a self-hosted runner for an organization.

        `GET /orgs/{org}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_self_hosted_runner_from_org(self, org: str, runner_id: int) -> Any:
        """Delete a self-hosted runner from an organization.

        `DELETE /orgs/{org}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_labels_for_self_hosted_runner_for_org(self, org: str, runner_id: int) -> Any:
        """List labels for a self-hosted runner for an organization.

        `GET /orgs/{org}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability()
    def actions_add_custom_labels_to_self_hosted_runner_for_org(
        self, org: str, runner_id: int, body: dict[str, Any]
    ) -> Any:
        """Add custom labels to a self-hosted runner for an organization.

        `POST /orgs/{org}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_custom_labels_for_self_hosted_runner_for_org(
        self, org: str, runner_id: int, body: dict[str, Any]
    ) -> Any:
        """Set custom labels for a self-hosted runner for an organization.

        `PUT /orgs/{org}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_all_custom_labels_from_self_hosted_runner_for_org(
        self, org: str, runner_id: int
    ) -> Any:
        """Remove all custom labels from a self-hosted runner for an organization.

        `DELETE /orgs/{org}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_custom_label_from_self_hosted_runner_for_org(
        self, org: str, runner_id: int, name: str
    ) -> Any:
        """Remove a custom label from a self-hosted runner for an organization.

        `DELETE /orgs/{org}/actions/runners/{runner_id}/labels/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_org_secrets(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization secrets.

        `GET /orgs/{org}/actions/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_org_public_key(self, org: str) -> Any:
        """Get an organization public key.

        `GET /orgs/{org}/actions/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_org_secret(self, org: str, secret_name: str) -> Any:
        """Get an organization secret.

        `GET /orgs/{org}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_create_or_update_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update an organization secret.

        `PUT /orgs/{org}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_org_secret(self, org: str, secret_name: str) -> Any:
        """Delete an organization secret.

        `DELETE /orgs/{org}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_selected_repos_for_org_secret(
        self, org: str, secret_name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization secret.

        `GET /orgs/{org}/actions/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_selected_repos_for_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization secret.

        `PUT /orgs/{org}/actions/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_add_selected_repo_to_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization secret.

        `PUT /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_selected_repo_from_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization secret.

        `DELETE /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_org_variables(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization variables.

        `GET /orgs/{org}/actions/variables`
        """
        raise NotImplementedError

    @capability()
    def actions_create_org_variable(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization variable.

        `POST /orgs/{org}/actions/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_org_variable(self, org: str, name: str) -> Any:
        """Get an organization variable.

        `GET /orgs/{org}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability()
    def actions_update_org_variable(self, org: str, name: str, body: dict[str, Any]) -> Any:
        """Update an organization variable.

        `PATCH /orgs/{org}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_org_variable(self, org: str, name: str) -> Any:
        """Delete an organization variable.

        `DELETE /orgs/{org}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_selected_repos_for_org_variable(
        self, org: str, name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization variable.

        `GET /orgs/{org}/actions/variables/{name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_selected_repos_for_org_variable(
        self, org: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization variable.

        `PUT /orgs/{org}/actions/variables/{name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_add_selected_repo_to_org_variable(
        self, org: str, name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization variable.

        `PUT /orgs/{org}/actions/variables/{name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_selected_repo_from_org_variable(
        self, org: str, name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization variable.

        `DELETE /orgs/{org}/actions/variables/{name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_org_secrets(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization secrets.

        `GET /orgs/{org}/agents/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_org_public_key(self, org: str) -> Any:
        """Get an organization public key.

        `GET /orgs/{org}/agents/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_org_secret(self, org: str, secret_name: str) -> Any:
        """Get an organization secret.

        `GET /orgs/{org}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_create_or_update_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update an organization secret.

        `PUT /orgs/{org}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_delete_org_secret(self, org: str, secret_name: str) -> Any:
        """Delete an organization secret.

        `DELETE /orgs/{org}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_selected_repos_for_org_secret(
        self, org: str, secret_name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization secret.

        `GET /orgs/{org}/agents/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_set_selected_repos_for_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization secret.

        `PUT /orgs/{org}/agents/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_add_selected_repo_to_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization secret.

        `PUT /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_remove_selected_repo_from_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization secret.

        `DELETE /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_org_variables(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization variables.

        `GET /orgs/{org}/agents/variables`
        """
        raise NotImplementedError

    @capability()
    def agents_create_org_variable(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization variable.

        `POST /orgs/{org}/agents/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_org_variable(self, org: str, name: str) -> Any:
        """Get an organization variable.

        `GET /orgs/{org}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability()
    def agents_update_org_variable(self, org: str, name: str, body: dict[str, Any]) -> Any:
        """Update an organization variable.

        `PATCH /orgs/{org}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_delete_org_variable(self, org: str, name: str) -> Any:
        """Delete an organization variable.

        `DELETE /orgs/{org}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_selected_repos_for_org_variable(
        self, org: str, name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization variable.

        `GET /orgs/{org}/agents/variables/{name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_set_selected_repos_for_org_variable(
        self, org: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization variable.

        `PUT /orgs/{org}/agents/variables/{name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_add_selected_repo_to_org_variable(
        self, org: str, name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization variable.

        `PUT /orgs/{org}/agents/variables/{name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_remove_selected_repo_from_org_variable(
        self, org: str, name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization variable.

        `DELETE /orgs/{org}/agents/variables/{name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_artifact_deployment_record(self, org: str, body: dict[str, Any]) -> Any:
        """Create an artifact deployment record.

        `POST /orgs/{org}/artifacts/metadata/deployment-record`
        """
        raise NotImplementedError

    @capability()
    def orgs_set_cluster_deployment_records(
        self, org: str, cluster: str, body: dict[str, Any]
    ) -> Any:
        """Set cluster deployment records.

        `POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_cluster_deployment_records_job(
        self, org: str, cluster: str, body: dict[str, Any]
    ) -> Any:
        """Create a cluster deployment records job.

        `POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_cluster_deployment_records_job(self, org: str, cluster: str, job_id: int) -> Any:
        """Get cluster deployment records job status.

        `GET /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs/{job_id}`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_artifact_storage_record(self, org: str, body: dict[str, Any]) -> Any:
        """Create artifact metadata storage record.

        `POST /orgs/{org}/artifacts/metadata/storage-record`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_artifact_deployment_records(self, org: str, subject_digest: str) -> Any:
        """List artifact deployment records.

        `GET /orgs/{org}/artifacts/{subject_digest}/metadata/deployment-records`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_artifact_storage_records(self, org: str, subject_digest: str) -> Any:
        """List artifact storage records.

        `GET /orgs/{org}/artifacts/{subject_digest}/metadata/storage-records`
        """
        raise NotImplementedError

    @capability()
    def orgs_list_attestations_bulk(
        self,
        org: str,
        body: dict[str, Any],
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List attestations by bulk subject digests.

        `POST /orgs/{org}/attestations/bulk-list`
        """
        raise NotImplementedError

    @capability()
    def orgs_delete_attestations_bulk(self, org: str, body: dict[str, Any]) -> Any:
        """Delete attestations in bulk.

        `POST /orgs/{org}/attestations/delete-request`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete_attestations_by_subject_digest(self, org: str, subject_digest: str) -> Any:
        """Delete attestations by subject digest.

        `DELETE /orgs/{org}/attestations/digest/{subject_digest}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_attestation_repositories(
        self,
        org: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        predicate_type: str | None = None,
    ) -> Any:
        """List attestation repositories.

        `GET /orgs/{org}/attestations/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete_attestations_by_id(self, org: str, attestation_id: int) -> Any:
        """Delete attestations by ID.

        `DELETE /orgs/{org}/attestations/{attestation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_attestations(
        self,
        org: str,
        subject_digest: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        predicate_type: str | None = None,
    ) -> Any:
        """List attestations.

        `GET /orgs/{org}/attestations/{subject_digest}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_blocked_users(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List users blocked by an organization.

        `GET /orgs/{org}/blocks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_check_blocked_user(self, org: str, username: str) -> Any:
        """Check if a user is blocked by an organization.

        `GET /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_block_user(self, org: str, username: str) -> Any:
        """Block a user from an organization.

        `PUT /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_unblock_user(self, org: str, username: str) -> Any:
        """Unblock a user from an organization.

        `DELETE /orgs/{org}/blocks/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def campaigns_list_org_campaigns(
        self,
        org: str,
        page: int | None = None,
        per_page: int | None = None,
        direction: str | None = None,
        state: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List campaigns for an organization.

        `GET /orgs/{org}/campaigns`
        """
        raise NotImplementedError

    @capability()
    def campaigns_create_campaign(self, org: str, body: dict[str, Any]) -> Any:
        """Create a campaign for an organization.

        `POST /orgs/{org}/campaigns`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def campaigns_get_campaign_summary(self, org: str, campaign_number: int) -> Any:
        """Get a campaign for an organization.

        `GET /orgs/{org}/campaigns/{campaign_number}`
        """
        raise NotImplementedError

    @capability()
    def campaigns_update_campaign(
        self, org: str, campaign_number: int, body: dict[str, Any]
    ) -> Any:
        """Update a campaign.

        `PATCH /orgs/{org}/campaigns/{campaign_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def campaigns_delete_campaign(self, org: str, campaign_number: int) -> Any:
        """Delete a campaign for an organization.

        `DELETE /orgs/{org}/campaigns/{campaign_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_ai_scan_enablement_for_org(self, org: str) -> Any:
        """Get the AI Scan setting for an organization.

        `GET /orgs/{org}/code-scanning/ai-scan`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_update_ai_scan_enablement_for_org(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Update the AI Scan setting for an organization.

        `PATCH /orgs/{org}/code-scanning/ai-scan`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_list_alerts_for_org(
        self,
        org: str,
        tool_name: str | None = None,
        tool_guid: str | None = None,
        before: str | None = None,
        after: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        direction: str | None = None,
        state: str | None = None,
        sort: str | None = None,
        severity: str | None = None,
        assignees: str | None = None,
    ) -> Any:
        """List code scanning alerts for an organization.

        `GET /orgs/{org}/code-scanning/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_configurations_for_org(
        self,
        org: str,
        target_type: str | None = None,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """Get code security configurations for an organization.

        `GET /orgs/{org}/code-security/configurations`
        """
        raise NotImplementedError

    @capability()
    def code_security_create_configuration(self, org: str, body: dict[str, Any]) -> Any:
        """Create a code security configuration.

        `POST /orgs/{org}/code-security/configurations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_default_configurations(self, org: str) -> Any:
        """Get default code security configurations.

        `GET /orgs/{org}/code-security/configurations/defaults`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_security_detach_configuration(self, org: str, body: dict[str, Any]) -> Any:
        """Detach configurations from repositories.

        `DELETE /orgs/{org}/code-security/configurations/detach`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_configuration(self, org: str, configuration_id: int) -> Any:
        """Get a code security configuration.

        `GET /orgs/{org}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability()
    def code_security_update_configuration(
        self, org: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a code security configuration.

        `PATCH /orgs/{org}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_security_delete_configuration(self, org: str, configuration_id: int) -> Any:
        """Delete a code security configuration.

        `DELETE /orgs/{org}/code-security/configurations/{configuration_id}`
        """
        raise NotImplementedError

    @capability()
    def code_security_attach_configuration(
        self, org: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Attach a configuration to repositories.

        `POST /orgs/{org}/code-security/configurations/{configuration_id}/attach`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_security_set_configuration_as_default(
        self, org: str, configuration_id: int, body: dict[str, Any]
    ) -> Any:
        """Set a code security configuration as a default for an organization.

        `PUT /orgs/{org}/code-security/configurations/{configuration_id}/defaults`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_repositories_for_configuration(
        self,
        org: str,
        configuration_id: int,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        status: str | None = None,
    ) -> Any:
        """Get repositories associated with a code security configuration.

        `GET /orgs/{org}/code-security/configurations/{configuration_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_in_organization(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List codespaces for the organization.

        `GET /orgs/{org}/codespaces`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_set_codespaces_access(self, org: str, body: dict[str, Any]) -> Any:
        """Manage access control for organization codespaces. Deprecated.

        `PUT /orgs/{org}/codespaces/access`
        """
        raise NotImplementedError

    @capability()
    def codespaces_set_codespaces_access_users(self, org: str, body: dict[str, Any]) -> Any:
        """Add users to Codespaces access for an organization. Deprecated.

        `POST /orgs/{org}/codespaces/access/selected_users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_codespaces_access_users(self, org: str, body: dict[str, Any]) -> Any:
        """Remove users from Codespaces access for an organization. Deprecated.

        `DELETE /orgs/{org}/codespaces/access/selected_users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_org_secrets(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization secrets.

        `GET /orgs/{org}/codespaces/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_org_public_key(self, org: str) -> Any:
        """Get an organization public key.

        `GET /orgs/{org}/codespaces/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_org_secret(self, org: str, secret_name: str) -> Any:
        """Get an organization secret.

        `GET /orgs/{org}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_create_or_update_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update an organization secret.

        `PUT /orgs/{org}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_org_secret(self, org: str, secret_name: str) -> Any:
        """Delete an organization secret.

        `DELETE /orgs/{org}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_selected_repos_for_org_secret(
        self, org: str, secret_name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization secret.

        `GET /orgs/{org}/codespaces/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_set_selected_repos_for_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization secret.

        `PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_add_selected_repo_to_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization secret.

        `PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_remove_selected_repo_from_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization secret.

        `DELETE /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_for_org(
        self,
        org: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List organization Copilot Spaces.

        `GET /orgs/{org}/copilot-spaces`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_create_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization Copilot Space.

        `POST /orgs/{org}/copilot-spaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_get_for_org(self, org: str, space_number: int) -> Any:
        """Get an organization Copilot Space.

        `GET /orgs/{org}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_for_org(
        self, org: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Set an organization Copilot Space.

        `PUT /orgs/{org}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_delete_for_org(self, org: str, space_number: int) -> Any:
        """Delete an organization Copilot Space.

        `DELETE /orgs/{org}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_collaborators_for_org(self, org: str, space_number: int) -> Any:
        """List collaborators for an organization Copilot Space.

        `GET /orgs/{org}/copilot-spaces/{space_number}/collaborators`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_add_collaborator_for_org(
        self, org: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Add a collaborator to an organization Copilot Space.

        `POST /orgs/{org}/copilot-spaces/{space_number}/collaborators`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_collaborator_for_org(
        self,
        org: str,
        space_number: int,
        actor_type: str,
        actor_identifier: str,
        body: dict[str, Any],
    ) -> Any:
        """Set a collaborator role for an organization Copilot Space.

        `PUT /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_remove_collaborator_for_org(
        self, org: str, space_number: int, actor_type: str, actor_identifier: str
    ) -> Any:
        """Remove a collaborator from an organization Copilot Space.

        `DELETE /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_resources_for_org(self, org: str, space_number: int) -> Any:
        """List resources for an organization Copilot Space.

        `GET /orgs/{org}/copilot-spaces/{space_number}/resources`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_create_resource_for_org(
        self, org: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a resource for an organization Copilot Space.

        `POST /orgs/{org}/copilot-spaces/{space_number}/resources`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_get_resource_for_org(
        self, org: str, space_number: int, space_resource_id: int
    ) -> Any:
        """Get a resource for an organization Copilot Space.

        `GET /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_resource_for_org(
        self, org: str, space_number: int, space_resource_id: int, body: dict[str, Any]
    ) -> Any:
        """Set a resource for an organization Copilot Space.

        `PUT /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_delete_resource_for_org(
        self, org: str, space_number: int, space_resource_id: int
    ) -> Any:
        """Delete a resource from an organization Copilot Space.

        `DELETE /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_copilot_organization_details(self, org: str) -> Any:
        """Get Copilot seat information and settings for an organization.

        `GET /orgs/{org}/copilot/billing`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_list_copilot_seats(
        self, org: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List all Copilot seat assignments for an organization.

        `GET /orgs/{org}/copilot/billing/seats`
        """
        raise NotImplementedError

    @capability()
    def copilot_add_copilot_seats_for_teams(self, org: str, body: dict[str, Any]) -> Any:
        """Add teams to the Copilot subscription for an organization.

        `POST /orgs/{org}/copilot/billing/selected_teams`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_cancel_copilot_seat_assignment_for_teams(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Remove teams from the Copilot subscription for an organization.

        `DELETE /orgs/{org}/copilot/billing/selected_teams`
        """
        raise NotImplementedError

    @capability()
    def copilot_add_copilot_seats_for_users(self, org: str, body: dict[str, Any]) -> Any:
        """Add users to the Copilot subscription for an organization.

        `POST /orgs/{org}/copilot/billing/selected_users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_cancel_copilot_seat_assignment_for_users(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Remove users from the Copilot subscription for an organization.

        `DELETE /orgs/{org}/copilot/billing/selected_users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_organization_code_review_runner(self, org: str) -> Any:
        """Get the Copilot code review runner configuration for an organization.

        `GET /orgs/{org}/copilot/code-review/runner`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_organization_code_review_runner(self, org: str, body: dict[str, Any]) -> Any:
        """Set the Copilot code review runner configuration for an organization.

        `PUT /orgs/{org}/copilot/code-review/runner`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_organization_code_review_settings(self, org: str) -> Any:
        """Get Copilot code review settings for an organization.

        `GET /orgs/{org}/copilot/code-review/settings`
        """
        raise NotImplementedError

    @capability()
    def copilot_update_organization_code_review_settings(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Update Copilot code review settings for an organization.

        `PATCH /orgs/{org}/copilot/code-review/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_copilot_coding_agent_permissions_organization(self, org: str) -> Any:
        """Get Copilot cloud agent permissions for an organization.

        `GET /orgs/{org}/copilot/coding-agent/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_copilot_coding_agent_permissions_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set Copilot cloud agent permissions for an organization.

        `PUT /orgs/{org}/copilot/coding-agent/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_list_copilot_coding_agent_selected_repositories_for_organization(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories enabled for Copilot cloud agent in an organization.

        `GET /orgs/{org}/copilot/coding-agent/permissions/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_copilot_coding_agent_selected_repositories_for_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for Copilot cloud agent in an organization.

        `PUT /orgs/{org}/copilot/coding-agent/permissions/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_enable_copilot_coding_agent_for_repository_in_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Enable a repository for Copilot cloud agent in an organization.

        `PUT /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_disable_copilot_coding_agent_for_repository_in_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Disable a repository for Copilot cloud agent in an organization.

        `DELETE /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_content_exclusion_for_organization(self, org: str) -> Any:
        """Get Copilot content exclusion rules for an organization.

        `GET /orgs/{org}/copilot/content_exclusion`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_copilot_content_exclusion_for_organization(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set Copilot content exclusion rules for an organization.

        `PUT /orgs/{org}/copilot/content_exclusion`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_one_day_usage_metrics(self, org: str, day: str) -> Any:
        """Get Copilot organization usage metrics for a specific day.

        `GET /orgs/{org}/copilot/metrics/reports/organization-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_usage_metrics(self, org: str) -> Any:
        """Get Copilot organization usage metrics.

        `GET /orgs/{org}/copilot/metrics/reports/organization-28-day/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_repos_one_day_report(self, org: str, day: str) -> Any:
        """Get Copilot organization repository report for a specific day.

        `GET /orgs/{org}/copilot/metrics/reports/repos-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_user_teams_one_day_report(self, org: str, day: str) -> Any:
        """Get Copilot organization user-teams report for a specific day.

        `GET /orgs/{org}/copilot/metrics/reports/user-teams-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_users_one_day_usage_metrics(self, org: str, day: str) -> Any:
        """Get Copilot organization users usage metrics for a specific day.

        `GET /orgs/{org}/copilot/metrics/reports/users-1-day`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_copilot_organization_users_usage_metrics(self, org: str) -> Any:
        """Get Copilot organization users usage metrics.

        `GET /orgs/{org}/copilot/metrics/reports/users-28-day/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_organization_code_review_policy(self, org: str) -> Any:
        """Get the Copilot code review policy for an organization.

        `GET /orgs/{org}/copilot/policies/code-review`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_organization_code_review_policy(self, org: str, body: dict[str, Any]) -> Any:
        """Set the Copilot code review policy for an organization.

        `PUT /orgs/{org}/copilot/policies/code-review`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_alerts_for_org(
        self,
        org: str,
        classification: str | None = None,
        state: str | None = None,
        severity: str | None = None,
        ecosystem: str | None = None,
        package: str | None = None,
        epss_percentage: str | None = None,
        artifact_registry_url: str | None = None,
        artifact_registry: str | None = None,
        has: str | list[str] | None = None,
        assignee: str | None = None,
        runtime_risk: str | None = None,
        scope: str | None = None,
        relationship: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Dependabot alerts for an organization.

        `GET /orgs/{org}/dependabot/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_repository_access_for_org(
        self, org: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """Lists the repositories Dependabot can access in an organization.

        `GET /orgs/{org}/dependabot/repository-access`
        """
        raise NotImplementedError

    @capability()
    def dependabot_update_repository_access_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Updates Dependabot's repository access list for an organization.

        `PATCH /orgs/{org}/dependabot/repository-access`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_set_repository_access_default_level(self, org: str, body: dict[str, Any]) -> Any:
        """Set the default repository access level for Dependabot.

        `PUT /orgs/{org}/dependabot/repository-access/default-level`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_org_secrets(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization secrets.

        `GET /orgs/{org}/dependabot/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_org_public_key(self, org: str) -> Any:
        """Get an organization public key.

        `GET /orgs/{org}/dependabot/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_org_secret(self, org: str, secret_name: str) -> Any:
        """Get an organization secret.

        `GET /orgs/{org}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_create_or_update_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update an organization secret.

        `PUT /orgs/{org}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_delete_org_secret(self, org: str, secret_name: str) -> Any:
        """Delete an organization secret.

        `DELETE /orgs/{org}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_selected_repos_for_org_secret(
        self, org: str, secret_name: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for an organization secret.

        `GET /orgs/{org}/dependabot/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_set_selected_repos_for_org_secret(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for an organization secret.

        `PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_add_selected_repo_to_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Add selected repository to an organization secret.

        `PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_remove_selected_repo_from_org_secret(
        self, org: str, secret_name: str, repository_id: int
    ) -> Any:
        """Remove selected repository from an organization secret.

        `DELETE /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_docker_migration_conflicting_packages_for_organization(self, org: str) -> Any:
        """Get list of conflicting packages during Docker migration for organization.

        `GET /orgs/{org}/docker/conflicts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_public_org_events(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public organization events.

        `GET /orgs/{org}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_failed_invitations(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List failed organization invitations.

        `GET /orgs/{org}/failed_invitations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_webhooks(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization webhooks.

        `GET /orgs/{org}/hooks`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_webhook(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization webhook.

        `POST /orgs/{org}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_webhook(self, org: str, hook_id: int) -> Any:
        """Get an organization webhook.

        `GET /orgs/{org}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_webhook(
        self, org: str, hook_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an organization webhook.

        `PATCH /orgs/{org}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete_webhook(self, org: str, hook_id: int) -> Any:
        """Delete an organization webhook.

        `DELETE /orgs/{org}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_webhook_config_for_org(self, org: str, hook_id: int) -> Any:
        """Get a webhook configuration for an organization.

        `GET /orgs/{org}/hooks/{hook_id}/config`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_webhook_config_for_org(
        self, org: str, hook_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a webhook configuration for an organization.

        `PATCH /orgs/{org}/hooks/{hook_id}/config`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_webhook_deliveries(
        self,
        org: str,
        hook_id: int,
        per_page: int | None = None,
        cursor: str | None = None,
        status: str | None = None,
    ) -> Any:
        """List deliveries for an organization webhook.

        `GET /orgs/{org}/hooks/{hook_id}/deliveries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_webhook_delivery(self, org: str, hook_id: int, delivery_id: int) -> Any:
        """Get a webhook delivery for an organization webhook.

        `GET /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}`
        """
        raise NotImplementedError

    @capability()
    def orgs_redeliver_webhook_delivery(self, org: str, hook_id: int, delivery_id: int) -> Any:
        """Redeliver a delivery for an organization webhook.

        `POST /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}/attempts`
        """
        raise NotImplementedError

    @capability()
    def orgs_ping_webhook(self, org: str, hook_id: int) -> Any:
        """Ping an organization webhook.

        `POST /orgs/{org}/hooks/{hook_id}/pings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_route_stats_by_actor(
        self,
        org: str,
        actor_type: str,
        actor_id: int,
        min_timestamp: str,
        max_timestamp: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        direction: str | None = None,
        sort: list[str] | None = None,
        api_route_substring: str | None = None,
    ) -> Any:
        """Get route stats by actor.

        `GET /orgs/{org}/insights/api/route-stats/{actor_type}/{actor_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_subject_stats(
        self,
        org: str,
        min_timestamp: str,
        max_timestamp: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        direction: str | None = None,
        sort: list[str] | None = None,
        subject_name_substring: str | None = None,
    ) -> Any:
        """Get subject stats.

        `GET /orgs/{org}/insights/api/subject-stats`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_summary_stats(
        self, org: str, min_timestamp: str, max_timestamp: str | None = None
    ) -> Any:
        """Get summary stats.

        `GET /orgs/{org}/insights/api/summary-stats`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_summary_stats_by_user(
        self, org: str, user_id: str, min_timestamp: str, max_timestamp: str | None = None
    ) -> Any:
        """Get summary stats by user.

        `GET /orgs/{org}/insights/api/summary-stats/users/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_summary_stats_by_actor(
        self,
        org: str,
        actor_type: str,
        actor_id: int,
        min_timestamp: str,
        max_timestamp: str | None = None,
    ) -> Any:
        """Get summary stats by actor.

        `GET /orgs/{org}/insights/api/summary-stats/{actor_type}/{actor_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_time_stats(
        self,
        org: str,
        min_timestamp: str,
        timestamp_increment: str,
        max_timestamp: str | None = None,
    ) -> Any:
        """Get time stats.

        `GET /orgs/{org}/insights/api/time-stats`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_time_stats_by_user(
        self,
        org: str,
        user_id: str,
        min_timestamp: str,
        timestamp_increment: str,
        max_timestamp: str | None = None,
    ) -> Any:
        """Get time stats by user.

        `GET /orgs/{org}/insights/api/time-stats/users/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_time_stats_by_actor(
        self,
        org: str,
        actor_type: str,
        actor_id: int,
        min_timestamp: str,
        timestamp_increment: str,
        max_timestamp: str | None = None,
    ) -> Any:
        """Get time stats by actor.

        `GET /orgs/{org}/insights/api/time-stats/{actor_type}/{actor_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_insights_get_user_stats(
        self,
        org: str,
        user_id: str,
        min_timestamp: str,
        max_timestamp: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        direction: str | None = None,
        sort: list[str] | None = None,
        actor_name_substring: str | None = None,
    ) -> Any:
        """Get user stats.

        `GET /orgs/{org}/insights/api/user-stats/{user_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_org_installation(self, org: str, client_id: str | None = None) -> Any:
        """Get an organization installation for the authenticated app.

        `GET /orgs/{org}/installation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_app_installations(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List app installations for an organization.

        `GET /orgs/{org}/installations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_restrictions_for_org(self, org: str) -> Any:
        """Get interaction restrictions for an organization.

        `GET /orgs/{org}/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_set_restrictions_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Set interaction restrictions for an organization.

        `PUT /orgs/{org}/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_remove_restrictions_for_org(self, org: str) -> Any:
        """Remove interaction restrictions for an organization.

        `DELETE /orgs/{org}/interaction-limits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_pull_request_creation_cap_for_org(self, org: str) -> Any:
        """Get pull request creation cap for an org.

        `GET /orgs/{org}/interaction-limits/pulls/creation-cap`
        """
        raise NotImplementedError

    @capability()
    def interactions_update_pull_request_creation_cap_for_org(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Update pull request creation cap for an org.

        `PATCH /orgs/{org}/interaction-limits/pulls/creation-cap`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_pending_invitations(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        role: str | None = None,
        invitation_source: str | None = None,
    ) -> Any:
        """List pending organization invitations.

        `GET /orgs/{org}/invitations`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_invitation(self, org: str, body: dict[str, Any] | None = None) -> Any:
        """Create an organization invitation.

        `POST /orgs/{org}/invitations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_cancel_invitation(self, org: str, invitation_id: int) -> Any:
        """Cancel an organization invitation.

        `DELETE /orgs/{org}/invitations/{invitation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_invitation_teams(
        self, org: str, invitation_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization invitation teams.

        `GET /orgs/{org}/invitations/{invitation_id}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_issue_fields(self, org: str) -> Any:
        """List issue fields for an organization.

        `GET /orgs/{org}/issue-fields`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_issue_field(self, org: str, body: dict[str, Any]) -> Any:
        """Create issue field for an organization.

        `POST /orgs/{org}/issue-fields`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_issue_field(self, org: str, issue_field_id: int, body: dict[str, Any]) -> Any:
        """Update issue field for an organization.

        `PATCH /orgs/{org}/issue-fields/{issue_field_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete_issue_field(self, org: str, issue_field_id: int) -> Any:
        """Delete issue field for an organization.

        `DELETE /orgs/{org}/issue-fields/{issue_field_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_issue_types(self, org: str) -> Any:
        """List issue types for an organization.

        `GET /orgs/{org}/issue-types`
        """
        raise NotImplementedError

    @capability()
    def orgs_create_issue_type(self, org: str, body: dict[str, Any]) -> Any:
        """Create issue type for an organization.

        `POST /orgs/{org}/issue-types`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_update_issue_type(self, org: str, issue_type_id: int, body: dict[str, Any]) -> Any:
        """Update issue type for an organization.

        `PUT /orgs/{org}/issue-types/{issue_type_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_delete_issue_type(self, org: str, issue_type_id: int) -> Any:
        """Delete issue type for an organization.

        `DELETE /orgs/{org}/issue-types/{issue_type_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_for_org(
        self,
        org: str,
        filter: str | None = None,
        state: str | None = None,
        labels: str | None = None,
        type: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List organization issues assigned to the authenticated user.

        `GET /orgs/{org}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_members(
        self,
        org: str,
        filter: str | None = None,
        role: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List organization members.

        `GET /orgs/{org}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_check_membership_for_user(self, org: str, username: str) -> Any:
        """Check organization membership for a user.

        `GET /orgs/{org}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_remove_member(self, org: str, username: str) -> Any:
        """Remove an organization member.

        `DELETE /orgs/{org}/members/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_codespaces_for_user_in_org(
        self, org: str, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List codespaces for a user in organization.

        `GET /orgs/{org}/members/{username}/codespaces`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_from_organization(
        self, org: str, username: str, codespace_name: str
    ) -> Any:
        """Delete a codespace from the organization.

        `DELETE /orgs/{org}/members/{username}/codespaces/{codespace_name}`
        """
        raise NotImplementedError

    @capability()
    def codespaces_stop_in_organization(self, org: str, username: str, codespace_name: str) -> Any:
        """Stop a codespace for an organization user.

        `POST /orgs/{org}/members/{username}/codespaces/{codespace_name}/stop`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_copilot_seat_details_for_user(self, org: str, username: str) -> Any:
        """Get Copilot seat assignment details for a user.

        `GET /orgs/{org}/members/{username}/copilot`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_membership_for_user(self, org: str, username: str) -> Any:
        """Get organization membership for a user.

        `GET /orgs/{org}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_set_membership_for_user(
        self, org: str, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Set organization membership for a user.

        `PUT /orgs/{org}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_remove_membership_for_user(self, org: str, username: str) -> Any:
        """Remove organization membership for a user.

        `DELETE /orgs/{org}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_list_for_org(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        exclude: list[str] | None = None,
    ) -> Any:
        """List organization migrations.

        `GET /orgs/{org}/migrations`
        """
        raise NotImplementedError

    @capability()
    def migrations_start_for_org(self, org: str, body: dict[str, Any]) -> Any:
        """Start an organization migration.

        `POST /orgs/{org}/migrations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_status_for_org(
        self, org: str, migration_id: int, exclude: list[str] | None = None
    ) -> Any:
        """Get an organization migration status.

        `GET /orgs/{org}/migrations/{migration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_download_archive_for_org(self, org: str, migration_id: int) -> Any:
        """Download an organization migration archive.

        `GET /orgs/{org}/migrations/{migration_id}/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migrations_delete_archive_for_org(self, org: str, migration_id: int) -> Any:
        """Delete an organization migration archive.

        `DELETE /orgs/{org}/migrations/{migration_id}/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migrations_unlock_repo_for_org(self, org: str, migration_id: int, repo_name: str) -> Any:
        """Unlock an organization repository.

        `DELETE /orgs/{org}/migrations/{migration_id}/repos/{repo_name}/lock`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_list_repos_for_org(
        self, org: str, migration_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories in an organization migration.

        `GET /orgs/{org}/migrations/{migration_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_org_roles(self, org: str) -> Any:
        """Get all organization roles for an organization.

        `GET /orgs/{org}/organization-roles`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_revoke_all_org_roles_team(self, org: str, team_slug: str) -> Any:
        """Remove all organization roles for a team.

        `DELETE /orgs/{org}/organization-roles/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_assign_team_to_org_role(self, org: str, team_slug: str, role_id: int) -> Any:
        """Assign an organization role to a team.

        `PUT /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_revoke_org_role_team(self, org: str, team_slug: str, role_id: int) -> Any:
        """Remove an organization role from a team.

        `DELETE /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_revoke_all_org_roles_user(self, org: str, username: str) -> Any:
        """Remove all organization roles for a user.

        `DELETE /orgs/{org}/organization-roles/users/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_assign_user_to_org_role(self, org: str, username: str, role_id: int) -> Any:
        """Assign an organization role to a user.

        `PUT /orgs/{org}/organization-roles/users/{username}/{role_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_revoke_org_role_user(self, org: str, username: str, role_id: int) -> Any:
        """Remove an organization role from a user.

        `DELETE /orgs/{org}/organization-roles/users/{username}/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_org_role(self, org: str, role_id: int) -> Any:
        """Get an organization role.

        `GET /orgs/{org}/organization-roles/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_org_role_teams(
        self, org: str, role_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List teams that are assigned to an organization role.

        `GET /orgs/{org}/organization-roles/{role_id}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_org_role_users(
        self, org: str, role_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List users that are assigned to an organization role.

        `GET /orgs/{org}/organization-roles/{role_id}/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_outside_collaborators(
        self,
        org: str,
        filter: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List outside collaborators for an organization.

        `GET /orgs/{org}/outside_collaborators`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_convert_member_to_outside_collaborator(
        self, org: str, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Convert an organization member to outside collaborator.

        `PUT /orgs/{org}/outside_collaborators/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_remove_outside_collaborator(self, org: str, username: str) -> Any:
        """Remove outside collaborator from an organization.

        `DELETE /orgs/{org}/outside_collaborators/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_packages_for_organization(
        self,
        org: str,
        package_type: str,
        visibility: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List packages for an organization.

        `GET /orgs/{org}/packages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_for_organization(
        self, org: str, package_type: str, package_name: str
    ) -> Any:
        """Get a package for an organization.

        `GET /orgs/{org}/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_for_org(
        self, org: str, package_type: str, package_name: str
    ) -> Any:
        """Delete a package for an organization.

        `DELETE /orgs/{org}/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_for_org(
        self, org: str, package_type: str, package_name: str, token: str | None = None
    ) -> Any:
        """Restore a package for an organization.

        `POST /orgs/{org}/packages/{package_type}/{package_name}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_all_package_versions_for_package_owned_by_org(
        self,
        org: str,
        package_type: str,
        package_name: str,
        page: int | None = None,
        per_page: int | None = None,
        state: str | None = None,
    ) -> Any:
        """List package versions for a package owned by an organization.

        `GET /orgs/{org}/packages/{package_type}/{package_name}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_version_for_organization(
        self, org: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Get a package version for an organization.

        `GET /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_version_for_org(
        self, org: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Delete package version for an organization.

        `DELETE /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_version_for_org(
        self, org: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Restore package version for an organization.

        `POST /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_pat_grant_requests(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        owner: list[str] | None = None,
        repository: str | None = None,
        permission: str | None = None,
        last_used_before: str | None = None,
        last_used_after: str | None = None,
        token_id: list[str] | None = None,
    ) -> Any:
        """List requests to access organization resources with fine-grained personal access tokens.

        `GET /orgs/{org}/personal-access-token-requests`
        """
        raise NotImplementedError

    @capability()
    def orgs_review_pat_grant_requests_in_bulk(self, org: str, body: dict[str, Any]) -> Any:
        """Review requests to access organization resources with fine-grained personal access tokens.

        `POST /orgs/{org}/personal-access-token-requests`
        """
        raise NotImplementedError

    @capability()
    def orgs_review_pat_grant_request(
        self, org: str, pat_request_id: int, body: dict[str, Any]
    ) -> Any:
        """Review a request to access organization resources with a fine-grained personal access token.

        `POST /orgs/{org}/personal-access-token-requests/{pat_request_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_pat_grant_request_repositories(
        self, org: str, pat_request_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories requested to be accessed by a fine-grained personal access token.

        `GET /orgs/{org}/personal-access-token-requests/{pat_request_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_pat_grants(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        owner: list[str] | None = None,
        repository: str | None = None,
        permission: str | None = None,
        last_used_before: str | None = None,
        last_used_after: str | None = None,
        token_id: list[str] | None = None,
    ) -> Any:
        """List fine-grained personal access tokens with access to organization resources.

        `GET /orgs/{org}/personal-access-tokens`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_pat_accesses(self, org: str, body: dict[str, Any]) -> Any:
        """Update the access to organization resources via fine-grained personal access tokens.

        `POST /orgs/{org}/personal-access-tokens`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_pat_access(self, org: str, pat_id: int, body: dict[str, Any]) -> Any:
        """Update the access a fine-grained personal access token has to organization resources.

        `POST /orgs/{org}/personal-access-tokens/{pat_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_pat_grant_repositories(
        self, org: str, pat_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories a fine-grained personal access token has access to.

        `GET /orgs/{org}/personal-access-tokens/{pat_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def private_registries_list_org_private_registries(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List private registries for an organization.

        `GET /orgs/{org}/private-registries`
        """
        raise NotImplementedError

    @capability()
    def private_registries_create_org_private_registry(self, org: str, body: dict[str, Any]) -> Any:
        """Create a private registry for an organization.

        `POST /orgs/{org}/private-registries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def private_registries_get_org_public_key(self, org: str) -> Any:
        """Get private registries public key for an organization.

        `GET /orgs/{org}/private-registries/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def private_registries_get_org_private_registry(self, org: str, secret_name: str) -> Any:
        """Get a private registry for an organization.

        `GET /orgs/{org}/private-registries/{secret_name}`
        """
        raise NotImplementedError

    @capability()
    def private_registries_update_org_private_registry(
        self, org: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Update a private registry for an organization.

        `PATCH /orgs/{org}/private-registries/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def private_registries_delete_org_private_registry(self, org: str, secret_name: str) -> Any:
        """Delete a private registry for an organization.

        `DELETE /orgs/{org}/private-registries/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_for_org(
        self,
        org: str,
        q: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List projects for organization.

        `GET /orgs/{org}/projectsV2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_for_org(self, org: str, project_number: int) -> Any:
        """Get project for organization.

        `GET /orgs/{org}/projectsV2/{project_number}`
        """
        raise NotImplementedError

    @capability()
    def projects_create_draft_item_for_org(
        self, org: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Create draft item for organization owned project.

        `POST /orgs/{org}/projectsV2/{project_number}/drafts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_fields_for_org(
        self,
        org: str,
        project_number: int,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List project fields for organization.

        `GET /orgs/{org}/projectsV2/{project_number}/fields`
        """
        raise NotImplementedError

    @capability()
    def projects_add_field_for_org(
        self, org: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Add a field to an organization-owned project.

        `POST /orgs/{org}/projectsV2/{project_number}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_field_for_org(self, org: str, project_number: int, field_id: int) -> Any:
        """Get project field for organization.

        `GET /orgs/{org}/projectsV2/{project_number}/fields/{field_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_items_for_org(
        self,
        org: str,
        project_number: int,
        q: str | None = None,
        fields: str | list[str] | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List items for an organization owned project.

        `GET /orgs/{org}/projectsV2/{project_number}/items`
        """
        raise NotImplementedError

    @capability()
    def projects_add_item_for_org(self, org: str, project_number: int, body: dict[str, Any]) -> Any:
        """Add item to organization owned project.

        `POST /orgs/{org}/projectsV2/{project_number}/items`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_org_item(
        self, org: str, project_number: int, item_id: int, fields: str | list[str] | None = None
    ) -> Any:
        """Get an item for an organization owned project.

        `GET /orgs/{org}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability()
    def projects_update_item_for_org(
        self, org: str, project_number: int, item_id: int, body: dict[str, Any]
    ) -> Any:
        """Update project item for organization.

        `PATCH /orgs/{org}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def projects_delete_item_for_org(self, org: str, project_number: int, item_id: int) -> Any:
        """Delete project item for organization.

        `DELETE /orgs/{org}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability()
    def projects_create_view_for_org(
        self, org: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a view for an organization-owned project.

        `POST /orgs/{org}/projectsV2/{project_number}/views`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_view_items_for_org(
        self,
        org: str,
        project_number: int,
        view_number: int,
        fields: str | list[str] | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List items for an organization project view.

        `GET /orgs/{org}/projectsV2/{project_number}/views/{view_number}/items`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_external_properties_for_repos_get_organization_app_installations(
        self, org: str
    ) -> Any:
        """Get registered app installations for external custom properties.

        `GET /orgs/{org}/properties/installations`
        """
        raise NotImplementedError

    @capability()
    def orgs_external_properties_for_repos_register_organization_app_installation(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Register an app installation for external custom properties.

        `POST /orgs/{org}/properties/installations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_external_properties_for_repos_get_organization_definitions(self, org: str) -> Any:
        """Get all external custom properties for a GitHub App installation in an organization.

        `GET /orgs/{org}/properties/installations/schema`
        """
        raise NotImplementedError

    @capability()
    def orgs_external_properties_for_repos_create_or_update_organization_values(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create or update external custom property values for organization repositories.

        `PATCH /orgs/{org}/properties/installations/values`
        """
        raise NotImplementedError

    @capability()
    def orgs_external_properties_for_repos_create_or_update_values_for_organization_property(
        self, org: str, property_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update external custom property values for a property across organization repositories.

        `PATCH /orgs/{org}/properties/installations/values/{property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_external_properties_for_repos_delete_organization_values(
        self, org: str, property_name: str
    ) -> Any:
        """Remove all external custom property values for a property across all organization repositories.

        `DELETE /orgs/{org}/properties/installations/values/{property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_custom_properties_for_repos_get_organization_definitions(self, org: str) -> Any:
        """Get all custom properties for an organization.

        `GET /orgs/{org}/properties/schema`
        """
        raise NotImplementedError

    @capability()
    def orgs_custom_properties_for_repos_create_or_update_organization_definitions(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create or update custom properties for an organization.

        `PATCH /orgs/{org}/properties/schema`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_custom_properties_for_repos_get_organization_definition(
        self, org: str, custom_property_name: str
    ) -> Any:
        """Get a custom property for an organization.

        `GET /orgs/{org}/properties/schema/{custom_property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_custom_properties_for_repos_create_or_update_organization_definition(
        self, org: str, custom_property_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a custom property for an organization.

        `PUT /orgs/{org}/properties/schema/{custom_property_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_custom_properties_for_repos_delete_organization_definition(
        self, org: str, custom_property_name: str
    ) -> Any:
        """Remove a custom property for an organization.

        `DELETE /orgs/{org}/properties/schema/{custom_property_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_custom_properties_for_repos_get_organization_values(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        repository_query: str | None = None,
    ) -> Any:
        """List custom property values for organization repositories.

        `GET /orgs/{org}/properties/values`
        """
        raise NotImplementedError

    @capability()
    def orgs_custom_properties_for_repos_create_or_update_organization_values(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create or update custom property values for organization repositories.

        `PATCH /orgs/{org}/properties/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_public_members(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public organization members.

        `GET /orgs/{org}/public_members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_check_public_membership_for_user(self, org: str, username: str) -> Any:
        """Check public organization membership for a user.

        `GET /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_set_public_membership_for_authenticated_user(self, org: str, username: str) -> Any:
        """Set public organization membership for the authenticated user.

        `PUT /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_remove_public_membership_for_authenticated_user(self, org: str, username: str) -> Any:
        """Remove public organization membership for the authenticated user.

        `DELETE /orgs/{org}/public_members/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_for_org(
        self,
        org: str,
        type: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List organization repositories.

        `GET /orgs/{org}/repos`
        """
        raise NotImplementedError

    @capability()
    def repos_create_in_org(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization repository.

        `POST /orgs/{org}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_org_rulesets(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        targets: str | None = None,
    ) -> Any:
        """Get all organization repository rulesets.

        `GET /orgs/{org}/rulesets`
        """
        raise NotImplementedError

    @capability()
    def repos_create_org_ruleset(self, org: str, body: dict[str, Any]) -> Any:
        """Create an organization repository ruleset.

        `POST /orgs/{org}/rulesets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_org_rule_suites(
        self,
        org: str,
        ref: str | None = None,
        repository_name: str | None = None,
        time_period: str | None = None,
        actor_name: str | None = None,
        rule_suite_result: str | None = None,
        evaluate_status: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List organization rule suites.

        `GET /orgs/{org}/rulesets/rule-suites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_org_rule_suite(
        self, org: str, rule_suite_id: int, include_metadata: bool | None = None
    ) -> Any:
        """Get an organization rule suite.

        `GET /orgs/{org}/rulesets/rule-suites/{rule_suite_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_org_ruleset(self, org: str, ruleset_id: int) -> Any:
        """Get an organization repository ruleset.

        `GET /orgs/{org}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_update_org_ruleset(
        self, org: str, ruleset_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an organization repository ruleset.

        `PUT /orgs/{org}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_org_ruleset(self, org: str, ruleset_id: int) -> Any:
        """Delete an organization repository ruleset.

        `DELETE /orgs/{org}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_org_ruleset_history(
        self, org: str, ruleset_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """Get organization ruleset history.

        `GET /orgs/{org}/rulesets/{ruleset_id}/history`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_org_ruleset_version(self, org: str, ruleset_id: int, version_id: int) -> Any:
        """Get organization ruleset version.

        `GET /orgs/{org}/rulesets/{ruleset_id}/history/{version_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_alerts_for_org(
        self,
        org: str,
        state: str | None = None,
        secret_type: str | None = None,
        exclude_secret_types: str | None = None,
        exclude_providers: str | None = None,
        providers: str | None = None,
        resolution: str | None = None,
        assignee: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        validity: str | None = None,
        is_publicly_leaked: bool | None = None,
        is_multi_repo: bool | None = None,
        hide_secret: bool | None = None,
        is_bypassed: bool | None = None,
        included_metadata: str | None = None,
        owner_email_hash: str | None = None,
    ) -> Any:
        """List secret scanning alerts for an organization.

        `GET /orgs/{org}/secret-scanning/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_org_custom_patterns(
        self,
        org: str,
        state: str | None = None,
        push_protection: str | None = None,
        dry_run_status: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List organization custom patterns.

        `GET /orgs/{org}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_bulk_create_org_custom_patterns(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Bulk create organization custom patterns.

        `POST /orgs/{org}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def secret_scanning_bulk_delete_org_custom_patterns(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Bulk delete organization custom patterns.

        `DELETE /orgs/{org}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_bulk_dry_run_org_custom_patterns(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Bulk dry run organization custom patterns.

        `POST /orgs/{org}/secret-scanning/custom-patterns/dry-runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_get_bulk_dry_run_org_custom_patterns(
        self, org: str, dry_run_id: int
    ) -> Any:
        """Get bulk dry run status for organization custom patterns.

        `GET /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def secret_scanning_cancel_bulk_dry_run_org_custom_patterns(
        self, org: str, dry_run_id: int
    ) -> Any:
        """Cancel bulk dry run for organization custom patterns.

        `DELETE /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_update_org_custom_pattern(
        self, org: str, pattern_id: int, body: Any
    ) -> Any:
        """Update an organization custom pattern.

        `PATCH /orgs/{org}/secret-scanning/custom-patterns/{pattern_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_org_pattern_configs(self, org: str) -> Any:
        """List organization pattern configurations.

        `GET /orgs/{org}/secret-scanning/pattern-configurations`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_update_org_pattern_configs(self, org: str, body: dict[str, Any]) -> Any:
        """Update organization pattern configurations.

        `PATCH /orgs/{org}/secret-scanning/pattern-configurations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_list_org_repository_advisories(
        self,
        org: str,
        direction: str | None = None,
        sort: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
        state: str | None = None,
    ) -> Any:
        """List repository security advisories for an organization.

        `GET /orgs/{org}/security-advisories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_security_manager_teams(self, org: str) -> Any:
        """List security manager teams. Deprecated.

        `GET /orgs/{org}/security-managers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_add_security_manager_team(self, org: str, team_slug: str) -> Any:
        """Add a security manager team. Deprecated.

        `PUT /orgs/{org}/security-managers/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_remove_security_manager_team(self, org: str, team_slug: str) -> Any:
        """Remove a security manager team. Deprecated.

        `DELETE /orgs/{org}/security-managers/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_immutable_releases_settings(self, org: str) -> Any:
        """Get immutable releases settings for an organization.

        `GET /orgs/{org}/settings/immutable-releases`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_set_immutable_releases_settings(self, org: str, body: dict[str, Any]) -> Any:
        """Set immutable releases settings for an organization.

        `PUT /orgs/{org}/settings/immutable-releases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_immutable_releases_settings_repositories(
        self, org: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """List selected repositories for immutable releases enforcement.

        `GET /orgs/{org}/settings/immutable-releases/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_set_immutable_releases_settings_repositories(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for immutable releases enforcement.

        `PUT /orgs/{org}/settings/immutable-releases/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_enable_selected_repository_immutable_releases_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Enable a selected repository for immutable releases in an organization.

        `PUT /orgs/{org}/settings/immutable-releases/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def orgs_disable_selected_repository_immutable_releases_organization(
        self, org: str, repository_id: int
    ) -> Any:
        """Disable a selected repository for immutable releases in an organization.

        `DELETE /orgs/{org}/settings/immutable-releases/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def hosted_compute_list_network_configurations_for_org(
        self, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List hosted compute network configurations for an organization.

        `GET /orgs/{org}/settings/network-configurations`
        """
        raise NotImplementedError

    @capability()
    def hosted_compute_create_network_configuration_for_org(
        self, org: str, body: dict[str, Any]
    ) -> Any:
        """Create a hosted compute network configuration for an organization.

        `POST /orgs/{org}/settings/network-configurations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def hosted_compute_get_network_configuration_for_org(
        self, org: str, network_configuration_id: str
    ) -> Any:
        """Get a hosted compute network configuration for an organization.

        `GET /orgs/{org}/settings/network-configurations/{network_configuration_id}`
        """
        raise NotImplementedError

    @capability()
    def hosted_compute_update_network_configuration_for_org(
        self, org: str, network_configuration_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a hosted compute network configuration for an organization.

        `PATCH /orgs/{org}/settings/network-configurations/{network_configuration_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def hosted_compute_delete_network_configuration_from_org(
        self, org: str, network_configuration_id: str
    ) -> Any:
        """Delete a hosted compute network configuration from an organization.

        `DELETE /orgs/{org}/settings/network-configurations/{network_configuration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def hosted_compute_get_network_settings_for_org(
        self, org: str, network_settings_id: str
    ) -> Any:
        """Get a hosted compute network settings resource for an organization.

        `GET /orgs/{org}/settings/network-settings/{network_settings_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list(
        self,
        org: str,
        per_page: int | None = None,
        page: int | None = None,
        team_type: str | None = None,
    ) -> Any:
        """List teams.

        `GET /orgs/{org}/teams`
        """
        raise NotImplementedError

    @capability()
    def teams_create(self, org: str, body: dict[str, Any]) -> Any:
        """Create a team.

        `POST /orgs/{org}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_get_by_name(self, org: str, team_slug: str) -> Any:
        """Get a team by name.

        `GET /orgs/{org}/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability()
    def teams_update_in_org(
        self, org: str, team_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a team.

        `PATCH /orgs/{org}/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_delete_in_org(self, org: str, team_slug: str) -> Any:
        """Delete a team.

        `DELETE /orgs/{org}/teams/{team_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_copilot_team_customizations(self, org: str, team_slug: str) -> Any:
        """Get Copilot customizations for a team.

        `GET /orgs/{org}/teams/{team_slug}/copilot/customizations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_set_copilot_team_customizations(
        self, org: str, team_slug: str, body: dict[str, Any]
    ) -> Any:
        """Set Copilot customizations for a team.

        `PUT /orgs/{org}/teams/{team_slug}/copilot/customizations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_delete_copilot_team_customizations(self, org: str, team_slug: str) -> Any:
        """Delete Copilot customizations for a team.

        `DELETE /orgs/{org}/teams/{team_slug}/copilot/customizations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_pending_invitations_in_org(
        self, org: str, team_slug: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List pending team invitations.

        `GET /orgs/{org}/teams/{team_slug}/invitations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_members_in_org(
        self,
        org: str,
        team_slug: str,
        role: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List team members.

        `GET /orgs/{org}/teams/{team_slug}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_get_membership_for_user_in_org(self, org: str, team_slug: str, username: str) -> Any:
        """Get team membership for a user.

        `GET /orgs/{org}/teams/{team_slug}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_add_or_update_membership_for_user_in_org(
        self, org: str, team_slug: str, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add or update team membership for a user.

        `PUT /orgs/{org}/teams/{team_slug}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_remove_membership_for_user_in_org(
        self, org: str, team_slug: str, username: str
    ) -> Any:
        """Remove team membership for a user.

        `DELETE /orgs/{org}/teams/{team_slug}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_repos_in_org(
        self, org: str, team_slug: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List team repositories.

        `GET /orgs/{org}/teams/{team_slug}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_check_permissions_for_repo_in_org(
        self, org: str, team_slug: str, owner: str, repo: str
    ) -> Any:
        """Check team permissions for a repository.

        `GET /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_add_or_update_repo_permissions_in_org(
        self, org: str, team_slug: str, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add or update team repository permissions.

        `PUT /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_remove_repo_in_org(self, org: str, team_slug: str, owner: str, repo: str) -> Any:
        """Remove a repository from a team.

        `DELETE /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_child_in_org(
        self, org: str, team_slug: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List child teams.

        `GET /orgs/{org}/teams/{team_slug}/teams`
        """
        raise NotImplementedError

    @capability()
    def orgs_enable_or_disable_security_product_on_all_org_repos(
        self, org: str, security_product: str, enablement: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Enable or disable a security feature for an organization. Deprecated.

        `POST /orgs/{org}/{security_product}/{enablement}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def rate_limit_get(self) -> Any:
        """Get rate limit status for the authenticated user.

        `GET /rate_limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get(self, owner: str, repo: str) -> Any:
        """Get a repository.

        `GET /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability()
    def repos_update(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Update a repository.

        `PATCH /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete(self, owner: str, repo: str) -> Any:
        """Delete a repository.

        `DELETE /repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_artifacts_for_repo(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        page: int | None = None,
        name: str | None = None,
    ) -> Any:
        """List artifacts for a repository.

        `GET /repos/{owner}/{repo}/actions/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_artifact(self, owner: str, repo: str, artifact_id: int) -> Any:
        """Get an artifact.

        `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_artifact(self, owner: str, repo: str, artifact_id: int) -> Any:
        """Delete an artifact.

        `DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_download_artifact(
        self, owner: str, repo: str, artifact_id: int, archive_format: str
    ) -> Any:
        """Download an artifact.

        `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}/{archive_format}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_retention_limit_for_repository(
        self, owner: str, repo: str
    ) -> Any:
        """Get GitHub Actions cache retention limit for a repository.

        `GET /repos/{owner}/{repo}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_retention_limit_for_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache retention limit for a repository.

        `PUT /repos/{owner}/{repo}/actions/cache/retention-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_storage_limit_for_repository(self, owner: str, repo: str) -> Any:
        """Get GitHub Actions cache storage limit for a repository.

        `GET /repos/{owner}/{repo}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_actions_cache_storage_limit_for_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions cache storage limit for a repository.

        `PUT /repos/{owner}/{repo}/actions/cache/storage-limit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_usage(self, owner: str, repo: str) -> Any:
        """Get GitHub Actions cache usage for a repository.

        `GET /repos/{owner}/{repo}/actions/cache/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_actions_cache_list(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        page: int | None = None,
        ref: str | None = None,
        key: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> Any:
        """List GitHub Actions caches for a repository.

        `GET /repos/{owner}/{repo}/actions/caches`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_actions_cache_by_key(
        self, owner: str, repo: str, key: str, ref: str | None = None
    ) -> Any:
        """Delete GitHub Actions caches for a repository (using a cache key).

        `DELETE /repos/{owner}/{repo}/actions/caches`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_actions_cache_by_id(self, owner: str, repo: str, cache_id: int) -> Any:
        """Delete a GitHub Actions cache for a repository (using a cache ID).

        `DELETE /repos/{owner}/{repo}/actions/caches/{cache_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_concurrency_groups_for_repository(
        self, owner: str, repo: str, per_page: int | None = None, after: str | None = None
    ) -> Any:
        """List concurrency groups for a repository.

        `GET /repos/{owner}/{repo}/actions/concurrency_groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_concurrency_group_for_repository(
        self,
        owner: str,
        repo: str,
        concurrency_group_name: str,
        ahead_of_run: int | None = None,
        ahead_of_job: int | None = None,
    ) -> Any:
        """Get a concurrency group for a repository.

        `GET /repos/{owner}/{repo}/actions/concurrency_groups/{concurrency_group_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_job_for_workflow_run(self, owner: str, repo: str, job_id: int) -> Any:
        """Get a job for a workflow run.

        `GET /repos/{owner}/{repo}/actions/jobs/{job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_download_job_logs_for_workflow_run(self, owner: str, repo: str, job_id: int) -> Any:
        """Download job logs for a workflow run.

        `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs`
        """
        raise NotImplementedError

    @capability()
    def actions_re_run_job_for_workflow_run(
        self, owner: str, repo: str, job_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Re-run a job from a workflow run.

        `POST /repos/{owner}/{repo}/actions/jobs/{job_id}/rerun`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_download_step_logs_for_workflow_run_job(
        self, owner: str, repo: str, job_id: int, step_number: int
    ) -> Any:
        """Download step logs for a workflow run job.

        `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/steps/{step_number}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_custom_oidc_sub_claim_for_repo(self, owner: str, repo: str) -> Any:
        """Get the customization template for an OIDC subject claim for a repository.

        `GET /repos/{owner}/{repo}/actions/oidc/customization/sub`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_custom_oidc_sub_claim_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set the customization template for an OIDC subject claim for a repository.

        `PUT /repos/{owner}/{repo}/actions/oidc/customization/sub`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_organization_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository organization secrets.

        `GET /repos/{owner}/{repo}/actions/organization-secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_organization_variables(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository organization variables.

        `GET /repos/{owner}/{repo}/actions/organization-variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_github_actions_permissions_repository(self, owner: str, repo: str) -> Any:
        """Get GitHub Actions permissions for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_github_actions_permissions_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set GitHub Actions permissions for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow_access_to_repository(self, owner: str, repo: str) -> Any:
        """Get the level of access for workflows outside of the repository.

        `GET /repos/{owner}/{repo}/actions/permissions/access`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_workflow_access_to_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set the level of access for workflows outside of the repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/access`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_artifact_and_log_retention_settings_repository(
        self, owner: str, repo: str
    ) -> Any:
        """Get artifact and log retention settings for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_artifact_and_log_retention_settings_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set artifact and log retention settings for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_fork_pr_contributor_approval_permissions_repository(
        self, owner: str, repo: str
    ) -> Any:
        """Get fork PR contributor approval permissions for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_fork_pr_contributor_approval_permissions_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set fork PR contributor approval permissions for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_private_repo_fork_pr_workflows_settings_repository(
        self, owner: str, repo: str
    ) -> Any:
        """Get private repo fork PR workflow settings for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_private_repo_fork_pr_workflows_settings_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set private repo fork PR workflow settings for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_allowed_actions_repository(self, owner: str, repo: str) -> Any:
        """Get allowed actions and reusable workflows for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions/selected-actions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_allowed_actions_repository(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Set allowed actions and reusable workflows for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/selected-actions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_github_actions_default_workflow_permissions_repository(
        self, owner: str, repo: str
    ) -> Any:
        """Get default workflow permissions for a repository.

        `GET /repos/{owner}/{repo}/actions/permissions/workflow`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_github_actions_default_workflow_permissions_repository(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set default workflow permissions for a repository.

        `PUT /repos/{owner}/{repo}/actions/permissions/workflow`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_repo_actions_policies(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        page: int | None = None,
        has_parents: bool | None = None,
    ) -> Any:
        """List repository Actions policies.

        `GET /repos/{owner}/{repo}/actions/policies`
        """
        raise NotImplementedError

    @capability()
    def actions_create_repo_actions_policy(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a repository Actions policy.

        `POST /repos/{owner}/{repo}/actions/policies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_repo_actions_policy(self, owner: str, repo: str, policy_id: int) -> Any:
        """Get a repository Actions policy.

        `GET /repos/{owner}/{repo}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_update_repo_actions_policy(
        self, owner: str, repo: str, policy_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a repository Actions policy.

        `PUT /repos/{owner}/{repo}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_repo_actions_policy(self, owner: str, repo: str, policy_id: int) -> Any:
        """Delete a repository Actions policy.

        `DELETE /repos/{owner}/{repo}/actions/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_self_hosted_runners_for_repo(
        self,
        owner: str,
        repo: str,
        name: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List self-hosted runners for a repository.

        `GET /repos/{owner}/{repo}/actions/runners`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_runner_version_deprecation_for_repo(
        self, owner: str, repo: str, version: str
    ) -> Any:
        """Get runner version end-of-life schedule for a repository.

        `GET /repos/{owner}/{repo}/actions/runners/deprecations/{version}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_runner_applications_for_repo(self, owner: str, repo: str) -> Any:
        """List runner applications for a repository.

        `GET /repos/{owner}/{repo}/actions/runners/downloads`
        """
        raise NotImplementedError

    @capability()
    def actions_generate_runner_jitconfig_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create configuration for a just-in-time runner for a repository.

        `POST /repos/{owner}/{repo}/actions/runners/generate-jitconfig`
        """
        raise NotImplementedError

    @capability()
    def actions_create_registration_token_for_repo(self, owner: str, repo: str) -> Any:
        """Create a registration token for a repository.

        `POST /repos/{owner}/{repo}/actions/runners/registration-token`
        """
        raise NotImplementedError

    @capability()
    def actions_create_remove_token_for_repo(self, owner: str, repo: str) -> Any:
        """Create a remove token for a repository.

        `POST /repos/{owner}/{repo}/actions/runners/remove-token`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_self_hosted_runner_for_repo(self, owner: str, repo: str, runner_id: int) -> Any:
        """Get a self-hosted runner for a repository.

        `GET /repos/{owner}/{repo}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_self_hosted_runner_from_repo(
        self, owner: str, repo: str, runner_id: int
    ) -> Any:
        """Delete a self-hosted runner from a repository.

        `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_labels_for_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int
    ) -> Any:
        """List labels for a self-hosted runner for a repository.

        `GET /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability()
    def actions_add_custom_labels_to_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, body: dict[str, Any]
    ) -> Any:
        """Add custom labels to a self-hosted runner for a repository.

        `POST /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_set_custom_labels_for_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, body: dict[str, Any]
    ) -> Any:
        """Set custom labels for a self-hosted runner for a repository.

        `PUT /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_all_custom_labels_from_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int
    ) -> Any:
        """Remove all custom labels from a self-hosted runner for a repository.

        `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_remove_custom_label_from_self_hosted_runner_for_repo(
        self, owner: str, repo: str, runner_id: int, name: str
    ) -> Any:
        """Remove a custom label from a self-hosted runner for a repository.

        `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_workflow_runs_for_repo(
        self,
        owner: str,
        repo: str,
        actor: str | None = None,
        branch: str | None = None,
        event: str | None = None,
        status: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
        created: str | None = None,
        exclude_pull_requests: bool | None = None,
        check_suite_id: int | None = None,
        head_sha: str | None = None,
    ) -> Any:
        """List workflow runs for a repository.

        `GET /repos/{owner}/{repo}/actions/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow_run(
        self, owner: str, repo: str, run_id: int, exclude_pull_requests: bool | None = None
    ) -> Any:
        """Get a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_workflow_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Delete a workflow run.

        `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_reviews_for_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Get the review history for a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/approvals`
        """
        raise NotImplementedError

    @capability()
    def actions_approve_workflow_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Approve a workflow run for a fork pull request.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/approve`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_workflow_run_artifacts(
        self,
        owner: str,
        repo: str,
        run_id: int,
        per_page: int | None = None,
        page: int | None = None,
        name: str | None = None,
        direction: str | None = None,
    ) -> Any:
        """List workflow run artifacts.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        exclude_pull_requests: bool | None = None,
    ) -> Any:
        """Get a workflow run attempt.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_jobs_for_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List jobs for a workflow run attempt.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_download_workflow_run_attempt_logs(
        self, owner: str, repo: str, run_id: int, attempt_number: int
    ) -> Any:
        """Download workflow run attempt logs.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/logs`
        """
        raise NotImplementedError

    @capability()
    def actions_cancel_workflow_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Cancel a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/cancel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_concurrency_groups_for_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List concurrency groups for a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/concurrency_groups`
        """
        raise NotImplementedError

    @capability()
    def actions_review_custom_gates_for_run(
        self, owner: str, repo: str, run_id: int, body: dict[str, Any]
    ) -> Any:
        """Review custom deployment protection rules for a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/deployment_protection_rule`
        """
        raise NotImplementedError

    @capability()
    def actions_force_cancel_workflow_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Force cancel a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/force-cancel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_jobs_for_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        filter: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List jobs for a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_download_workflow_run_logs(self, owner: str, repo: str, run_id: int) -> Any:
        """Download workflow run logs.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/logs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_workflow_run_logs(self, owner: str, repo: str, run_id: int) -> Any:
        """Delete workflow run logs.

        `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_pending_deployments_for_run(self, owner: str, repo: str, run_id: int) -> Any:
        """Get pending deployments for a workflow run.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments`
        """
        raise NotImplementedError

    @capability()
    def actions_review_pending_deployments_for_run(
        self, owner: str, repo: str, run_id: int, body: dict[str, Any]
    ) -> Any:
        """Review pending deployments for a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments`
        """
        raise NotImplementedError

    @capability()
    def actions_re_run_workflow(
        self, owner: str, repo: str, run_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Re-run a workflow.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun`
        """
        raise NotImplementedError

    @capability()
    def actions_re_run_workflow_failed_jobs(
        self, owner: str, repo: str, run_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Re-run failed jobs from a workflow run.

        `POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun-failed-jobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow_run_usage(self, owner: str, repo: str, run_id: int) -> Any:
        """Get workflow run usage.

        `GET /repos/{owner}/{repo}/actions/runs/{run_id}/timing`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository secrets.

        `GET /repos/{owner}/{repo}/actions/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_repo_public_key(self, owner: str, repo: str) -> Any:
        """Get a repository public key.

        `GET /repos/{owner}/{repo}/actions/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Get a repository secret.

        `GET /repos/{owner}/{repo}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_create_or_update_repo_secret(
        self, owner: str, repo: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a repository secret.

        `PUT /repos/{owner}/{repo}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Delete a repository secret.

        `DELETE /repos/{owner}/{repo}/actions/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_variables(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository variables.

        `GET /repos/{owner}/{repo}/actions/variables`
        """
        raise NotImplementedError

    @capability()
    def actions_create_repo_variable(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a repository variable.

        `POST /repos/{owner}/{repo}/actions/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_repo_variable(self, owner: str, repo: str, name: str) -> Any:
        """Get a repository variable.

        `GET /repos/{owner}/{repo}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability()
    def actions_update_repo_variable(
        self, owner: str, repo: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Update a repository variable.

        `PATCH /repos/{owner}/{repo}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_repo_variable(self, owner: str, repo: str, name: str) -> Any:
        """Delete a repository variable.

        `DELETE /repos/{owner}/{repo}/actions/variables/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_repo_workflows(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository workflows.

        `GET /repos/{owner}/{repo}/actions/workflows`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow(self, owner: str, repo: str, workflow_id: int | str) -> Any:
        """Get a workflow.

        `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_disable_workflow(self, owner: str, repo: str, workflow_id: int | str) -> Any:
        """Disable a workflow.

        `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable`
        """
        raise NotImplementedError

    @capability()
    def actions_create_workflow_dispatch(
        self, owner: str, repo: str, workflow_id: int | str, body: dict[str, Any]
    ) -> Any:
        """Create a workflow dispatch event.

        `POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_enable_workflow(self, owner: str, repo: str, workflow_id: int | str) -> Any:
        """Enable a workflow.

        `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_workflow_runs(
        self,
        owner: str,
        repo: str,
        workflow_id: int | str,
        actor: str | None = None,
        branch: str | None = None,
        event: str | None = None,
        status: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
        created: str | None = None,
        exclude_pull_requests: bool | None = None,
        check_suite_id: int | None = None,
        head_sha: str | None = None,
    ) -> Any:
        """List workflow runs for a workflow.

        `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_workflow_usage(self, owner: str, repo: str, workflow_id: int | str) -> Any:
        """Get workflow usage.

        `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/timing`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_activities(
        self,
        owner: str,
        repo: str,
        direction: str | None = None,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        ref: str | None = None,
        actor: str | None = None,
        time_period: str | None = None,
        activity_type: str | None = None,
    ) -> Any:
        """List repository activities.

        `GET /repos/{owner}/{repo}/activity`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_repo_organization_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository organization secrets.

        `GET /repos/{owner}/{repo}/agents/organization-secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_repo_organization_variables(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository organization variables.

        `GET /repos/{owner}/{repo}/agents/organization-variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_repo_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository secrets.

        `GET /repos/{owner}/{repo}/agents/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_repo_public_key(self, owner: str, repo: str) -> Any:
        """Get a repository public key.

        `GET /repos/{owner}/{repo}/agents/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Get a repository secret.

        `GET /repos/{owner}/{repo}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_create_or_update_repo_secret(
        self, owner: str, repo: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a repository secret.

        `PUT /repos/{owner}/{repo}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_delete_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Delete a repository secret.

        `DELETE /repos/{owner}/{repo}/agents/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_list_repo_variables(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository variables.

        `GET /repos/{owner}/{repo}/agents/variables`
        """
        raise NotImplementedError

    @capability()
    def agents_create_repo_variable(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a repository variable.

        `POST /repos/{owner}/{repo}/agents/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def agents_get_repo_variable(self, owner: str, repo: str, name: str) -> Any:
        """Get a repository variable.

        `GET /repos/{owner}/{repo}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability()
    def agents_update_repo_variable(
        self, owner: str, repo: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Update a repository variable.

        `PATCH /repos/{owner}/{repo}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def agents_delete_repo_variable(self, owner: str, repo: str, name: str) -> Any:
        """Delete a repository variable.

        `DELETE /repos/{owner}/{repo}/agents/variables/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_assignees(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List assignees.

        `GET /repos/{owner}/{repo}/assignees`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_check_user_can_be_assigned(self, owner: str, repo: str, assignee: str) -> Any:
        """Check if a user can be assigned.

        `GET /repos/{owner}/{repo}/assignees/{assignee}`
        """
        raise NotImplementedError

    @capability()
    def repos_create_attestation(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create an attestation.

        `POST /repos/{owner}/{repo}/attestations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_attestations(
        self,
        owner: str,
        repo: str,
        subject_digest: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        predicate_type: str | None = None,
    ) -> Any:
        """List attestations.

        `GET /repos/{owner}/{repo}/attestations/{subject_digest}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_autolinks(self, owner: str, repo: str) -> Any:
        """Get all autolinks of a repository.

        `GET /repos/{owner}/{repo}/autolinks`
        """
        raise NotImplementedError

    @capability()
    def repos_create_autolink(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create an autolink reference for a repository.

        `POST /repos/{owner}/{repo}/autolinks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_autolink(self, owner: str, repo: str, autolink_id: int) -> Any:
        """Get an autolink reference of a repository.

        `GET /repos/{owner}/{repo}/autolinks/{autolink_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_autolink(self, owner: str, repo: str, autolink_id: int) -> Any:
        """Delete an autolink reference from a repository.

        `DELETE /repos/{owner}/{repo}/autolinks/{autolink_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_check_automated_security_fixes(self, owner: str, repo: str) -> Any:
        """Check if Dependabot security updates are enabled for a repository.

        `GET /repos/{owner}/{repo}/automated-security-fixes`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_enable_automated_security_fixes(self, owner: str, repo: str) -> Any:
        """Enable Dependabot security updates.

        `PUT /repos/{owner}/{repo}/automated-security-fixes`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_disable_automated_security_fixes(self, owner: str, repo: str) -> Any:
        """Disable Dependabot security updates.

        `DELETE /repos/{owner}/{repo}/automated-security-fixes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_branches(
        self,
        owner: str,
        repo: str,
        protected: bool | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List branches.

        `GET /repos/{owner}/{repo}/branches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_branch(self, owner: str, repo: str, branch: str) -> Any:
        """Get a branch.

        `GET /repos/{owner}/{repo}/branches/{branch}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_branch_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Get branch protection.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_update_branch_protection(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Update branch protection.

        `PUT /repos/{owner}/{repo}/branches/{branch}/protection`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_branch_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Delete branch protection.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_admin_branch_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Get admin branch protection.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`
        """
        raise NotImplementedError

    @capability()
    def repos_set_admin_branch_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Set admin branch protection.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_admin_branch_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Delete admin branch protection.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_pull_request_review_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Get pull request review protection.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`
        """
        raise NotImplementedError

    @capability()
    def repos_update_pull_request_review_protection(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update pull request review protection.

        `PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_pull_request_review_protection(
        self, owner: str, repo: str, branch: str
    ) -> Any:
        """Delete pull request review protection.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_commit_signature_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Get commit signature protection.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`
        """
        raise NotImplementedError

    @capability()
    def repos_create_commit_signature_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Create commit signature protection.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_commit_signature_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Delete commit signature protection.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_status_checks_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Get status checks protection.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`
        """
        raise NotImplementedError

    @capability()
    def repos_update_status_check_protection(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update status check protection.

        `PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_status_check_protection(self, owner: str, repo: str, branch: str) -> Any:
        """Remove status check protection.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_all_status_check_contexts(self, owner: str, repo: str, branch: str) -> Any:
        """Get all status check contexts.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`
        """
        raise NotImplementedError

    @capability()
    def repos_add_status_check_contexts(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Add status check contexts.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_set_status_check_contexts(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Set status check contexts.

        `PUT /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_status_check_contexts(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Remove status check contexts.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_access_restrictions(self, owner: str, repo: str, branch: str) -> Any:
        """Get access restrictions.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_access_restrictions(self, owner: str, repo: str, branch: str) -> Any:
        """Delete access restrictions.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_apps_with_access_to_protected_branch(
        self, owner: str, repo: str, branch: str
    ) -> Any:
        """Get apps with access to the protected branch.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`
        """
        raise NotImplementedError

    @capability()
    def repos_add_app_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Add app access restrictions.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_set_app_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Set app access restrictions.

        `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_app_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Remove app access restrictions.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_teams_with_access_to_protected_branch(
        self, owner: str, repo: str, branch: str
    ) -> Any:
        """Get teams with access to the protected branch.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`
        """
        raise NotImplementedError

    @capability()
    def repos_add_team_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Add team access restrictions.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_set_team_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Set team access restrictions.

        `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_team_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any] | list[str] | None = None
    ) -> Any:
        """Remove team access restrictions.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_users_with_access_to_protected_branch(
        self, owner: str, repo: str, branch: str
    ) -> Any:
        """Get users with access to the protected branch.

        `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`
        """
        raise NotImplementedError

    @capability()
    def repos_add_user_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Add user access restrictions.

        `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_set_user_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Set user access restrictions.

        `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_user_access_restrictions(
        self, owner: str, repo: str, branch: str, body: dict[str, Any]
    ) -> Any:
        """Remove user access restrictions.

        `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`
        """
        raise NotImplementedError

    @capability()
    def repos_rename_branch(self, owner: str, repo: str, branch: str, body: dict[str, Any]) -> Any:
        """Rename a branch.

        `POST /repos/{owner}/{repo}/branches/{branch}/rename`
        """
        raise NotImplementedError

    @capability()
    def checks_create(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a check run.

        `POST /repos/{owner}/{repo}/check-runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_get(self, owner: str, repo: str, check_run_id: int) -> Any:
        """Get a check run.

        `GET /repos/{owner}/{repo}/check-runs/{check_run_id}`
        """
        raise NotImplementedError

    @capability()
    def checks_update(self, owner: str, repo: str, check_run_id: int, body: dict[str, Any]) -> Any:
        """Update a check run.

        `PATCH /repos/{owner}/{repo}/check-runs/{check_run_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_list_annotations(
        self,
        owner: str,
        repo: str,
        check_run_id: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List check run annotations.

        `GET /repos/{owner}/{repo}/check-runs/{check_run_id}/annotations`
        """
        raise NotImplementedError

    @capability()
    def checks_rerequest_run(self, owner: str, repo: str, check_run_id: int) -> Any:
        """Rerequest a check run.

        `POST /repos/{owner}/{repo}/check-runs/{check_run_id}/rerequest`
        """
        raise NotImplementedError

    @capability()
    def checks_create_suite(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a check suite.

        `POST /repos/{owner}/{repo}/check-suites`
        """
        raise NotImplementedError

    @capability()
    def checks_set_suites_preferences(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Update repository preferences for check suites.

        `PATCH /repos/{owner}/{repo}/check-suites/preferences`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_get_suite(self, owner: str, repo: str, check_suite_id: int) -> Any:
        """Get a check suite.

        `GET /repos/{owner}/{repo}/check-suites/{check_suite_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_list_for_suite(
        self,
        owner: str,
        repo: str,
        check_suite_id: int,
        check_name: str | None = None,
        status: str | None = None,
        filter: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List check runs in a check suite.

        `GET /repos/{owner}/{repo}/check-suites/{check_suite_id}/check-runs`
        """
        raise NotImplementedError

    @capability()
    def checks_rerequest_suite(self, owner: str, repo: str, check_suite_id: int) -> Any:
        """Rerequest a check suite.

        `POST /repos/{owner}/{repo}/check-suites/{check_suite_id}/rerequest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_quality_list_findings_for_repo(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
        state: str | None = None,
    ) -> Any:
        """List code quality findings for a repository.

        `GET /repos/{owner}/{repo}/code-quality/findings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_quality_get_finding(self, owner: str, repo: str, finding_number: int) -> Any:
        """Get a code quality finding.

        `GET /repos/{owner}/{repo}/code-quality/findings/{finding_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_quality_get_setup(self, owner: str, repo: str) -> Any:
        """Get a code quality setup configuration.

        `GET /repos/{owner}/{repo}/code-quality/setup`
        """
        raise NotImplementedError

    @capability()
    def code_quality_update_setup(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Update a code quality setup configuration.

        `PATCH /repos/{owner}/{repo}/code-quality/setup`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_create_agentic_autofix(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Send code scanning alerts to agentic autofix.

        `POST /repos/{owner}/{repo}/code-scanning/agentic-autofixes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_ai_scan_enablement(self, owner: str, repo: str) -> Any:
        """Get AI Scan enablement for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/ai-scan`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_update_ai_scan_enablement(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Update AI Scan enablement for a repository.

        `PATCH /repos/{owner}/{repo}/code-scanning/ai-scan`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_list_alerts_for_repo(
        self,
        owner: str,
        repo: str,
        tool_name: str | None = None,
        tool_guid: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        ref: str | None = None,
        pr: int | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
        sort: str | None = None,
        state: str | None = None,
        severity: str | None = None,
        assignees: str | None = None,
    ) -> Any:
        """List code scanning alerts for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_alert(self, owner: str, repo: str, alert_number: int) -> Any:
        """Get a code scanning alert.

        `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_update_alert(
        self, owner: str, repo: str, alert_number: int, body: dict[str, Any]
    ) -> Any:
        """Update a code scanning alert.

        `PATCH /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_autofix(self, owner: str, repo: str, alert_number: int) -> Any:
        """Get the status of an autofix for a code scanning alert.

        `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_create_autofix(self, owner: str, repo: str, alert_number: int) -> Any:
        """Create an autofix for a code scanning alert.

        `POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_commit_autofix(
        self, owner: str, repo: str, alert_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Commit an autofix for a code scanning alert.

        `POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_list_alert_instances(
        self,
        owner: str,
        repo: str,
        alert_number: int,
        page: int | None = None,
        per_page: int | None = None,
        ref: str | None = None,
        pr: int | None = None,
    ) -> Any:
        """List instances of a code scanning alert.

        `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_list_recent_analyses(
        self,
        owner: str,
        repo: str,
        tool_name: str | None = None,
        tool_guid: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        pr: int | None = None,
        ref: str | None = None,
        sarif_id: str | None = None,
        direction: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List code scanning analyses for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/analyses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_analysis(self, owner: str, repo: str, analysis_id: int) -> Any:
        """Get a code scanning analysis for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_scanning_delete_analysis(
        self, owner: str, repo: str, analysis_id: int, confirm_delete: str | None = None
    ) -> Any:
        """Delete a code scanning analysis from a repository.

        `DELETE /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_list_codeql_databases(self, owner: str, repo: str) -> Any:
        """List CodeQL databases for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/codeql/databases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_codeql_database(self, owner: str, repo: str, language: str) -> Any:
        """Get a CodeQL database for a repository.

        `GET /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def code_scanning_delete_codeql_database(self, owner: str, repo: str, language: str) -> Any:
        """Delete a CodeQL database.

        `DELETE /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_create_variant_analysis(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a CodeQL variant analysis.

        `POST /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_variant_analysis(
        self, owner: str, repo: str, codeql_variant_analysis_id: int
    ) -> Any:
        """Get the summary of a CodeQL variant analysis.

        `GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_variant_analysis_repo_task(
        self,
        owner: str,
        repo: str,
        codeql_variant_analysis_id: int,
        repo_owner: str,
        repo_name: str,
    ) -> Any:
        """Get the analysis status of a repository in a CodeQL variant analysis.

        `GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}/repos/{repo_owner}/{repo_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_default_setup(self, owner: str, repo: str) -> Any:
        """Get a code scanning default setup configuration.

        `GET /repos/{owner}/{repo}/code-scanning/default-setup`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_update_default_setup(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Update a code scanning default setup configuration.

        `PATCH /repos/{owner}/{repo}/code-scanning/default-setup`
        """
        raise NotImplementedError

    @capability()
    def code_scanning_upload_sarif(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Upload an analysis as SARIF data.

        `POST /repos/{owner}/{repo}/code-scanning/sarifs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_scanning_get_sarif(self, owner: str, repo: str, sarif_id: str) -> Any:
        """Get information about a SARIF upload.

        `GET /repos/{owner}/{repo}/code-scanning/sarifs/{sarif_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def code_security_get_configuration_for_repository(self, owner: str, repo: str) -> Any:
        """Get the code security configuration associated with a repository.

        `GET /repos/{owner}/{repo}/code-security-configuration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_codeowners_errors(self, owner: str, repo: str, ref: str | None = None) -> Any:
        """List CODEOWNERS errors.

        `GET /repos/{owner}/{repo}/codeowners/errors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_in_repository_for_authenticated_user(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List codespaces in a repository for the authenticated user.

        `GET /repos/{owner}/{repo}/codespaces`
        """
        raise NotImplementedError

    @capability()
    def codespaces_create_with_repo_for_authenticated_user(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a codespace in a repository.

        `POST /repos/{owner}/{repo}/codespaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_devcontainers_in_repository_for_authenticated_user(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List devcontainer configurations in a repository for the authenticated user.

        `GET /repos/{owner}/{repo}/codespaces/devcontainers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_repo_machines_for_authenticated_user(
        self,
        owner: str,
        repo: str,
        location: str | None = None,
        client_ip: str | None = None,
        ref: str | None = None,
    ) -> Any:
        """List available machine types for a repository.

        `GET /repos/{owner}/{repo}/codespaces/machines`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_pre_flight_with_repo_for_authenticated_user(
        self, owner: str, repo: str, ref: str | None = None, client_ip: str | None = None
    ) -> Any:
        """Get default attributes for a codespace.

        `GET /repos/{owner}/{repo}/codespaces/new`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_check_permissions_for_devcontainer(
        self, owner: str, repo: str, ref: str, devcontainer_path: str
    ) -> Any:
        """Check if permissions defined by a devcontainer have been accepted by the authenticated user.

        `GET /repos/{owner}/{repo}/codespaces/permissions_check`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_repo_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository secrets.

        `GET /repos/{owner}/{repo}/codespaces/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_repo_public_key(self, owner: str, repo: str) -> Any:
        """Get a repository public key.

        `GET /repos/{owner}/{repo}/codespaces/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Get a repository secret.

        `GET /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_create_or_update_repo_secret(
        self, owner: str, repo: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a repository secret.

        `PUT /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Delete a repository secret.

        `DELETE /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_collaborators(
        self,
        owner: str,
        repo: str,
        affiliation: str | None = None,
        permission: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository collaborators.

        `GET /repos/{owner}/{repo}/collaborators`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_check_collaborator(self, owner: str, repo: str, username: str) -> Any:
        """Check if a user is a repository collaborator.

        `GET /repos/{owner}/{repo}/collaborators/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_add_collaborator(
        self, owner: str, repo: str, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add a repository collaborator.

        `PUT /repos/{owner}/{repo}/collaborators/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_remove_collaborator(self, owner: str, repo: str, username: str) -> Any:
        """Remove a repository collaborator.

        `DELETE /repos/{owner}/{repo}/collaborators/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_collaborator_permission_level(self, owner: str, repo: str, username: str) -> Any:
        """Get repository permissions for a user.

        `GET /repos/{owner}/{repo}/collaborators/{username}/permission`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_commit_comments_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List commit comments for a repository.

        `GET /repos/{owner}/{repo}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_commit_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Get a commit comment.

        `GET /repos/{owner}/{repo}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_update_commit_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a commit comment.

        `PATCH /repos/{owner}/{repo}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_commit_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Delete a commit comment.

        `DELETE /repos/{owner}/{repo}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reactions_list_for_commit_comment(
        self,
        owner: str,
        repo: str,
        comment_id: int,
        content: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reactions for a commit comment.

        `GET /repos/{owner}/{repo}/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability()
    def reactions_create_for_commit_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Create reaction for a commit comment.

        `POST /repos/{owner}/{repo}/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reactions_delete_for_commit_comment(
        self, owner: str, repo: str, comment_id: int, reaction_id: int
    ) -> Any:
        """Delete a commit comment reaction.

        `DELETE /repos/{owner}/{repo}/comments/{comment_id}/reactions/{reaction_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_commits(
        self,
        owner: str,
        repo: str,
        sha: str | None = None,
        path: str | None = None,
        author: str | None = None,
        committer: str | None = None,
        since: str | None = None,
        until: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List commits.

        `GET /repos/{owner}/{repo}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_branches_for_head_commit(self, owner: str, repo: str, commit_sha: str) -> Any:
        """List branches for HEAD commit.

        `GET /repos/{owner}/{repo}/commits/{commit_sha}/branches-where-head`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_comments_for_commit(
        self,
        owner: str,
        repo: str,
        commit_sha: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List commit comments.

        `GET /repos/{owner}/{repo}/commits/{commit_sha}/comments`
        """
        raise NotImplementedError

    @capability()
    def repos_create_commit_comment(
        self, owner: str, repo: str, commit_sha: str, body: dict[str, Any]
    ) -> Any:
        """Create a commit comment.

        `POST /repos/{owner}/{repo}/commits/{commit_sha}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_pull_requests_associated_with_commit(
        self,
        owner: str,
        repo: str,
        commit_sha: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List pull requests associated with a commit.

        `GET /repos/{owner}/{repo}/commits/{commit_sha}/pulls`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_commit(
        self, owner: str, repo: str, ref: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """Get a commit.

        `GET /repos/{owner}/{repo}/commits/{ref}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_list_for_ref(
        self,
        owner: str,
        repo: str,
        ref: str,
        check_name: str | None = None,
        status: str | None = None,
        filter: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
        app_id: int | None = None,
    ) -> Any:
        """List check runs for a Git reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/check-runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def checks_list_suites_for_ref(
        self,
        owner: str,
        repo: str,
        ref: str,
        app_id: int | None = None,
        check_name: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List check suites for a Git reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/check-suites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_combined_status_for_ref(
        self, owner: str, repo: str, ref: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """Get the combined status for a specific reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/status`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_commit_statuses_for_ref(
        self, owner: str, repo: str, ref: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List commit statuses for a reference.

        `GET /repos/{owner}/{repo}/commits/{ref}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_community_profile_metrics(self, owner: str, repo: str) -> Any:
        """Get community profile metrics.

        `GET /repos/{owner}/{repo}/community/profile`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_compare_commits(
        self,
        owner: str,
        repo: str,
        basehead: str,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """Compare two commits.

        `GET /repos/{owner}/{repo}/compare/{basehead}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_content(
        self, owner: str, repo: str, path: str, ref: str | None = None, body: Any = None
    ) -> Any:
        """Get repository content.

        `GET /repos/{owner}/{repo}/contents/{path}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_create_or_update_file_contents(
        self, owner: str, repo: str, path: str, body: dict[str, Any]
    ) -> Any:
        """Create or update file contents.

        `PUT /repos/{owner}/{repo}/contents/{path}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_file(self, owner: str, repo: str, path: str, body: dict[str, Any]) -> Any:
        """Delete a file.

        `DELETE /repos/{owner}/{repo}/contents/{path}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_contributors(
        self,
        owner: str,
        repo: str,
        anon: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository contributors.

        `GET /repos/{owner}/{repo}/contributors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_copilot_cloud_agent_configuration(self, owner: str, repo: str) -> Any:
        """Get Copilot cloud agent configuration for a repository.

        `GET /repos/{owner}/{repo}/copilot/cloud-agent/configuration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_get_repository_code_review_settings(self, owner: str, repo: str) -> Any:
        """Get Copilot code review settings for a repository.

        `GET /repos/{owner}/{repo}/copilot/code-review/settings`
        """
        raise NotImplementedError

    @capability()
    def copilot_update_repository_code_review_settings(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Update Copilot code review settings for a repository.

        `PATCH /repos/{owner}/{repo}/copilot/code-review/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_alerts_for_repo(
        self,
        owner: str,
        repo: str,
        classification: str | None = None,
        state: str | None = None,
        severity: str | None = None,
        ecosystem: str | None = None,
        package: str | None = None,
        manifest: str | None = None,
        epss_percentage: str | None = None,
        has: str | list[str] | None = None,
        assignee: str | None = None,
        scope: str | None = None,
        relationship: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Dependabot alerts for a repository.

        `GET /repos/{owner}/{repo}/dependabot/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_alert(self, owner: str, repo: str, alert_number: int) -> Any:
        """Get a Dependabot alert.

        `GET /repos/{owner}/{repo}/dependabot/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability()
    def dependabot_update_alert(
        self, owner: str, repo: str, alert_number: int, body: dict[str, Any]
    ) -> Any:
        """Update a Dependabot alert.

        `PATCH /repos/{owner}/{repo}/dependabot/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_repository_runner_settings(self, owner: str, repo: str) -> Any:
        """Get repository Dependabot runner settings.

        `GET /repos/{owner}/{repo}/dependabot/runner-settings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_set_repository_runner_settings(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set repository Dependabot runner settings.

        `PUT /repos/{owner}/{repo}/dependabot/runner-settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_list_repo_secrets(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository secrets.

        `GET /repos/{owner}/{repo}/dependabot/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_repo_public_key(self, owner: str, repo: str) -> Any:
        """Get a repository public key.

        `GET /repos/{owner}/{repo}/dependabot/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Get a repository secret.

        `GET /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_create_or_update_repo_secret(
        self, owner: str, repo: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a repository secret.

        `PUT /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dependabot_delete_repo_secret(self, owner: str, repo: str, secret_name: str) -> Any:
        """Delete a repository secret.

        `DELETE /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability()
    def dependabot_trigger_version_update(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Trigger a Dependabot version update.

        `POST /repos/{owner}/{repo}/dependabot/updates`
        """
        raise NotImplementedError

    @capability()
    def dependabot_trigger_multi_ecosystem_group_update(
        self, owner: str, repo: str, group_name: str
    ) -> Any:
        """Trigger Dependabot version updates for a multi-ecosystem group.

        `POST /repos/{owner}/{repo}/dependabot/updates/multi-ecosystem-groups/{group_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependabot_get_update_job(self, owner: str, repo: str, update_job_id: int) -> Any:
        """Get a Dependabot version update job.

        `GET /repos/{owner}/{repo}/dependabot/updates/{update_job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependency_graph_diff_range(
        self, owner: str, repo: str, basehead: str, name: str | None = None
    ) -> Any:
        """Get a diff of the dependencies between commits.

        `GET /repos/{owner}/{repo}/dependency-graph/compare/{basehead}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependency_graph_export_sbom(self, owner: str, repo: str) -> Any:
        """Export a software bill of materials (SBOM) for a repository. Deprecated.

        `GET /repos/{owner}/{repo}/dependency-graph/sbom`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dependency_graph_fetch_sbom_report(self, owner: str, repo: str, sbom_uuid: str) -> Any:
        """Fetch a software bill of materials (SBOM) for a repository.

        `GET /repos/{owner}/{repo}/dependency-graph/sbom/fetch-report/{sbom_uuid}`
        """
        raise NotImplementedError

    @capability()
    def dependency_graph_generate_sbom_report(self, owner: str, repo: str) -> Any:
        """Request generation of a software bill of materials (SBOM) for a repository.

        `GET /repos/{owner}/{repo}/dependency-graph/sbom/generate-report`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def dependency_graph_create_repository_snapshot(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a snapshot of dependencies for a repository.

        `POST /repos/{owner}/{repo}/dependency-graph/snapshots`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_deployments(
        self,
        owner: str,
        repo: str,
        sha: str | None = None,
        ref: str | None = None,
        task: str | None = None,
        environment: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List deployments.

        `GET /repos/{owner}/{repo}/deployments`
        """
        raise NotImplementedError

    @capability()
    def repos_create_deployment(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a deployment.

        `POST /repos/{owner}/{repo}/deployments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_deployment(self, owner: str, repo: str, deployment_id: int) -> Any:
        """Get a deployment.

        `GET /repos/{owner}/{repo}/deployments/{deployment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_deployment(self, owner: str, repo: str, deployment_id: int) -> Any:
        """Delete a deployment.

        `DELETE /repos/{owner}/{repo}/deployments/{deployment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_deployment_statuses(
        self,
        owner: str,
        repo: str,
        deployment_id: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List deployment statuses.

        `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses`
        """
        raise NotImplementedError

    @capability()
    def repos_create_deployment_status(
        self, owner: str, repo: str, deployment_id: int, body: dict[str, Any]
    ) -> Any:
        """Create a deployment status.

        `POST /repos/{owner}/{repo}/deployments/{deployment_id}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_deployment_status(
        self, owner: str, repo: str, deployment_id: int, status_id: int
    ) -> Any:
        """Get a deployment status.

        `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses/{status_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_create_dispatch_event(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a repository dispatch event.

        `POST /repos/{owner}/{repo}/dispatches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_all_environments(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List environments.

        `GET /repos/{owner}/{repo}/environments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_environment(self, owner: str, repo: str, environment_name: str) -> Any:
        """Get an environment.

        `GET /repos/{owner}/{repo}/environments/{environment_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_create_or_update_environment(
        self, owner: str, repo: str, environment_name: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create or update an environment.

        `PUT /repos/{owner}/{repo}/environments/{environment_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_an_environment(self, owner: str, repo: str, environment_name: str) -> Any:
        """Delete an environment.

        `DELETE /repos/{owner}/{repo}/environments/{environment_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_deployment_branch_policies(
        self,
        owner: str,
        repo: str,
        environment_name: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List deployment branch policies.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies`
        """
        raise NotImplementedError

    @capability()
    def repos_create_deployment_branch_policy(
        self, owner: str, repo: str, environment_name: str, body: dict[str, Any]
    ) -> Any:
        """Create a deployment branch policy.

        `POST /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_deployment_branch_policy(
        self, owner: str, repo: str, environment_name: str, branch_policy_id: int
    ) -> Any:
        """Get a deployment branch policy.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_update_deployment_branch_policy(
        self,
        owner: str,
        repo: str,
        environment_name: str,
        branch_policy_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a deployment branch policy.

        `PUT /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_deployment_branch_policy(
        self, owner: str, repo: str, environment_name: str, branch_policy_id: int
    ) -> Any:
        """Delete a deployment branch policy.

        `DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_all_deployment_protection_rules(
        self, owner: str, repo: str, environment_name: str
    ) -> Any:
        """Get all deployment protection rules for an environment.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules`
        """
        raise NotImplementedError

    @capability()
    def repos_create_deployment_protection_rule(
        self, owner: str, repo: str, environment_name: str, body: dict[str, Any]
    ) -> Any:
        """Create a custom deployment protection rule on an environment.

        `POST /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_custom_deployment_rule_integrations(
        self,
        owner: str,
        repo: str,
        environment_name: str,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List custom deployment rule integrations available for an environment.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/apps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_custom_deployment_protection_rule(
        self, owner: str, repo: str, environment_name: str, protection_rule_id: int
    ) -> Any:
        """Get a custom deployment protection rule.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_disable_deployment_protection_rule(
        self, owner: str, repo: str, environment_name: str, protection_rule_id: int
    ) -> Any:
        """Disable a custom protection rule for an environment.

        `DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_environment_secrets(
        self,
        owner: str,
        repo: str,
        environment_name: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List environment secrets.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_environment_public_key(
        self, owner: str, repo: str, environment_name: str
    ) -> Any:
        """Get an environment public key.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_environment_secret(
        self, owner: str, repo: str, environment_name: str, secret_name: str
    ) -> Any:
        """Get an environment secret.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_create_or_update_environment_secret(
        self, owner: str, repo: str, environment_name: str, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update an environment secret.

        `PUT /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_environment_secret(
        self, owner: str, repo: str, environment_name: str, secret_name: str
    ) -> Any:
        """Delete an environment secret.

        `DELETE /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_list_environment_variables(
        self,
        owner: str,
        repo: str,
        environment_name: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List environment variables.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/variables`
        """
        raise NotImplementedError

    @capability()
    def actions_create_environment_variable(
        self, owner: str, repo: str, environment_name: str, body: dict[str, Any]
    ) -> Any:
        """Create an environment variable.

        `POST /repos/{owner}/{repo}/environments/{environment_name}/variables`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def actions_get_environment_variable(
        self, owner: str, repo: str, environment_name: str, name: str
    ) -> Any:
        """Get an environment variable.

        `GET /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`
        """
        raise NotImplementedError

    @capability()
    def actions_update_environment_variable(
        self, owner: str, repo: str, environment_name: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Update an environment variable.

        `PATCH /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def actions_delete_environment_variable(
        self, owner: str, repo: str, environment_name: str, name: str
    ) -> Any:
        """Delete an environment variable.

        `DELETE /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_repo_events(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository events.

        `GET /repos/{owner}/{repo}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_forks(
        self,
        owner: str,
        repo: str,
        sort: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List forks.

        `GET /repos/{owner}/{repo}/forks`
        """
        raise NotImplementedError

    @capability()
    def repos_create_fork(self, owner: str, repo: str, body: dict[str, Any] | None = None) -> Any:
        """Create a fork.

        `POST /repos/{owner}/{repo}/forks`
        """
        raise NotImplementedError

    @capability()
    def git_create_blob(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a blob.

        `POST /repos/{owner}/{repo}/git/blobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_get_blob(self, owner: str, repo: str, file_sha: str) -> Any:
        """Get a blob.

        `GET /repos/{owner}/{repo}/git/blobs/{file_sha}`
        """
        raise NotImplementedError

    @capability()
    def git_create_commit(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a commit.

        `POST /repos/{owner}/{repo}/git/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_get_commit(self, owner: str, repo: str, commit_sha: str) -> Any:
        """Get a commit object.

        `GET /repos/{owner}/{repo}/git/commits/{commit_sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_list_matching_refs(self, owner: str, repo: str, ref: str) -> Any:
        """List matching references.

        `GET /repos/{owner}/{repo}/git/matching-refs/{ref}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_get_ref(self, owner: str, repo: str, ref: str) -> Any:
        """Get a reference.

        `GET /repos/{owner}/{repo}/git/ref/{ref}`
        """
        raise NotImplementedError

    @capability()
    def git_create_ref(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a reference.

        `POST /repos/{owner}/{repo}/git/refs`
        """
        raise NotImplementedError

    @capability()
    def git_update_ref(self, owner: str, repo: str, ref: str, body: dict[str, Any]) -> Any:
        """Update a reference.

        `PATCH /repos/{owner}/{repo}/git/refs/{ref}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def git_delete_ref(self, owner: str, repo: str, ref: str) -> Any:
        """Delete a reference.

        `DELETE /repos/{owner}/{repo}/git/refs/{ref}`
        """
        raise NotImplementedError

    @capability()
    def git_create_tag(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a tag object.

        `POST /repos/{owner}/{repo}/git/tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_get_tag(self, owner: str, repo: str, tag_sha: str) -> Any:
        """Get a tag.

        `GET /repos/{owner}/{repo}/git/tags/{tag_sha}`
        """
        raise NotImplementedError

    @capability()
    def git_create_tree(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a tree.

        `POST /repos/{owner}/{repo}/git/trees`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def git_get_tree(
        self, owner: str, repo: str, tree_sha: str, recursive: str | None = None
    ) -> Any:
        """Get a tree.

        `GET /repos/{owner}/{repo}/git/trees/{tree_sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_hash_algorithm(self, owner: str, repo: str) -> Any:
        """Get the hash algorithm for a repository.

        `GET /repos/{owner}/{repo}/hash-algorithm`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_webhooks(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository webhooks.

        `GET /repos/{owner}/{repo}/hooks`
        """
        raise NotImplementedError

    @capability()
    def repos_create_webhook(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a repository webhook.

        `POST /repos/{owner}/{repo}/hooks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_webhook(self, owner: str, repo: str, hook_id: int) -> Any:
        """Get a repository webhook.

        `GET /repos/{owner}/{repo}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_update_webhook(
        self, owner: str, repo: str, hook_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a repository webhook.

        `PATCH /repos/{owner}/{repo}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_webhook(self, owner: str, repo: str, hook_id: int) -> Any:
        """Delete a repository webhook.

        `DELETE /repos/{owner}/{repo}/hooks/{hook_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_webhook_config_for_repo(self, owner: str, repo: str, hook_id: int) -> Any:
        """Get a webhook configuration for a repository.

        `GET /repos/{owner}/{repo}/hooks/{hook_id}/config`
        """
        raise NotImplementedError

    @capability()
    def repos_update_webhook_config_for_repo(
        self, owner: str, repo: str, hook_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a webhook configuration for a repository.

        `PATCH /repos/{owner}/{repo}/hooks/{hook_id}/config`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_webhook_deliveries(
        self,
        owner: str,
        repo: str,
        hook_id: int,
        per_page: int | None = None,
        cursor: str | None = None,
        status: str | None = None,
    ) -> Any:
        """List deliveries for a repository webhook.

        `GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_webhook_delivery(
        self, owner: str, repo: str, hook_id: int, delivery_id: int
    ) -> Any:
        """Get a delivery for a repository webhook.

        `GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_redeliver_webhook_delivery(
        self, owner: str, repo: str, hook_id: int, delivery_id: int
    ) -> Any:
        """Redeliver a delivery for a repository webhook.

        `POST /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}/attempts`
        """
        raise NotImplementedError

    @capability()
    def repos_ping_webhook(self, owner: str, repo: str, hook_id: int) -> Any:
        """Ping a repository webhook.

        `POST /repos/{owner}/{repo}/hooks/{hook_id}/pings`
        """
        raise NotImplementedError

    @capability()
    def repos_test_push_webhook(self, owner: str, repo: str, hook_id: int) -> Any:
        """Test the push repository webhook.

        `POST /repos/{owner}/{repo}/hooks/{hook_id}/tests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_check_immutable_releases(self, owner: str, repo: str) -> Any:
        """Check if immutable releases are enabled for a repository.

        `GET /repos/{owner}/{repo}/immutable-releases`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_enable_immutable_releases(self, owner: str, repo: str) -> Any:
        """Enable immutable releases.

        `PUT /repos/{owner}/{repo}/immutable-releases`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_disable_immutable_releases(self, owner: str, repo: str) -> Any:
        """Disable immutable releases.

        `DELETE /repos/{owner}/{repo}/immutable-releases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_import_status(self, owner: str, repo: str) -> Any:
        """Get an import status. Deprecated.

        `GET /repos/{owner}/{repo}/import`
        """
        raise NotImplementedError

    @capability()
    def migrations_start_import(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Start an import. Deprecated.

        `PUT /repos/{owner}/{repo}/import`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def migrations_update_import(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an import. Deprecated.

        `PATCH /repos/{owner}/{repo}/import`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migrations_cancel_import(self, owner: str, repo: str) -> Any:
        """Cancel an import. Deprecated.

        `DELETE /repos/{owner}/{repo}/import`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_commit_authors(self, owner: str, repo: str, since: int | None = None) -> Any:
        """Get commit authors. Deprecated.

        `GET /repos/{owner}/{repo}/import/authors`
        """
        raise NotImplementedError

    @capability()
    def migrations_map_commit_author(
        self, owner: str, repo: str, author_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Map a commit author. Deprecated.

        `PATCH /repos/{owner}/{repo}/import/authors/{author_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_large_files(self, owner: str, repo: str) -> Any:
        """Get large files. Deprecated.

        `GET /repos/{owner}/{repo}/import/large_files`
        """
        raise NotImplementedError

    @capability()
    def migrations_set_lfs_preference(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Update Git LFS preference. Deprecated.

        `PATCH /repos/{owner}/{repo}/import/lfs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_repo_installation(
        self, owner: str, repo: str, client_id: str | None = None
    ) -> Any:
        """Get a repository installation for the authenticated app.

        `GET /repos/{owner}/{repo}/installation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_restrictions_for_repo(self, owner: str, repo: str) -> Any:
        """Get interaction restrictions for a repository.

        `GET /repos/{owner}/{repo}/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_set_restrictions_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Set interaction restrictions for a repository.

        `PUT /repos/{owner}/{repo}/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_remove_restrictions_for_repo(self, owner: str, repo: str) -> Any:
        """Remove interaction restrictions for a repository.

        `DELETE /repos/{owner}/{repo}/interaction-limits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_pull_request_bypass_list_for_repo(self, owner: str, repo: str) -> Any:
        """Get pull request creation cap bypass list for a repository.

        `GET /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_set_pull_request_bypass_list_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Add users to the pull request creation cap bypass list for a repository.

        `PUT /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_remove_pull_request_bypass_list_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Remove users from the pull request creation cap bypass list for a repository.

        `DELETE /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_pull_request_creation_cap_for_repo(self, owner: str, repo: str) -> Any:
        """Get pull request creation cap for a repository.

        `GET /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap`
        """
        raise NotImplementedError

    @capability()
    def interactions_update_pull_request_creation_cap_for_repo(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Update pull request creation cap for a repository.

        `PATCH /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_invitations(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository invitations.

        `GET /repos/{owner}/{repo}/invitations`
        """
        raise NotImplementedError

    @capability()
    def repos_update_invitation(
        self, owner: str, repo: str, invitation_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a repository invitation.

        `PATCH /repos/{owner}/{repo}/invitations/{invitation_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_invitation(self, owner: str, repo: str, invitation_id: int) -> Any:
        """Delete a repository invitation.

        `DELETE /repos/{owner}/{repo}/invitations/{invitation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_issue_types(self, owner: str, repo: str) -> Any:
        """List issue types for a repository.

        `GET /repos/{owner}/{repo}/issue-types`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_for_repo(
        self,
        owner: str,
        repo: str,
        milestone: str | None = None,
        state: str | None = None,
        assignee: str | None = None,
        type: str | None = None,
        creator: str | None = None,
        mentioned: str | None = None,
        issue_field_values: str | None = None,
        labels: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository issues.

        `GET /repos/{owner}/{repo}/issues`
        """
        raise NotImplementedError

    @capability()
    def issues_create(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create an issue.

        `POST /repos/{owner}/{repo}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_comments_for_repo(
        self,
        owner: str,
        repo: str,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue comments for a repository.

        `GET /repos/{owner}/{repo}/issues/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Get an issue comment.

        `GET /repos/{owner}/{repo}/issues/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def issues_update_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an issue comment.

        `PATCH /repos/{owner}/{repo}/issues/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_delete_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Delete an issue comment.

        `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_pin_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Pin an issue comment.

        `PUT /repos/{owner}/{repo}/issues/comments/{comment_id}/pin`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_unpin_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Unpin an issue comment.

        `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/pin`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reactions_list_for_issue_comment(
        self,
        owner: str,
        repo: str,
        comment_id: int,
        content: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reactions for an issue comment.

        `GET /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability()
    def reactions_create_for_issue_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Create reaction for an issue comment.

        `POST /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reactions_delete_for_issue_comment(
        self, owner: str, repo: str, comment_id: int, reaction_id: int
    ) -> Any:
        """Delete an issue comment reaction.

        `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions/{reaction_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_events_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List issue events for a repository.

        `GET /repos/{owner}/{repo}/issues/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_event(self, owner: str, repo: str, event_id: int) -> Any:
        """Get an issue event.

        `GET /repos/{owner}/{repo}/issues/events/{event_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get(self, owner: str, repo: str, issue_number: int) -> Any:
        """Get an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}`
        """
        raise NotImplementedError

    @capability()
    def issues_update(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an issue.

        `PATCH /repos/{owner}/{repo}/issues/{issue_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_issue_artifacts(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        type: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue artifacts.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts`
        """
        raise NotImplementedError

    @capability()
    def issues_create_issue_artifact(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Create an issue artifact.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_issue_artifact(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        artifact_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Get an issue artifact.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`
        """
        raise NotImplementedError

    @capability()
    def issues_update_issue_artifact(
        self, owner: str, repo: str, issue_number: int, artifact_number: int, body: dict[str, Any]
    ) -> Any:
        """Update an issue artifact.

        `PATCH /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_delete_issue_artifact(
        self, owner: str, repo: str, issue_number: int, artifact_number: int
    ) -> Any:
        """Delete an issue artifact.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}`
        """
        raise NotImplementedError

    @capability()
    def issues_add_assignees(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Add assignees to an issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/assignees`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_assignees(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Remove assignees from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/assignees`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_check_user_can_be_assigned_to_issue(
        self, owner: str, repo: str, issue_number: int, assignee: str
    ) -> Any:
        """Check if a user can be assigned to a issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/assignees/{assignee}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_comments(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue comments.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/comments`
        """
        raise NotImplementedError

    @capability()
    def issues_create_comment(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Create an issue comment.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_dependencies_blocked_by(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List dependencies an issue is blocked by.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by`
        """
        raise NotImplementedError

    @capability()
    def issues_add_blocked_by_dependency(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Add a dependency an issue is blocked by.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_dependency_blocked_by(
        self, owner: str, repo: str, issue_number: int, issue_id: int
    ) -> Any:
        """Remove dependency an issue is blocked by.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by/{issue_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_dependencies_blocking(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List dependencies an issue is blocking.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocking`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_events(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue events.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_issue_field_values_for_issue(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue field values for an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`
        """
        raise NotImplementedError

    @capability()
    def issues_add_issue_field_values(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Add issue field values to an issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_set_issue_field_values(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Set issue field values for an issue.

        `PUT /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_delete_issue_field_value(
        self, owner: str, repo: str, issue_number: int, issue_field_id: int
    ) -> Any:
        """Delete an issue field value from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values/{issue_field_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_labels_on_issue(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List labels for an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/labels`
        """
        raise NotImplementedError

    @capability()
    def issues_add_labels(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        body: dict[str, Any] | list[str] | list[dict[str, Any]] | None = None,
    ) -> Any:
        """Add labels to an issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_set_labels(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        body: dict[str, Any] | list[str] | list[dict[str, Any]] | str | None = None,
    ) -> Any:
        """Set labels for an issue.

        `PUT /repos/{owner}/{repo}/issues/{issue_number}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_all_labels(self, owner: str, repo: str, issue_number: int) -> Any:
        """Remove all labels from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_label(self, owner: str, repo: str, issue_number: int, name: str) -> Any:
        """Remove a label from an issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_lock(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Lock an issue.

        `PUT /repos/{owner}/{repo}/issues/{issue_number}/lock`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_unlock(self, owner: str, repo: str, issue_number: int) -> Any:
        """Unlock an issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/lock`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_parent(self, owner: str, repo: str, issue_number: int) -> Any:
        """Get parent issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/parent`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reactions_list_for_issue(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        content: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reactions for an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/reactions`
        """
        raise NotImplementedError

    @capability()
    def reactions_create_for_issue(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Create reaction for an issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reactions_delete_for_issue(
        self, owner: str, repo: str, issue_number: int, reaction_id: int
    ) -> Any:
        """Delete an issue reaction.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/reactions/{reaction_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_relates_to(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issues related to an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/relates_to`
        """
        raise NotImplementedError

    @capability()
    def issues_add_relates_to(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Add a related issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/relates_to`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_relates_to(
        self, owner: str, repo: str, issue_number: int, issue_id: int
    ) -> Any:
        """Remove a related issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/relates_to/{issue_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_remove_sub_issue(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Remove sub-issue.

        `DELETE /repos/{owner}/{repo}/issues/{issue_number}/sub_issue`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_sub_issues(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List sub-issues.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/sub_issues`
        """
        raise NotImplementedError

    @capability()
    def issues_add_sub_issue(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Add sub-issue.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues`
        """
        raise NotImplementedError

    @capability()
    def issues_reprioritize_sub_issue(
        self, owner: str, repo: str, issue_number: int, body: dict[str, Any]
    ) -> Any:
        """Reprioritize sub-issue.

        `PATCH /repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_suggestions(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        state: str | None = None,
        action: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List issue suggestions.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/suggestions`
        """
        raise NotImplementedError

    @capability()
    def issues_approve_suggestion(
        self, owner: str, repo: str, issue_number: int, suggestion_id: int
    ) -> Any:
        """Approve an issue suggestion.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/approve`
        """
        raise NotImplementedError

    @capability()
    def issues_dismiss_suggestion(
        self, owner: str, repo: str, issue_number: int, suggestion_id: int
    ) -> Any:
        """Dismiss an issue suggestion.

        `POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/dismiss`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_events_for_timeline(
        self,
        owner: str,
        repo: str,
        issue_number: int,
        per_page: int | None = None,
        page: int | None = None,
        exclude: str | None = None,
    ) -> Any:
        """List timeline events for an issue.

        `GET /repos/{owner}/{repo}/issues/{issue_number}/timeline`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_deploy_keys(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List deploy keys.

        `GET /repos/{owner}/{repo}/keys`
        """
        raise NotImplementedError

    @capability()
    def repos_create_deploy_key(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a deploy key.

        `POST /repos/{owner}/{repo}/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_deploy_key(self, owner: str, repo: str, key_id: int) -> Any:
        """Get a deploy key.

        `GET /repos/{owner}/{repo}/keys/{key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_deploy_key(self, owner: str, repo: str, key_id: int) -> Any:
        """Delete a deploy key.

        `DELETE /repos/{owner}/{repo}/keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_labels_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List labels for a repository.

        `GET /repos/{owner}/{repo}/labels`
        """
        raise NotImplementedError

    @capability()
    def issues_create_label(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a label.

        `POST /repos/{owner}/{repo}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_label(self, owner: str, repo: str, name: str) -> Any:
        """Get a label.

        `GET /repos/{owner}/{repo}/labels/{name}`
        """
        raise NotImplementedError

    @capability()
    def issues_update_label(
        self, owner: str, repo: str, name: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a label.

        `PATCH /repos/{owner}/{repo}/labels/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_delete_label(self, owner: str, repo: str, name: str) -> Any:
        """Delete a label.

        `DELETE /repos/{owner}/{repo}/labels/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_languages(self, owner: str, repo: str) -> Any:
        """List repository languages.

        `GET /repos/{owner}/{repo}/languages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def licenses_get_for_repo(self, owner: str, repo: str, ref: str | None = None) -> Any:
        """Get the license for a repository.

        `GET /repos/{owner}/{repo}/license`
        """
        raise NotImplementedError

    @capability()
    def repos_merge_upstream(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Sync a fork branch with the upstream repository.

        `POST /repos/{owner}/{repo}/merge-upstream`
        """
        raise NotImplementedError

    @capability()
    def repos_merge(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Merge a branch.

        `POST /repos/{owner}/{repo}/merges`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_milestones(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List milestones.

        `GET /repos/{owner}/{repo}/milestones`
        """
        raise NotImplementedError

    @capability()
    def issues_create_milestone(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a milestone.

        `POST /repos/{owner}/{repo}/milestones`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_get_milestone(self, owner: str, repo: str, milestone_number: int) -> Any:
        """Get a milestone.

        `GET /repos/{owner}/{repo}/milestones/{milestone_number}`
        """
        raise NotImplementedError

    @capability()
    def issues_update_milestone(
        self, owner: str, repo: str, milestone_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a milestone.

        `PATCH /repos/{owner}/{repo}/milestones/{milestone_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def issues_delete_milestone(self, owner: str, repo: str, milestone_number: int) -> Any:
        """Delete a milestone.

        `DELETE /repos/{owner}/{repo}/milestones/{milestone_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_labels_for_milestone(
        self,
        owner: str,
        repo: str,
        milestone_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List labels for issues in a milestone.

        `GET /repos/{owner}/{repo}/milestones/{milestone_number}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_repo_notifications_for_authenticated_user(
        self,
        owner: str,
        repo: str,
        all: bool | None = None,
        is_done: bool | None = None,
        participating: bool | None = None,
        since: str | None = None,
        before: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository notifications for the authenticated user.

        `GET /repos/{owner}/{repo}/notifications`
        """
        raise NotImplementedError

    @capability()
    def activity_mark_repo_notifications_as_read(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Mark repository notifications as read.

        `PUT /repos/{owner}/{repo}/notifications`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_pages(self, owner: str, repo: str) -> Any:
        """Get a GitHub Pages site.

        `GET /repos/{owner}/{repo}/pages`
        """
        raise NotImplementedError

    @capability()
    def repos_create_pages_site(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a GitHub Pages site.

        `POST /repos/{owner}/{repo}/pages`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_update_information_about_pages_site(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Update information about a GitHub Pages site.

        `PUT /repos/{owner}/{repo}/pages`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_pages_site(self, owner: str, repo: str) -> Any:
        """Delete a GitHub Pages site.

        `DELETE /repos/{owner}/{repo}/pages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_pages_builds(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List GitHub Pages builds.

        `GET /repos/{owner}/{repo}/pages/builds`
        """
        raise NotImplementedError

    @capability()
    def repos_request_pages_build(self, owner: str, repo: str) -> Any:
        """Request a GitHub Pages build.

        `POST /repos/{owner}/{repo}/pages/builds`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_latest_pages_build(self, owner: str, repo: str) -> Any:
        """Get latest Pages build.

        `GET /repos/{owner}/{repo}/pages/builds/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_pages_build(self, owner: str, repo: str, build_id: int) -> Any:
        """Get GitHub Pages build.

        `GET /repos/{owner}/{repo}/pages/builds/{build_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_create_pages_deployment(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a GitHub Pages deployment.

        `POST /repos/{owner}/{repo}/pages/deployments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_pages_deployment(
        self, owner: str, repo: str, pages_deployment_id: int | str
    ) -> Any:
        """Get the status of a GitHub Pages deployment.

        `GET /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_cancel_pages_deployment(
        self, owner: str, repo: str, pages_deployment_id: int | str
    ) -> Any:
        """Cancel a GitHub Pages deployment.

        `POST /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}/cancel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_pages_health_check(self, owner: str, repo: str) -> Any:
        """Get a DNS health check for GitHub Pages.

        `GET /repos/{owner}/{repo}/pages/health`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_planning_statuses(self, owner: str, repo: str) -> Any:
        """List planning statuses for a repository.

        `GET /repos/{owner}/{repo}/planning-statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_check_private_vulnerability_reporting(self, owner: str, repo: str) -> Any:
        """Check if private vulnerability reporting is enabled for a repository.

        `GET /repos/{owner}/{repo}/private-vulnerability-reporting`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_enable_private_vulnerability_reporting(self, owner: str, repo: str) -> Any:
        """Enable private vulnerability reporting for a repository.

        `PUT /repos/{owner}/{repo}/private-vulnerability-reporting`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_disable_private_vulnerability_reporting(self, owner: str, repo: str) -> Any:
        """Disable private vulnerability reporting for a repository.

        `DELETE /repos/{owner}/{repo}/private-vulnerability-reporting`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_custom_properties_for_repos_get_repository_values(self, owner: str, repo: str) -> Any:
        """Get all custom property values for a repository.

        `GET /repos/{owner}/{repo}/properties/values`
        """
        raise NotImplementedError

    @capability()
    def repos_custom_properties_for_repos_create_or_update_repository_values(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create or update custom property values for a repository.

        `PATCH /repos/{owner}/{repo}/properties/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        head: str | None = None,
        base: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List pull requests.

        `GET /repos/{owner}/{repo}/pulls`
        """
        raise NotImplementedError

    @capability()
    def pulls_create(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a pull request.

        `POST /repos/{owner}/{repo}/pulls`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_review_comments_for_repo(
        self,
        owner: str,
        repo: str,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List review comments in a repository.

        `GET /repos/{owner}/{repo}/pulls/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_get_review_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Get a review comment for a pull request.

        `GET /repos/{owner}/{repo}/pulls/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def pulls_update_review_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a review comment for a pull request.

        `PATCH /repos/{owner}/{repo}/pulls/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_delete_review_comment(self, owner: str, repo: str, comment_id: int) -> Any:
        """Delete a review comment for a pull request.

        `DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reactions_list_for_pull_request_review_comment(
        self,
        owner: str,
        repo: str,
        comment_id: int,
        content: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reactions for a pull request review comment.

        `GET /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability()
    def reactions_create_for_pull_request_review_comment(
        self, owner: str, repo: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Create reaction for a pull request review comment.

        `POST /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reactions_delete_for_pull_request_comment(
        self, owner: str, repo: str, comment_id: int, reaction_id: int
    ) -> Any:
        """Delete a pull request comment reaction.

        `DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions/{reaction_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_get(self, owner: str, repo: str, pull_number: int) -> Any:
        """Get a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}`
        """
        raise NotImplementedError

    @capability()
    def pulls_update(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a pull request.

        `PATCH /repos/{owner}/{repo}/pulls/{pull_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_pull_request_artifacts(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        commit_oid: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List pull request artifacts.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_get_pull_request_artifact(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        identifier: str,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """Get a pull request artifact.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_create_or_update_pull_request_artifact(
        self, owner: str, repo: str, pull_number: int, identifier: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a pull request artifact.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`
        """
        raise NotImplementedError

    @capability()
    def pulls_update_pull_request_artifact(
        self, owner: str, repo: str, pull_number: int, identifier: str, body: dict[str, Any]
    ) -> Any:
        """Update a pull request artifact.

        `PATCH /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_delete_pull_request_artifact(
        self, owner: str, repo: str, pull_number: int, identifier: str
    ) -> Any:
        """Delete a pull request artifact.

        `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`
        """
        raise NotImplementedError

    @capability()
    def codespaces_create_with_pr_for_authenticated_user(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a codespace from a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/codespaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_review_comments(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List review comments on a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/comments`
        """
        raise NotImplementedError

    @capability()
    def pulls_create_review_comment(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a review comment for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments`
        """
        raise NotImplementedError

    @capability()
    def pulls_create_reply_for_review_comment(
        self, owner: str, repo: str, pull_number: int, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Create a reply for a review comment.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_commits(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List commits on a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/commits`
        """
        raise NotImplementedError

    @capability()
    def pulls_request_copilot_code_review(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Request a Copilot code review for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/copilot-code-review`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_files(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List pull requests files.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/files`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_check_if_merged(self, owner: str, repo: str, pull_number: int) -> Any:
        """Check if a pull request has been merged.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/merge`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_merge(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Merge a pull request.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_merge_async(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Merge a pull request asynchronously.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge-async`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_get_merge_async_result(
        self, owner: str, repo: str, pull_number: int, uuid: str
    ) -> Any:
        """Get the result of an asynchronous merge.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/merge-async/{uuid}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_requested_reviewers(self, owner: str, repo: str, pull_number: int) -> Any:
        """Get all requested reviewers for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`
        """
        raise NotImplementedError

    @capability()
    def pulls_request_reviewers(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Request reviewers for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_remove_requested_reviewers(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any]
    ) -> Any:
        """Remove requested reviewers from a pull request.

        `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`
        """
        raise NotImplementedError

    @capability()
    def pulls_rerequest_reviewers(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Rerequest reviewers for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers/rerequest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_reviews(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reviews for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews`
        """
        raise NotImplementedError

    @capability()
    def pulls_create_review(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a review for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_get_review(self, owner: str, repo: str, pull_number: int, review_id: int) -> Any:
        """Get a review for a pull request.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_update_review(
        self, owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a review for a pull request.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_delete_pending_review(
        self, owner: str, repo: str, pull_number: int, review_id: int
    ) -> Any:
        """Delete a pending review for a pull request.

        `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pulls_list_comments_for_review(
        self,
        owner: str,
        repo: str,
        pull_number: int,
        review_id: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List comments for a pull request review.

        `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/comments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pulls_dismiss_review(
        self, owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, Any]
    ) -> Any:
        """Dismiss a review for a pull request.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/dismissals`
        """
        raise NotImplementedError

    @capability()
    def pulls_submit_review(
        self, owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, Any]
    ) -> Any:
        """Submit a review for a pull request.

        `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events`
        """
        raise NotImplementedError

    @capability()
    def pulls_update_branch(
        self, owner: str, repo: str, pull_number: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a pull request branch.

        `PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_readme(self, owner: str, repo: str, ref: str | None = None) -> Any:
        """Get a repository README.

        `GET /repos/{owner}/{repo}/readme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_readme_in_directory(
        self, owner: str, repo: str, dir: str, ref: str | None = None
    ) -> Any:
        """Get a repository README for a directory.

        `GET /repos/{owner}/{repo}/readme/{dir}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_releases(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List releases.

        `GET /repos/{owner}/{repo}/releases`
        """
        raise NotImplementedError

    @capability()
    def repos_create_release(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a release.

        `POST /repos/{owner}/{repo}/releases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_release_asset(self, owner: str, repo: str, asset_id: int) -> Any:
        """Get a release asset.

        `GET /repos/{owner}/{repo}/releases/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_update_release_asset(
        self, owner: str, repo: str, asset_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a release asset.

        `PATCH /repos/{owner}/{repo}/releases/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_release_asset(self, owner: str, repo: str, asset_id: int) -> Any:
        """Delete a release asset.

        `DELETE /repos/{owner}/{repo}/releases/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_generate_release_notes(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Generate release notes content for a release.

        `POST /repos/{owner}/{repo}/releases/generate-notes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_latest_release(self, owner: str, repo: str) -> Any:
        """Get the latest release.

        `GET /repos/{owner}/{repo}/releases/latest`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_release_by_tag(self, owner: str, repo: str, tag: str) -> Any:
        """Get a release by tag name.

        `GET /repos/{owner}/{repo}/releases/tags/{tag}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_release(self, owner: str, repo: str, release_id: int) -> Any:
        """Get a release.

        `GET /repos/{owner}/{repo}/releases/{release_id}`
        """
        raise NotImplementedError

    @capability()
    def repos_update_release(
        self, owner: str, repo: str, release_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a release.

        `PATCH /repos/{owner}/{repo}/releases/{release_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_release(self, owner: str, repo: str, release_id: int) -> Any:
        """Delete a release.

        `DELETE /repos/{owner}/{repo}/releases/{release_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_release_assets(
        self,
        owner: str,
        repo: str,
        release_id: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List release assets.

        `GET /repos/{owner}/{repo}/releases/{release_id}/assets`
        """
        raise NotImplementedError

    @capability()
    def repos_upload_release_asset(
        self,
        owner: str,
        repo: str,
        release_id: int,
        name: str,
        label: str | None = None,
        body: bytes | str | None = None,
    ) -> Any:
        """Upload a release asset.

        `POST /repos/{owner}/{repo}/releases/{release_id}/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reactions_list_for_release(
        self,
        owner: str,
        repo: str,
        release_id: int,
        content: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List reactions for a release.

        `GET /repos/{owner}/{repo}/releases/{release_id}/reactions`
        """
        raise NotImplementedError

    @capability()
    def reactions_create_for_release(
        self, owner: str, repo: str, release_id: int, body: dict[str, Any]
    ) -> Any:
        """Create reaction for a release.

        `POST /repos/{owner}/{repo}/releases/{release_id}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reactions_delete_for_release(
        self, owner: str, repo: str, release_id: int, reaction_id: int
    ) -> Any:
        """Delete a release reaction.

        `DELETE /repos/{owner}/{repo}/releases/{release_id}/reactions/{reaction_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_branch_rules(
        self,
        owner: str,
        repo: str,
        branch: str,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Get rules for a branch.

        `GET /repos/{owner}/{repo}/rules/branches/{branch}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_rulesets(
        self,
        owner: str,
        repo: str,
        per_page: int | None = None,
        page: int | None = None,
        includes_parents: bool | None = None,
        targets: str | None = None,
    ) -> Any:
        """Get all repository rulesets.

        `GET /repos/{owner}/{repo}/rulesets`
        """
        raise NotImplementedError

    @capability()
    def repos_create_repo_ruleset(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a repository ruleset.

        `POST /repos/{owner}/{repo}/rulesets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_rule_suites(
        self,
        owner: str,
        repo: str,
        ref: str | None = None,
        time_period: str | None = None,
        actor_name: str | None = None,
        rule_suite_result: str | None = None,
        evaluate_status: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository rule suites.

        `GET /repos/{owner}/{repo}/rulesets/rule-suites`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_rule_suite(
        self, owner: str, repo: str, rule_suite_id: int, include_metadata: bool | None = None
    ) -> Any:
        """Get a repository rule suite.

        `GET /repos/{owner}/{repo}/rulesets/rule-suites/{rule_suite_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_ruleset(
        self, owner: str, repo: str, ruleset_id: int, includes_parents: bool | None = None
    ) -> Any:
        """Get a repository ruleset.

        `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_update_repo_ruleset(
        self, owner: str, repo: str, ruleset_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a repository ruleset.

        `PUT /repos/{owner}/{repo}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_delete_repo_ruleset(self, owner: str, repo: str, ruleset_id: int) -> Any:
        """Delete a repository ruleset.

        `DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_ruleset_history(
        self,
        owner: str,
        repo: str,
        ruleset_id: int,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Get repository ruleset history.

        `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_repo_ruleset_version(
        self, owner: str, repo: str, ruleset_id: int, version_id: int
    ) -> Any:
        """Get repository ruleset version.

        `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history/{version_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_alerts_for_repo(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        secret_type: str | None = None,
        exclude_secret_types: str | None = None,
        exclude_providers: str | None = None,
        providers: str | None = None,
        resolution: str | None = None,
        assignee: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        validity: str | None = None,
        is_publicly_leaked: bool | None = None,
        is_multi_repo: bool | None = None,
        hide_secret: bool | None = None,
        is_bypassed: bool | None = None,
        included_metadata: str | None = None,
        owner_email_hash: str | None = None,
    ) -> Any:
        """List secret scanning alerts for a repository.

        `GET /repos/{owner}/{repo}/secret-scanning/alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_get_alert(
        self, owner: str, repo: str, alert_number: int, hide_secret: bool | None = None
    ) -> Any:
        """Get a secret scanning alert.

        `GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_update_alert(
        self, owner: str, repo: str, alert_number: int, body: dict[str, Any]
    ) -> Any:
        """Update a secret scanning alert.

        `PATCH /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_locations_for_alert(
        self,
        owner: str,
        repo: str,
        alert_number: int,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List locations for a secret scanning alert.

        `GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}/locations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_list_repo_custom_patterns(
        self,
        owner: str,
        repo: str,
        state: str | None = None,
        push_protection: str | None = None,
        dry_run_status: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List repository custom patterns.

        `GET /repos/{owner}/{repo}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_bulk_create_repo_custom_patterns(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Bulk create repository custom patterns.

        `POST /repos/{owner}/{repo}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def secret_scanning_bulk_delete_repo_custom_patterns(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Bulk delete repository custom patterns.

        `DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_bulk_dry_run_repo_custom_patterns(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Bulk dry run repository custom patterns.

        `POST /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_get_bulk_dry_run_repo_custom_patterns(
        self, owner: str, repo: str, dry_run_id: int
    ) -> Any:
        """Get bulk dry run status for repository custom patterns.

        `GET /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def secret_scanning_cancel_bulk_dry_run_repo_custom_patterns(
        self, owner: str, repo: str, dry_run_id: int
    ) -> Any:
        """Cancel bulk dry run for repository custom patterns.

        `DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_update_repo_custom_pattern(
        self, owner: str, repo: str, pattern_id: int, body: Any
    ) -> Any:
        """Update a repository custom pattern.

        `PATCH /repos/{owner}/{repo}/secret-scanning/custom-patterns/{pattern_id}`
        """
        raise NotImplementedError

    @capability()
    def secret_scanning_create_push_protection_bypass(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a push protection bypass.

        `POST /repos/{owner}/{repo}/secret-scanning/push-protection-bypasses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def secret_scanning_get_scan_history(self, owner: str, repo: str) -> Any:
        """Get secret scanning scan history for a repository.

        `GET /repos/{owner}/{repo}/secret-scanning/scan-history`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_list_repository_advisories(
        self,
        owner: str,
        repo: str,
        direction: str | None = None,
        sort: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
        state: str | None = None,
    ) -> Any:
        """List repository security advisories.

        `GET /repos/{owner}/{repo}/security-advisories`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_create_repository_advisory(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a repository security advisory.

        `POST /repos/{owner}/{repo}/security-advisories`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_create_private_vulnerability_report(
        self, owner: str, repo: str, body: dict[str, Any]
    ) -> Any:
        """Privately report a security vulnerability.

        `POST /repos/{owner}/{repo}/security-advisories/reports`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_get_repository_advisory(
        self, owner: str, repo: str, ghsa_id: str
    ) -> Any:
        """Get a repository security advisory.

        `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_update_repository_advisory(
        self, owner: str, repo: str, ghsa_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a repository security advisory.

        `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_list_repository_advisory_comments(
        self,
        owner: str,
        repo: str,
        ghsa_id: str,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repository security advisory comments.

        `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_create_repository_advisory_comment(
        self, owner: str, repo: str, ghsa_id: str, body: dict[str, Any]
    ) -> Any:
        """Create a repository advisory comment.

        `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def security_advisories_get_repository_advisory_comment(
        self, owner: str, repo: str, ghsa_id: str, comment_id: int
    ) -> Any:
        """Get a repository advisory comment.

        `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_update_repository_advisory_comment(
        self, owner: str, repo: str, ghsa_id: str, comment_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a repository advisory comment.

        `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_create_repository_advisory_cve_request(
        self, owner: str, repo: str, ghsa_id: str
    ) -> Any:
        """Request a CVE for a repository security advisory.

        `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/cve`
        """
        raise NotImplementedError

    @capability()
    def security_advisories_create_fork(self, owner: str, repo: str, ghsa_id: str) -> Any:
        """Create a temporary private fork.

        `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/forks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_stacks_list(
        self,
        owner: str,
        repo: str,
        pull_request: int | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List pull request stacks.

        `GET /repos/{owner}/{repo}/stacks`
        """
        raise NotImplementedError

    @capability()
    def pull_request_stacks_create(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Create a pull request stack.

        `POST /repos/{owner}/{repo}/stacks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_stacks_get(self, owner: str, repo: str, stack_number: int) -> Any:
        """Get a pull request stack.

        `GET /repos/{owner}/{repo}/stacks/{stack_number}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_stacks_add(
        self, owner: str, repo: str, stack_number: int, body: dict[str, Any]
    ) -> Any:
        """Add pull requests to a pull request stack.

        `POST /repos/{owner}/{repo}/stacks/{stack_number}/add`
        """
        raise NotImplementedError

    @capability()
    def pull_request_stacks_unstack(self, owner: str, repo: str, stack_number: int) -> Any:
        """Remove pull requests from a pull request stack.

        `POST /repos/{owner}/{repo}/stacks/{stack_number}/unstack`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_stargazers_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List stargazers.

        `GET /repos/{owner}/{repo}/stargazers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_stargazer_count_for_repo(self, owner: str, repo: str) -> Any:
        """Get stargazer count.

        `GET /repos/{owner}/{repo}/stargazers/count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_stargazer_history_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """Get repository star history.

        `GET /repos/{owner}/{repo}/stargazers/history`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_code_frequency_stats(self, owner: str, repo: str) -> Any:
        """Get the weekly commit activity.

        `GET /repos/{owner}/{repo}/stats/code_frequency`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_commit_activity_stats(self, owner: str, repo: str) -> Any:
        """Get the last year of commit activity.

        `GET /repos/{owner}/{repo}/stats/commit_activity`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_contributors_stats(self, owner: str, repo: str) -> Any:
        """Get all contributor commit activity.

        `GET /repos/{owner}/{repo}/stats/contributors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_participation_stats(self, owner: str, repo: str) -> Any:
        """Get the weekly commit count.

        `GET /repos/{owner}/{repo}/stats/participation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_punch_card_stats(self, owner: str, repo: str) -> Any:
        """Get the hourly commit count for each day.

        `GET /repos/{owner}/{repo}/stats/punch_card`
        """
        raise NotImplementedError

    @capability()
    def repos_create_commit_status(
        self, owner: str, repo: str, sha: str, body: dict[str, Any]
    ) -> Any:
        """Create a commit status.

        `POST /repos/{owner}/{repo}/statuses/{sha}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_watchers_for_repo(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List watchers.

        `GET /repos/{owner}/{repo}/subscribers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_get_repo_subscription(self, owner: str, repo: str) -> Any:
        """Get a repository subscription.

        `GET /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_set_repo_subscription(
        self, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Set a repository subscription.

        `PUT /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_delete_repo_subscription(self, owner: str, repo: str) -> Any:
        """Delete a repository subscription.

        `DELETE /repos/{owner}/{repo}/subscription`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_tags(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository tags.

        `GET /repos/{owner}/{repo}/tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_download_tarball_archive(self, owner: str, repo: str, ref: str) -> Any:
        """Download a repository archive (tar).

        `GET /repos/{owner}/{repo}/tarball/{ref}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_teams(
        self, owner: str, repo: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository teams.

        `GET /repos/{owner}/{repo}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_all_topics(
        self, owner: str, repo: str, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """Get all repository topics.

        `GET /repos/{owner}/{repo}/topics`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_replace_all_topics(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Replace all repository topics.

        `PUT /repos/{owner}/{repo}/topics`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_clones(self, owner: str, repo: str, per: str | None = None) -> Any:
        """Get repository clones.

        `GET /repos/{owner}/{repo}/traffic/clones`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_top_paths(self, owner: str, repo: str) -> Any:
        """Get top referral paths.

        `GET /repos/{owner}/{repo}/traffic/popular/paths`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_top_referrers(self, owner: str, repo: str) -> Any:
        """Get top referral sources.

        `GET /repos/{owner}/{repo}/traffic/popular/referrers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_get_views(self, owner: str, repo: str, per: str | None = None) -> Any:
        """Get page views.

        `GET /repos/{owner}/{repo}/traffic/views`
        """
        raise NotImplementedError

    @capability()
    def repos_transfer(self, owner: str, repo: str, body: dict[str, Any]) -> Any:
        """Transfer a repository.

        `POST /repos/{owner}/{repo}/transfer`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_check_vulnerability_alerts(self, owner: str, repo: str) -> Any:
        """Check if vulnerability alerts are enabled for a repository.

        `GET /repos/{owner}/{repo}/vulnerability-alerts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_enable_vulnerability_alerts(self, owner: str, repo: str) -> Any:
        """Enable vulnerability alerts.

        `PUT /repos/{owner}/{repo}/vulnerability-alerts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_disable_vulnerability_alerts(self, owner: str, repo: str) -> Any:
        """Disable vulnerability alerts.

        `DELETE /repos/{owner}/{repo}/vulnerability-alerts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_download_zipball_archive(self, owner: str, repo: str, ref: str) -> Any:
        """Download a repository archive (zip).

        `GET /repos/{owner}/{repo}/zipball/{ref}`
        """
        raise NotImplementedError

    @capability()
    def repos_create_using_template(
        self, template_owner: str, template_repo: str, body: dict[str, Any]
    ) -> Any:
        """Create a repository using a template.

        `POST /repos/{template_owner}/{template_repo}/generate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_public(self, since: int | None = None) -> Any:
        """List public repositories.

        `GET /repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_code(
        self,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Search code.

        `GET /search/code`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_commits(
        self,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Search commits.

        `GET /search/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_issues_and_pull_requests(
        self,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
        advanced_search: str | None = None,
        search_type: str | None = None,
    ) -> Any:
        """Search issues and pull requests.

        `GET /search/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_labels(
        self,
        repository_id: int,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Search labels.

        `GET /search/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_repos(
        self,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Search repositories.

        `GET /search/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_topics(self, q: str, per_page: int | None = None, page: int | None = None) -> Any:
        """Search topics.

        `GET /search/topics`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_users(
        self,
        q: str,
        sort: str | None = None,
        order: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """Search users.

        `GET /search/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_get_legacy(self, team_id: int) -> Any:
        """Get a team (Legacy). Deprecated.

        `GET /teams/{team_id}`
        """
        raise NotImplementedError

    @capability()
    def teams_update_legacy(self, team_id: int, body: dict[str, Any]) -> Any:
        """Update a team (Legacy). Deprecated.

        `PATCH /teams/{team_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_delete_legacy(self, team_id: int) -> Any:
        """Delete a team (Legacy). Deprecated.

        `DELETE /teams/{team_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_pending_invitations_legacy(
        self, team_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List pending team invitations (Legacy). Deprecated.

        `GET /teams/{team_id}/invitations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_members_legacy(
        self,
        team_id: int,
        role: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List team members (Legacy). Deprecated.

        `GET /teams/{team_id}/members`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_get_member_legacy(self, team_id: int, username: str) -> Any:
        """Get team member (Legacy). Deprecated.

        `GET /teams/{team_id}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_add_member_legacy(self, team_id: int, username: str) -> Any:
        """Add team member (Legacy). Deprecated.

        `PUT /teams/{team_id}/members/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_remove_member_legacy(self, team_id: int, username: str) -> Any:
        """Remove team member (Legacy). Deprecated.

        `DELETE /teams/{team_id}/members/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_get_membership_for_user_legacy(self, team_id: int, username: str) -> Any:
        """Get team membership for a user (Legacy). Deprecated.

        `GET /teams/{team_id}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_add_or_update_membership_for_user_legacy(
        self, team_id: int, username: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add or update team membership for a user (Legacy). Deprecated.

        `PUT /teams/{team_id}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_remove_membership_for_user_legacy(self, team_id: int, username: str) -> Any:
        """Remove team membership for a user (Legacy). Deprecated.

        `DELETE /teams/{team_id}/memberships/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_repos_legacy(
        self, team_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List team repositories (Legacy). Deprecated.

        `GET /teams/{team_id}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_check_permissions_for_repo_legacy(self, team_id: int, owner: str, repo: str) -> Any:
        """Check team permissions for a repository (Legacy). Deprecated.

        `GET /teams/{team_id}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_add_or_update_repo_permissions_legacy(
        self, team_id: int, owner: str, repo: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add or update team repository permissions (Legacy). Deprecated.

        `PUT /teams/{team_id}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def teams_remove_repo_legacy(self, team_id: int, owner: str, repo: str) -> Any:
        """Remove a repository from a team (Legacy). Deprecated.

        `DELETE /teams/{team_id}/repos/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_child_legacy(
        self, team_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List child teams (Legacy). Deprecated.

        `GET /teams/{team_id}/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_authenticated(self) -> Any:
        """Get the authenticated user.

        `GET /user`
        """
        raise NotImplementedError

    @capability()
    def users_update_authenticated(self, body: dict[str, Any] | None = None) -> Any:
        """Update the authenticated user.

        `PATCH /user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_blocked_by_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List users blocked by the authenticated user.

        `GET /user/blocks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_check_blocked(self, username: str) -> Any:
        """Check if a user is blocked by the authenticated user.

        `GET /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_block(self, username: str) -> Any:
        """Block a user.

        `PUT /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_unblock(self, username: str) -> Any:
        """Unblock a user.

        `DELETE /user/blocks/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None, repository_id: int | None = None
    ) -> Any:
        """List codespaces for the authenticated user.

        `GET /user/codespaces`
        """
        raise NotImplementedError

    @capability()
    def codespaces_create_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create a codespace for the authenticated user.

        `POST /user/codespaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_secrets_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List secrets for the authenticated user.

        `GET /user/codespaces/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_public_key_for_authenticated_user(self) -> Any:
        """Get public key for the authenticated user.

        `GET /user/codespaces/secrets/public-key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_secret_for_authenticated_user(self, secret_name: str) -> Any:
        """Get a secret for the authenticated user.

        `GET /user/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_create_or_update_secret_for_authenticated_user(
        self, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Create or update a secret for the authenticated user.

        `PUT /user/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_secret_for_authenticated_user(self, secret_name: str) -> Any:
        """Delete a secret for the authenticated user.

        `DELETE /user/codespaces/secrets/{secret_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_list_repositories_for_secret_for_authenticated_user(
        self, secret_name: str
    ) -> Any:
        """List selected repositories for a user secret.

        `GET /user/codespaces/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_set_repositories_for_secret_for_authenticated_user(
        self, secret_name: str, body: dict[str, Any]
    ) -> Any:
        """Set selected repositories for a user secret.

        `PUT /user/codespaces/secrets/{secret_name}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_add_repository_for_secret_for_authenticated_user(
        self, secret_name: str, repository_id: int
    ) -> Any:
        """Add a selected repository to a user secret.

        `PUT /user/codespaces/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_remove_repository_for_secret_for_authenticated_user(
        self, secret_name: str, repository_id: int
    ) -> Any:
        """Remove a selected repository from a user secret.

        `DELETE /user/codespaces/secrets/{secret_name}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_for_authenticated_user(self, codespace_name: str) -> Any:
        """Get a codespace for the authenticated user.

        `GET /user/codespaces/{codespace_name}`
        """
        raise NotImplementedError

    @capability()
    def codespaces_update_for_authenticated_user(
        self, codespace_name: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a codespace for the authenticated user.

        `PATCH /user/codespaces/{codespace_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def codespaces_delete_for_authenticated_user(self, codespace_name: str) -> Any:
        """Delete a codespace for the authenticated user.

        `DELETE /user/codespaces/{codespace_name}`
        """
        raise NotImplementedError

    @capability()
    def codespaces_export_for_authenticated_user(self, codespace_name: str) -> Any:
        """Export a codespace for the authenticated user.

        `POST /user/codespaces/{codespace_name}/exports`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_get_export_details_for_authenticated_user(
        self, codespace_name: str, export_id: str
    ) -> Any:
        """Get details about a codespace export.

        `GET /user/codespaces/{codespace_name}/exports/{export_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def codespaces_codespace_machines_for_authenticated_user(self, codespace_name: str) -> Any:
        """List machine types for a codespace.

        `GET /user/codespaces/{codespace_name}/machines`
        """
        raise NotImplementedError

    @capability()
    def codespaces_publish_for_authenticated_user(
        self, codespace_name: str, body: dict[str, Any]
    ) -> Any:
        """Create a repository from an unpublished codespace.

        `POST /user/codespaces/{codespace_name}/publish`
        """
        raise NotImplementedError

    @capability()
    def codespaces_start_for_authenticated_user(self, codespace_name: str) -> Any:
        """Start a codespace for the authenticated user.

        `POST /user/codespaces/{codespace_name}/start`
        """
        raise NotImplementedError

    @capability()
    def codespaces_stop_for_authenticated_user(self, codespace_name: str) -> Any:
        """Stop a codespace for the authenticated user.

        `POST /user/codespaces/{codespace_name}/stop`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_docker_migration_conflicting_packages_for_authenticated_user(self) -> Any:
        """Get list of conflicting packages during Docker migration for authenticated-user.

        `GET /user/docker/conflicts`
        """
        raise NotImplementedError

    @capability()
    def users_set_primary_email_visibility_for_authenticated_user(
        self, body: dict[str, Any]
    ) -> Any:
        """Set primary email visibility for the authenticated user.

        `PATCH /user/email/visibility`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_emails_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List email addresses for the authenticated user.

        `GET /user/emails`
        """
        raise NotImplementedError

    @capability()
    def users_add_email_for_authenticated_user(
        self, body: dict[str, Any] | list[str] | str | None = None
    ) -> Any:
        """Add an email address for the authenticated user.

        `POST /user/emails`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_email_for_authenticated_user(
        self, body: dict[str, Any] | list[str] | str | None = None
    ) -> Any:
        """Delete an email address for the authenticated user.

        `DELETE /user/emails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_followers_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List followers of the authenticated user.

        `GET /user/followers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_followed_by_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List the people the authenticated user follows.

        `GET /user/following`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_check_person_is_followed_by_authenticated(self, username: str) -> Any:
        """Check if a person is followed by the authenticated user.

        `GET /user/following/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_follow(self, username: str) -> Any:
        """Follow a user.

        `PUT /user/following/{username}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_unfollow(self, username: str) -> Any:
        """Unfollow a user.

        `DELETE /user/following/{username}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_gpg_keys_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List GPG keys for the authenticated user.

        `GET /user/gpg_keys`
        """
        raise NotImplementedError

    @capability()
    def users_create_gpg_key_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create a GPG key for the authenticated user.

        `POST /user/gpg_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_gpg_key_for_authenticated_user(self, gpg_key_id: int) -> Any:
        """Get a GPG key for the authenticated user.

        `GET /user/gpg_keys/{gpg_key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_gpg_key_for_authenticated_user(self, gpg_key_id: int) -> Any:
        """Delete a GPG key for the authenticated user.

        `DELETE /user/gpg_keys/{gpg_key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_installations_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List app installations accessible to the user access token.

        `GET /user/installations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_installation_repos_for_authenticated_user(
        self, installation_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories accessible to the user access token.

        `GET /user/installations/{installation_id}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_add_repo_to_installation_for_authenticated_user(
        self, installation_id: int, repository_id: int
    ) -> Any:
        """Add a repository to an app installation.

        `PUT /user/installations/{installation_id}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def apps_remove_repo_from_installation_for_authenticated_user(
        self, installation_id: int, repository_id: int
    ) -> Any:
        """Remove a repository from an app installation.

        `DELETE /user/installations/{installation_id}/repositories/{repository_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def interactions_get_restrictions_for_authenticated_user(self) -> Any:
        """Get interaction restrictions for your public repositories.

        `GET /user/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_set_restrictions_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Set interaction restrictions for your public repositories.

        `PUT /user/interaction-limits`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def interactions_remove_restrictions_for_authenticated_user(self) -> Any:
        """Remove interaction restrictions from your public repositories.

        `DELETE /user/interaction-limits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_issue_fields_for_authenticated_user(self) -> Any:
        """List issue fields.

        `GET /user/issue-fields`
        """
        raise NotImplementedError

    @capability()
    def users_create_issue_field_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create an issue field.

        `POST /user/issue-fields`
        """
        raise NotImplementedError

    @capability()
    def users_update_issue_field_for_authenticated_user(
        self, issue_field_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an issue field.

        `PATCH /user/issue-fields/{issue_field_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_issue_field_for_authenticated_user(self, issue_field_id: int) -> Any:
        """Delete an issue field.

        `DELETE /user/issue-fields/{issue_field_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_issue_types_for_authenticated_user(self) -> Any:
        """List issue types.

        `GET /user/issue-types`
        """
        raise NotImplementedError

    @capability()
    def users_create_issue_type_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create an issue type.

        `POST /user/issue-types`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_update_issue_type_for_authenticated_user(
        self, issue_type_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an issue type.

        `PUT /user/issue-types/{issue_type_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_issue_type_for_authenticated_user(self, issue_type_id: int) -> Any:
        """Delete an issue type.

        `DELETE /user/issue-types/{issue_type_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def issues_list_for_authenticated_user(
        self,
        filter: str | None = None,
        state: str | None = None,
        labels: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List user account issues assigned to the authenticated user.

        `GET /user/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_public_ssh_keys_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public SSH keys for the authenticated user.

        `GET /user/keys`
        """
        raise NotImplementedError

    @capability()
    def users_create_public_ssh_key_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create a public SSH key for the authenticated user.

        `POST /user/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_public_ssh_key_for_authenticated_user(self, key_id: int) -> Any:
        """Get a public SSH key for the authenticated user.

        `GET /user/keys/{key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_public_ssh_key_for_authenticated_user(self, key_id: int) -> Any:
        """Delete a public SSH key for the authenticated user.

        `DELETE /user/keys/{key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_subscriptions_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List subscriptions for the authenticated user.

        `GET /user/marketplace_purchases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_list_subscriptions_for_authenticated_user_stubbed(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List subscriptions for the authenticated user (stubbed).

        `GET /user/marketplace_purchases/stubbed`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_memberships_for_authenticated_user(
        self, state: str | None = None, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization memberships for the authenticated user.

        `GET /user/memberships/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_get_membership_for_authenticated_user(self, org: str) -> Any:
        """Get an organization membership for the authenticated user.

        `GET /user/memberships/orgs/{org}`
        """
        raise NotImplementedError

    @capability()
    def orgs_update_membership_for_authenticated_user(self, org: str, body: dict[str, Any]) -> Any:
        """Update an organization membership for the authenticated user.

        `PATCH /user/memberships/orgs/{org}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_list_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List user migrations.

        `GET /user/migrations`
        """
        raise NotImplementedError

    @capability()
    def migrations_start_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Start a user migration.

        `POST /user/migrations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_status_for_authenticated_user(
        self, migration_id: int, exclude: list[str] | None = None
    ) -> Any:
        """Get a user migration status.

        `GET /user/migrations/{migration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_get_archive_for_authenticated_user(self, migration_id: int) -> Any:
        """Download a user migration archive.

        `GET /user/migrations/{migration_id}/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migrations_delete_archive_for_authenticated_user(self, migration_id: int) -> Any:
        """Delete a user migration archive.

        `DELETE /user/migrations/{migration_id}/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migrations_unlock_repo_for_authenticated_user(
        self, migration_id: int, repo_name: str
    ) -> Any:
        """Unlock a user repository.

        `DELETE /user/migrations/{migration_id}/repos/{repo_name}/lock`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def migrations_list_repos_for_authenticated_user(
        self, migration_id: int, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories for a user migration.

        `GET /user/migrations/{migration_id}/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organizations for the authenticated user.

        `GET /user/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_packages_for_authenticated_user(
        self,
        package_type: str,
        visibility: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List packages for the authenticated user's namespace.

        `GET /user/packages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_for_authenticated_user(
        self, package_type: str, package_name: str
    ) -> Any:
        """Get a package for the authenticated user.

        `GET /user/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_for_authenticated_user(
        self, package_type: str, package_name: str
    ) -> Any:
        """Delete a package for the authenticated user.

        `DELETE /user/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_for_authenticated_user(
        self, package_type: str, package_name: str, token: str | None = None
    ) -> Any:
        """Restore a package for the authenticated user.

        `POST /user/packages/{package_type}/{package_name}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_all_package_versions_for_package_owned_by_authenticated_user(
        self,
        package_type: str,
        package_name: str,
        page: int | None = None,
        per_page: int | None = None,
        state: str | None = None,
    ) -> Any:
        """List package versions for a package owned by the authenticated user.

        `GET /user/packages/{package_type}/{package_name}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_version_for_authenticated_user(
        self, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Get a package version for the authenticated user.

        `GET /user/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_version_for_authenticated_user(
        self, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Delete a package version for the authenticated user.

        `DELETE /user/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_version_for_authenticated_user(
        self, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Restore a package version for the authenticated user.

        `POST /user/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_public_emails_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public email addresses for the authenticated user.

        `GET /user/public_emails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_for_authenticated_user(
        self,
        visibility: str | None = None,
        affiliation: str | None = None,
        type: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
        since: str | None = None,
        before: str | None = None,
    ) -> Any:
        """List repositories for the authenticated user.

        `GET /user/repos`
        """
        raise NotImplementedError

    @capability()
    def repos_create_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create a repository for the authenticated user.

        `POST /user/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_invitations_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repository invitations for the authenticated user.

        `GET /user/repository_invitations`
        """
        raise NotImplementedError

    @capability()
    def repos_accept_invitation_for_authenticated_user(self, invitation_id: int) -> Any:
        """Accept a repository invitation.

        `PATCH /user/repository_invitations/{invitation_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repos_decline_invitation_for_authenticated_user(self, invitation_id: int) -> Any:
        """Decline a repository invitation.

        `DELETE /user/repository_invitations/{invitation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_social_accounts_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List social accounts for the authenticated user.

        `GET /user/social_accounts`
        """
        raise NotImplementedError

    @capability()
    def users_add_social_account_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Add social accounts for the authenticated user.

        `POST /user/social_accounts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_social_account_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Delete social accounts for the authenticated user.

        `DELETE /user/social_accounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_ssh_signing_keys_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List SSH signing keys for the authenticated user.

        `GET /user/ssh_signing_keys`
        """
        raise NotImplementedError

    @capability()
    def users_create_ssh_signing_key_for_authenticated_user(self, body: dict[str, Any]) -> Any:
        """Create a SSH signing key for the authenticated user.

        `POST /user/ssh_signing_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_ssh_signing_key_for_authenticated_user(self, ssh_signing_key_id: int) -> Any:
        """Get an SSH signing key for the authenticated user.

        `GET /user/ssh_signing_keys/{ssh_signing_key_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_ssh_signing_key_for_authenticated_user(self, ssh_signing_key_id: int) -> Any:
        """Delete an SSH signing key for the authenticated user.

        `DELETE /user/ssh_signing_keys/{ssh_signing_key_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_repos_starred_by_authenticated_user(
        self,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repositories starred by the authenticated user.

        `GET /user/starred`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_check_repo_is_starred_by_authenticated_user(self, owner: str, repo: str) -> Any:
        """Check if a repository is starred by the authenticated user.

        `GET /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_star_repo_for_authenticated_user(self, owner: str, repo: str) -> Any:
        """Star a repository for the authenticated user.

        `PUT /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def activity_unstar_repo_for_authenticated_user(self, owner: str, repo: str) -> Any:
        """Unstar a repository for the authenticated user.

        `DELETE /user/starred/{owner}/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_watched_repos_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories watched by the authenticated user.

        `GET /user/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def teams_list_for_authenticated_user(
        self, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List teams for the authenticated user.

        `GET /user/teams`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_by_id(self, account_id: int) -> Any:
        """Get a user using their ID.

        `GET /user/{account_id}`
        """
        raise NotImplementedError

    @capability()
    def projects_create_draft_item_for_authenticated_user(
        self, user_id: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Create draft item for user owned project.

        `POST /user/{user_id}/projectsV2/{project_number}/drafts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list(self, since: int | None = None, per_page: int | None = None) -> Any:
        """List users.

        `GET /users`
        """
        raise NotImplementedError

    @capability()
    def projects_create_view_for_user(
        self, user_id: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a view for a user-owned project.

        `POST /users/{user_id}/projectsV2/{project_number}/views`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_by_username(self, username: str) -> Any:
        """Get a user.

        `GET /users/{username}`
        """
        raise NotImplementedError

    @capability()
    def users_list_attestations_bulk(
        self,
        username: str,
        body: dict[str, Any],
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List attestations by bulk subject digests.

        `POST /users/{username}/attestations/bulk-list`
        """
        raise NotImplementedError

    @capability()
    def users_delete_attestations_bulk(self, username: str, body: dict[str, Any]) -> Any:
        """Delete attestations in bulk.

        `POST /users/{username}/attestations/delete-request`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_attestations_by_subject_digest(
        self, username: str, subject_digest: str
    ) -> Any:
        """Delete attestations by subject digest.

        `DELETE /users/{username}/attestations/digest/{subject_digest}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def users_delete_attestations_by_id(self, username: str, attestation_id: int) -> Any:
        """Delete attestations by ID.

        `DELETE /users/{username}/attestations/{attestation_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_attestations(
        self,
        username: str,
        subject_digest: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
        predicate_type: str | None = None,
    ) -> Any:
        """List attestations.

        `GET /users/{username}/attestations/{subject_digest}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_for_user(
        self,
        username: str,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List Copilot Spaces for a user.

        `GET /users/{username}/copilot-spaces`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_create_for_user(self, username: str, body: dict[str, Any]) -> Any:
        """Create a Copilot Space for a user.

        `POST /users/{username}/copilot-spaces`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_get_for_user(self, username: str, space_number: int) -> Any:
        """Get a Copilot Space for a user.

        `GET /users/{username}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_for_user(
        self, username: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Set a Copilot Space for a user.

        `PUT /users/{username}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_delete_for_user(self, username: str, space_number: int) -> Any:
        """Delete a Copilot Space for a user.

        `DELETE /users/{username}/copilot-spaces/{space_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_collaborators_for_user(self, username: str, space_number: int) -> Any:
        """List collaborators for a Copilot Space for a user.

        `GET /users/{username}/copilot-spaces/{space_number}/collaborators`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_add_collaborator_for_user(
        self, username: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Add a collaborator to a Copilot Space for a user.

        `POST /users/{username}/copilot-spaces/{space_number}/collaborators`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_collaborator_for_user(
        self,
        username: str,
        space_number: int,
        actor_type: str,
        actor_identifier: str,
        body: dict[str, Any],
    ) -> Any:
        """Set a collaborator role for a Copilot Space for a user.

        `PUT /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_remove_collaborator_for_user(
        self, username: str, space_number: int, actor_type: str, actor_identifier: str
    ) -> Any:
        """Remove a collaborator from a Copilot Space for a user.

        `DELETE /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_list_resources_for_user(self, username: str, space_number: int) -> Any:
        """List resources for a Copilot Space for a user.

        `GET /users/{username}/copilot-spaces/{space_number}/resources`
        """
        raise NotImplementedError

    @capability()
    def copilot_spaces_create_resource_for_user(
        self, username: str, space_number: int, body: dict[str, Any]
    ) -> Any:
        """Create a resource for a Copilot Space for a user.

        `POST /users/{username}/copilot-spaces/{space_number}/resources`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def copilot_spaces_get_resource_for_user(
        self, username: str, space_number: int, space_resource_id: int
    ) -> Any:
        """Get a resource for a Copilot Space for a user.

        `GET /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_update_resource_for_user(
        self, username: str, space_number: int, space_resource_id: int, body: dict[str, Any]
    ) -> Any:
        """Set a resource for a Copilot Space for a user.

        `PUT /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def copilot_spaces_delete_resource_for_user(
        self, username: str, space_number: int, space_resource_id: int
    ) -> Any:
        """Delete a resource from a Copilot Space for a user.

        `DELETE /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_docker_migration_conflicting_packages_for_user(self, username: str) -> Any:
        """Get list of conflicting packages during Docker migration for user.

        `GET /users/{username}/docker/conflicts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_events_for_authenticated_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List events for the authenticated user.

        `GET /users/{username}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_org_events_for_authenticated_user(
        self, username: str, org: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organization events for the authenticated user.

        `GET /users/{username}/events/orgs/{org}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_public_events_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public events for a user.

        `GET /users/{username}/events/public`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_followers_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List followers of a user.

        `GET /users/{username}/followers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_following_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List the people a user follows.

        `GET /users/{username}/following`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_check_following_for_user(self, username: str, target_user: str) -> Any:
        """Check if a user follows another user.

        `GET /users/{username}/following/{target_user}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gists_list_for_user(
        self,
        username: str,
        since: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List gists for a user.

        `GET /users/{username}/gists`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_gpg_keys_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List GPG keys for a user.

        `GET /users/{username}/gpg_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_get_context_for_user(
        self, username: str, subject_type: str | None = None, subject_id: str | None = None
    ) -> Any:
        """Get contextual information for a user.

        `GET /users/{username}/hovercard`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def apps_get_user_installation(self, username: str, client_id: str | None = None) -> Any:
        """Get a user installation for the authenticated app.

        `GET /users/{username}/installation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_public_keys_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public keys for a user.

        `GET /users/{username}/keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def orgs_list_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List organizations for a user.

        `GET /users/{username}/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_list_packages_for_user(
        self,
        username: str,
        package_type: str,
        visibility: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List packages for a user.

        `GET /users/{username}/packages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_for_user(
        self, username: str, package_type: str, package_name: str
    ) -> Any:
        """Get a package for a user.

        `GET /users/{username}/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_for_user(
        self, username: str, package_type: str, package_name: str
    ) -> Any:
        """Delete a package for a user.

        `DELETE /users/{username}/packages/{package_type}/{package_name}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_for_user(
        self, username: str, package_type: str, package_name: str, token: str | None = None
    ) -> Any:
        """Restore a package for a user.

        `POST /users/{username}/packages/{package_type}/{package_name}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_all_package_versions_for_package_owned_by_user(
        self, username: str, package_type: str, package_name: str
    ) -> Any:
        """List package versions for a package owned by a user.

        `GET /users/{username}/packages/{package_type}/{package_name}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def packages_get_package_version_for_user(
        self, username: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Get a package version for a user.

        `GET /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def packages_delete_package_version_for_user(
        self, username: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Delete package version for a user.

        `DELETE /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}`
        """
        raise NotImplementedError

    @capability()
    def packages_restore_package_version_for_user(
        self, username: str, package_type: str, package_name: str, package_version_id: int
    ) -> Any:
        """Restore package version for a user.

        `POST /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_for_user(
        self,
        username: str,
        q: str | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List projects for user.

        `GET /users/{username}/projectsV2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_for_user(self, username: str, project_number: int) -> Any:
        """Get project for user.

        `GET /users/{username}/projectsV2/{project_number}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_fields_for_user(
        self,
        username: str,
        project_number: int,
        per_page: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """List project fields for user.

        `GET /users/{username}/projectsV2/{project_number}/fields`
        """
        raise NotImplementedError

    @capability()
    def projects_add_field_for_user(
        self, username: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Add field to user owned project.

        `POST /users/{username}/projectsV2/{project_number}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_field_for_user(self, username: str, project_number: int, field_id: int) -> Any:
        """Get project field for user.

        `GET /users/{username}/projectsV2/{project_number}/fields/{field_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_items_for_user(
        self,
        username: str,
        project_number: int,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
        q: str | None = None,
        fields: str | list[str] | None = None,
    ) -> Any:
        """List items for a user owned project.

        `GET /users/{username}/projectsV2/{project_number}/items`
        """
        raise NotImplementedError

    @capability()
    def projects_add_item_for_user(
        self, username: str, project_number: int, body: dict[str, Any]
    ) -> Any:
        """Add item to user owned project.

        `POST /users/{username}/projectsV2/{project_number}/items`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_get_user_item(
        self,
        username: str,
        project_number: int,
        item_id: int,
        fields: str | list[str] | None = None,
    ) -> Any:
        """Get an item for a user owned project.

        `GET /users/{username}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability()
    def projects_update_item_for_user(
        self, username: str, project_number: int, item_id: int, body: dict[str, Any]
    ) -> Any:
        """Update project item for user.

        `PATCH /users/{username}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def projects_delete_item_for_user(
        self, username: str, project_number: int, item_id: int
    ) -> Any:
        """Delete project item for user.

        `DELETE /users/{username}/projectsV2/{project_number}/items/{item_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def projects_list_view_items_for_user(
        self,
        username: str,
        project_number: int,
        view_number: int,
        fields: str | list[str] | None = None,
        before: str | None = None,
        after: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List items for a user project view.

        `GET /users/{username}/projectsV2/{project_number}/views/{view_number}/items`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_received_events_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List events received by the authenticated user.

        `GET /users/{username}/received_events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_received_public_events_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List public events received by a user.

        `GET /users/{username}/received_events/public`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repos_list_for_user(
        self,
        username: str,
        type: str | None = None,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repositories for a user.

        `GET /users/{username}/repos`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_ai_credit_usage_report_user(
        self,
        username: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        model: str | None = None,
        product: str | None = None,
    ) -> Any:
        """Get billing AI credit usage report for a user.

        `GET /users/{username}/settings/billing/ai_credit/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_premium_request_usage_report_user(
        self,
        username: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        model: str | None = None,
        product: str | None = None,
    ) -> Any:
        """Get billing premium request usage report for a user.

        `GET /users/{username}/settings/billing/premium_request/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_usage_report_user(
        self,
        username: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
    ) -> Any:
        """Get billing usage report for a user.

        `GET /users/{username}/settings/billing/usage`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def billing_get_github_billing_usage_summary_report_user(
        self,
        username: str,
        year: int | None = None,
        month: int | None = None,
        day: int | None = None,
        repository: str | None = None,
        product: str | None = None,
        sku: str | None = None,
    ) -> Any:
        """Get billing usage summary for a user.

        `GET /users/{username}/settings/billing/usage/summary`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_social_accounts_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List social accounts for a user.

        `GET /users/{username}/social_accounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def users_list_ssh_signing_keys_for_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List SSH signing keys for a user.

        `GET /users/{username}/ssh_signing_keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_repos_starred_by_user(
        self,
        username: str,
        sort: str | None = None,
        direction: str | None = None,
        per_page: int | None = None,
        page: int | None = None,
    ) -> Any:
        """List repositories starred by a user.

        `GET /users/{username}/starred`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def activity_list_repos_watched_by_user(
        self, username: str, per_page: int | None = None, page: int | None = None
    ) -> Any:
        """List repositories watched by a user.

        `GET /users/{username}/subscriptions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def meta_get_all_versions(self) -> Any:
        """Get all API versions.

        `GET /versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def meta_get_zen(self) -> Any:
        """Get the Zen of GitHub.

        `GET /zen`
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

    @capability()
    def graphql(self, query: str, variables: dict[str, Any] | None = None) -> Any:
        """Send one GraphQL document and give the `data` of the answer. It may hold a mutation, so
        the call is not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def graphql_read(self, query: str, variables: dict[str, Any] | None = None) -> Any:
        """Send one GraphQL query and give the `data` of the answer. A document with a mutation is
        refused.
        """
        raise NotImplementedError
