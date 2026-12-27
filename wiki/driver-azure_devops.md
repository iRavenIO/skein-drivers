# Driver `azure_devops`

Git, WorkItemTracking, Pipelines, version 7.1.

Package `skein-drivers-azure-devops` · interface 1

## About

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

## Capabilities

### `repositories_get_deleted_repositories(organization: str, project: str) -> Any`

Retrieve deleted git repositories.

`GET /{organization}/{project}/_apis/git/deletedrepositories`

- Flags: read-only
- A step that uses it is safe: yes

### `refs_favorites_list(organization: str, project: str, repository_id: str | None = None, identity_id: str | None = None) -> Any`

Gets the refs favorites for a repo and an identity.

`GET /{organization}/{project}/_apis/git/favorites/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `refs_favorites_create(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Creates a ref favorite.

`POST /{organization}/{project}/_apis/git/favorites/refs`

- Flags: neither
- A step that uses it is safe: no

### `refs_favorites_get(organization: str, project: str, favorite_id: int) -> Any`

Gets the refs favorite for a favorite Id.

`GET /{organization}/{project}/_apis/git/favorites/refs/{favoriteId}`

- Flags: read-only
- A step that uses it is safe: yes

### `refs_favorites_delete(organization: str, project: str, favorite_id: int) -> Any`

Deletes the refs favorite specified.

`DELETE /{organization}/{project}/_apis/git/favorites/refs/{favoriteId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `policy_configurations_get(organization: str, project: str, repository_id: str | None = None, ref_name: str | None = None, policy_type: str | None = None, top: int | None = None, continuation_token: str | None = None) -> Any`

Retrieve a list of policy configurations by a given set of scope/filtering criteria.

`GET /{organization}/{project}/_apis/git/policy/configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_requests_get_pull_requests_by_project(organization: str, project: str, search_criteria_creator_id: str | None = None, search_criteria_include_links: bool | None = None, search_criteria_max_time: str | None = None, search_criteria_min_time: str | None = None, search_criteria_query_time_range_type: str | None = None, search_criteria_repository_id: str | None = None, search_criteria_reviewer_id: str | None = None, search_criteria_source_ref_name: str | None = None, search_criteria_source_repository_id: str | None = None, search_criteria_status: str | None = None, search_criteria_target_ref_name: str | None = None, max_comment_length: int | None = None, skip: int | None = None, top: int | None = None) -> Any`

Retrieve all pull requests matching a specified criteria.

`GET /{organization}/{project}/_apis/git/pullrequests`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_requests_get_pull_request_by_id(organization: str, project: str, pull_request_id: int) -> Any`

Retrieve a pull request.

`GET /{organization}/{project}/_apis/git/pullrequests/{pullRequestId}`

- Flags: read-only
- A step that uses it is safe: yes

### `repositories_get_recycle_bin_repositories(organization: str, project: str) -> Any`

Retrieve soft-deleted git repositories from the recycle bin.

`GET /{organization}/{project}/_apis/git/recycleBin/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `repositories_delete_repository_from_recycle_bin(organization: str, project: str, repository_id: str) -> Any`

Destroy (hard delete) a soft-deleted Git repository.

`DELETE /{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repositories_restore_repository_from_recycle_bin(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Recover a soft-deleted Git repository.

`PATCH /{organization}/{project}/_apis/git/recycleBin/repositories/{repositoryId}`

- Flags: neither
- A step that uses it is safe: no

### `repositories_list(organization: str, project: str, include_links: bool | None = None, include_all_urls: bool | None = None, include_hidden: bool | None = None) -> Any`

Retrieve git repositories.

`GET /{organization}/{project}/_apis/git/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `repositories_create(organization: str, project: str, body: dict[str, typing.Any], source_ref: str | None = None) -> Any`

Create a git repository in a team project.

`POST /{organization}/{project}/_apis/git/repositories`

- Flags: neither
- A step that uses it is safe: no

### `repositories_get_repository(organization: str, project: str, repository_id: str) -> Any`

Retrieve a git repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}`

- Flags: read-only
- A step that uses it is safe: yes

### `repositories_delete(organization: str, project: str, repository_id: str) -> Any`

Delete a git repository.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repositories_update(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Updates the Git repository with either a new repo name or a new default branch.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}`

- Flags: neither
- A step that uses it is safe: no

### `annotated_tags_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Create an annotated tag.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags`

- Flags: neither
- A step that uses it is safe: no

### `annotated_tags_get(organization: str, project: str, repository_id: str, object_id: str) -> Any`

Get an annotated tag.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/annotatedtags/{objectId}`

- Flags: read-only
- A step that uses it is safe: yes

### `blobs_get_blobs_zip(organization: str, project: str, repository_id: str, body: list[str], filename: str | None = None) -> Any`

Gets one or more blobs in a zip file download.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs`

- Flags: neither
- A step that uses it is safe: no

### `blobs_get_blob(organization: str, project: str, repository_id: str, sha1: str, download: bool | None = None, file_name: str | None = None, format: str | None = None, resolve_lfs: bool | None = None) -> Any`

Get a single blob.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/blobs/{sha1}`

- Flags: read-only
- A step that uses it is safe: yes

### `cherry_picks_get_cherry_pick_for_ref_name(organization: str, project: str, repository_id: str, ref_name: str) -> Any`

Retrieve information about a cherry pick operation for a specific branch.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks`

- Flags: read-only
- A step that uses it is safe: yes

### `cherry_picks_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Cherry pick a specific commit or commits that are associated to a pull request into a new branch.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks`

- Flags: neither
- A step that uses it is safe: no

### `cherry_picks_get_cherry_pick(organization: str, project: str, repository_id: str, cherry_pick_id: int) -> Any`

Retrieve information about a cherry pick operation by cherry pick Id.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/cherryPicks/{cherryPickId}`

- Flags: read-only
- A step that uses it is safe: yes

### `commits_get_push_commits(organization: str, project: str, repository_id: str, push_id: int, top: int | None = None, skip: int | None = None, include_links: bool | None = None) -> Any`

Retrieve a list of commits associated with a particular push.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `commits_get(organization: str, project: str, repository_id: str, commit_id: str, change_count: int | None = None) -> Any`

Retrieve a particular commit.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}`

- Flags: read-only
- A step that uses it is safe: yes

### `commits_get_changes(organization: str, project: str, repository_id: str, commit_id: str, top: int | None = None, skip: int | None = None) -> Any`

Retrieve changes for a particular commit.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/changes`

- Flags: read-only
- A step that uses it is safe: yes

### `statuses_list(organization: str, project: str, repository_id: str, commit_id: str, top: int | None = None, skip: int | None = None, latest_only: bool | None = None) -> Any`

Get statuses associated with the Git commit.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `statuses_create(organization: str, project: str, repository_id: str, commit_id: str, body: dict[str, typing.Any]) -> Any`

Create Git commit status.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits/{commitId}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `commits_get_commits_batch(organization: str, project: str, repository_id: str, body: dict[str, typing.Any], skip: int | None = None, top: int | None = None, include_statuses: bool | None = None) -> Any`

Retrieve git commits for a project matching the search criteria.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/commitsbatch`

- Flags: neither
- A step that uses it is safe: no

### `diffs_get(organization: str, project: str, repository_id: str, diff_common_commit: bool | None = None, top: int | None = None, skip: int | None = None, base_version: str | None = None, base_version_options: str | None = None, base_version_type: str | None = None, target_version: str | None = None, target_version_options: str | None = None, target_version_type: str | None = None) -> Any`

Find the closest common commit (the merge base) between base and target commits, and get the diff between either the base and target commits or common and target commits.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/diffs/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `import_requests_query(organization: str, project: str, repository_id: str, include_abandoned: bool | None = None) -> Any`

Retrieve import requests for a repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests`

- Flags: read-only
- A step that uses it is safe: yes

### `import_requests_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Create an import request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests`

- Flags: neither
- A step that uses it is safe: no

### `import_requests_get(organization: str, project: str, repository_id: str, import_request_id: int) -> Any`

Retrieve a particular import request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}`

- Flags: read-only
- A step that uses it is safe: yes

### `import_requests_update(organization: str, project: str, repository_id: str, import_request_id: int, body: dict[str, typing.Any]) -> Any`

Retry or abandon a failed import request.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/importRequests/{importRequestId}`

- Flags: neither
- A step that uses it is safe: no

### `items_list(organization: str, project: str, repository_id: str, scope_path: str | None = None, recursion_level: str | None = None, include_content_metadata: bool | None = None, latest_processed_change: bool | None = None, download: bool | None = None, include_links: bool | None = None, format: str | None = None, version_descriptor_version: str | None = None, version_descriptor_version_options: str | None = None, version_descriptor_version_type: str | None = None, zip_for_unix: bool | None = None) -> Any`

Get Item Metadata and/or Content for a collection of items.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/items`

- Flags: read-only
- A step that uses it is safe: yes

### `items_get_items_batch(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Retrieves a batch of items in a repo / project for a given list of paths or a long path.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/itemsbatch`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_query_get(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

This API is used to find what pull requests are related to a given commit.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequestquery`

- Flags: neither
- A step that uses it is safe: no

### `pull_requests_get_pull_requests(organization: str, project: str, repository_id: str, search_criteria_creator_id: str | None = None, search_criteria_include_links: bool | None = None, search_criteria_max_time: str | None = None, search_criteria_min_time: str | None = None, search_criteria_query_time_range_type: str | None = None, search_criteria_repository_id: str | None = None, search_criteria_reviewer_id: str | None = None, search_criteria_source_ref_name: str | None = None, search_criteria_source_repository_id: str | None = None, search_criteria_status: str | None = None, search_criteria_target_ref_name: str | None = None, max_comment_length: int | None = None, skip: int | None = None, top: int | None = None) -> Any`

Retrieve all pull requests matching a specified criteria.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_requests_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any], supports_iterations: bool | None = None) -> Any`

Create a pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests`

