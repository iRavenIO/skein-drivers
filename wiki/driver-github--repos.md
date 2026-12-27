# Driver `github`: repos

[All groups](driver-github.md)

## Capabilities

### `repos_list_for_org(org: str, type: str | None = None, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List organization repositories.

`GET /orgs/{org}/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_in_org(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization repository.

`POST /orgs/{org}/repos`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_org_rulesets(org: str, per_page: int | None = None, page: int | None = None, targets: str | None = None) -> Any`

Get all organization repository rulesets.

`GET /orgs/{org}/rulesets`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_org_ruleset(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization repository ruleset.

`POST /orgs/{org}/rulesets`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_org_rule_suites(org: str, ref: str | None = None, repository_name: str | None = None, time_period: str | None = None, actor_name: str | None = None, rule_suite_result: str | None = None, evaluate_status: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List organization rule suites.

`GET /orgs/{org}/rulesets/rule-suites`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_org_rule_suite(org: str, rule_suite_id: int, include_metadata: bool | None = None) -> Any`

Get an organization rule suite.

`GET /orgs/{org}/rulesets/rule-suites/{rule_suite_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_org_ruleset(org: str, ruleset_id: int) -> Any`

Get an organization repository ruleset.

`GET /orgs/{org}/rulesets/{ruleset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_org_ruleset(org: str, ruleset_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an organization repository ruleset.

`PUT /orgs/{org}/rulesets/{ruleset_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_org_ruleset(org: str, ruleset_id: int) -> Any`

Delete an organization repository ruleset.

`DELETE /orgs/{org}/rulesets/{ruleset_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get(owner: str, repo: str) -> Any`

Get a repository.

`GET /repos/{owner}/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a repository.

`PATCH /repos/{owner}/{repo}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete(owner: str, repo: str) -> Any`

Delete a repository.

`DELETE /repos/{owner}/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_activities(owner: str, repo: str, direction: str | None = None, per_page: int | None = None, before: str | None = None, after: str | None = None, ref: str | None = None, actor: str | None = None, time_period: str | None = None, activity_type: str | None = None) -> Any`

List repository activities.

`GET /repos/{owner}/{repo}/activity`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_attestation(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create an attestation.

`POST /repos/{owner}/{repo}/attestations`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_attestations(owner: str, repo: str, subject_digest: str, per_page: int | None = None, before: str | None = None, after: str | None = None, predicate_type: str | None = None) -> Any`

List attestations.

`GET /repos/{owner}/{repo}/attestations/{subject_digest}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_autolinks(owner: str, repo: str) -> Any`

Get all autolinks of a repository.

`GET /repos/{owner}/{repo}/autolinks`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_autolink(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create an autolink reference for a repository.

`POST /repos/{owner}/{repo}/autolinks`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_autolink(owner: str, repo: str, autolink_id: int) -> Any`

Get an autolink reference of a repository.

`GET /repos/{owner}/{repo}/autolinks/{autolink_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_delete_autolink(owner: str, repo: str, autolink_id: int) -> Any`

Delete an autolink reference from a repository.

`DELETE /repos/{owner}/{repo}/autolinks/{autolink_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_check_automated_security_fixes(owner: str, repo: str) -> Any`

Check if Dependabot security updates are enabled for a repository.

`GET /repos/{owner}/{repo}/automated-security-fixes`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_enable_automated_security_fixes(owner: str, repo: str) -> Any`

Enable Dependabot security updates.

`PUT /repos/{owner}/{repo}/automated-security-fixes`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_disable_automated_security_fixes(owner: str, repo: str) -> Any`

Disable Dependabot security updates.

`DELETE /repos/{owner}/{repo}/automated-security-fixes`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_branches(owner: str, repo: str, protected: bool | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List branches.

`GET /repos/{owner}/{repo}/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_branch(owner: str, repo: str, branch: str) -> Any`

Get a branch.

`GET /repos/{owner}/{repo}/branches/{branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_branch_protection(owner: str, repo: str, branch: str) -> Any`

Get branch protection.

`GET /repos/{owner}/{repo}/branches/{branch}/protection`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_branch_protection(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Update branch protection.

`PUT /repos/{owner}/{repo}/branches/{branch}/protection`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_branch_protection(owner: str, repo: str, branch: str) -> Any`

Delete branch protection.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_admin_branch_protection(owner: str, repo: str, branch: str) -> Any`

Get admin branch protection.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_set_admin_branch_protection(owner: str, repo: str, branch: str) -> Any`

Set admin branch protection.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_admin_branch_protection(owner: str, repo: str, branch: str) -> Any`

Delete admin branch protection.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_pull_request_review_protection(owner: str, repo: str, branch: str) -> Any`

Get pull request review protection.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_pull_request_review_protection(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | None = None) -> Any`

Update pull request review protection.

`PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_pull_request_review_protection(owner: str, repo: str, branch: str) -> Any`

Delete pull request review protection.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_commit_signature_protection(owner: str, repo: str, branch: str) -> Any`

Get commit signature protection.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_commit_signature_protection(owner: str, repo: str, branch: str) -> Any`

Create commit signature protection.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_commit_signature_protection(owner: str, repo: str, branch: str) -> Any`

Delete commit signature protection.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_status_checks_protection(owner: str, repo: str, branch: str) -> Any`

Get status checks protection.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_status_check_protection(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | None = None) -> Any`

Update status check protection.

`PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`

- Flags: neither
- A step that uses it is safe: no

### `repos_remove_status_check_protection(owner: str, repo: str, branch: str) -> Any`

Remove status check protection.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_all_status_check_contexts(owner: str, repo: str, branch: str) -> Any`

Get all status check contexts.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_add_status_check_contexts(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Add status check contexts.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`

- Flags: neither
- A step that uses it is safe: no

### `repos_set_status_check_contexts(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Set status check contexts.

`PUT /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_remove_status_check_contexts(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Remove status check contexts.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_access_restrictions(owner: str, repo: str, branch: str) -> Any`

Get access restrictions.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_delete_access_restrictions(owner: str, repo: str, branch: str) -> Any`

Delete access restrictions.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_apps_with_access_to_protected_branch(owner: str, repo: str, branch: str) -> Any`

Get apps with access to the protected branch.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_add_app_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Add app access restrictions.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`

- Flags: neither
- A step that uses it is safe: no

### `repos_set_app_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Set app access restrictions.

`PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_remove_app_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Remove app access restrictions.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_teams_with_access_to_protected_branch(owner: str, repo: str, branch: str) -> Any`

Get teams with access to the protected branch.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_add_team_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Add team access restrictions.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`

- Flags: neither
- A step that uses it is safe: no

### `repos_set_team_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Set team access restrictions.

`PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_remove_team_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any] | list[str] | None = None) -> Any`

Remove team access restrictions.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_users_with_access_to_protected_branch(owner: str, repo: str, branch: str) -> Any`

Get users with access to the protected branch.

`GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_add_user_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Add user access restrictions.

`POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`

- Flags: neither
- A step that uses it is safe: no

### `repos_set_user_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Set user access restrictions.

`PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_remove_user_access_restrictions(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Remove user access restrictions.

`DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_rename_branch(owner: str, repo: str, branch: str, body: dict[str, typing.Any]) -> Any`

Rename a branch.

`POST /repos/{owner}/{repo}/branches/{branch}/rename`

- Flags: neither
- A step that uses it is safe: no

### `repos_codeowners_errors(owner: str, repo: str, ref: str | None = None) -> Any`

List CODEOWNERS errors.

`GET /repos/{owner}/{repo}/codeowners/errors`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_collaborators(owner: str, repo: str, affiliation: str | None = None, permission: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository collaborators.

`GET /repos/{owner}/{repo}/collaborators`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_check_collaborator(owner: str, repo: str, username: str) -> Any`

Check if a user is a repository collaborator.

`GET /repos/{owner}/{repo}/collaborators/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_add_collaborator(owner: str, repo: str, username: str, body: dict[str, typing.Any] | None = None) -> Any`

Add a repository collaborator.

`PUT /repos/{owner}/{repo}/collaborators/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_remove_collaborator(owner: str, repo: str, username: str) -> Any`

Remove a repository collaborator.

`DELETE /repos/{owner}/{repo}/collaborators/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_collaborator_permission_level(owner: str, repo: str, username: str) -> Any`

Get repository permissions for a user.

`GET /repos/{owner}/{repo}/collaborators/{username}/permission`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_commit_comments_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List commit comments for a repository.

`GET /repos/{owner}/{repo}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_commit_comment(owner: str, repo: str, comment_id: int) -> Any`

Get a commit comment.

`GET /repos/{owner}/{repo}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_commit_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a commit comment.

`PATCH /repos/{owner}/{repo}/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_commit_comment(owner: str, repo: str, comment_id: int) -> Any`

Delete a commit comment.

`DELETE /repos/{owner}/{repo}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_commits(owner: str, repo: str, sha: str | None = None, path: str | None = None, author: str | None = None, committer: str | None = None, since: str | None = None, until: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List commits.

`GET /repos/{owner}/{repo}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_branches_for_head_commit(owner: str, repo: str, commit_sha: str) -> Any`

List branches for HEAD commit.

`GET /repos/{owner}/{repo}/commits/{commit_sha}/branches-where-head`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_comments_for_commit(owner: str, repo: str, commit_sha: str, per_page: int | None = None, page: int | None = None) -> Any`

List commit comments.

`GET /repos/{owner}/{repo}/commits/{commit_sha}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_commit_comment(owner: str, repo: str, commit_sha: str, body: dict[str, typing.Any]) -> Any`

Create a commit comment.

`POST /repos/{owner}/{repo}/commits/{commit_sha}/comments`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_pull_requests_associated_with_commit(owner: str, repo: str, commit_sha: str, per_page: int | None = None, page: int | None = None) -> Any`

List pull requests associated with a commit.

`GET /repos/{owner}/{repo}/commits/{commit_sha}/pulls`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_commit(owner: str, repo: str, ref: str, page: int | None = None, per_page: int | None = None) -> Any`

Get a commit.

`GET /repos/{owner}/{repo}/commits/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_combined_status_for_ref(owner: str, repo: str, ref: str, per_page: int | None = None, page: int | None = None) -> Any`

Get the combined status for a specific reference.

`GET /repos/{owner}/{repo}/commits/{ref}/status`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_commit_statuses_for_ref(owner: str, repo: str, ref: str, per_page: int | None = None, page: int | None = None) -> Any`

List commit statuses for a reference.

`GET /repos/{owner}/{repo}/commits/{ref}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_community_profile_metrics(owner: str, repo: str) -> Any`

Get community profile metrics.

`GET /repos/{owner}/{repo}/community/profile`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_compare_commits(owner: str, repo: str, basehead: str, page: int | None = None, per_page: int | None = None) -> Any`

Compare two commits.

`GET /repos/{owner}/{repo}/compare/{basehead}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_content(owner: str, repo: str, path: str, ref: str | None = None, body: Any = None) -> Any`

Get repository content.

`GET /repos/{owner}/{repo}/contents/{path}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_or_update_file_contents(owner: str, repo: str, path: str, body: dict[str, typing.Any]) -> Any`

Create or update file contents.

`PUT /repos/{owner}/{repo}/contents/{path}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_file(owner: str, repo: str, path: str, body: dict[str, typing.Any]) -> Any`

Delete a file.

`DELETE /repos/{owner}/{repo}/contents/{path}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_contributors(owner: str, repo: str, anon: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository contributors.

`GET /repos/{owner}/{repo}/contributors`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_deployments(owner: str, repo: str, sha: str | None = None, ref: str | None = None, task: str | None = None, environment: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List deployments.

`GET /repos/{owner}/{repo}/deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_deployment(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a deployment.

`POST /repos/{owner}/{repo}/deployments`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_deployment(owner: str, repo: str, deployment_id: int) -> Any`

Get a deployment.

`GET /repos/{owner}/{repo}/deployments/{deployment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_delete_deployment(owner: str, repo: str, deployment_id: int) -> Any`

Delete a deployment.

`DELETE /repos/{owner}/{repo}/deployments/{deployment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_deployment_statuses(owner: str, repo: str, deployment_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List deployment statuses.

`GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_deployment_status(owner: str, repo: str, deployment_id: int, body: dict[str, typing.Any]) -> Any`

Create a deployment status.

`POST /repos/{owner}/{repo}/deployments/{deployment_id}/statuses`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_deployment_status(owner: str, repo: str, deployment_id: int, status_id: int) -> Any`

Get a deployment status.

`GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses/{status_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_dispatch_event(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository dispatch event.

`POST /repos/{owner}/{repo}/dispatches`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_all_environments(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List environments.

`GET /repos/{owner}/{repo}/environments`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_environment(owner: str, repo: str, environment_name: str) -> Any`

Get an environment.

`GET /repos/{owner}/{repo}/environments/{environment_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_or_update_environment(owner: str, repo: str, environment_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Create or update an environment.

`PUT /repos/{owner}/{repo}/environments/{environment_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_an_environment(owner: str, repo: str, environment_name: str) -> Any`

Delete an environment.

`DELETE /repos/{owner}/{repo}/environments/{environment_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_deployment_branch_policies(owner: str, repo: str, environment_name: str, per_page: int | None = None, page: int | None = None) -> Any`

List deployment branch policies.

`GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_deployment_branch_policy(owner: str, repo: str, environment_name: str, body: dict[str, typing.Any]) -> Any`

Create a deployment branch policy.

`POST /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_deployment_branch_policy(owner: str, repo: str, environment_name: str, branch_policy_id: int) -> Any`

Get a deployment branch policy.

`GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_deployment_branch_policy(owner: str, repo: str, environment_name: str, branch_policy_id: int, body: dict[str, typing.Any]) -> Any`

Update a deployment branch policy.

`PUT /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_deployment_branch_policy(owner: str, repo: str, environment_name: str, branch_policy_id: int) -> Any`

Delete a deployment branch policy.

`DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_all_deployment_protection_rules(owner: str, repo: str, environment_name: str) -> Any`

Get all deployment protection rules for an environment.

`GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_deployment_protection_rule(owner: str, repo: str, environment_name: str, body: dict[str, typing.Any]) -> Any`

Create a custom deployment protection rule on an environment.

`POST /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_custom_deployment_rule_integrations(owner: str, repo: str, environment_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List custom deployment rule integrations available for an environment.

`GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/apps`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_custom_deployment_protection_rule(owner: str, repo: str, environment_name: str, protection_rule_id: int) -> Any`

Get a custom deployment protection rule.

`GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_disable_deployment_protection_rule(owner: str, repo: str, environment_name: str, protection_rule_id: int) -> Any`

Disable a custom protection rule for an environment.

`DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_forks(owner: str, repo: str, sort: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List forks.

`GET /repos/{owner}/{repo}/forks`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_fork(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a fork.

`POST /repos/{owner}/{repo}/forks`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_hash_algorithm(owner: str, repo: str) -> Any`

Get the hash algorithm for a repository.

`GET /repos/{owner}/{repo}/hash-algorithm`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_webhooks(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository webhooks.

`GET /repos/{owner}/{repo}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_webhook(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository webhook.

`POST /repos/{owner}/{repo}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_webhook(owner: str, repo: str, hook_id: int) -> Any`

Get a repository webhook.

`GET /repos/{owner}/{repo}/hooks/{hook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_webhook(owner: str, repo: str, hook_id: int, body: dict[str, typing.Any]) -> Any`

Update a repository webhook.

`PATCH /repos/{owner}/{repo}/hooks/{hook_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_webhook(owner: str, repo: str, hook_id: int) -> Any`

Delete a repository webhook.

`DELETE /repos/{owner}/{repo}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_webhook_config_for_repo(owner: str, repo: str, hook_id: int) -> Any`

Get a webhook configuration for a repository.

`GET /repos/{owner}/{repo}/hooks/{hook_id}/config`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_webhook_config_for_repo(owner: str, repo: str, hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a webhook configuration for a repository.

`PATCH /repos/{owner}/{repo}/hooks/{hook_id}/config`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_webhook_deliveries(owner: str, repo: str, hook_id: int, per_page: int | None = None, cursor: str | None = None, status: str | None = None) -> Any`

List deliveries for a repository webhook.

`GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_webhook_delivery(owner: str, repo: str, hook_id: int, delivery_id: int) -> Any`

Get a delivery for a repository webhook.

`GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_redeliver_webhook_delivery(owner: str, repo: str, hook_id: int, delivery_id: int) -> Any`

Redeliver a delivery for a repository webhook.

`POST /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}/attempts`

- Flags: neither
- A step that uses it is safe: no

### `repos_ping_webhook(owner: str, repo: str, hook_id: int) -> Any`

Ping a repository webhook.

`POST /repos/{owner}/{repo}/hooks/{hook_id}/pings`

- Flags: neither
- A step that uses it is safe: no

### `repos_test_push_webhook(owner: str, repo: str, hook_id: int) -> Any`

Test the push repository webhook.

`POST /repos/{owner}/{repo}/hooks/{hook_id}/tests`

- Flags: neither
- A step that uses it is safe: no

### `repos_check_immutable_releases(owner: str, repo: str) -> Any`

Check if immutable releases are enabled for a repository.

`GET /repos/{owner}/{repo}/immutable-releases`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_enable_immutable_releases(owner: str, repo: str) -> Any`

Enable immutable releases.

`PUT /repos/{owner}/{repo}/immutable-releases`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_disable_immutable_releases(owner: str, repo: str) -> Any`

Disable immutable releases.

`DELETE /repos/{owner}/{repo}/immutable-releases`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_invitations(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository invitations.

`GET /repos/{owner}/{repo}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_invitation(owner: str, repo: str, invitation_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a repository invitation.

`PATCH /repos/{owner}/{repo}/invitations/{invitation_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_invitation(owner: str, repo: str, invitation_id: int) -> Any`

Delete a repository invitation.

`DELETE /repos/{owner}/{repo}/invitations/{invitation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_issue_types(owner: str, repo: str) -> Any`

List issue types for a repository.

`GET /repos/{owner}/{repo}/issue-types`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_deploy_keys(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List deploy keys.

`GET /repos/{owner}/{repo}/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_deploy_key(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a deploy key.

`POST /repos/{owner}/{repo}/keys`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_deploy_key(owner: str, repo: str, key_id: int) -> Any`

Get a deploy key.

`GET /repos/{owner}/{repo}/keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_delete_deploy_key(owner: str, repo: str, key_id: int) -> Any`

Delete a deploy key.

`DELETE /repos/{owner}/{repo}/keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_languages(owner: str, repo: str) -> Any`

List repository languages.

`GET /repos/{owner}/{repo}/languages`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_merge_upstream(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Sync a fork branch with the upstream repository.

`POST /repos/{owner}/{repo}/merge-upstream`

- Flags: neither
- A step that uses it is safe: no

### `repos_merge(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Merge a branch.

`POST /repos/{owner}/{repo}/merges`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_pages(owner: str, repo: str) -> Any`

Get a GitHub Pages site.

`GET /repos/{owner}/{repo}/pages`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_pages_site(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a GitHub Pages site.

`POST /repos/{owner}/{repo}/pages`

- Flags: neither
- A step that uses it is safe: no

### `repos_update_information_about_pages_site(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update information about a GitHub Pages site.

`PUT /repos/{owner}/{repo}/pages`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_pages_site(owner: str, repo: str) -> Any`

Delete a GitHub Pages site.

`DELETE /repos/{owner}/{repo}/pages`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_pages_builds(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List GitHub Pages builds.

`GET /repos/{owner}/{repo}/pages/builds`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_request_pages_build(owner: str, repo: str) -> Any`

Request a GitHub Pages build.

`POST /repos/{owner}/{repo}/pages/builds`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_latest_pages_build(owner: str, repo: str) -> Any`

Get latest Pages build.

`GET /repos/{owner}/{repo}/pages/builds/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_pages_build(owner: str, repo: str, build_id: int) -> Any`

Get GitHub Pages build.

`GET /repos/{owner}/{repo}/pages/builds/{build_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_pages_deployment(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a GitHub Pages deployment.

`POST /repos/{owner}/{repo}/pages/deployments`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_pages_deployment(owner: str, repo: str, pages_deployment_id: int | str) -> Any`

Get the status of a GitHub Pages deployment.

`GET /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_cancel_pages_deployment(owner: str, repo: str, pages_deployment_id: int | str) -> Any`

Cancel a GitHub Pages deployment.

`POST /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_pages_health_check(owner: str, repo: str) -> Any`

Get a DNS health check for GitHub Pages.

`GET /repos/{owner}/{repo}/pages/health`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_planning_statuses(owner: str, repo: str) -> Any`

List planning statuses for a repository.

`GET /repos/{owner}/{repo}/planning-statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_check_private_vulnerability_reporting(owner: str, repo: str) -> Any`

Check if private vulnerability reporting is enabled for a repository.

`GET /repos/{owner}/{repo}/private-vulnerability-reporting`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_enable_private_vulnerability_reporting(owner: str, repo: str) -> Any`

Enable private vulnerability reporting for a repository.

`PUT /repos/{owner}/{repo}/private-vulnerability-reporting`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_disable_private_vulnerability_reporting(owner: str, repo: str) -> Any`

Disable private vulnerability reporting for a repository.

`DELETE /repos/{owner}/{repo}/private-vulnerability-reporting`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_custom_properties_for_repos_get_repository_values(owner: str, repo: str) -> Any`

Get all custom property values for a repository.

`GET /repos/{owner}/{repo}/properties/values`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_custom_properties_for_repos_create_or_update_repository_values(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create or update custom property values for a repository.

`PATCH /repos/{owner}/{repo}/properties/values`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_readme(owner: str, repo: str, ref: str | None = None) -> Any`

Get a repository README.

`GET /repos/{owner}/{repo}/readme`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_readme_in_directory(owner: str, repo: str, dir: str, ref: str | None = None) -> Any`

Get a repository README for a directory.

`GET /repos/{owner}/{repo}/readme/{dir}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_releases(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List releases.

`GET /repos/{owner}/{repo}/releases`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_release(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a release.

`POST /repos/{owner}/{repo}/releases`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_release_asset(owner: str, repo: str, asset_id: int) -> Any`

Get a release asset.

`GET /repos/{owner}/{repo}/releases/assets/{asset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_release_asset(owner: str, repo: str, asset_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a release asset.

`PATCH /repos/{owner}/{repo}/releases/assets/{asset_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_release_asset(owner: str, repo: str, asset_id: int) -> Any`

Delete a release asset.

`DELETE /repos/{owner}/{repo}/releases/assets/{asset_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_generate_release_notes(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Generate release notes content for a release.

`POST /repos/{owner}/{repo}/releases/generate-notes`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_latest_release(owner: str, repo: str) -> Any`

Get the latest release.

`GET /repos/{owner}/{repo}/releases/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_release_by_tag(owner: str, repo: str, tag: str) -> Any`

Get a release by tag name.

`GET /repos/{owner}/{repo}/releases/tags/{tag}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_release(owner: str, repo: str, release_id: int) -> Any`

Get a release.

`GET /repos/{owner}/{repo}/releases/{release_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_release(owner: str, repo: str, release_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a release.

`PATCH /repos/{owner}/{repo}/releases/{release_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_delete_release(owner: str, repo: str, release_id: int) -> Any`

Delete a release.

`DELETE /repos/{owner}/{repo}/releases/{release_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_release_assets(owner: str, repo: str, release_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List release assets.

`GET /repos/{owner}/{repo}/releases/{release_id}/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_upload_release_asset(owner: str, repo: str, release_id: int, name: str, label: str | None = None, body: bytes | str | None = None) -> Any`

Upload a release asset.

`POST /repos/{owner}/{repo}/releases/{release_id}/assets`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_branch_rules(owner: str, repo: str, branch: str, per_page: int | None = None, page: int | None = None) -> Any`

Get rules for a branch.

`GET /repos/{owner}/{repo}/rules/branches/{branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_repo_rulesets(owner: str, repo: str, per_page: int | None = None, page: int | None = None, includes_parents: bool | None = None, targets: str | None = None) -> Any`

Get all repository rulesets.

`GET /repos/{owner}/{repo}/rulesets`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_repo_ruleset(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository ruleset.

`POST /repos/{owner}/{repo}/rulesets`

- Flags: neither
- A step that uses it is safe: no

### `repos_get_repo_rule_suites(owner: str, repo: str, ref: str | None = None, time_period: str | None = None, actor_name: str | None = None, rule_suite_result: str | None = None, evaluate_status: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository rule suites.

`GET /repos/{owner}/{repo}/rulesets/rule-suites`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_repo_rule_suite(owner: str, repo: str, rule_suite_id: int, include_metadata: bool | None = None) -> Any`

Get a repository rule suite.

`GET /repos/{owner}/{repo}/rulesets/rule-suites/{rule_suite_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_repo_ruleset(owner: str, repo: str, ruleset_id: int, includes_parents: bool | None = None) -> Any`

Get a repository ruleset.

`GET /repos/{owner}/{repo}/rulesets/{ruleset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_update_repo_ruleset(owner: str, repo: str, ruleset_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a repository ruleset.

`PUT /repos/{owner}/{repo}/rulesets/{ruleset_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_delete_repo_ruleset(owner: str, repo: str, ruleset_id: int) -> Any`

Delete a repository ruleset.

`DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_repo_ruleset_history(owner: str, repo: str, ruleset_id: int, per_page: int | None = None, page: int | None = None) -> Any`

Get repository ruleset history.

`GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_repo_ruleset_version(owner: str, repo: str, ruleset_id: int, version_id: int) -> Any`

Get repository ruleset version.

`GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history/{version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_code_frequency_stats(owner: str, repo: str) -> Any`

Get the weekly commit activity.

`GET /repos/{owner}/{repo}/stats/code_frequency`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_commit_activity_stats(owner: str, repo: str) -> Any`

Get the last year of commit activity.

`GET /repos/{owner}/{repo}/stats/commit_activity`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_contributors_stats(owner: str, repo: str) -> Any`

Get all contributor commit activity.

`GET /repos/{owner}/{repo}/stats/contributors`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_participation_stats(owner: str, repo: str) -> Any`

Get the weekly commit count.

`GET /repos/{owner}/{repo}/stats/participation`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_punch_card_stats(owner: str, repo: str) -> Any`

Get the hourly commit count for each day.

`GET /repos/{owner}/{repo}/stats/punch_card`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_commit_status(owner: str, repo: str, sha: str, body: dict[str, typing.Any]) -> Any`

Create a commit status.

`POST /repos/{owner}/{repo}/statuses/{sha}`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_tags(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository tags.

`GET /repos/{owner}/{repo}/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_download_tarball_archive(owner: str, repo: str, ref: str) -> Any`

Download a repository archive (tar).

`GET /repos/{owner}/{repo}/tarball/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_teams(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository teams.

`GET /repos/{owner}/{repo}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_all_topics(owner: str, repo: str, page: int | None = None, per_page: int | None = None) -> Any`

Get all repository topics.

`GET /repos/{owner}/{repo}/topics`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_replace_all_topics(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Replace all repository topics.

`PUT /repos/{owner}/{repo}/topics`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_get_clones(owner: str, repo: str, per: str | None = None) -> Any`

Get repository clones.

`GET /repos/{owner}/{repo}/traffic/clones`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_top_paths(owner: str, repo: str) -> Any`

Get top referral paths.

`GET /repos/{owner}/{repo}/traffic/popular/paths`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_top_referrers(owner: str, repo: str) -> Any`

Get top referral sources.

`GET /repos/{owner}/{repo}/traffic/popular/referrers`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_get_views(owner: str, repo: str, per: str | None = None) -> Any`

Get page views.

`GET /repos/{owner}/{repo}/traffic/views`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_transfer(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Transfer a repository.

`POST /repos/{owner}/{repo}/transfer`

- Flags: neither
- A step that uses it is safe: no

### `repos_check_vulnerability_alerts(owner: str, repo: str) -> Any`

Check if vulnerability alerts are enabled for a repository.

`GET /repos/{owner}/{repo}/vulnerability-alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_enable_vulnerability_alerts(owner: str, repo: str) -> Any`

Enable vulnerability alerts.

`PUT /repos/{owner}/{repo}/vulnerability-alerts`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_disable_vulnerability_alerts(owner: str, repo: str) -> Any`

Disable vulnerability alerts.

`DELETE /repos/{owner}/{repo}/vulnerability-alerts`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_download_zipball_archive(owner: str, repo: str, ref: str) -> Any`

Download a repository archive (zip).

`GET /repos/{owner}/{repo}/zipball/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_using_template(template_owner: str, template_repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository using a template.

`POST /repos/{template_owner}/{template_repo}/generate`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_public(since: int | None = None) -> Any`

List public repositories.

`GET /repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_list_for_authenticated_user(visibility: str | None = None, affiliation: str | None = None, type: str | None = None, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None, since: str | None = None, before: str | None = None) -> Any`

List repositories for the authenticated user.

`GET /user/repos`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_create_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create a repository for the authenticated user.

`POST /user/repos`

- Flags: neither
- A step that uses it is safe: no

### `repos_list_invitations_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List repository invitations for the authenticated user.

`GET /user/repository_invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `repos_accept_invitation_for_authenticated_user(invitation_id: int) -> Any`

Accept a repository invitation.

`PATCH /user/repository_invitations/{invitation_id}`

- Flags: neither
- A step that uses it is safe: no

### `repos_decline_invitation_for_authenticated_user(invitation_id: int) -> Any`

Decline a repository invitation.

`DELETE /user/repository_invitations/{invitation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repos_list_for_user(username: str, type: str | None = None, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repositories for a user.

`GET /users/{username}/repos`

- Flags: read-only
- A step that uses it is safe: yes
