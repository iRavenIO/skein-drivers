"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class AzureDevops(Driver):
    """Git, WorkItemTracking, Pipelines, version 7.1.

    207 operations, by tag, and a raw call for each method:

    - Repositories: repositories_get_deleted_repositories,
      repositories_get_recycle_bin_repositories,
      repositories_delete_repository_from_recycle_bin,
      repositories_restore_repository_from_recycle_bin, repositories_list,
      repositories_create, repositories_get_repository, repositories_delete,
      repositories_update, repositories_get_repository_with_parent
    - Refs Favorites: refs_favorites_list, refs_favorites_create, refs_favorites_get,
      refs_favorites_delete
    - Policy Configurations: policy_configurations_get
    - Pull Requests: pull_requests_get_pull_requests_by_project,
      pull_requests_get_pull_request_by_id, pull_requests_get_pull_requests,
      pull_requests_create, pull_requests_get_pull_request, pull_requests_update
    - Annotated Tags: annotated_tags_create, annotated_tags_get
    - Blobs: blobs_get_blobs_zip, blobs_get_blob
    - Cherry Picks: cherry_picks_get_cherry_pick_for_ref_name, cherry_picks_create,
      cherry_picks_get_cherry_pick
    - Commits: commits_get_push_commits, commits_get, commits_get_changes,
      commits_get_commits_batch, commits_get_commits
    - Statuses: statuses_list, statuses_create
    - Diffs: diffs_get
    - Import Requests: import_requests_query, import_requests_create, import_requests_get,
      import_requests_update
    - Items: items_list, items_get_items_batch, items_get
    - Pull Request Query: pull_request_query_get
    - Pull Request Attachments: pull_request_attachments_list, pull_request_attachments_get,
      pull_request_attachments_create, pull_request_attachments_delete
    - Pull Request Commits: pull_request_commits_get_pull_request_commits,
      pull_request_commits_get_pull_request_iteration_commits
    - Pull Request Iterations: pull_request_iterations_list, pull_request_iterations_get
    - Pull Request Iteration Changes: pull_request_iteration_changes_get
    - Pull Request Iteration Statuses: pull_request_iteration_statuses_list,
      pull_request_iteration_statuses_create, pull_request_iteration_statuses_update,
      pull_request_iteration_statuses_get, pull_request_iteration_statuses_delete
    - Pull Request Labels: pull_request_labels_list, pull_request_labels_create,
      pull_request_labels_get, pull_request_labels_delete
    - Pull Request Properties: pull_request_properties_list, pull_request_properties_update
    - Pull Request Reviewers: pull_request_reviewers_list,
      pull_request_reviewers_create_unmaterialized_pull_request_reviewer,
      pull_request_reviewers_create_pull_request_reviewers,
      pull_request_reviewers_update_pull_request_reviewers, pull_request_reviewers_get,
      pull_request_reviewers_create_pull_request_reviewer, pull_request_reviewers_delete,
      pull_request_reviewers_update_pull_request_reviewer
    - Pull Request Share: pull_request_share_share_pull_request
    - Pull Request Statuses: pull_request_statuses_list, pull_request_statuses_create,
      pull_request_statuses_update, pull_request_statuses_get, pull_request_statuses_delete
    - Pull Request Threads: pull_request_threads_list, pull_request_threads_create,
      pull_request_threads_get, pull_request_threads_update
    - Pull Request Thread Comments: pull_request_thread_comments_list,
      pull_request_thread_comments_create, pull_request_thread_comments_get,
      pull_request_thread_comments_delete, pull_request_thread_comments_update
    - Pull Request Comment Likes: pull_request_comment_likes_list,
      pull_request_comment_likes_create, pull_request_comment_likes_delete
    - Pull Request Work Items: pull_request_work_items_list
    - Pushes: pushes_list, pushes_create, pushes_get
    - Refs: refs_list, refs_update_refs, refs_update_ref
    - Reverts: reverts_get_revert_for_ref_name, reverts_create, reverts_get_revert
    - Stats: stats_list, stats_get
    - Suggestions: suggestions_list
    - Trees: trees_get
    - Merge Bases: merge_bases_list
    - Forks: forks_list, forks_get_fork_sync_requests, forks_create_fork_sync_request,
      forks_get_fork_sync_request
    - Merges: merges_create, merges_get
    - Artifact Link Types: artifact_link_types_list
    - Work Item Icons: work_item_icons_list, work_item_icons_get
    - Work Item Relation Types: work_item_relation_types_list, work_item_relation_types_get
    - Work Item Transitions: work_item_transitions_list
    - Account My Work Recent Activity: account_my_work_recent_activity_list
    - Artifact Uri Query: artifact_uri_query_query
    - Attachments: attachments_create, attachments_get, attachments_upload_chunk
    - Classification Nodes: classification_nodes_get_root_nodes, classification_nodes_get,
      classification_nodes_create_or_update, classification_nodes_delete,
      classification_nodes_update, classification_nodes_get_classification_nodes
    - Fields: fields_list, fields_create, fields_get, fields_delete, fields_update
    - Project Process Migration: project_process_migration_migrate_projects_process
    - Queries: queries_list, queries_get, queries_create, queries_delete, queries_update,
      queries_get_queries_batch, queries_search_queries
    - Recyclebin: recyclebin_get_deleted_work_item_shallow_references, recyclebin_get,
      recyclebin_destroy_work_item, recyclebin_restore_work_item,
      recyclebin_get_deleted_work_items
    - Reporting Work Item Links: reporting_work_item_links_get
    - Reporting Work Item Revisions:
      reporting_work_item_revisions_read_reporting_revisions_get,
      reporting_work_item_revisions_read_reporting_revisions_post
    - Work Item Revisions Discussions:
      work_item_revisions_discussions_read_reporting_discussions
    - Send Mail: send_mail_send_mail
    - Tags: tags_list, tags_get, tags_delete, tags_update
    - Temp Queries: temp_queries_create
    - Work Items: work_items_list, work_items_get_work_item_template, work_items_create,
      work_items_get_work_item, work_items_delete, work_items_update,
      work_items_get_work_items_batch, work_items_delete_work_items
    - Revisions: revisions_list, revisions_get
    - Updates: updates_list, updates_get
    - Comments: comments_get_comments_batch, comments_add_comment, comments_get_comment,
      comments_delete, comments_update_comment, comments_add_work_item_comment,
      comments_get_comments, comments_update_work_item_comment
    - Comments Reactions: comments_reactions_list, comments_reactions_create,
      comments_reactions_delete
    - Comment Reactions Engaged Users: comment_reactions_engaged_users_list
    - Comments Versions: comments_versions_list, comments_versions_get
    - Work Item Type Categories: work_item_type_categories_list,
      work_item_type_categories_get
    - Work Item Types: work_item_types_list, work_item_types_get
    - Work Item Types Field: work_item_types_field_list, work_item_types_field_get
    - Work Item Type States: work_item_type_states_list
    - Templates: templates_list, templates_create, templates_get,
      templates_replace_template, templates_delete
    - Wiql: wiql_query_by_wiql, wiql_query_by_id, wiql_get
    - Pipelines: pipelines_list, pipelines_create, pipelines_get
    - Preview: preview_preview
    - Runs: runs_list, runs_run_pipeline, runs_get
    - Artifacts: artifacts_get
    - Logs: logs_list, logs_get
    """

    server: ClassVar[str] = "https://dev.azure.com"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "repositories_get_deleted_repositories": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/deletedrepositories",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "refs_favorites_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/favorites/refs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "query repositoryId",
                "identity_id": "query identityId",
            },
        },
        "refs_favorites_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/favorites/refs",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "refs_favorites_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/favorites/refs/{favoriteId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "favorite_id": "path favoriteId",
            },
        },
        "refs_favorites_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/favorites/refs/{favoriteId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "favorite_id": "path favoriteId",
            },
        },
        "policy_configurations_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/policy/configurations",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "query repositoryId",
                "ref_name": "query refName",
                "policy_type": "query policyType",
                "top": "query $top",
                "continuation_token": "query continuationToken",
            },
        },
        "pull_requests_get_pull_requests_by_project": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/pullrequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "search_criteria_creator_id": "query searchCriteria.creatorId",
                "search_criteria_include_links": "query searchCriteria.includeLinks",
                "search_criteria_max_time": "query searchCriteria.maxTime",
                "search_criteria_min_time": "query searchCriteria.minTime",
                "search_criteria_query_time_range_type": "query searchCriteria.queryTimeRangeType",
                "search_criteria_repository_id": "query searchCriteria.repositoryId",
                "search_criteria_reviewer_id": "query searchCriteria.reviewerId",
                "search_criteria_source_ref_name": "query searchCriteria.sourceRefName",
                "search_criteria_source_repository_id": "query searchCriteria.sourceRepositoryId",
                "search_criteria_status": "query searchCriteria.status",
                "search_criteria_target_ref_name": "query searchCriteria.targetRefName",
                "max_comment_length": "query maxCommentLength",
                "skip": "query $skip",
                "top": "query $top",
            },
        },
        "pull_requests_get_pull_request_by_id": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/pullrequests/{pullRequestId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pull_request_id": "path pullRequestId",
            },
        },
        "repositories_get_recycle_bin_repositories": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/recycleBin/repositories",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "repositories_delete_repository_from_recycle_bin": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
        },
        "repositories_restore_repository_from_recycle_bin": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "repositories_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "include_links": "query includeLinks",
                "include_all_urls": "query includeAllUrls",
                "include_hidden": "query includeHidden",
            },
        },
        "repositories_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "source_ref": "query sourceRef",
            },
            "body": "application/json",
        },
        "repositories_get_repository": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
        },
        "repositories_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
        },
        "repositories_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "annotated_tags_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "annotated_tags_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags/{objectId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "object_id": "path objectId",
            },
        },
        "blobs_get_blobs_zip": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "filename": "query filename",
            },
            "body": "application/json",
        },
        "blobs_get_blob": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs/{sha1}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "sha1": "path sha1",
                "download": "query download",
                "file_name": "query fileName",
                "format": "query $format",
                "resolve_lfs": "query resolveLfs",
            },
        },
        "cherry_picks_get_cherry_pick_for_ref_name": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "ref_name": "query refName",
            },
        },
        "cherry_picks_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "cherry_picks_get_cherry_pick": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks/{cherryPickId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "cherry_pick_id": "path cherryPickId",
            },
        },
        "commits_get_push_commits": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "push_id": "query pushId",
                "top": "query top",
                "skip": "query skip",
                "include_links": "query includeLinks",
            },
        },
        "commits_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "commit_id": "path commitId",
                "change_count": "query changeCount",
            },
        },
        "commits_get_changes": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/changes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "commit_id": "path commitId",
                "top": "query top",
                "skip": "query skip",
            },
        },
        "statuses_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "commit_id": "path commitId",
                "top": "query top",
                "skip": "query skip",
                "latest_only": "query latestOnly",
            },
        },
        "statuses_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "commit_id": "path commitId",
            },
            "body": "application/json",
        },
        "commits_get_commits_batch": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commitsbatch",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "skip": "query $skip",
                "top": "query $top",
                "include_statuses": "query includeStatuses",
            },
            "body": "application/json",
        },
        "diffs_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/diffs/commits",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "diff_common_commit": "query diffCommonCommit",
                "top": "query $top",
                "skip": "query $skip",
                "base_version": "query baseVersion",
                "base_version_options": "query baseVersionOptions",
                "base_version_type": "query baseVersionType",
                "target_version": "query targetVersion",
                "target_version_options": "query targetVersionOptions",
                "target_version_type": "query targetVersionType",
            },
        },
        "import_requests_query": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "include_abandoned": "query includeAbandoned",
            },
        },
        "import_requests_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "import_requests_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "import_request_id": "path importRequestId",
            },
        },
        "import_requests_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "import_request_id": "path importRequestId",
            },
            "body": "application/json",
        },
        "items_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/items",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "scope_path": "query scopePath",
                "recursion_level": "query recursionLevel",
                "include_content_metadata": "query includeContentMetadata",
                "latest_processed_change": "query latestProcessedChange",
                "download": "query download",
                "include_links": "query includeLinks",
                "format": "query $format",
                "version_descriptor_version": "query versionDescriptor.version",
                "version_descriptor_version_options": "query versionDescriptor.versionOptions",
                "version_descriptor_version_type": "query versionDescriptor.versionType",
                "zip_for_unix": "query zipForUnix",
            },
        },
        "items_get_items_batch": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/itemsbatch",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "pull_request_query_get": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequestquery",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "pull_requests_get_pull_requests": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "search_criteria_creator_id": "query searchCriteria.creatorId",
                "search_criteria_include_links": "query searchCriteria.includeLinks",
                "search_criteria_max_time": "query searchCriteria.maxTime",
                "search_criteria_min_time": "query searchCriteria.minTime",
                "search_criteria_query_time_range_type": "query searchCriteria.queryTimeRangeType",
                "search_criteria_repository_id": "query searchCriteria.repositoryId",
                "search_criteria_reviewer_id": "query searchCriteria.reviewerId",
                "search_criteria_source_ref_name": "query searchCriteria.sourceRefName",
                "search_criteria_source_repository_id": "query searchCriteria.sourceRepositoryId",
                "search_criteria_status": "query searchCriteria.status",
                "search_criteria_target_ref_name": "query searchCriteria.targetRefName",
                "max_comment_length": "query maxCommentLength",
                "skip": "query $skip",
                "top": "query $top",
            },
        },
        "pull_requests_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "supports_iterations": "query supportsIterations",
            },
            "body": "application/json",
        },
        "pull_requests_get_pull_request": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "max_comment_length": "query maxCommentLength",
                "skip": "query $skip",
                "top": "query $top",
                "include_commits": "query includeCommits",
                "include_work_item_refs": "query includeWorkItemRefs",
            },
        },
        "pull_requests_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_attachments_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
        },
        "pull_request_attachments_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "file_name": "path fileName",
            },
        },
        "pull_request_attachments_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "file_name": "path fileName",
            },
            "body": "application/octet-stream",
        },
        "pull_request_attachments_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "file_name": "path fileName",
            },
        },
        "pull_request_commits_get_pull_request_commits": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/commits",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "top": "query $top",
                "continuation_token": "query continuationToken",
            },
        },
        "pull_request_iterations_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "include_commits": "query includeCommits",
            },
        },
        "pull_request_iterations_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
            },
        },
        "pull_request_iteration_changes_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/changes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
                "top": "query $top",
                "skip": "query $skip",
                "compare_to": "query $compareTo",
            },
        },
        "pull_request_commits_get_pull_request_iteration_commits": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/commits",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
                "top": "query top",
                "skip": "query skip",
            },
        },
        "pull_request_iteration_statuses_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
            },
        },
        "pull_request_iteration_statuses_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
            },
            "body": "application/json",
        },
        "pull_request_iteration_statuses_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
            },
            "body": "application/json-patch+json",
        },
        "pull_request_iteration_statuses_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
                "status_id": "path statusId",
            },
        },
        "pull_request_iteration_statuses_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration_id": "path iterationId",
                "status_id": "path statusId",
            },
        },
        "pull_request_labels_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "project_id": "query projectId",
            },
        },
        "pull_request_labels_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "project_id": "query projectId",
            },
            "body": "application/json",
        },
        "pull_request_labels_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "label_id_or_name": "path labelIdOrName",
                "project_id": "query projectId",
            },
        },
        "pull_request_labels_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "label_id_or_name": "path labelIdOrName",
                "project_id": "query projectId",
            },
        },
        "pull_request_properties_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
        },
        "pull_request_properties_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json-patch+json",
        },
        "pull_request_reviewers_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
        },
        "pull_request_reviewers_create_unmaterialized_pull_request_reviewer": {
            "method": "PUT",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_reviewers_create_pull_request_reviewers": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_reviewers_update_pull_request_reviewers": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_reviewers_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "reviewer_id": "path reviewerId",
            },
        },
        "pull_request_reviewers_create_pull_request_reviewer": {
            "method": "PUT",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "reviewer_id": "path reviewerId",
            },
            "body": "application/json",
        },
        "pull_request_reviewers_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "reviewer_id": "path reviewerId",
            },
        },
        "pull_request_reviewers_update_pull_request_reviewer": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "reviewer_id": "path reviewerId",
            },
            "body": "application/json",
        },
        "pull_request_share_share_pull_request": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/share",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_statuses_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
        },
        "pull_request_statuses_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_statuses_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json-patch+json",
        },
        "pull_request_statuses_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "status_id": "path statusId",
            },
        },
        "pull_request_statuses_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "status_id": "path statusId",
            },
        },
        "pull_request_threads_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "iteration": "query $iteration",
                "base_iteration": "query $baseIteration",
            },
        },
        "pull_request_threads_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
            "body": "application/json",
        },
        "pull_request_threads_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "iteration": "query $iteration",
                "base_iteration": "query $baseIteration",
            },
        },
        "pull_request_threads_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
            },
            "body": "application/json",
        },
        "pull_request_thread_comments_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
            },
        },
        "pull_request_thread_comments_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
            },
            "body": "application/json",
        },
        "pull_request_thread_comments_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
        },
        "pull_request_thread_comments_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
        },
        "pull_request_thread_comments_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
            "body": "application/json",
        },
        "pull_request_comment_likes_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
        },
        "pull_request_comment_likes_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
        },
        "pull_request_comment_likes_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
                "thread_id": "path threadId",
                "comment_id": "path commentId",
            },
        },
        "pull_request_work_items_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/workitems",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "pull_request_id": "path pullRequestId",
            },
        },
        "pushes_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "skip": "query $skip",
                "top": "query $top",
                "search_criteria_from_date": "query searchCriteria.fromDate",
                "search_criteria_include_links": "query searchCriteria.includeLinks",
                "search_criteria_include_ref_updates": "query searchCriteria.includeRefUpdates",
                "search_criteria_pusher_id": "query searchCriteria.pusherId",
                "search_criteria_ref_name": "query searchCriteria.refName",
                "search_criteria_to_date": "query searchCriteria.toDate",
            },
        },
        "pushes_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "pushes_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes/{pushId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "push_id": "path pushId",
                "include_commits": "query includeCommits",
                "include_ref_updates": "query includeRefUpdates",
            },
        },
        "refs_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/refs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "filter": "query filter",
                "include_links": "query includeLinks",
                "include_statuses": "query includeStatuses",
                "include_my_branches": "query includeMyBranches",
                "latest_statuses_only": "query latestStatusesOnly",
                "peel_tags": "query peelTags",
                "filter_contains": "query filterContains",
                "top": "query $top",
                "continuation_token": "query continuationToken",
            },
        },
        "refs_update_refs": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/refs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "project_id": "query projectId",
            },
            "body": "application/json",
        },
        "refs_update_ref": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/refs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "filter": "query filter",
                "project_id": "query projectId",
            },
            "body": "application/json",
        },
        "reverts_get_revert_for_ref_name": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "ref_name": "query refName",
            },
        },
        "reverts_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
            "body": "application/json",
        },
        "reverts_get_revert": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts/{revertId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "revert_id": "path revertId",
            },
        },
        "stats_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "base_version_descriptor_version": "query baseVersionDescriptor.version",
                "base_version_descriptor_version_options": "query baseVersionDescriptor.versionOptions",
                "base_version_descriptor_version_type": "query baseVersionDescriptor.versionType",
            },
        },
        "suggestions_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/suggestions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
            },
        },
        "trees_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/trees/{sha1}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "sha1": "path sha1",
                "project_id": "query projectId",
                "recursive": "query recursive",
                "file_name": "query fileName",
                "format": "query $format",
            },
        },
        "merge_bases_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/commits/{commitId}/mergebases",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "commit_id": "path commitId",
                "other_commit_id": "query otherCommitId",
                "other_collection_id": "query otherCollectionId",
                "other_repository_id": "query otherRepositoryId",
            },
        },
        "forks_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forks/{collectionId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "collection_id": "path collectionId",
                "include_links": "query includeLinks",
            },
        },
        "forks_get_fork_sync_requests": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "include_abandoned": "query includeAbandoned",
                "include_links": "query includeLinks",
            },
        },
        "forks_create_fork_sync_request": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "include_links": "query includeLinks",
            },
            "body": "application/json",
        },
        "forks_get_fork_sync_request": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests/{forkSyncOperationId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "fork_sync_operation_id": "path forkSyncOperationId",
                "include_links": "query includeLinks",
            },
        },
        "merges_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "include_links": "query includeLinks",
            },
            "body": "application/json",
        },
        "merges_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges/{mergeOperationId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_name_or_id": "path repositoryNameOrId",
                "merge_operation_id": "path mergeOperationId",
                "include_links": "query includeLinks",
            },
        },
        "repositories_get_repository_with_parent": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "include_parent": "query includeParent",
            },
        },
        "commits_get_commits": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/commits",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "search_criteria_skip": "query searchCriteria.$skip",
                "search_criteria_top": "query searchCriteria.$top",
                "search_criteria_author": "query searchCriteria.author",
                "search_criteria_compare_version_version": "query searchCriteria.compareVersion.version",
                "search_criteria_compare_version_version_options": "query searchCriteria.compareVersion.versionOptions",
                "search_criteria_compare_version_version_type": "query searchCriteria.compareVersion.versionType",
                "search_criteria_exclude_deletes": "query searchCriteria.excludeDeletes",
                "search_criteria_from_commit_id": "query searchCriteria.fromCommitId",
                "search_criteria_from_date": "query searchCriteria.fromDate",
                "search_criteria_history_mode": "query searchCriteria.historyMode",
                "search_criteria_ids": "query.csv searchCriteria.ids",
                "search_criteria_include_links": "query searchCriteria.includeLinks",
                "search_criteria_include_push_data": "query searchCriteria.includePushData",
                "search_criteria_include_user_image_url": "query searchCriteria.includeUserImageUrl",
                "search_criteria_include_work_items": "query searchCriteria.includeWorkItems",
                "search_criteria_item_path": "query searchCriteria.itemPath",
                "search_criteria_item_version_version": "query searchCriteria.itemVersion.version",
                "search_criteria_item_version_version_options": "query searchCriteria.itemVersion.versionOptions",
                "search_criteria_item_version_version_type": "query searchCriteria.itemVersion.versionType",
                "search_criteria_show_oldest_commits_first": "query searchCriteria.showOldestCommitsFirst",
                "search_criteria_to_commit_id": "query searchCriteria.toCommitId",
                "search_criteria_to_date": "query searchCriteria.toDate",
                "search_criteria_user": "query searchCriteria.user",
            },
        },
        "items_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/items",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "path": "query path",
                "scope_path": "query scopePath",
                "recursion_level": "query recursionLevel",
                "include_content_metadata": "query includeContentMetadata",
                "latest_processed_change": "query latestProcessedChange",
                "download": "query download",
                "format": "query $format",
                "version_descriptor_version": "query versionDescriptor.version",
                "version_descriptor_version_options": "query versionDescriptor.versionOptions",
                "version_descriptor_version_type": "query versionDescriptor.versionType",
                "include_content": "query includeContent",
                "resolve_lfs": "query resolveLfs",
                "sanitize": "query sanitize",
            },
        },
        "stats_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "repository_id": "path repositoryId",
                "name": "query name",
                "base_version_descriptor_version": "query baseVersionDescriptor.version",
                "base_version_descriptor_version_options": "query baseVersionDescriptor.versionOptions",
                "base_version_descriptor_version_type": "query baseVersionDescriptor.versionType",
            },
        },
        "artifact_link_types_list": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/artifactlinktypes",
            "params": {"organization": "path organization"},
        },
        "work_item_icons_list": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/workitemicons",
            "params": {"organization": "path organization"},
        },
        "work_item_icons_get": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/workitemicons/{icon}",
            "params": {
                "organization": "path organization",
                "icon": "path icon",
                "color": "query color",
                "v": "query v",
            },
        },
        "work_item_relation_types_list": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/workitemrelationtypes",
            "params": {"organization": "path organization"},
        },
        "work_item_relation_types_get": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/workitemrelationtypes/{relation}",
            "params": {"organization": "path organization", "relation": "path relation"},
        },
        "work_item_transitions_list": {
            "method": "GET",
            "path": "/{organization}/_apis/wit/workitemtransitions",
            "params": {
                "organization": "path organization",
                "ids": "query ids",
                "action": "query action",
            },
        },
        "account_my_work_recent_activity_list": {
            "method": "GET",
            "path": "/{organization}/_apis/work/accountmyworkrecentactivity",
            "params": {"organization": "path organization"},
        },
        "artifact_uri_query_query": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/artifacturiquery",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "attachments_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/attachments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "file_name": "query fileName",
                "upload_type": "query uploadType",
                "area_path": "query areaPath",
            },
            "body": "application/octet-stream",
        },
        "attachments_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/attachments/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "file_name": "query fileName",
                "download": "query download",
            },
        },
        "attachments_upload_chunk": {
            "method": "PUT",
            "path": "/{organization}/{project}/_apis/wit/attachments/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "content_range_header": "header contentRangeHeader",
                "file_name": "query fileName",
            },
            "body": "application/octet-stream",
        },
        "classification_nodes_get_root_nodes": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "depth": "query $depth",
            },
        },
        "classification_nodes_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "structure_group": "path structureGroup",
                "path": "path path",
                "depth": "query $depth",
            },
        },
        "classification_nodes_create_or_update": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "structure_group": "path structureGroup",
                "path": "path path",
            },
            "body": "application/json",
        },
        "classification_nodes_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "structure_group": "path structureGroup",
                "path": "path path",
                "reclassify_id": "query $reclassifyId",
            },
        },
        "classification_nodes_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "structure_group": "path structureGroup",
                "path": "path path",
            },
            "body": "application/json",
        },
        "fields_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/fields",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "expand": "query $expand",
            },
        },
        "fields_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/fields",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "fields_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "field_name_or_ref_name": "path fieldNameOrRefName",
            },
        },
        "fields_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "field_name_or_ref_name": "path fieldNameOrRefName",
            },
        },
        "fields_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "field_name_or_ref_name": "path fieldNameOrRefName",
            },
            "body": "application/json",
        },
        "project_process_migration_migrate_projects_process": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/projectprocessmigration",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "queries_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/queries",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "expand": "query $expand",
                "depth": "query $depth",
                "include_deleted": "query $includeDeleted",
            },
        },
        "queries_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/queries/{query}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "query": "path query",
                "expand": "query $expand",
                "depth": "query $depth",
                "include_deleted": "query $includeDeleted",
                "use_iso_date_format": "query $useIsoDateFormat",
            },
        },
        "queries_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/queries/{query}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "query": "path query",
                "validate_wiql_only": "query validateWiqlOnly",
            },
            "body": "application/json",
        },
        "queries_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/queries/{query}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "query": "path query",
            },
        },
        "queries_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/queries/{query}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "query": "path query",
                "undelete_descendants": "query $undeleteDescendants",
            },
            "body": "application/json",
        },
        "queries_get_queries_batch": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/queriesbatch",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "recyclebin_get_deleted_work_item_shallow_references": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/recyclebin",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "recyclebin_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/recyclebin/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
            },
        },
        "recyclebin_destroy_work_item": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/recyclebin/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
            },
        },
        "recyclebin_restore_work_item": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/recyclebin/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
            },
            "body": "application/json",
        },
        "reporting_work_item_links_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/reporting/workitemlinks",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "link_types": "query linkTypes",
                "types": "query types",
                "continuation_token": "query continuationToken",
                "start_date_time": "query startDateTime",
            },
        },
        "reporting_work_item_revisions_read_reporting_revisions_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/reporting/workitemrevisions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "fields": "query fields",
                "types": "query types",
                "continuation_token": "query continuationToken",
                "start_date_time": "query startDateTime",
                "include_identity_ref": "query includeIdentityRef",
                "include_deleted": "query includeDeleted",
                "include_tag_ref": "query includeTagRef",
                "include_latest_only": "query includeLatestOnly",
                "expand": "query $expand",
                "include_discussion_changes_only": "query includeDiscussionChangesOnly",
                "max_page_size": "query $maxPageSize",
            },
        },
        "reporting_work_item_revisions_read_reporting_revisions_post": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/reporting/workitemrevisions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "continuation_token": "query continuationToken",
                "start_date_time": "query startDateTime",
                "expand": "query $expand",
            },
            "body": "application/json",
        },
        "work_item_revisions_discussions_read_reporting_discussions": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/reporting/workItemRevisions/discussions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "continuation_token": "query continuationToken",
                "max_page_size": "query $maxPageSize",
            },
        },
        "send_mail_send_mail": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/sendmail",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "tags_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/tags",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "tags_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/tags/{tagIdOrName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "tag_id_or_name": "path tagIdOrName",
            },
        },
        "tags_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/tags/{tagIdOrName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "tag_id_or_name": "path tagIdOrName",
            },
        },
        "tags_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/tags/{tagIdOrName}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "tag_id_or_name": "path tagIdOrName",
            },
            "body": "application/json",
        },
        "temp_queries_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/tempqueries",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "work_items_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitems",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "ids": "query ids",
                "fields": "query fields",
                "as_of": "query asOf",
                "expand": "query $expand",
                "error_policy": "query errorPolicy",
            },
        },
        "work_items_get_work_item_template": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitems/${type}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
                "fields": "query fields",
                "as_of": "query asOf",
                "expand": "query $expand",
            },
        },
        "work_items_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/workitems/${type}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
                "validate_only": "query validateOnly",
                "bypass_rules": "query bypassRules",
                "suppress_notifications": "query suppressNotifications",
                "expand": "query $expand",
            },
            "body": "application/json-patch+json",
        },
        "work_items_get_work_item": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitems/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "fields": "query fields",
                "as_of": "query asOf",
                "expand": "query $expand",
            },
        },
        "work_items_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/workitems/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "destroy": "query destroy",
            },
        },
        "work_items_update": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/workitems/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "validate_only": "query validateOnly",
                "bypass_rules": "query bypassRules",
                "suppress_notifications": "query suppressNotifications",
                "expand": "query $expand",
            },
            "body": "application/json-patch+json",
        },
        "revisions_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{id}/revisions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "top": "query $top",
                "skip": "query $skip",
                "expand": "query $expand",
            },
        },
        "revisions_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{id}/revisions/{revisionNumber}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "revision_number": "path revisionNumber",
                "expand": "query $expand",
            },
        },
        "updates_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{id}/updates",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "top": "query $top",
                "skip": "query $skip",
            },
        },
        "updates_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{id}/updates/{updateNumber}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "id": "path id",
                "update_number": "path updateNumber",
            },
        },
        "comments_get_comments_batch": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "ids": "query ids",
                "include_deleted": "query includeDeleted",
                "expand": "query $expand",
            },
        },
        "comments_add_comment": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
            },
            "body": "application/json",
        },
        "comments_get_comment": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "include_deleted": "query includeDeleted",
                "expand": "query $expand",
            },
        },
        "comments_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
            },
        },
        "comments_update_comment": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
            },
            "body": "application/json",
        },
        "comments_reactions_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
            },
        },
        "comments_reactions_create": {
            "method": "PUT",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "reaction_type": "path reactionType",
            },
        },
        "comments_reactions_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "reaction_type": "path reactionType",
            },
        },
        "comment_reactions_engaged_users_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}/users",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "reaction_type": "path reactionType",
                "top": "query $top",
                "skip": "query $skip",
            },
        },
        "comments_versions_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
            },
        },
        "comments_versions_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions/{version}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "version": "path version",
            },
        },
        "work_items_get_work_items_batch": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/workitemsbatch",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "work_items_delete_work_items": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/workitemsdelete",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "work_item_type_categories_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypecategories",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "work_item_type_categories_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypecategories/{category}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "category": "path category",
            },
        },
        "work_item_types_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypes",
            "params": {"organization": "path organization", "project": "path project"},
        },
        "work_item_types_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypes/{type}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
            },
        },
        "work_item_types_field_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypes/{type}/fields",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
                "expand": "query $expand",
            },
        },
        "work_item_types_field_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypes/{type}/fields/{field}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
                "field": "path field",
                "expand": "query $expand",
            },
        },
        "work_item_type_states_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workitemtypes/{type}/states",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "type": "path type",
            },
        },
        "templates_list": {
            "method": "GET",
            "path": "/{organization}/{project}/{team}/_apis/wit/templates",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "workitemtypename": "query workitemtypename",
            },
        },
        "templates_create": {
            "method": "POST",
            "path": "/{organization}/{project}/{team}/_apis/wit/templates",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
            },
            "body": "application/json",
        },
        "templates_get": {
            "method": "GET",
            "path": "/{organization}/{project}/{team}/_apis/wit/templates/{templateId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "template_id": "path templateId",
            },
        },
        "templates_replace_template": {
            "method": "PUT",
            "path": "/{organization}/{project}/{team}/_apis/wit/templates/{templateId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "template_id": "path templateId",
            },
            "body": "application/json",
        },
        "templates_delete": {
            "method": "DELETE",
            "path": "/{organization}/{project}/{team}/_apis/wit/templates/{templateId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "template_id": "path templateId",
            },
        },
        "wiql_query_by_wiql": {
            "method": "POST",
            "path": "/{organization}/{project}/{team}/_apis/wit/wiql",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "time_precision": "query timePrecision",
                "top": "query $top",
            },
            "body": "application/json",
        },
        "wiql_query_by_id": {
            "method": "GET",
            "path": "/{organization}/{project}/{team}/_apis/wit/wiql/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "id": "path id",
                "time_precision": "query timePrecision",
                "top": "query $top",
            },
        },
        "wiql_get": {
            "method": "HEAD",
            "path": "/{organization}/{project}/{team}/_apis/wit/wiql/{id}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "team": "path team",
                "id": "path id",
                "time_precision": "query timePrecision",
                "top": "query $top",
            },
        },
        "classification_nodes_get_classification_nodes": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/classificationnodes",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "ids": "query ids",
                "depth": "query $depth",
                "error_policy": "query errorPolicy",
            },
        },
        "queries_search_queries": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/queries",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "filter": "query $filter",
                "top": "query $top",
                "expand": "query $expand",
                "include_deleted": "query $includeDeleted",
            },
        },
        "recyclebin_get_deleted_work_items": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/recyclebin",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "ids": "query ids",
            },
        },
        "comments_add_work_item_comment": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "format": "query format",
            },
            "body": "application/json",
        },
        "comments_get_comments": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "top": "query $top",
                "continuation_token": "query continuationToken",
                "include_deleted": "query includeDeleted",
                "expand": "query $expand",
                "order": "query order",
            },
        },
        "comments_update_work_item_comment": {
            "method": "PATCH",
            "path": "/{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "work_item_id": "path workItemId",
                "comment_id": "path commentId",
                "format": "query format",
            },
            "body": "application/json",
        },
        "pipelines_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "order_by": "query orderBy",
                "top": "query $top",
                "continuation_token": "query continuationToken",
            },
        },
        "pipelines_create": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/pipelines",
            "params": {"organization": "path organization", "project": "path project"},
            "body": "application/json",
        },
        "pipelines_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "pipeline_version": "query pipelineVersion",
            },
        },
        "preview_preview": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/preview",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "pipeline_version": "query pipelineVersion",
            },
            "body": "application/json",
        },
        "runs_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
            },
        },
        "runs_run_pipeline": {
            "method": "POST",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "pipeline_version": "query pipelineVersion",
            },
            "body": "application/json",
        },
        "runs_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "run_id": "path runId",
            },
        },
        "artifacts_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/artifacts",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "run_id": "path runId",
                "artifact_name": "query artifactName",
                "expand": "query $expand",
            },
        },
        "logs_list": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "run_id": "path runId",
                "expand": "query $expand",
            },
        },
        "logs_get": {
            "method": "GET",
            "path": "/{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs/{logId}",
            "params": {
                "organization": "path organization",
                "project": "path project",
                "pipeline_id": "path pipelineId",
                "run_id": "path runId",
                "log_id": "path logId",
                "expand": "query $expand",
            },
        },
    }

    @capability(read_only=True)
    def repositories_get_deleted_repositories(self, organization: str, project: str) -> Any:
        """Retrieve deleted git repositories.

        `GET /{organization}/{project}/_apis/git/deletedrepositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def refs_favorites_list(
        self,
        organization: str,
        project: str,
        repository_id: str | None = None,
        identity_id: str | None = None,
    ) -> Any:
        """Gets the refs favorites for a repo and an identity.

        `GET /{organization}/{project}/_apis/git/favorites/refs`
        """
        raise NotImplementedError

    @capability()
    def refs_favorites_create(self, organization: str, project: str, body: dict[str, Any]) -> Any:
        """Creates a ref favorite.

        `POST /{organization}/{project}/_apis/git/favorites/refs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def refs_favorites_get(self, organization: str, project: str, favorite_id: int) -> Any:
        """Gets the refs favorite for a favorite Id.

        `GET /{organization}/{project}/_apis/git/favorites/refs/{favoriteId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def refs_favorites_delete(self, organization: str, project: str, favorite_id: int) -> Any:
        """Deletes the refs favorite specified.

        `DELETE /{organization}/{project}/_apis/git/favorites/refs/{favoriteId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def policy_configurations_get(
        self,
        organization: str,
        project: str,
        repository_id: str | None = None,
        ref_name: str | None = None,
        policy_type: str | None = None,
        top: int | None = None,
        continuation_token: str | None = None,
    ) -> Any:
        """Retrieve a list of policy configurations by a given set of scope/filtering criteria.

        `GET /{organization}/{project}/_apis/git/policy/configurations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_requests_get_pull_requests_by_project(
        self,
        organization: str,
        project: str,
        search_criteria_creator_id: str | None = None,
        search_criteria_include_links: bool | None = None,
        search_criteria_max_time: str | None = None,
        search_criteria_min_time: str | None = None,
        search_criteria_query_time_range_type: str | None = None,
        search_criteria_repository_id: str | None = None,
        search_criteria_reviewer_id: str | None = None,
        search_criteria_source_ref_name: str | None = None,
        search_criteria_source_repository_id: str | None = None,
        search_criteria_status: str | None = None,
        search_criteria_target_ref_name: str | None = None,
        max_comment_length: int | None = None,
        skip: int | None = None,
        top: int | None = None,
    ) -> Any:
        """Retrieve all pull requests matching a specified criteria.

        `GET /{organization}/{project}/_apis/git/pullrequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_requests_get_pull_request_by_id(
        self, organization: str, project: str, pull_request_id: int
    ) -> Any:
        """Retrieve a pull request.

        `GET /{organization}/{project}/_apis/git/pullrequests/{pullRequestId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repositories_get_recycle_bin_repositories(self, organization: str, project: str) -> Any:
        """Retrieve soft-deleted git repositories from the recycle bin.

        `GET /{organization}/{project}/_apis/git/recycleBin/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repositories_delete_repository_from_recycle_bin(
        self, organization: str, project: str, repository_id: str
    ) -> Any:
        """Destroy (hard delete) a soft-deleted Git repository.

        `DELETE /{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability()
    def repositories_restore_repository_from_recycle_bin(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Recover a soft-deleted Git repository.

        `PATCH /{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repositories_list(
        self,
        organization: str,
        project: str,
        include_links: bool | None = None,
        include_all_urls: bool | None = None,
        include_hidden: bool | None = None,
    ) -> Any:
        """Retrieve git repositories.

        `GET /{organization}/{project}/_apis/git/repositories`
        """
        raise NotImplementedError

    @capability()
    def repositories_create(
        self, organization: str, project: str, body: dict[str, Any], source_ref: str | None = None
    ) -> Any:
        """Create a git repository in a team project.

        `POST /{organization}/{project}/_apis/git/repositories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repositories_get_repository(
        self, organization: str, project: str, repository_id: str
    ) -> Any:
        """Retrieve a git repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repositories_delete(self, organization: str, project: str, repository_id: str) -> Any:
        """Delete a git repository.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability()
    def repositories_update(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Updates the Git repository with either a new repo name or a new default branch.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability()
    def annotated_tags_create(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Create an annotated tag.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def annotated_tags_get(
        self, organization: str, project: str, repository_id: str, object_id: str
    ) -> Any:
        """Get an annotated tag.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags/{objectId}`
        """
        raise NotImplementedError

    @capability()
    def blobs_get_blobs_zip(
        self,
        organization: str,
        project: str,
        repository_id: str,
        body: list[str],
        filename: str | None = None,
    ) -> Any:
        """Gets one or more blobs in a zip file download.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def blobs_get_blob(
        self,
        organization: str,
        project: str,
        repository_id: str,
        sha1: str,
        download: bool | None = None,
        file_name: str | None = None,
        format: str | None = None,
        resolve_lfs: bool | None = None,
    ) -> Any:
        """Get a single blob.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs/{sha1}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cherry_picks_get_cherry_pick_for_ref_name(
        self, organization: str, project: str, repository_id: str, ref_name: str
    ) -> Any:
        """Retrieve information about a cherry pick operation for a specific branch.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks`
        """
        raise NotImplementedError

    @capability()
    def cherry_picks_create(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Cherry pick a specific commit or commits that are associated to a pull request into a new branch.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cherry_picks_get_cherry_pick(
        self, organization: str, project: str, repository_id: str, cherry_pick_id: int
    ) -> Any:
        """Retrieve information about a cherry pick operation by cherry pick Id.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks/{cherryPickId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def commits_get_push_commits(
        self,
        organization: str,
        project: str,
        repository_id: str,
        push_id: int,
        top: int | None = None,
        skip: int | None = None,
        include_links: bool | None = None,
    ) -> Any:
        """Retrieve a list of commits associated with a particular push.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def commits_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        commit_id: str,
        change_count: int | None = None,
    ) -> Any:
        """Retrieve a particular commit.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def commits_get_changes(
        self,
        organization: str,
        project: str,
        repository_id: str,
        commit_id: str,
        top: int | None = None,
        skip: int | None = None,
    ) -> Any:
        """Retrieve changes for a particular commit.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/changes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def statuses_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        commit_id: str,
        top: int | None = None,
        skip: int | None = None,
        latest_only: bool | None = None,
    ) -> Any:
        """Get statuses associated with the Git commit.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def statuses_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        commit_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Create Git commit status.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def commits_get_commits_batch(
        self,
        organization: str,
        project: str,
        repository_id: str,
        body: dict[str, Any],
        skip: int | None = None,
        top: int | None = None,
        include_statuses: bool | None = None,
    ) -> Any:
        """Retrieve git commits for a project matching the search criteria.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/commitsbatch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def diffs_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        diff_common_commit: bool | None = None,
        top: int | None = None,
        skip: int | None = None,
        base_version: str | None = None,
        base_version_options: str | None = None,
        base_version_type: str | None = None,
        target_version: str | None = None,
        target_version_options: str | None = None,
        target_version_type: str | None = None,
    ) -> Any:
        """Find the closest common commit (the merge base) between base and target commits, and get the diff between either the base and target commits or common and target commits.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/diffs/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def import_requests_query(
        self,
        organization: str,
        project: str,
        repository_id: str,
        include_abandoned: bool | None = None,
    ) -> Any:
        """Retrieve import requests for a repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests`
        """
        raise NotImplementedError

    @capability()
    def import_requests_create(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Create an import request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def import_requests_get(
        self, organization: str, project: str, repository_id: str, import_request_id: int
    ) -> Any:
        """Retrieve a particular import request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}`
        """
        raise NotImplementedError

    @capability()
    def import_requests_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        import_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Retry or abandon a failed import request.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def items_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        scope_path: str | None = None,
        recursion_level: str | None = None,
        include_content_metadata: bool | None = None,
        latest_processed_change: bool | None = None,
        download: bool | None = None,
        include_links: bool | None = None,
        format: str | None = None,
        version_descriptor_version: str | None = None,
        version_descriptor_version_options: str | None = None,
        version_descriptor_version_type: str | None = None,
        zip_for_unix: bool | None = None,
    ) -> Any:
        """Get Item Metadata and/or Content for a collection of items.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/items`
        """
        raise NotImplementedError

    @capability()
    def items_get_items_batch(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Retrieves a batch of items in a repo / project for a given list of paths or a long path.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/itemsbatch`
        """
        raise NotImplementedError

    @capability()
    def pull_request_query_get(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """This API is used to find what pull requests are related to a given commit.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequestquery`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_requests_get_pull_requests(
        self,
        organization: str,
        project: str,
        repository_id: str,
        search_criteria_creator_id: str | None = None,
        search_criteria_include_links: bool | None = None,
        search_criteria_max_time: str | None = None,
        search_criteria_min_time: str | None = None,
        search_criteria_query_time_range_type: str | None = None,
        search_criteria_repository_id: str | None = None,
        search_criteria_reviewer_id: str | None = None,
        search_criteria_source_ref_name: str | None = None,
        search_criteria_source_repository_id: str | None = None,
        search_criteria_status: str | None = None,
        search_criteria_target_ref_name: str | None = None,
        max_comment_length: int | None = None,
        skip: int | None = None,
        top: int | None = None,
    ) -> Any:
        """Retrieve all pull requests matching a specified criteria.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests`
        """
        raise NotImplementedError

    @capability()
    def pull_requests_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        body: dict[str, Any],
        supports_iterations: bool | None = None,
    ) -> Any:
        """Create a pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_requests_get_pull_request(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        max_comment_length: int | None = None,
        skip: int | None = None,
        top: int | None = None,
        include_commits: bool | None = None,
        include_work_item_refs: bool | None = None,
    ) -> Any:
        """Retrieve a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}`
        """
        raise NotImplementedError

    @capability()
    def pull_requests_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a pull request These are the properties that can be updated with the API: - Status - Title - Description (up to 4000 characters) - CompletionOptions - MergeOptions - AutoCompleteSetBy.Id - TargetRefName (when the PR retargeting feature is enabled) Attempting to update other properties outside of this list will either cause the server to throw an `InvalidArgumentValueException`, or to silently ignore the update.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_attachments_list(
        self, organization: str, project: str, repository_id: str, pull_request_id: int
    ) -> Any:
        """Get a list of files attached to a given pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_attachments_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        file_name: str,
    ) -> Any:
        """Get the file content of a pull request attachment.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_attachments_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        file_name: str,
        body: bytes | str,
    ) -> Any:
        """Attach a new file to a pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_attachments_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        file_name: str,
    ) -> Any:
        """Delete a pull request attachment.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_commits_get_pull_request_commits(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        top: int | None = None,
        continuation_token: str | None = None,
    ) -> Any:
        """Get the commits for the specified pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_iterations_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        include_commits: bool | None = None,
    ) -> Any:
        """Get the list of iterations for the specified pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_iterations_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
    ) -> Any:
        """Get the specified iteration for a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_iteration_changes_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        top: int | None = None,
        skip: int | None = None,
        compare_to: int | None = None,
    ) -> Any:
        """Retrieve the changes made in a pull request between two iterations.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/changes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_commits_get_pull_request_iteration_commits(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        top: int | None = None,
        skip: int | None = None,
    ) -> Any:
        """Get the commits for the specified iteration of a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_iteration_statuses_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
    ) -> Any:
        """Get all the statuses associated with a pull request iteration.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def pull_request_iteration_statuses_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Create a pull request status on the iteration.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def pull_request_iteration_statuses_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update pull request iteration statuses collection.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_iteration_statuses_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        status_id: int,
    ) -> Any:
        """Get the specific pull request iteration status by ID.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_iteration_statuses_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration_id: int,
        status_id: int,
    ) -> Any:
        """Delete pull request iteration status.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_labels_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        project_id: str | None = None,
    ) -> Any:
        """Get all the labels (tags) assigned to a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels`
        """
        raise NotImplementedError

    @capability()
    def pull_request_labels_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
        project_id: str | None = None,
    ) -> Any:
        """Create a tag (if that does not exists yet) and add that as a label (tag) for a specified pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_labels_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        label_id_or_name: str,
        project_id: str | None = None,
    ) -> Any:
        """Retrieves a single label (tag) that has been assigned to a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_labels_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        label_id_or_name: str,
        project_id: str | None = None,
    ) -> Any:
        """Removes a label (tag) from the set of those assigned to the pull request.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_properties_list(
        self, organization: str, project: str, repository_id: str, pull_request_id: int
    ) -> Any:
        """Get external properties of the pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties`
        """
        raise NotImplementedError

    @capability()
    def pull_request_properties_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Create or update pull request external properties.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_reviewers_list(
        self, organization: str, project: str, repository_id: str, pull_request_id: int
    ) -> Any:
        """Retrieve the reviewers for a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_reviewers_create_unmaterialized_pull_request_reviewer(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Add an unmaterialized identity to the reviewers of a pull request.

        `PUT /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`
        """
        raise NotImplementedError

    @capability()
    def pull_request_reviewers_create_pull_request_reviewers(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: list[dict[str, Any]],
    ) -> Any:
        """Add reviewers to a pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`
        """
        raise NotImplementedError

    @capability()
    def pull_request_reviewers_update_pull_request_reviewers(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: list[dict[str, Any]],
    ) -> Any:
        """Reset the votes of multiple reviewers on a pull request.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_reviewers_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        reviewer_id: str,
    ) -> Any:
        """Retrieve information about a particular reviewer on a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_reviewers_create_pull_request_reviewer(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        reviewer_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Add a reviewer to a pull request or cast a vote.

        `PUT /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_reviewers_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        reviewer_id: str,
    ) -> Any:
        """Remove a reviewer from a pull request.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_reviewers_update_pull_request_reviewer(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        reviewer_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Edit a reviewer entry.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_share_share_pull_request(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Sends an e-mail notification about a specific pull request to a set of recipients.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/share`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_statuses_list(
        self, organization: str, project: str, repository_id: str, pull_request_id: int
    ) -> Any:
        """Get all the statuses associated with a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def pull_request_statuses_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Create a pull request status.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`
        """
        raise NotImplementedError

    @capability()
    def pull_request_statuses_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update pull request statuses collection.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_statuses_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        status_id: int,
    ) -> Any:
        """Get the specific pull request status by ID.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_statuses_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        status_id: int,
    ) -> Any:
        """Delete pull request status.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_threads_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        iteration: int | None = None,
        base_iteration: int | None = None,
    ) -> Any:
        """Retrieve all threads in a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads`
        """
        raise NotImplementedError

    @capability()
    def pull_request_threads_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Create a thread in a pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_threads_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        iteration: int | None = None,
        base_iteration: int | None = None,
    ) -> Any:
        """Retrieve a thread in a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_threads_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a thread in a pull request.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_thread_comments_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
    ) -> Any:
        """Retrieve all comments associated with a specific thread in a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments`
        """
        raise NotImplementedError

    @capability()
    def pull_request_thread_comments_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Create a comment on a specific thread in a pull request (up to 500 comments can be created per thread).

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_thread_comments_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
    ) -> Any:
        """Retrieve a comment associated with a specific thread in a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_thread_comments_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
    ) -> Any:
        """Delete a comment associated with a specific thread in a pull request.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability()
    def pull_request_thread_comments_update(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a comment associated with a specific thread in a pull request.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_comment_likes_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
    ) -> Any:
        """Get likes for a comment.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`
        """
        raise NotImplementedError

    @capability()
    def pull_request_comment_likes_create(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
    ) -> Any:
        """Add a like on a comment.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def pull_request_comment_likes_delete(
        self,
        organization: str,
        project: str,
        repository_id: str,
        pull_request_id: int,
        thread_id: int,
        comment_id: int,
    ) -> Any:
        """Delete a like on a comment.

        `DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pull_request_work_items_list(
        self, organization: str, project: str, repository_id: str, pull_request_id: int
    ) -> Any:
        """Retrieve a list of work items associated with a pull request.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/workitems`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pushes_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        skip: int | None = None,
        top: int | None = None,
        search_criteria_from_date: str | None = None,
        search_criteria_include_links: bool | None = None,
        search_criteria_include_ref_updates: bool | None = None,
        search_criteria_pusher_id: str | None = None,
        search_criteria_ref_name: str | None = None,
        search_criteria_to_date: str | None = None,
    ) -> Any:
        """Retrieves pushes associated with the specified repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes`
        """
        raise NotImplementedError

    @capability()
    def pushes_create(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Push changes to the repository.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pushes_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        push_id: int,
        include_commits: int | None = None,
        include_ref_updates: bool | None = None,
    ) -> Any:
        """Retrieves a particular push.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes/{pushId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def refs_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        filter: str | None = None,
        include_links: bool | None = None,
        include_statuses: bool | None = None,
        include_my_branches: bool | None = None,
        latest_statuses_only: bool | None = None,
        peel_tags: bool | None = None,
        filter_contains: str | None = None,
        top: int | None = None,
        continuation_token: str | None = None,
    ) -> Any:
        """Queries the provided repository for its refs and returns them.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`
        """
        raise NotImplementedError

    @capability()
    def refs_update_refs(
        self,
        organization: str,
        project: str,
        repository_id: str,
        body: list[dict[str, Any]],
        project_id: str | None = None,
    ) -> Any:
        """Creating, updating, or deleting refs(branches).

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`
        """
        raise NotImplementedError

    @capability()
    def refs_update_ref(
        self,
        organization: str,
        project: str,
        repository_id: str,
        filter: str,
        body: dict[str, Any],
        project_id: str | None = None,
    ) -> Any:
        """Lock or Unlock a branch.

        `PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reverts_get_revert_for_ref_name(
        self, organization: str, project: str, repository_id: str, ref_name: str
    ) -> Any:
        """Retrieve information about a revert operation for a specific branch.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts`
        """
        raise NotImplementedError

    @capability()
    def reverts_create(
        self, organization: str, project: str, repository_id: str, body: dict[str, Any]
    ) -> Any:
        """Starts the operation to create a new branch which reverts changes introduced by either a specific commit or commits that are associated to a pull request.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reverts_get_revert(
        self, organization: str, project: str, repository_id: str, revert_id: int
    ) -> Any:
        """Retrieve information about a revert operation by revert Id.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts/{revertId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def stats_list(
        self,
        organization: str,
        project: str,
        repository_id: str,
        base_version_descriptor_version: str | None = None,
        base_version_descriptor_version_options: str | None = None,
        base_version_descriptor_version_type: str | None = None,
    ) -> Any:
        """Retrieve statistics about all branches within a repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def suggestions_list(self, organization: str, project: str, repository_id: str) -> Any:
        """Retrieve a pull request suggestion for a particular repository or team project.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/suggestions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def trees_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        sha1: str,
        project_id: str | None = None,
        recursive: bool | None = None,
        file_name: str | None = None,
        format: str | None = None,
    ) -> Any:
        """The Tree endpoint returns the collection of objects underneath the specified tree.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/trees/{sha1}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def merge_bases_list(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        commit_id: str,
        other_commit_id: str,
        other_collection_id: str | None = None,
        other_repository_id: str | None = None,
    ) -> Any:
        """Find the merge bases of two commits, optionally across forks.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/commits/{commitId}/mergebases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def forks_list(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        collection_id: str,
        include_links: bool | None = None,
    ) -> Any:
        """Retrieve all forks of a repository in the collection.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forks/{collectionId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def forks_get_fork_sync_requests(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        include_abandoned: bool | None = None,
        include_links: bool | None = None,
    ) -> Any:
        """Retrieve all requested fork sync operations on this repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests`
        """
        raise NotImplementedError

    @capability()
    def forks_create_fork_sync_request(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        body: dict[str, Any],
        include_links: bool | None = None,
    ) -> Any:
        """Request that another repository's refs be fetched into this one.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def forks_get_fork_sync_request(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        fork_sync_operation_id: int,
        include_links: bool | None = None,
    ) -> Any:
        """Get a specific fork sync operation's details.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests/{forkSyncOperationId}`
        """
        raise NotImplementedError

    @capability()
    def merges_create(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        body: dict[str, Any],
        include_links: bool | None = None,
    ) -> Any:
        """Request a git merge operation.

        `POST /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def merges_get(
        self,
        organization: str,
        project: str,
        repository_name_or_id: str,
        merge_operation_id: int,
        include_links: bool | None = None,
    ) -> Any:
        """Get a specific merge operation's details.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges/{mergeOperationId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repositories_get_repository_with_parent(
        self, organization: str, project: str, repository_id: str, include_parent: bool
    ) -> Any:
        """Retrieve a git repository.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def commits_get_commits(
        self,
        organization: str,
        project: str,
        repository_id: str,
        search_criteria_skip: int | None = None,
        search_criteria_top: int | None = None,
        search_criteria_author: str | None = None,
        search_criteria_compare_version_version: str | None = None,
        search_criteria_compare_version_version_options: str | None = None,
        search_criteria_compare_version_version_type: str | None = None,
        search_criteria_exclude_deletes: bool | None = None,
        search_criteria_from_commit_id: str | None = None,
        search_criteria_from_date: str | None = None,
        search_criteria_history_mode: str | None = None,
        search_criteria_ids: list[str] | None = None,
        search_criteria_include_links: bool | None = None,
        search_criteria_include_push_data: bool | None = None,
        search_criteria_include_user_image_url: bool | None = None,
        search_criteria_include_work_items: bool | None = None,
        search_criteria_item_path: str | None = None,
        search_criteria_item_version_version: str | None = None,
        search_criteria_item_version_version_options: str | None = None,
        search_criteria_item_version_version_type: str | None = None,
        search_criteria_show_oldest_commits_first: bool | None = None,
        search_criteria_to_commit_id: str | None = None,
        search_criteria_to_date: str | None = None,
        search_criteria_user: str | None = None,
    ) -> Any:
        """Retrieve git commits for a project Parameters that use the searchCriteria prefix in their name can be specified without it as query parameters, e.g.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def items_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        path: str,
        scope_path: str | None = None,
        recursion_level: str | None = None,
        include_content_metadata: bool | None = None,
        latest_processed_change: bool | None = None,
        download: bool | None = None,
        format: str | None = None,
        version_descriptor_version: str | None = None,
        version_descriptor_version_options: str | None = None,
        version_descriptor_version_type: str | None = None,
        include_content: bool | None = None,
        resolve_lfs: bool | None = None,
        sanitize: bool | None = None,
    ) -> Any:
        """Get Item Metadata and/or Content for a single item.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/items`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def stats_get(
        self,
        organization: str,
        project: str,
        repository_id: str,
        name: str,
        base_version_descriptor_version: str | None = None,
        base_version_descriptor_version_options: str | None = None,
        base_version_descriptor_version_type: str | None = None,
    ) -> Any:
        """Retrieve statistics about a single branch.

        `GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_link_types_list(self, organization: str) -> Any:
        """Get the list of work item tracking outbound artifact link types.

        `GET /{organization}/_apis/wit/artifactlinktypes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_icons_list(self, organization: str) -> Any:
        """Get a list of all work item icons.

        `GET /{organization}/_apis/wit/workitemicons`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_icons_get(
        self, organization: str, icon: str, color: str | None = None, v: int | None = None
    ) -> Any:
        """Get a work item icon given the friendly name and icon color.

        `GET /{organization}/_apis/wit/workitemicons/{icon}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_relation_types_list(self, organization: str) -> Any:
        """Gets the work item relation types.

        `GET /{organization}/_apis/wit/workitemrelationtypes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_relation_types_get(self, organization: str, relation: str) -> Any:
        """Gets the work item relation type definition.

        `GET /{organization}/_apis/wit/workitemrelationtypes/{relation}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_transitions_list(
        self, organization: str, ids: str, action: str | None = None
    ) -> Any:
        """Returns the next state on the given work item IDs.

        `GET /{organization}/_apis/wit/workitemtransitions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def account_my_work_recent_activity_list(self, organization: str) -> Any:
        """Gets recent work item activities.

        `GET /{organization}/_apis/work/accountmyworkrecentactivity`
        """
        raise NotImplementedError

    @capability()
    def artifact_uri_query_query(
        self, organization: str, project: str, body: dict[str, Any]
    ) -> Any:
        """Queries work items linked to a given list of artifact URI.

        `POST /{organization}/{project}/_apis/wit/artifacturiquery`
        """
        raise NotImplementedError

    @capability()
    def attachments_create(
        self,
        organization: str,
        project: str,
        body: bytes | str,
        file_name: str | None = None,
        upload_type: str | None = None,
        area_path: str | None = None,
    ) -> Any:
        """Uploads an attachment.

        `POST /{organization}/{project}/_apis/wit/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def attachments_get(
        self,
        organization: str,
        project: str,
        id: str,
        file_name: str | None = None,
        download: bool | None = None,
    ) -> Any:
        """Downloads an attachment.

        `GET /{organization}/{project}/_apis/wit/attachments/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def attachments_upload_chunk(
        self,
        organization: str,
        project: str,
        id: str,
        content_range_header: str,
        body: bytes | str,
        file_name: str | None = None,
    ) -> Any:
        """Uploads an attachment chunk.

        `PUT /{organization}/{project}/_apis/wit/attachments/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classification_nodes_get_root_nodes(
        self, organization: str, project: str, depth: int | None = None
    ) -> Any:
        """Gets root classification nodes under the project.

        `GET /{organization}/{project}/_apis/wit/classificationnodes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classification_nodes_get(
        self,
        organization: str,
        project: str,
        structure_group: str,
        path: str,
        depth: int | None = None,
    ) -> Any:
        """Gets the classification node for a given node path.

        `GET /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`
        """
        raise NotImplementedError

    @capability()
    def classification_nodes_create_or_update(
        self, organization: str, project: str, structure_group: str, path: str, body: dict[str, Any]
    ) -> Any:
        """Create new or update an existing classification node.

        `POST /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def classification_nodes_delete(
        self,
        organization: str,
        project: str,
        structure_group: str,
        path: str,
        reclassify_id: int | None = None,
    ) -> Any:
        """Delete an existing classification node.

        `DELETE /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`
        """
        raise NotImplementedError

    @capability()
    def classification_nodes_update(
        self, organization: str, project: str, structure_group: str, path: str, body: dict[str, Any]
    ) -> Any:
        """Update an existing classification node.

        `PATCH /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def fields_list(self, organization: str, project: str, expand: str | None = None) -> Any:
        """Returns information for all fields.

        `GET /{organization}/{project}/_apis/wit/fields`
        """
        raise NotImplementedError

    @capability()
    def fields_create(self, organization: str, project: str, body: dict[str, Any]) -> Any:
        """Create a new field.

        `POST /{organization}/{project}/_apis/wit/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def fields_get(self, organization: str, project: str, field_name_or_ref_name: str) -> Any:
        """Gets information on a specific field.

        `GET /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def fields_delete(self, organization: str, project: str, field_name_or_ref_name: str) -> Any:
        """Deletes the field.

        `DELETE /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`
        """
        raise NotImplementedError

    @capability()
    def fields_update(
        self, organization: str, project: str, field_name_or_ref_name: str, body: dict[str, Any]
    ) -> Any:
        """Update a field.

        `PATCH /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`
        """
        raise NotImplementedError

    @capability()
    def project_process_migration_migrate_projects_process(
        self, organization: str, project: str, body: dict[str, Any]
    ) -> Any:
        """Migrates a project to a different process within the same OOB type.

        `POST /{organization}/{project}/_apis/wit/projectprocessmigration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def queries_list(
        self,
        organization: str,
        project: str,
        expand: str | None = None,
        depth: int | None = None,
        include_deleted: bool | None = None,
    ) -> Any:
        """Gets the root queries and their children.

        `GET /{organization}/{project}/_apis/wit/queries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def queries_get(
        self,
        organization: str,
        project: str,
        query: str,
        expand: str | None = None,
        depth: int | None = None,
        include_deleted: bool | None = None,
        use_iso_date_format: bool | None = None,
    ) -> Any:
        """Retrieves an individual query and its children.

        `GET /{organization}/{project}/_apis/wit/queries/{query}`
        """
        raise NotImplementedError

    @capability()
    def queries_create(
        self,
        organization: str,
        project: str,
        query: str,
        body: dict[str, Any],
        validate_wiql_only: bool | None = None,
    ) -> Any:
        """Creates a query, or moves a query.

        `POST /{organization}/{project}/_apis/wit/queries/{query}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def queries_delete(self, organization: str, project: str, query: str) -> Any:
        """Delete a query or a folder.

        `DELETE /{organization}/{project}/_apis/wit/queries/{query}`
        """
        raise NotImplementedError

    @capability()
    def queries_update(
        self,
        organization: str,
        project: str,
        query: str,
        body: dict[str, Any],
        undelete_descendants: bool | None = None,
    ) -> Any:
        """Update a query or a folder.

        `PATCH /{organization}/{project}/_apis/wit/queries/{query}`
        """
        raise NotImplementedError

    @capability()
    def queries_get_queries_batch(
        self, organization: str, project: str, body: dict[str, Any]
    ) -> Any:
        """Gets a list of queries by ids (Maximum 1000).

        `POST /{organization}/{project}/_apis/wit/queriesbatch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def recyclebin_get_deleted_work_item_shallow_references(
        self, organization: str, project: str
    ) -> Any:
        """Gets a list of the IDs and the URLs of the deleted the work items in the Recycle Bin.

        `GET /{organization}/{project}/_apis/wit/recyclebin`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def recyclebin_get(self, organization: str, project: str, id: int) -> Any:
        """Gets a deleted work item from Recycle Bin.

        `GET /{organization}/{project}/_apis/wit/recyclebin/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def recyclebin_destroy_work_item(self, organization: str, project: str, id: int) -> Any:
        """Destroys the specified work item permanently from the Recycle Bin.

        `DELETE /{organization}/{project}/_apis/wit/recyclebin/{id}`
        """
        raise NotImplementedError

    @capability()
    def recyclebin_restore_work_item(
        self, organization: str, project: str, id: int, body: dict[str, Any]
    ) -> Any:
        """Restores the deleted work item from Recycle Bin.

        `PATCH /{organization}/{project}/_apis/wit/recyclebin/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reporting_work_item_links_get(
        self,
        organization: str,
        project: str,
        link_types: str | None = None,
        types: str | None = None,
        continuation_token: str | None = None,
        start_date_time: str | None = None,
    ) -> Any:
        """Get a batch of work item links.

        `GET /{organization}/{project}/_apis/wit/reporting/workitemlinks`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def reporting_work_item_revisions_read_reporting_revisions_get(
        self,
        organization: str,
        project: str,
        fields: str | None = None,
        types: str | None = None,
        continuation_token: str | None = None,
        start_date_time: str | None = None,
        include_identity_ref: bool | None = None,
        include_deleted: bool | None = None,
        include_tag_ref: bool | None = None,
        include_latest_only: bool | None = None,
        expand: str | None = None,
        include_discussion_changes_only: bool | None = None,
        max_page_size: int | None = None,
    ) -> Any:
        """Get a batch of work item revisions with the option of including deleted items.

        `GET /{organization}/{project}/_apis/wit/reporting/workitemrevisions`
        """
        raise NotImplementedError

    @capability()
    def reporting_work_item_revisions_read_reporting_revisions_post(
        self,
        organization: str,
        project: str,
        body: dict[str, Any],
        continuation_token: str | None = None,
        start_date_time: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get a batch of work item revisions.

        `POST /{organization}/{project}/_apis/wit/reporting/workitemrevisions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_revisions_discussions_read_reporting_discussions(
        self,
        organization: str,
        project: str,
        continuation_token: str | None = None,
        max_page_size: int | None = None,
    ) -> Any:
        """Work item revisions discussions read reporting discussions.

        `GET /{organization}/{project}/_apis/wit/reporting/workItemRevisions/discussions`
        """
        raise NotImplementedError

    @capability()
    def send_mail_send_mail(self, organization: str, project: str, body: dict[str, Any]) -> Any:
        """RESTful method to send mail for selected/queried work items.

        `POST /{organization}/{project}/_apis/wit/sendmail`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def tags_list(self, organization: str, project: str) -> Any:
        """Get all the tags for the project.

        `GET /{organization}/{project}/_apis/wit/tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def tags_get(self, organization: str, project: str, tag_id_or_name: str) -> Any:
        """Get the tag for the project.

        `GET /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def tags_delete(self, organization: str, project: str, tag_id_or_name: str) -> Any:
        """Delete the tag for the project.

        `DELETE /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`
        """
        raise NotImplementedError

    @capability()
    def tags_update(
        self, organization: str, project: str, tag_id_or_name: str, body: dict[str, Any]
    ) -> Any:
        """Update the tag for the project.

        `PATCH /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`
        """
        raise NotImplementedError

    @capability()
    def temp_queries_create(self, organization: str, project: str, body: dict[str, Any]) -> Any:
        """Creates a temporary query Learn more about Work Item Query Language (WIQL) syntax [here](https://docs.microsoft.com/en-us/vsts/collaborate/wiql-syntax?toc=/vsts/work/track/toc.json&bc=/vsts/work/track/breadcrumb/toc.json&view=vsts).

        `POST /{organization}/{project}/_apis/wit/tempqueries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_items_list(
        self,
        organization: str,
        project: str,
        ids: str,
        fields: str | None = None,
        as_of: str | None = None,
        expand: str | None = None,
        error_policy: str | None = None,
    ) -> Any:
        """Returns a list of work items (Maximum 200).

        `GET /{organization}/{project}/_apis/wit/workitems`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_items_get_work_item_template(
        self,
        organization: str,
        project: str,
        type: str,
        fields: str | None = None,
        as_of: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Returns a single work item from a template.

        `GET /{organization}/{project}/_apis/wit/workitems/${type}`
        """
        raise NotImplementedError

    @capability()
    def work_items_create(
        self,
        organization: str,
        project: str,
        type: str,
        body: dict[str, Any],
        validate_only: bool | None = None,
        bypass_rules: bool | None = None,
        suppress_notifications: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Creates a single work item.

        `POST /{organization}/{project}/_apis/wit/workitems/${type}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_items_get_work_item(
        self,
        organization: str,
        project: str,
        id: int,
        fields: str | None = None,
        as_of: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Returns a single work item.

        `GET /{organization}/{project}/_apis/wit/workitems/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def work_items_delete(
        self, organization: str, project: str, id: int, destroy: bool | None = None
    ) -> Any:
        """Deletes the specified work item and sends it to the Recycle Bin, so that it can be restored back, if required.

        `DELETE /{organization}/{project}/_apis/wit/workitems/{id}`
        """
        raise NotImplementedError

    @capability()
    def work_items_update(
        self,
        organization: str,
        project: str,
        id: int,
        body: dict[str, Any],
        validate_only: bool | None = None,
        bypass_rules: bool | None = None,
        suppress_notifications: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Updates a single work item.

        `PATCH /{organization}/{project}/_apis/wit/workitems/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def revisions_list(
        self,
        organization: str,
        project: str,
        id: int,
        top: int | None = None,
        skip: int | None = None,
        expand: str | None = None,
    ) -> Any:
        """Returns the list of fully hydrated work item revisions, paged.

        `GET /{organization}/{project}/_apis/wit/workItems/{id}/revisions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def revisions_get(
        self,
        organization: str,
        project: str,
        id: int,
        revision_number: int,
        expand: str | None = None,
    ) -> Any:
        """Returns a fully hydrated work item for the requested revision.

        `GET /{organization}/{project}/_apis/wit/workItems/{id}/revisions/{revisionNumber}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def updates_list(
        self,
        organization: str,
        project: str,
        id: int,
        top: int | None = None,
        skip: int | None = None,
    ) -> Any:
        """Returns a the deltas between work item revisions.

        `GET /{organization}/{project}/_apis/wit/workItems/{id}/updates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def updates_get(self, organization: str, project: str, id: int, update_number: int) -> Any:
        """Returns a single update for a work item.

        `GET /{organization}/{project}/_apis/wit/workItems/{id}/updates/{updateNumber}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_get_comments_batch(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        ids: str,
        include_deleted: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Returns a list of work item comments by ids.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`
        """
        raise NotImplementedError

    @capability()
    def comments_add_comment(
        self, organization: str, project: str, work_item_id: int, body: dict[str, Any]
    ) -> Any:
        """Add a comment on a work item.

        `POST /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_get_comment(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        include_deleted: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Returns a work item comment.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def comments_delete(
        self, organization: str, project: str, work_item_id: int, comment_id: int
    ) -> Any:
        """Delete a comment on a work item.

        `DELETE /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability()
    def comments_update_comment(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update a comment on a work item.

        `PATCH /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_reactions_list(
        self, organization: str, project: str, work_item_id: int, comment_id: int
    ) -> Any:
        """Gets reactions of a comment.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def comments_reactions_create(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        reaction_type: str,
    ) -> Any:
        """Adds a new reaction to a comment.

        `PUT /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def comments_reactions_delete(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        reaction_type: str,
    ) -> Any:
        """Deletes an existing reaction on a comment.

        `DELETE /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comment_reactions_engaged_users_list(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        reaction_type: str,
        top: int | None = None,
        skip: int | None = None,
    ) -> Any:
        """Get users who reacted on the comment.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_versions_list(
        self, organization: str, project: str, work_item_id: int, comment_id: int
    ) -> Any:
        """Comments versions list.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_versions_get(
        self, organization: str, project: str, work_item_id: int, comment_id: int, version: int
    ) -> Any:
        """Comments versions get.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions/{version}`
        """
        raise NotImplementedError

    @capability()
    def work_items_get_work_items_batch(
        self, organization: str, project: str, body: dict[str, Any]
    ) -> Any:
        """Gets work items for a list of work item ids (Maximum 200).

        `POST /{organization}/{project}/_apis/wit/workitemsbatch`
        """
        raise NotImplementedError

    @capability()
    def work_items_delete_work_items(
        self, organization: str, project: str, body: dict[str, Any]
    ) -> Any:
        """Deletes specified work items and sends them to the Recycle Bin, so that it can be restored back, if required.

        `POST /{organization}/{project}/_apis/wit/workitemsdelete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_type_categories_list(self, organization: str, project: str) -> Any:
        """Get all work item type categories.

        `GET /{organization}/{project}/_apis/wit/workitemtypecategories`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_type_categories_get(self, organization: str, project: str, category: str) -> Any:
        """Get specific work item type category by name.

        `GET /{organization}/{project}/_apis/wit/workitemtypecategories/{category}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_types_list(self, organization: str, project: str) -> Any:
        """Returns the list of work item types.

        `GET /{organization}/{project}/_apis/wit/workitemtypes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_types_get(self, organization: str, project: str, type: str) -> Any:
        """Returns a work item type definition.

        `GET /{organization}/{project}/_apis/wit/workitemtypes/{type}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_types_field_list(
        self, organization: str, project: str, type: str, expand: str | None = None
    ) -> Any:
        """Get a list of fields for a work item type with detailed references.

        `GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_types_field_get(
        self, organization: str, project: str, type: str, field: str, expand: str | None = None
    ) -> Any:
        """Get a field for a work item type with detailed references.

        `GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/fields/{field}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def work_item_type_states_list(self, organization: str, project: str, type: str) -> Any:
        """Returns the state names and colors for a work item type.

        `GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/states`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def templates_list(
        self, organization: str, project: str, team: str, workitemtypename: str | None = None
    ) -> Any:
        """Gets template.

        `GET /{organization}/{project}/{team}/_apis/wit/templates`
        """
        raise NotImplementedError

    @capability()
    def templates_create(
        self, organization: str, project: str, team: str, body: dict[str, Any]
    ) -> Any:
        """Creates a template.

        `POST /{organization}/{project}/{team}/_apis/wit/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def templates_get(self, organization: str, project: str, team: str, template_id: str) -> Any:
        """Gets the template with specified id.

        `GET /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def templates_replace_template(
        self, organization: str, project: str, team: str, template_id: str, body: dict[str, Any]
    ) -> Any:
        """Replace template contents.

        `PUT /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def templates_delete(self, organization: str, project: str, team: str, template_id: str) -> Any:
        """Deletes the template with given id.

        `DELETE /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`
        """
        raise NotImplementedError

    @capability()
    def wiql_query_by_wiql(
        self,
        organization: str,
        project: str,
        team: str,
        body: dict[str, Any],
        time_precision: bool | None = None,
        top: int | None = None,
    ) -> Any:
        """Gets the results of the query given its WIQL.

        `POST /{organization}/{project}/{team}/_apis/wit/wiql`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def wiql_query_by_id(
        self,
        organization: str,
        project: str,
        team: str,
        id: str,
        time_precision: bool | None = None,
        top: int | None = None,
    ) -> Any:
        """Gets the results of the query given the query ID.

        `GET /{organization}/{project}/{team}/_apis/wit/wiql/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def wiql_get(
        self,
        organization: str,
        project: str,
        team: str,
        id: str,
        time_precision: bool | None = None,
        top: int | None = None,
    ) -> Any:
        """Gets the results of the query given the query ID.

        `HEAD /{organization}/{project}/{team}/_apis/wit/wiql/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def classification_nodes_get_classification_nodes(
        self,
        organization: str,
        project: str,
        ids: str,
        depth: int | None = None,
        error_policy: str | None = None,
    ) -> Any:
        """Gets root classification nodes or list of classification nodes for a given list of nodes ids, for a given project.

        `GET /{organization}/{project}/_apis/wit/classificationnodes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def queries_search_queries(
        self,
        organization: str,
        project: str,
        filter: str,
        top: int | None = None,
        expand: str | None = None,
        include_deleted: bool | None = None,
    ) -> Any:
        """Searches all queries the user has access to in the current project.

        `GET /{organization}/{project}/_apis/wit/queries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def recyclebin_get_deleted_work_items(self, organization: str, project: str, ids: str) -> Any:
        """Gets the work items from the recycle bin, whose IDs have been specified in the parameters.

        `GET /{organization}/{project}/_apis/wit/recyclebin`
        """
        raise NotImplementedError

    @capability()
    def comments_add_work_item_comment(
        self, organization: str, project: str, work_item_id: int, format: str, body: dict[str, Any]
    ) -> Any:
        """Add a comment on a work item.

        `POST /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def comments_get_comments(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        top: int | None = None,
        continuation_token: str | None = None,
        include_deleted: bool | None = None,
        expand: str | None = None,
        order: str | None = None,
    ) -> Any:
        """Returns a list of work item comments, pageable.

        `GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`
        """
        raise NotImplementedError

    @capability()
    def comments_update_work_item_comment(
        self,
        organization: str,
        project: str,
        work_item_id: int,
        comment_id: int,
        format: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a comment on a work item.

        `PATCH /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pipelines_list(
        self,
        organization: str,
        project: str,
        order_by: str | None = None,
        top: int | None = None,
        continuation_token: str | None = None,
    ) -> Any:
        """Get a list of pipelines.

        `GET /{organization}/{project}/_apis/pipelines`
        """
        raise NotImplementedError

    @capability()
    def pipelines_create(self, organization: str, project: str, body: dict[str, Any]) -> Any:
        """Create a pipeline.

        `POST /{organization}/{project}/_apis/pipelines`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def pipelines_get(
        self, organization: str, project: str, pipeline_id: int, pipeline_version: int | None = None
    ) -> Any:
        """Gets a pipeline, optionally at the specified version.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}`
        """
        raise NotImplementedError

    @capability()
    def preview_preview(
        self,
        organization: str,
        project: str,
        pipeline_id: int,
        body: dict[str, Any],
        pipeline_version: int | None = None,
    ) -> Any:
        """Queues a dry run of the pipeline and returns an object containing the final yaml.

        `POST /{organization}/{project}/_apis/pipelines/{pipelineId}/preview`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def runs_list(self, organization: str, project: str, pipeline_id: int) -> Any:
        """Gets top 10000 runs for a particular pipeline.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs`
        """
        raise NotImplementedError

    @capability()
    def runs_run_pipeline(
        self,
        organization: str,
        project: str,
        pipeline_id: int,
        body: dict[str, Any],
        pipeline_version: int | None = None,
    ) -> Any:
        """Runs a pipeline.

        `POST /{organization}/{project}/_apis/pipelines/{pipelineId}/runs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def runs_get(self, organization: str, project: str, pipeline_id: int, run_id: int) -> Any:
        """Gets a run for a particular pipeline.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifacts_get(
        self,
        organization: str,
        project: str,
        pipeline_id: int,
        run_id: int,
        artifact_name: str,
        expand: str | None = None,
    ) -> Any:
        """Get a specific artifact from a pipeline run.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/artifacts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def logs_list(
        self,
        organization: str,
        project: str,
        pipeline_id: int,
        run_id: int,
        expand: str | None = None,
    ) -> Any:
        """Get a list of logs from a pipeline run.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def logs_get(
        self,
        organization: str,
        project: str,
        pipeline_id: int,
        run_id: int,
        log_id: int,
        expand: str | None = None,
    ) -> Any:
        """Get a specific log from a pipeline run.

        `GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs/{logId}`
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