- Flags: neither
- A step that uses it is safe: no

### `pull_requests_get_pull_request(organization: str, project: str, repository_id: str, pull_request_id: int, max_comment_length: int | None = None, skip: int | None = None, top: int | None = None, include_commits: bool | None = None, include_work_item_refs: bool | None = None) -> Any`

Retrieve a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_requests_update(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Update a pull request These are the properties that can be updated with the API: - Status - Title - Description (up to 4000 characters) - CompletionOptions - MergeOptions - AutoCompleteSetBy.Id - TargetRefName (when the PR retargeting feature is enabled) Attempting to update other properties outside of this list will either cause the server to throw an `InvalidArgumentValueException`, or to silently ignore the update.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullrequests/{pullRequestId}`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_attachments_list(organization: str, project: str, repository_id: str, pull_request_id: int) -> Any`

Get a list of files attached to a given pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_attachments_get(organization: str, project: str, repository_id: str, pull_request_id: int, file_name: str) -> Any`

Get the file content of a pull request attachment.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_attachments_create(organization: str, project: str, repository_id: str, pull_request_id: int, file_name: str, body: bytes | str) -> Any`

Attach a new file to a pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_attachments_delete(organization: str, project: str, repository_id: str, pull_request_id: int, file_name: str) -> Any`

Delete a pull request attachment.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/attachments/{fileName}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_commits_get_pull_request_commits(organization: str, project: str, repository_id: str, pull_request_id: int, top: int | None = None, continuation_token: str | None = None) -> Any`

Get the commits for the specified pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iterations_list(organization: str, project: str, repository_id: str, pull_request_id: int, include_commits: bool | None = None) -> Any`

Get the list of iterations for the specified pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iterations_get(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int) -> Any`

Get the specified iteration for a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iteration_changes_get(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, top: int | None = None, skip: int | None = None, compare_to: int | None = None) -> Any`

Retrieve the changes made in a pull request between two iterations.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/changes`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_commits_get_pull_request_iteration_commits(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, top: int | None = None, skip: int | None = None) -> Any`

Get the commits for the specified iteration of a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iteration_statuses_list(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int) -> Any`

Get all the statuses associated with a pull request iteration.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iteration_statuses_create(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, body: dict[str, typing.Any]) -> Any`

Create a pull request status on the iteration.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_iteration_statuses_update(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, body: dict[str, typing.Any]) -> Any`

Update pull request iteration statuses collection.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_iteration_statuses_get(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, status_id: int) -> Any`

Get the specific pull request iteration status by ID.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_iteration_statuses_delete(organization: str, project: str, repository_id: str, pull_request_id: int, iteration_id: int, status_id: int) -> Any`

Delete pull request iteration status.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/iterations/{iterationId}/statuses/{statusId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_labels_list(organization: str, project: str, repository_id: str, pull_request_id: int, project_id: str | None = None) -> Any`

Get all the labels (tags) assigned to a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_labels_create(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any], project_id: str | None = None) -> Any`

Create a tag (if that does not exists yet) and add that as a label (tag) for a specified pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_labels_get(organization: str, project: str, repository_id: str, pull_request_id: int, label_id_or_name: str, project_id: str | None = None) -> Any`

Retrieves a single label (tag) that has been assigned to a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_labels_delete(organization: str, project: str, repository_id: str, pull_request_id: int, label_id_or_name: str, project_id: str | None = None) -> Any`

Removes a label (tag) from the set of those assigned to the pull request.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/labels/{labelIdOrName}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_properties_list(organization: str, project: str, repository_id: str, pull_request_id: int) -> Any`

Get external properties of the pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_properties_update(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Create or update pull request external properties.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/properties`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_reviewers_list(organization: str, project: str, repository_id: str, pull_request_id: int) -> Any`

Retrieve the reviewers for a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_reviewers_create_unmaterialized_pull_request_reviewer(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Add an unmaterialized identity to the reviewers of a pull request.

`PUT /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_reviewers_create_pull_request_reviewers(organization: str, project: str, repository_id: str, pull_request_id: int, body: list[dict[str, typing.Any]]) -> Any`

Add reviewers to a pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_reviewers_update_pull_request_reviewers(organization: str, project: str, repository_id: str, pull_request_id: int, body: list[dict[str, typing.Any]]) -> Any`

Reset the votes of multiple reviewers on a pull request.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_reviewers_get(organization: str, project: str, repository_id: str, pull_request_id: int, reviewer_id: str) -> Any`

Retrieve information about a particular reviewer on a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_reviewers_create_pull_request_reviewer(organization: str, project: str, repository_id: str, pull_request_id: int, reviewer_id: str, body: dict[str, typing.Any]) -> Any`

Add a reviewer to a pull request or cast a vote.

`PUT /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_reviewers_delete(organization: str, project: str, repository_id: str, pull_request_id: int, reviewer_id: str) -> Any`

Remove a reviewer from a pull request.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_reviewers_update_pull_request_reviewer(organization: str, project: str, repository_id: str, pull_request_id: int, reviewer_id: str, body: dict[str, typing.Any]) -> Any`

Edit a reviewer entry.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/reviewers/{reviewerId}`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_share_share_pull_request(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Sends an e-mail notification about a specific pull request to a set of recipients.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/share`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_statuses_list(organization: str, project: str, repository_id: str, pull_request_id: int) -> Any`

Get all the statuses associated with a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_statuses_create(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Create a pull request status.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_statuses_update(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Update pull request statuses collection.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_statuses_get(organization: str, project: str, repository_id: str, pull_request_id: int, status_id: int) -> Any`

Get the specific pull request status by ID.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_statuses_delete(organization: str, project: str, repository_id: str, pull_request_id: int, status_id: int) -> Any`

Delete pull request status.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/statuses/{statusId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_threads_list(organization: str, project: str, repository_id: str, pull_request_id: int, iteration: int | None = None, base_iteration: int | None = None) -> Any`

Retrieve all threads in a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_threads_create(organization: str, project: str, repository_id: str, pull_request_id: int, body: dict[str, typing.Any]) -> Any`

Create a thread in a pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_threads_get(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, iteration: int | None = None, base_iteration: int | None = None) -> Any`

Retrieve a thread in a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_threads_update(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, body: dict[str, typing.Any]) -> Any`

Update a thread in a pull request.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_thread_comments_list(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int) -> Any`

Retrieve all comments associated with a specific thread in a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_thread_comments_create(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, body: dict[str, typing.Any]) -> Any`

Create a comment on a specific thread in a pull request (up to 500 comments can be created per thread).

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_thread_comments_get(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int) -> Any`

Retrieve a comment associated with a specific thread in a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_thread_comments_delete(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int) -> Any`

Delete a comment associated with a specific thread in a pull request.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_thread_comments_update(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a comment associated with a specific thread in a pull request.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_comment_likes_list(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int) -> Any`

Get likes for a comment.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_comment_likes_create(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int) -> Any`

Add a like on a comment.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_comment_likes_delete(organization: str, project: str, repository_id: str, pull_request_id: int, thread_id: int, comment_id: int) -> Any`

Delete a like on a comment.

`DELETE /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/threads/{threadId}/comments/{commentId}/likes`

- Flags: idempotent
- A step that uses it is safe: yes

### `pull_request_work_items_list(organization: str, project: str, repository_id: str, pull_request_id: int) -> Any`

Retrieve a list of work items associated with a pull request.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pullRequests/{pullRequestId}/workitems`

- Flags: read-only
- A step that uses it is safe: yes

### `pushes_list(organization: str, project: str, repository_id: str, skip: int | None = None, top: int | None = None, search_criteria_from_date: str | None = None, search_criteria_include_links: bool | None = None, search_criteria_include_ref_updates: bool | None = None, search_criteria_pusher_id: str | None = None, search_criteria_ref_name: str | None = None, search_criteria_to_date: str | None = None) -> Any`

Retrieves pushes associated with the specified repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes`

- Flags: read-only
- A step that uses it is safe: yes

### `pushes_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Push changes to the repository.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes`

- Flags: neither
- A step that uses it is safe: no

### `pushes_get(organization: str, project: str, repository_id: str, push_id: int, include_commits: int | None = None, include_ref_updates: bool | None = None) -> Any`

Retrieves a particular push.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/pushes/{pushId}`

- Flags: read-only
- A step that uses it is safe: yes

### `refs_list(organization: str, project: str, repository_id: str, filter: str | None = None, include_links: bool | None = None, include_statuses: bool | None = None, include_my_branches: bool | None = None, latest_statuses_only: bool | None = None, peel_tags: bool | None = None, filter_contains: str | None = None, top: int | None = None, continuation_token: str | None = None) -> Any`

Queries the provided repository for its refs and returns them.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `refs_update_refs(organization: str, project: str, repository_id: str, body: list[dict[str, typing.Any]], project_id: str | None = None) -> Any`

Creating, updating, or deleting refs(branches).

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`

- Flags: neither
- A step that uses it is safe: no

### `refs_update_ref(organization: str, project: str, repository_id: str, filter: str, body: dict[str, typing.Any], project_id: str | None = None) -> Any`

Lock or Unlock a branch.

`PATCH /{organization}/{project}/_apis/git/repositories/{repositoryId}/refs`

- Flags: neither
- A step that uses it is safe: no

### `reverts_get_revert_for_ref_name(organization: str, project: str, repository_id: str, ref_name: str) -> Any`

Retrieve information about a revert operation for a specific branch.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts`

- Flags: read-only
- A step that uses it is safe: yes

### `reverts_create(organization: str, project: str, repository_id: str, body: dict[str, typing.Any]) -> Any`

Starts the operation to create a new branch which reverts changes introduced by either a specific commit or commits that are associated to a pull request.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts`

- Flags: neither
- A step that uses it is safe: no

### `reverts_get_revert(organization: str, project: str, repository_id: str, revert_id: int) -> Any`

Retrieve information about a revert operation by revert Id.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/reverts/{revertId}`

- Flags: read-only
- A step that uses it is safe: yes

### `stats_list(organization: str, project: str, repository_id: str, base_version_descriptor_version: str | None = None, base_version_descriptor_version_options: str | None = None, base_version_descriptor_version_type: str | None = None) -> Any`

Retrieve statistics about all branches within a repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `suggestions_list(organization: str, project: str, repository_id: str) -> Any`

Retrieve a pull request suggestion for a particular repository or team project.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/suggestions`

- Flags: read-only
- A step that uses it is safe: yes

### `trees_get(organization: str, project: str, repository_id: str, sha1: str, project_id: str | None = None, recursive: bool | None = None, file_name: str | None = None, format: str | None = None) -> Any`

The Tree endpoint returns the collection of objects underneath the specified tree.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/trees/{sha1}`

- Flags: read-only
- A step that uses it is safe: yes

### `merge_bases_list(organization: str, project: str, repository_name_or_id: str, commit_id: str, other_commit_id: str, other_collection_id: str | None = None, other_repository_id: str | None = None) -> Any`

Find the merge bases of two commits, optionally across forks.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/commits/{commitId}/mergebases`

- Flags: read-only
- A step that uses it is safe: yes

### `forks_list(organization: str, project: str, repository_name_or_id: str, collection_id: str, include_links: bool | None = None) -> Any`

Retrieve all forks of a repository in the collection.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forks/{collectionId}`

- Flags: read-only
- A step that uses it is safe: yes

### `forks_get_fork_sync_requests(organization: str, project: str, repository_name_or_id: str, include_abandoned: bool | None = None, include_links: bool | None = None) -> Any`

Retrieve all requested fork sync operations on this repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests`

- Flags: read-only
- A step that uses it is safe: yes

### `forks_create_fork_sync_request(organization: str, project: str, repository_name_or_id: str, body: dict[str, typing.Any], include_links: bool | None = None) -> Any`

Request that another repository's refs be fetched into this one.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests`

- Flags: neither
- A step that uses it is safe: no

### `forks_get_fork_sync_request(organization: str, project: str, repository_name_or_id: str, fork_sync_operation_id: int, include_links: bool | None = None) -> Any`

Get a specific fork sync operation's details.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/forkSyncRequests/{forkSyncOperationId}`

- Flags: read-only
- A step that uses it is safe: yes

### `merges_create(organization: str, project: str, repository_name_or_id: str, body: dict[str, typing.Any], include_links: bool | None = None) -> Any`

Request a git merge operation.

`POST /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges`

- Flags: neither
- A step that uses it is safe: no

### `merges_get(organization: str, project: str, repository_name_or_id: str, merge_operation_id: int, include_links: bool | None = None) -> Any`

Get a specific merge operation's details.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryNameOrId}/merges/{mergeOperationId}`

- Flags: read-only
- A step that uses it is safe: yes

### `repositories_get_repository_with_parent(organization: str, project: str, repository_id: str, include_parent: bool) -> Any`

Retrieve a git repository.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}`

- Flags: read-only
- A step that uses it is safe: yes

### `commits_get_commits(organization: str, project: str, repository_id: str, search_criteria_skip: int | None = None, search_criteria_top: int | None = None, search_criteria_author: str | None = None, search_criteria_compare_version_version: str | None = None, search_criteria_compare_version_version_options: str | None = None, search_criteria_compare_version_version_type: str | None = None, search_criteria_exclude_deletes: bool | None = None, search_criteria_from_commit_id: str | None = None, search_criteria_from_date: str | None = None, search_criteria_history_mode: str | None = None, search_criteria_ids: list[str] | None = None, search_criteria_include_links: bool | None = None, search_criteria_include_push_data: bool | None = None, search_criteria_include_user_image_url: bool | None = None, search_criteria_include_work_items: bool | None = None, search_criteria_item_path: str | None = None, search_criteria_item_version_version: str | None = None, search_criteria_item_version_version_options: str | None = None, search_criteria_item_version_version_type: str | None = None, search_criteria_show_oldest_commits_first: bool | None = None, search_criteria_to_commit_id: str | None = None, search_criteria_to_date: str | None = None, search_criteria_user: str | None = None) -> Any`

Retrieve git commits for a project Parameters that use the searchCriteria prefix in their name can be specified without it as query parameters, e.g.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `items_get(organization: str, project: str, repository_id: str, path: str, scope_path: str | None = None, recursion_level: str | None = None, include_content_metadata: bool | None = None, latest_processed_change: bool | None = None, download: bool | None = None, format: str | None = None, version_descriptor_version: str | None = None, version_descriptor_version_options: str | None = None, version_descriptor_version_type: str | None = None, include_content: bool | None = None, resolve_lfs: bool | None = None, sanitize: bool | None = None) -> Any`

Get Item Metadata and/or Content for a single item.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/items`

- Flags: read-only
- A step that uses it is safe: yes

### `stats_get(organization: str, project: str, repository_id: str, name: str, base_version_descriptor_version: str | None = None, base_version_descriptor_version_options: str | None = None, base_version_descriptor_version_type: str | None = None) -> Any`

Retrieve statistics about a single branch.

`GET /{organization}/{project}/_apis/git/repositories/{repositoryId}/stats/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_link_types_list(organization: str) -> Any`

Get the list of work item tracking outbound artifact link types.

`GET /{organization}/_apis/wit/artifactlinktypes`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_icons_list(organization: str) -> Any`

Get a list of all work item icons.

`GET /{organization}/_apis/wit/workitemicons`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_icons_get(organization: str, icon: str, color: str | None = None, v: int | None = None) -> Any`

Get a work item icon given the friendly name and icon color.

`GET /{organization}/_apis/wit/workitemicons/{icon}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_relation_types_list(organization: str) -> Any`

Gets the work item relation types.

`GET /{organization}/_apis/wit/workitemrelationtypes`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_relation_types_get(organization: str, relation: str) -> Any`

Gets the work item relation type definition.

`GET /{organization}/_apis/wit/workitemrelationtypes/{relation}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_transitions_list(organization: str, ids: str, action: str | None = None) -> Any`

Returns the next state on the given work item IDs.

`GET /{organization}/_apis/wit/workitemtransitions`

- Flags: read-only
- A step that uses it is safe: yes

### `account_my_work_recent_activity_list(organization: str) -> Any`

Gets recent work item activities.

`GET /{organization}/_apis/work/accountmyworkrecentactivity`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_uri_query_query(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Queries work items linked to a given list of artifact URI.

`POST /{organization}/{project}/_apis/wit/artifacturiquery`

- Flags: neither
- A step that uses it is safe: no

### `attachments_create(organization: str, project: str, body: bytes | str, file_name: str | None = None, upload_type: str | None = None, area_path: str | None = None) -> Any`

Uploads an attachment.

`POST /{organization}/{project}/_apis/wit/attachments`

- Flags: neither
- A step that uses it is safe: no

### `attachments_get(organization: str, project: str, id: str, file_name: str | None = None, download: bool | None = None) -> Any`

Downloads an attachment.

`GET /{organization}/{project}/_apis/wit/attachments/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `attachments_upload_chunk(organization: str, project: str, id: str, content_range_header: str, body: bytes | str, file_name: str | None = None) -> Any`

Uploads an attachment chunk.

`PUT /{organization}/{project}/_apis/wit/attachments/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `classification_nodes_get_root_nodes(organization: str, project: str, depth: int | None = None) -> Any`

Gets root classification nodes under the project.

`GET /{organization}/{project}/_apis/wit/classificationnodes`

- Flags: read-only
- A step that uses it is safe: yes

### `classification_nodes_get(organization: str, project: str, structure_group: str, path: str, depth: int | None = None) -> Any`

Gets the classification node for a given node path.

`GET /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `classification_nodes_create_or_update(organization: str, project: str, structure_group: str, path: str, body: dict[str, typing.Any]) -> Any`

Create new or update an existing classification node.

`POST /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`

- Flags: neither
- A step that uses it is safe: no

### `classification_nodes_delete(organization: str, project: str, structure_group: str, path: str, reclassify_id: int | None = None) -> Any`

Delete an existing classification node.

`DELETE /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`

- Flags: idempotent
- A step that uses it is safe: yes

### `classification_nodes_update(organization: str, project: str, structure_group: str, path: str, body: dict[str, typing.Any]) -> Any`

Update an existing classification node.

`PATCH /{organization}/{project}/_apis/wit/classificationnodes/{structureGroup}/{path}`

- Flags: neither
- A step that uses it is safe: no

### `fields_list(organization: str, project: str, expand: str | None = None) -> Any`

Returns information for all fields.

`GET /{organization}/{project}/_apis/wit/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `fields_create(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Create a new field.

`POST /{organization}/{project}/_apis/wit/fields`

- Flags: neither
- A step that uses it is safe: no

### `fields_get(organization: str, project: str, field_name_or_ref_name: str) -> Any`

Gets information on a specific field.

`GET /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`

- Flags: read-only
- A step that uses it is safe: yes

### `fields_delete(organization: str, project: str, field_name_or_ref_name: str) -> Any`

Deletes the field.

`DELETE /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`

- Flags: idempotent
- A step that uses it is safe: yes

### `fields_update(organization: str, project: str, field_name_or_ref_name: str, body: dict[str, typing.Any]) -> Any`

Update a field.

`PATCH /{organization}/{project}/_apis/wit/fields/{fieldNameOrRefName}`

- Flags: neither
- A step that uses it is safe: no

### `project_process_migration_migrate_projects_process(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Migrates a project to a different process within the same OOB type.

`POST /{organization}/{project}/_apis/wit/projectprocessmigration`

- Flags: neither
- A step that uses it is safe: no

### `queries_list(organization: str, project: str, expand: str | None = None, depth: int | None = None, include_deleted: bool | None = None) -> Any`

Gets the root queries and their children.

`GET /{organization}/{project}/_apis/wit/queries`

- Flags: read-only
- A step that uses it is safe: yes

### `queries_get(organization: str, project: str, query: str, expand: str | None = None, depth: int | None = None, include_deleted: bool | None = None, use_iso_date_format: bool | None = None) -> Any`

Retrieves an individual query and its children.

`GET /{organization}/{project}/_apis/wit/queries/{query}`

- Flags: read-only
- A step that uses it is safe: yes

### `queries_create(organization: str, project: str, query: str, body: dict[str, typing.Any], validate_wiql_only: bool | None = None) -> Any`

Creates a query, or moves a query.

`POST /{organization}/{project}/_apis/wit/queries/{query}`

- Flags: neither
- A step that uses it is safe: no

### `queries_delete(organization: str, project: str, query: str) -> Any`

Delete a query or a folder.

`DELETE /{organization}/{project}/_apis/wit/queries/{query}`

- Flags: idempotent
- A step that uses it is safe: yes

### `queries_update(organization: str, project: str, query: str, body: dict[str, typing.Any], undelete_descendants: bool | None = None) -> Any`

Update a query or a folder.

`PATCH /{organization}/{project}/_apis/wit/queries/{query}`

- Flags: neither
- A step that uses it is safe: no

### `queries_get_queries_batch(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Gets a list of queries by ids (Maximum 1000).

`POST /{organization}/{project}/_apis/wit/queriesbatch`

- Flags: neither
- A step that uses it is safe: no

### `recyclebin_get_deleted_work_item_shallow_references(organization: str, project: str) -> Any`

Gets a list of the IDs and the URLs of the deleted the work items in the Recycle Bin.

`GET /{organization}/{project}/_apis/wit/recyclebin`

- Flags: read-only
- A step that uses it is safe: yes

### `recyclebin_get(organization: str, project: str, id: int) -> Any`

Gets a deleted work item from Recycle Bin.

`GET /{organization}/{project}/_apis/wit/recyclebin/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `recyclebin_destroy_work_item(organization: str, project: str, id: int) -> Any`

Destroys the specified work item permanently from the Recycle Bin.

`DELETE /{organization}/{project}/_apis/wit/recyclebin/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `recyclebin_restore_work_item(organization: str, project: str, id: int, body: dict[str, typing.Any]) -> Any`

Restores the deleted work item from Recycle Bin.

`PATCH /{organization}/{project}/_apis/wit/recyclebin/{id}`

- Flags: neither
- A step that uses it is safe: no

### `reporting_work_item_links_get(organization: str, project: str, link_types: str | None = None, types: str | None = None, continuation_token: str | None = None, start_date_time: str | None = None) -> Any`

Get a batch of work item links.

`GET /{organization}/{project}/_apis/wit/reporting/workitemlinks`

- Flags: read-only
- A step that uses it is safe: yes

### `reporting_work_item_revisions_read_reporting_revisions_get(organization: str, project: str, fields: str | None = None, types: str | None = None, continuation_token: str | None = None, start_date_time: str | None = None, include_identity_ref: bool | None = None, include_deleted: bool | None = None, include_tag_ref: bool | None = None, include_latest_only: bool | None = None, expand: str | None = None, include_discussion_changes_only: bool | None = None, max_page_size: int | None = None) -> Any`

Get a batch of work item revisions with the option of including deleted items.

`GET /{organization}/{project}/_apis/wit/reporting/workitemrevisions`

- Flags: read-only
- A step that uses it is safe: yes

### `reporting_work_item_revisions_read_reporting_revisions_post(organization: str, project: str, body: dict[str, typing.Any], continuation_token: str | None = None, start_date_time: str | None = None, expand: str | None = None) -> Any`

Get a batch of work item revisions.

`POST /{organization}/{project}/_apis/wit/reporting/workitemrevisions`

- Flags: neither
- A step that uses it is safe: no

### `work_item_revisions_discussions_read_reporting_discussions(organization: str, project: str, continuation_token: str | None = None, max_page_size: int | None = None) -> Any`

Work item revisions discussions read reporting discussions.

`GET /{organization}/{project}/_apis/wit/reporting/workItemRevisions/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `send_mail_send_mail(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

RESTful method to send mail for selected/queried work items.

`POST /{organization}/{project}/_apis/wit/sendmail`

- Flags: neither
- A step that uses it is safe: no

### `tags_list(organization: str, project: str) -> Any`

Get all the tags for the project.

`GET /{organization}/{project}/_apis/wit/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `tags_get(organization: str, project: str, tag_id_or_name: str) -> Any`

Get the tag for the project.

`GET /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`

- Flags: read-only
- A step that uses it is safe: yes

### `tags_delete(organization: str, project: str, tag_id_or_name: str) -> Any`

Delete the tag for the project.

`DELETE /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`

- Flags: idempotent
- A step that uses it is safe: yes

### `tags_update(organization: str, project: str, tag_id_or_name: str, body: dict[str, typing.Any]) -> Any`

Update the tag for the project.

`PATCH /{organization}/{project}/_apis/wit/tags/{tagIdOrName}`

- Flags: neither
- A step that uses it is safe: no

### `temp_queries_create(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Creates a temporary query Learn more about Work Item Query Language (WIQL) syntax [here](https://docs.microsoft.com/en-us/vsts/collaborate/wiql-syntax?toc=/vsts/work/track/toc.json&bc=/vsts/work/track/breadcrumb/toc.json&view=vsts).

`POST /{organization}/{project}/_apis/wit/tempqueries`

- Flags: neither
- A step that uses it is safe: no

### `work_items_list(organization: str, project: str, ids: str, fields: str | None = None, as_of: str | None = None, expand: str | None = None, error_policy: str | None = None) -> Any`

Returns a list of work items (Maximum 200).

`GET /{organization}/{project}/_apis/wit/workitems`

- Flags: read-only
- A step that uses it is safe: yes

### `work_items_get_work_item_template(organization: str, project: str, type: str, fields: str | None = None, as_of: str | None = None, expand: str | None = None) -> Any`

Returns a single work item from a template.

`GET /{organization}/{project}/_apis/wit/workitems/${type}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_items_create(organization: str, project: str, type: str, body: dict[str, typing.Any], validate_only: bool | None = None, bypass_rules: bool | None = None, suppress_notifications: bool | None = None, expand: str | None = None) -> Any`

Creates a single work item.

`POST /{organization}/{project}/_apis/wit/workitems/${type}`

- Flags: neither
- A step that uses it is safe: no

### `work_items_get_work_item(organization: str, project: str, id: int, fields: str | None = None, as_of: str | None = None, expand: str | None = None) -> Any`

Returns a single work item.

`GET /{organization}/{project}/_apis/wit/workitems/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_items_delete(organization: str, project: str, id: int, destroy: bool | None = None) -> Any`

Deletes the specified work item and sends it to the Recycle Bin, so that it can be restored back, if required.

`DELETE /{organization}/{project}/_apis/wit/workitems/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `work_items_update(organization: str, project: str, id: int, body: dict[str, typing.Any], validate_only: bool | None = None, bypass_rules: bool | None = None, suppress_notifications: bool | None = None, expand: str | None = None) -> Any`

Updates a single work item.

`PATCH /{organization}/{project}/_apis/wit/workitems/{id}`

- Flags: neither
- A step that uses it is safe: no

### `revisions_list(organization: str, project: str, id: int, top: int | None = None, skip: int | None = None, expand: str | None = None) -> Any`

Returns the list of fully hydrated work item revisions, paged.

`GET /{organization}/{project}/_apis/wit/workItems/{id}/revisions`

- Flags: read-only
- A step that uses it is safe: yes

### `revisions_get(organization: str, project: str, id: int, revision_number: int, expand: str | None = None) -> Any`

Returns a fully hydrated work item for the requested revision.

`GET /{organization}/{project}/_apis/wit/workItems/{id}/revisions/{revisionNumber}`

- Flags: read-only
- A step that uses it is safe: yes

### `updates_list(organization: str, project: str, id: int, top: int | None = None, skip: int | None = None) -> Any`

Returns a the deltas between work item revisions.

`GET /{organization}/{project}/_apis/wit/workItems/{id}/updates`

- Flags: read-only
- A step that uses it is safe: yes

### `updates_get(organization: str, project: str, id: int, update_number: int) -> Any`

Returns a single update for a work item.

`GET /{organization}/{project}/_apis/wit/workItems/{id}/updates/{updateNumber}`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_get_comments_batch(organization: str, project: str, work_item_id: int, ids: str, include_deleted: bool | None = None, expand: str | None = None) -> Any`

Returns a list of work item comments by ids.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_add_comment(organization: str, project: str, work_item_id: int, body: dict[str, typing.Any]) -> Any`

Add a comment on a work item.

`POST /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`

- Flags: neither
- A step that uses it is safe: no

### `comments_get_comment(organization: str, project: str, work_item_id: int, comment_id: int, include_deleted: bool | None = None, expand: str | None = None) -> Any`

Returns a work item comment.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_delete(organization: str, project: str, work_item_id: int, comment_id: int) -> Any`

Delete a comment on a work item.

`DELETE /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `comments_update_comment(organization: str, project: str, work_item_id: int, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a comment on a work item.

`PATCH /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`

- Flags: neither
- A step that uses it is safe: no

### `comments_reactions_list(organization: str, project: str, work_item_id: int, comment_id: int) -> Any`

Gets reactions of a comment.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_reactions_create(organization: str, project: str, work_item_id: int, comment_id: int, reaction_type: str) -> Any`

Adds a new reaction to a comment.

`PUT /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `comments_reactions_delete(organization: str, project: str, work_item_id: int, comment_id: int, reaction_type: str) -> Any`

Deletes an existing reaction on a comment.

`DELETE /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `comment_reactions_engaged_users_list(organization: str, project: str, work_item_id: int, comment_id: int, reaction_type: str, top: int | None = None, skip: int | None = None) -> Any`

Get users who reacted on the comment.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/reactions/{reactionType}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_versions_list(organization: str, project: str, work_item_id: int, comment_id: int) -> Any`

Comments versions list.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_versions_get(organization: str, project: str, work_item_id: int, comment_id: int, version: int) -> Any`

Comments versions get.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}/versions/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_items_get_work_items_batch(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Gets work items for a list of work item ids (Maximum 200).

`POST /{organization}/{project}/_apis/wit/workitemsbatch`

- Flags: neither
- A step that uses it is safe: no

### `work_items_delete_work_items(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Deletes specified work items and sends them to the Recycle Bin, so that it can be restored back, if required.

`POST /{organization}/{project}/_apis/wit/workitemsdelete`

- Flags: neither
- A step that uses it is safe: no

### `work_item_type_categories_list(organization: str, project: str) -> Any`

Get all work item type categories.

`GET /{organization}/{project}/_apis/wit/workitemtypecategories`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_type_categories_get(organization: str, project: str, category: str) -> Any`

Get specific work item type category by name.

`GET /{organization}/{project}/_apis/wit/workitemtypecategories/{category}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_types_list(organization: str, project: str) -> Any`

Returns the list of work item types.

`GET /{organization}/{project}/_apis/wit/workitemtypes`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_types_get(organization: str, project: str, type: str) -> Any`

Returns a work item type definition.

`GET /{organization}/{project}/_apis/wit/workitemtypes/{type}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_types_field_list(organization: str, project: str, type: str, expand: str | None = None) -> Any`

Get a list of fields for a work item type with detailed references.

`GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_types_field_get(organization: str, project: str, type: str, field: str, expand: str | None = None) -> Any`

Get a field for a work item type with detailed references.

`GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/fields/{field}`

- Flags: read-only
- A step that uses it is safe: yes

### `work_item_type_states_list(organization: str, project: str, type: str) -> Any`

Returns the state names and colors for a work item type.

`GET /{organization}/{project}/_apis/wit/workitemtypes/{type}/states`

- Flags: read-only
- A step that uses it is safe: yes

### `templates_list(organization: str, project: str, team: str, workitemtypename: str | None = None) -> Any`

Gets template.

`GET /{organization}/{project}/{team}/_apis/wit/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `templates_create(organization: str, project: str, team: str, body: dict[str, typing.Any]) -> Any`

Creates a template.

`POST /{organization}/{project}/{team}/_apis/wit/templates`

- Flags: neither
- A step that uses it is safe: no

### `templates_get(organization: str, project: str, team: str, template_id: str) -> Any`

Gets the template with specified id.

`GET /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`

- Flags: read-only
- A step that uses it is safe: yes

### `templates_replace_template(organization: str, project: str, team: str, template_id: str, body: dict[str, typing.Any]) -> Any`

Replace template contents.

`PUT /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `templates_delete(organization: str, project: str, team: str, template_id: str) -> Any`

Deletes the template with given id.

`DELETE /{organization}/{project}/{team}/_apis/wit/templates/{templateId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `wiql_query_by_wiql(organization: str, project: str, team: str, body: dict[str, typing.Any], time_precision: bool | None = None, top: int | None = None) -> Any`

Gets the results of the query given its WIQL.

`POST /{organization}/{project}/{team}/_apis/wit/wiql`

- Flags: neither
- A step that uses it is safe: no

### `wiql_query_by_id(organization: str, project: str, team: str, id: str, time_precision: bool | None = None, top: int | None = None) -> Any`

Gets the results of the query given the query ID.

`GET /{organization}/{project}/{team}/_apis/wit/wiql/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `wiql_get(organization: str, project: str, team: str, id: str, time_precision: bool | None = None, top: int | None = None) -> Any`

Gets the results of the query given the query ID.

`HEAD /{organization}/{project}/{team}/_apis/wit/wiql/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `classification_nodes_get_classification_nodes(organization: str, project: str, ids: str, depth: int | None = None, error_policy: str | None = None) -> Any`

Gets root classification nodes or list of classification nodes for a given list of nodes ids, for a given project.

`GET /{organization}/{project}/_apis/wit/classificationnodes`

- Flags: read-only
- A step that uses it is safe: yes

### `queries_search_queries(organization: str, project: str, filter: str, top: int | None = None, expand: str | None = None, include_deleted: bool | None = None) -> Any`

Searches all queries the user has access to in the current project.

`GET /{organization}/{project}/_apis/wit/queries`

- Flags: read-only
- A step that uses it is safe: yes

### `recyclebin_get_deleted_work_items(organization: str, project: str, ids: str) -> Any`

Gets the work items from the recycle bin, whose IDs have been specified in the parameters.

`GET /{organization}/{project}/_apis/wit/recyclebin`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_add_work_item_comment(organization: str, project: str, work_item_id: int, format: str, body: dict[str, typing.Any]) -> Any`

Add a comment on a work item.

`POST /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`

- Flags: neither
- A step that uses it is safe: no

### `comments_get_comments(organization: str, project: str, work_item_id: int, top: int | None = None, continuation_token: str | None = None, include_deleted: bool | None = None, expand: str | None = None, order: str | None = None) -> Any`

Returns a list of work item comments, pageable.

`GET /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `comments_update_work_item_comment(organization: str, project: str, work_item_id: int, comment_id: int, format: str, body: dict[str, typing.Any]) -> Any`

Update a comment on a work item.

`PATCH /{organization}/{project}/_apis/wit/workItems/{workItemId}/comments/{commentId}`

- Flags: neither
- A step that uses it is safe: no

### `pipelines_list(organization: str, project: str, order_by: str | None = None, top: int | None = None, continuation_token: str | None = None) -> Any`

Get a list of pipelines.

`GET /{organization}/{project}/_apis/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `pipelines_create(organization: str, project: str, body: dict[str, typing.Any]) -> Any`

Create a pipeline.

`POST /{organization}/{project}/_apis/pipelines`

- Flags: neither
- A step that uses it is safe: no

### `pipelines_get(organization: str, project: str, pipeline_id: int, pipeline_version: int | None = None) -> Any`

Gets a pipeline, optionally at the specified version.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}`

- Flags: read-only
- A step that uses it is safe: yes

### `preview_preview(organization: str, project: str, pipeline_id: int, body: dict[str, typing.Any], pipeline_version: int | None = None) -> Any`

Queues a dry run of the pipeline and returns an object containing the final yaml.

`POST /{organization}/{project}/_apis/pipelines/{pipelineId}/preview`

- Flags: neither
- A step that uses it is safe: no

### `runs_list(organization: str, project: str, pipeline_id: int) -> Any`

Gets top 10000 runs for a particular pipeline.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `runs_run_pipeline(organization: str, project: str, pipeline_id: int, body: dict[str, typing.Any], pipeline_version: int | None = None) -> Any`

Runs a pipeline.

`POST /{organization}/{project}/_apis/pipelines/{pipelineId}/runs`

- Flags: neither
- A step that uses it is safe: no

### `runs_get(organization: str, project: str, pipeline_id: int, run_id: int) -> Any`

Gets a run for a particular pipeline.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}`

- Flags: read-only
- A step that uses it is safe: yes

### `artifacts_get(organization: str, project: str, pipeline_id: int, run_id: int, artifact_name: str, expand: str | None = None) -> Any`

Get a specific artifact from a pipeline run.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `logs_list(organization: str, project: str, pipeline_id: int, run_id: int, expand: str | None = None) -> Any`

Get a list of logs from a pipeline run.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `logs_get(organization: str, project: str, pipeline_id: int, run_id: int, log_id: int, expand: str | None = None) -> Any`

Get a specific log from a pipeline run.

`GET /{organization}/{project}/_apis/pipelines/{pipelineId}/runs/{runId}/logs/{logId}`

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

### `AzureDevopsApi`

Calls Azure DevOps.

```toml
[drivers.azure_devops]
use = "skein_drivers_azure_devops.driver:AzureDevopsApi"
```

Install: `uv add "skein-drivers-azure-devops @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/azure_devops"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://dev.azure.com" | no | The address of Azure DevOps. | `base_url` | `SKEIN_DRIVERS__AZURE_DEVOPS__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__AZURE_DEVOPS__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__AZURE_DEVOPS__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__AZURE_DEVOPS__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__AZURE_DEVOPS__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic: a personal access token. bearer: a token of Microsoft Entra. | `auth` | `SKEIN_DRIVERS__AZURE_DEVOPS__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__AZURE_DEVOPS__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__AZURE_DEVOPS__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__AZURE_DEVOPS__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__AZURE_DEVOPS__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__AZURE_DEVOPS__MAX_PAGES` |
| `api_version` | str | "7.1" | no | The version of the API, sent as api-version. | `api_version` | `SKEIN_DRIVERS__AZURE_DEVOPS__API_VERSION` |

### `ScriptedAzureDevops`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.azure_devops]
use = "skein_drivers_azure_devops.driver:ScriptedAzureDevops"
```

Install: `uv add "skein-drivers-azure-devops @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/azure_devops"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of AzureDevops.
# Real ones are in <capability>.json.
answers:
  repositories_get_deleted_repositories: []
  refs_favorites_list: []
  refs_favorites_create: {}
  refs_favorites_get: {}
  refs_favorites_delete: null
  policy_configurations_get: []
  pull_requests_get_pull_requests_by_project: []
  pull_requests_get_pull_request_by_id: {}
  repositories_get_recycle_bin_repositories: []
  repositories_delete_repository_from_recycle_bin: null
  repositories_restore_repository_from_recycle_bin: {}
  repositories_list: []
  repositories_create: {}
  repositories_get_repository: {}
  repositories_delete: null
  repositories_update: {}
  annotated_tags_create: {}
  annotated_tags_get: {}
  blobs_get_blobs_zip: null
  blobs_get_blob: {}
  cherry_picks_get_cherry_pick_for_ref_name: {}
  cherry_picks_create: {}
  cherry_picks_get_cherry_pick: {}
  commits_get_push_commits: []
  commits_get: {}
  commits_get_changes: {}
  statuses_list: []
  statuses_create: {}
  commits_get_commits_batch: []
  diffs_get: {}
  import_requests_query: []
  import_requests_create: {}
  import_requests_get: {}
  import_requests_update: {}
  items_list: []
  items_get_items_batch: []
  pull_request_query_get: {}
  pull_requests_get_pull_requests: []
  pull_requests_create: {}
  pull_requests_get_pull_request: {}
  pull_requests_update: {}
  pull_request_attachments_list: []
  pull_request_attachments_get: null
  pull_request_attachments_create: {}
  pull_request_attachments_delete: null
  pull_request_commits_get_pull_request_commits: []
  pull_request_iterations_list: []
  pull_request_iterations_get: {}
  pull_request_iteration_changes_get: {}
  pull_request_commits_get_pull_request_iteration_commits: []
  pull_request_iteration_statuses_list: []
  pull_request_iteration_statuses_create: {}
  pull_request_iteration_statuses_update: null
  pull_request_iteration_statuses_get: {}
  pull_request_iteration_statuses_delete: null
  pull_request_labels_list: []
  pull_request_labels_create: {}
  pull_request_labels_get: {}
  pull_request_labels_delete: null
  pull_request_properties_list: {}
  pull_request_properties_update: {}
  pull_request_reviewers_list: []
  pull_request_reviewers_create_unmaterialized_pull_request_reviewer: {}
  pull_request_reviewers_create_pull_request_reviewers: []
  pull_request_reviewers_update_pull_request_reviewers: null
  pull_request_reviewers_get: {}
  pull_request_reviewers_create_pull_request_reviewer: {}
  pull_request_reviewers_delete: null
  pull_request_reviewers_update_pull_request_reviewer: {}
  pull_request_share_share_pull_request: null
  pull_request_statuses_list: []
  pull_request_statuses_create: {}
  pull_request_statuses_update: null
  pull_request_statuses_get: {}
  pull_request_statuses_delete: null
  pull_request_threads_list: []
  pull_request_threads_create: {}
  pull_request_threads_get: {}
  pull_request_threads_update: {}
  pull_request_thread_comments_list: []
  pull_request_thread_comments_create: {}
  pull_request_thread_comments_get: {}
  pull_request_thread_comments_delete: null
  pull_request_thread_comments_update: {}
  pull_request_comment_likes_list: []
  pull_request_comment_likes_create: null
  pull_request_comment_likes_delete: null
  pull_request_work_items_list: []
  pushes_list: []
  pushes_create: {}
  pushes_get: {}
  refs_list: []
  refs_update_refs: []
  refs_update_ref: {}
  reverts_get_revert_for_ref_name: {}
  reverts_create: {}
  reverts_get_revert: {}
  stats_list: []
  suggestions_list: []
  trees_get: {}
  merge_bases_list: []
  forks_list: []
  forks_get_fork_sync_requests: []
  forks_create_fork_sync_request: {}
  forks_get_fork_sync_request: {}
  merges_create: {}
  merges_get: {}
  repositories_get_repository_with_parent: {}
  commits_get_commits: []
  items_get: {}
  stats_get: {}
  artifact_link_types_list: []
  work_item_icons_list: []
  work_item_icons_get: {}
  work_item_relation_types_list: []
  work_item_relation_types_get: {}
  work_item_transitions_list: []
  account_my_work_recent_activity_list: []
  artifact_uri_query_query: {}
  attachments_create: {}
  attachments_get: null
  attachments_upload_chunk: {}
  classification_nodes_get_root_nodes: []
  classification_nodes_get: {}
  classification_nodes_create_or_update: {}
  classification_nodes_delete: null
  classification_nodes_update: {}
  fields_list: []
  fields_create: {}
  fields_get: {}
  fields_delete: null
  fields_update: {}
  project_process_migration_migrate_projects_process: {}
  queries_list: []
  queries_get: {}
  queries_create: {}
  queries_delete: null
  queries_update: {}
  queries_get_queries_batch: []
  recyclebin_get_deleted_work_item_shallow_references: []
  recyclebin_get: {}
  recyclebin_destroy_work_item: null
  recyclebin_restore_work_item: {}
  reporting_work_item_links_get: {}
  reporting_work_item_revisions_read_reporting_revisions_get: {}
  reporting_work_item_revisions_read_reporting_revisions_post: {}
  work_item_revisions_discussions_read_reporting_discussions: {}
  send_mail_send_mail: null
  tags_list: []
  tags_get: {}
  tags_delete: null
  tags_update: {}
  temp_queries_create: {}
  work_items_list: []
  work_items_get_work_item_template: {}
  work_items_create: {}
  work_items_get_work_item: {}
  work_items_delete: {}
  work_items_update: {}
  revisions_list: []
  revisions_get: {}
  updates_list: []
  updates_get: {}
  comments_get_comments_batch: {}
  comments_add_comment: {}
  comments_get_comment: {}
  comments_delete: null
  comments_update_comment: {}
  comments_reactions_list: []
  comments_reactions_create: {}
  comments_reactions_delete: {}
  comment_reactions_engaged_users_list: []
  comments_versions_list: []
  comments_versions_get: {}
  work_items_get_work_items_batch: []
  work_items_delete_work_items: {}
  work_item_type_categories_list: []
  work_item_type_categories_get: {}
  work_item_types_list: []
  work_item_types_get: {}
  work_item_types_field_list: []
  work_item_types_field_get: {}
  work_item_type_states_list: []
  templates_list: []
  templates_create: {}
  templates_get: {}
  templates_replace_template: {}
  templates_delete: null
  wiql_query_by_wiql: {}
  wiql_query_by_id: {}
  wiql_get: null
  classification_nodes_get_classification_nodes: []
  queries_search_queries: {}
  recyclebin_get_deleted_work_items: []
  comments_add_work_item_comment: {}
  comments_get_comments: {}
  comments_update_work_item_comment: {}
  pipelines_list: []
  pipelines_create: {}
  pipelines_get: {}
  preview_preview: {}
  runs_list: []
  runs_run_pipeline: {}
  runs_get: {}
  artifacts_get: {}
  logs_list: {}
  logs_get: {}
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
