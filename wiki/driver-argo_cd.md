# Driver `argo_cd`

Consolidate Services.

Package `skein-drivers-argo-cd` · interface 1

## About

103 operations, by tag, and a raw call for each method:

- AccountService: account_service_list_accounts, account_service_can_i,
  account_service_update_password, account_service_get_account,
  account_service_create_token, account_service_delete_token
- ApplicationService: application_service_list, application_service_create,
  application_service_get_manifests_with_files, application_service_server_side_diff,
  application_service_update, application_service_managed_resources,
  application_service_resource_tree, application_service_get,
  application_service_delete, application_service_patch,
  application_service_list_resource_events, application_service_list_links,
  application_service_pod_logs2, application_service_get_manifests,
  application_service_terminate_operation, application_service_pod_logs,
  application_service_get_resource, application_service_patch_resource,
  application_service_delete_resource, application_service_list_resource_actions,
  application_service_run_resource_action, application_service_run_resource_action_v2,
  application_service_list_resource_links, application_service_revision_chart_details,
  application_service_revision_metadata, application_service_get_oci_metadata,
  application_service_rollback, application_service_update_spec,
  application_service_sync, application_service_get_application_sync_windows
- ApplicationSetService: application_set_service_list, application_set_service_create,
  application_set_service_generate, application_set_service_get,
  application_set_service_delete, application_set_service_list_resource_events,
  application_set_service_resource_tree
- CertificateService: certificate_service_list_certificates,
  certificate_service_create_certificate, certificate_service_delete_certificate
- ClusterService: cluster_service_list, cluster_service_create, cluster_service_get,
  cluster_service_update, cluster_service_delete, cluster_service_invalidate_cache,
  cluster_service_rotate_auth
- GPGKeyService: gpg_key_service_list, gpg_key_service_create, gpg_key_service_delete,
  gpg_key_service_get
- NotificationService: notification_service_list_services,
  notification_service_list_templates, notification_service_list_triggers
- ProjectService: project_service_list, project_service_create, project_service_get,
  project_service_delete, project_service_get_detailed_project,
  project_service_list_events, project_service_get_global_projects,
  project_service_list_links, project_service_get_sync_windows_state,
  project_service_update, project_service_create_token, project_service_delete_token
- RepoCredsService: repo_creds_service_list_repository_credentials,
  repo_creds_service_create_repository_credentials,
  repo_creds_service_update_repository_credentials,
  repo_creds_service_delete_repository_credentials,
  repo_creds_service_list_write_repository_credentials,
  repo_creds_service_create_write_repository_credentials,
  repo_creds_service_update_write_repository_credentials,
  repo_creds_service_delete_write_repository_credentials
- RepositoryService: repository_service_list_repositories,
  repository_service_create_repository, repository_service_update_repository,
  repository_service_get, repository_service_delete_repository,
  repository_service_list_apps, repository_service_get_helm_charts,
  repository_service_list_oci_tags, repository_service_list_refs,
  repository_service_validate_access, repository_service_get_app_details,
  repository_service_list_write_repositories,
  repository_service_create_write_repository,
  repository_service_update_write_repository, repository_service_get_write,
  repository_service_delete_write_repository, repository_service_validate_write_access
- SessionService: session_service_create, session_service_delete,
  session_service_get_user_info
- SettingsService: settings_service_get, settings_service_get_plugins
- VersionService: version_service_version

## Capabilities

### `account_service_list_accounts() -> Any`

ListAccounts returns the list of accounts.

`GET /api/v1/account`

- Flags: read-only
- A step that uses it is safe: yes

### `account_service_can_i(resource: str, action: str, subresource: str) -> Any`

CanI checks if the current account has permission to perform an action.

`GET /api/v1/account/can-i/{resource}/{action}/{subresource}`

- Flags: read-only
- A step that uses it is safe: yes

### `account_service_update_password(body: dict[str, typing.Any]) -> Any`

UpdatePassword updates an account's password to a new value.

`PUT /api/v1/account/password`

- Flags: idempotent
- A step that uses it is safe: yes

### `account_service_get_account(name: str) -> Any`

GetAccount returns an account.

`GET /api/v1/account/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `account_service_create_token(name: str, body: dict[str, typing.Any]) -> Any`

CreateToken creates a token.

`POST /api/v1/account/{name}/token`

- Flags: neither
- A step that uses it is safe: no

### `account_service_delete_token(name: str, id: str) -> Any`

DeleteToken deletes a token.

`DELETE /api/v1/account/{name}/token/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `application_service_list(name: str | None = None, refresh: str | None = None, projects: list[str] | None = None, resource_version: str | None = None, selector: str | None = None, repo: str | None = None, app_namespace: str | None = None, project: list[str] | None = None, names: list[str] | None = None) -> Any`

List returns list of applications.

`GET /api/v1/applications`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_create(body: dict[str, typing.Any], upsert: bool | None = None, validate: bool | None = None) -> Any`

Create creates an application.

`POST /api/v1/applications`

- Flags: neither
- A step that uses it is safe: no

### `application_service_get_manifests_with_files(body: dict[str, typing.Any]) -> Any`

GetManifestsWithFiles returns application manifests using provided files to generate them.

`POST /api/v1/applications/manifestsWithFiles`

- Flags: neither
- A step that uses it is safe: no

### `application_service_server_side_diff(app_name: str, app_namespace: str | None = None, project: str | None = None, target_manifests: list[str] | None = None) -> Any`

ServerSideDiff performs server-side diff calculation using dry-run apply.

`GET /api/v1/applications/{appName}/server-side-diff`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_update(application_metadata_name: str, body: dict[str, typing.Any], validate: bool | None = None, project: str | None = None) -> Any`

Update updates an application.

`PUT /api/v1/applications/{application.metadata.name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `application_service_managed_resources(application_name: str, namespace: str | None = None, name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

ManagedResources returns list of managed resources.

`GET /api/v1/applications/{applicationName}/managed-resources`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_resource_tree(application_name: str, namespace: str | None = None, name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

ResourceTree returns resource tree.

`GET /api/v1/applications/{applicationName}/resource-tree`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_get(name: str, refresh: str | None = None, projects: list[str] | None = None, resource_version: str | None = None, selector: str | None = None, repo: str | None = None, app_namespace: str | None = None, project: list[str] | None = None, names: list[str] | None = None) -> Any`

Get returns an application by name.

`GET /api/v1/applications/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_delete(name: str, cascade: bool | None = None, propagation_policy: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

Delete deletes an application.

`DELETE /api/v1/applications/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `application_service_patch(name: str, body: dict[str, typing.Any]) -> Any`

Patch patch an application.

`PATCH /api/v1/applications/{name}`

- Flags: neither
- A step that uses it is safe: no

### `application_service_list_resource_events(name: str, resource_namespace: str | None = None, resource_name: str | None = None, resource_uid: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

ListResourceEvents returns a list of event resources.

`GET /api/v1/applications/{name}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_list_links(name: str, namespace: str | None = None, project: str | None = None) -> Any`

ListLinks returns the list of all application deep links.

`GET /api/v1/applications/{name}/links`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_pod_logs2(name: str, namespace: str | None = None, pod_name: str | None = None, container: str | None = None, since_seconds: str | None = None, since_time_seconds: str | None = None, since_time_nanos: int | None = None, tail_lines: str | None = None, follow: bool | None = None, until_time: str | None = None, filter: str | None = None, kind: str | None = None, group: str | None = None, resource_name: str | None = None, previous: bool | None = None, app_namespace: str | None = None, project: str | None = None, match_case: bool | None = None) -> Any`

PodLogs returns stream of log entries for the specified pod. Pod.

`GET /api/v1/applications/{name}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_get_manifests(name: str, revision: str | None = None, app_namespace: str | None = None, project: str | None = None, source_positions: list[str] | None = None, revisions: list[str] | None = None, no_cache: bool | None = None) -> Any`

GetManifests returns application manifests.

`GET /api/v1/applications/{name}/manifests`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_terminate_operation(name: str, app_namespace: str | None = None, project: str | None = None) -> Any`

TerminateOperation terminates the currently running operation.

`DELETE /api/v1/applications/{name}/operation`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `application_service_pod_logs(name: str, pod_name: str, namespace: str | None = None, container: str | None = None, since_seconds: str | None = None, since_time_seconds: str | None = None, since_time_nanos: int | None = None, tail_lines: str | None = None, follow: bool | None = None, until_time: str | None = None, filter: str | None = None, kind: str | None = None, group: str | None = None, resource_name: str | None = None, previous: bool | None = None, app_namespace: str | None = None, project: str | None = None, match_case: bool | None = None) -> Any`

PodLogs returns stream of log entries for the specified pod. Pod.

`GET /api/v1/applications/{name}/pods/{podName}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_get_resource(name: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

GetResource returns single application resource.

`GET /api/v1/applications/{name}/resource`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_patch_resource(name: str, body: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, patch_type: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

PatchResource patch single application resource.

`POST /api/v1/applications/{name}/resource`

- Flags: neither
- A step that uses it is safe: no

### `application_service_delete_resource(name: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, force: bool | None = None, orphan: bool | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

DeleteResource deletes a single application resource.

`DELETE /api/v1/applications/{name}/resource`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `application_service_list_resource_actions(name: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

ListResourceActions returns list of resource actions.

`GET /api/v1/applications/{name}/resource/actions`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_run_resource_action(name: str, body: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

RunResourceAction runs a resource action.

`POST /api/v1/applications/{name}/resource/actions`

- Flags: neither
- A step that uses it is safe: no

### `application_service_run_resource_action_v2(name: str, body: dict[str, typing.Any]) -> Any`

RunResourceActionV2 runs a resource action with parameters.

`POST /api/v1/applications/{name}/resource/actions/v2`

- Flags: neither
- A step that uses it is safe: no

### `application_service_list_resource_links(name: str, namespace: str | None = None, resource_name: str | None = None, version: str | None = None, group: str | None = None, kind: str | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

ListResourceLinks returns the list of all resource deep links.

`GET /api/v1/applications/{name}/resource/links`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_revision_chart_details(name: str, revision: str, app_namespace: str | None = None, project: str | None = None, source_index: int | None = None, version_id: int | None = None) -> Any`

Get the chart metadata (description, maintainers, home) for a specific revision of the application.

`GET /api/v1/applications/{name}/revisions/{revision}/chartdetails`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_revision_metadata(name: str, revision: str, app_namespace: str | None = None, project: str | None = None, source_index: int | None = None, version_id: int | None = None) -> Any`

Get the meta-data (author, date, tags, message) for a specific revision of the application.

`GET /api/v1/applications/{name}/revisions/{revision}/metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_get_oci_metadata(name: str, revision: str, app_namespace: str | None = None, project: str | None = None, source_index: int | None = None, version_id: int | None = None) -> Any`

Get the chart metadata (description, maintainers, home) for a specific revision of the application.

`GET /api/v1/applications/{name}/revisions/{revision}/ocimetadata`

- Flags: read-only
- A step that uses it is safe: yes

### `application_service_rollback(name: str, body: dict[str, typing.Any]) -> Any`

Rollback syncs an application to its target state.

`POST /api/v1/applications/{name}/rollback`

- Flags: neither
- A step that uses it is safe: no

### `application_service_update_spec(name: str, body: dict[str, typing.Any], validate: bool | None = None, app_namespace: str | None = None, project: str | None = None) -> Any`

UpdateSpec updates an application spec.

`PUT /api/v1/applications/{name}/spec`

- Flags: idempotent
- A step that uses it is safe: yes

### `application_service_sync(name: str, body: dict[str, typing.Any]) -> Any`

Sync syncs an application to its target state.

`POST /api/v1/applications/{name}/sync`

- Flags: neither
- A step that uses it is safe: no

### `application_service_get_application_sync_windows(name: str, app_namespace: str | None = None, project: str | None = None) -> Any`

Get returns sync windows of the application.

`GET /api/v1/applications/{name}/syncwindows`

- Flags: read-only
- A step that uses it is safe: yes

### `application_set_service_list(projects: list[str] | None = None, selector: str | None = None, appset_namespace: str | None = None) -> Any`

List returns list of applicationset.

`GET /api/v1/applicationsets`

- Flags: read-only
- A step that uses it is safe: yes

### `application_set_service_create(body: dict[str, typing.Any], upsert: bool | None = None, dry_run: bool | None = None) -> Any`

Create creates an applicationset.

`POST /api/v1/applicationsets`

- Flags: neither
- A step that uses it is safe: no

### `application_set_service_generate(body: dict[str, typing.Any]) -> Any`

Generate generates.

`POST /api/v1/applicationsets/generate`

- Flags: neither
- A step that uses it is safe: no

### `application_set_service_get(name: str, appset_namespace: str | None = None) -> Any`

Get returns an applicationset by name.

`GET /api/v1/applicationsets/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `application_set_service_delete(name: str, appset_namespace: str | None = None) -> Any`

Delete deletes an application set.

`DELETE /api/v1/applicationsets/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `application_set_service_list_resource_events(name: str, appset_namespace: str | None = None) -> Any`

ListResourceEvents returns a list of event resources.

`GET /api/v1/applicationsets/{name}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `application_set_service_resource_tree(name: str, appset_namespace: str | None = None) -> Any`

ResourceTree returns resource tree.

`GET /api/v1/applicationsets/{name}/resource-tree`

- Flags: read-only
- A step that uses it is safe: yes

### `certificate_service_list_certificates(host_name_pattern: str | None = None, cert_type: str | None = None, cert_sub_type: str | None = None) -> Any`

List all available repository certificates.

`GET /api/v1/certificates`

- Flags: read-only
- A step that uses it is safe: yes

### `certificate_service_create_certificate(body: dict[str, typing.Any], upsert: bool | None = None) -> Any`

Creates repository certificates on the server.

`POST /api/v1/certificates`

- Flags: neither
- A step that uses it is safe: no

### `certificate_service_delete_certificate(host_name_pattern: str | None = None, cert_type: str | None = None, cert_sub_type: str | None = None) -> Any`

Delete the certificates that match the RepositoryCertificateQuery.

`DELETE /api/v1/certificates`

- Flags: idempotent
- A step that uses it is safe: yes

### `cluster_service_list(server: str | None = None, name: str | None = None, id_type: str | None = None, id_value: str | None = None) -> Any`

List returns list of clusters.

`GET /api/v1/clusters`

- Flags: read-only
- A step that uses it is safe: yes

### `cluster_service_create(body: dict[str, typing.Any], upsert: bool | None = None) -> Any`

Create creates a cluster.

`POST /api/v1/clusters`

- Flags: neither
- A step that uses it is safe: no

### `cluster_service_get(id_value: str, server: str | None = None, name: str | None = None, id_type: str | None = None) -> Any`

Get returns a cluster by server address.

`GET /api/v1/clusters/{id.value}`

- Flags: read-only
- A step that uses it is safe: yes

### `cluster_service_update(id_value: str, body: dict[str, typing.Any], updated_fields: list[str] | None = None, id_type: str | None = None) -> Any`

Update updates a cluster.

`PUT /api/v1/clusters/{id.value}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cluster_service_delete(id_value: str, server: str | None = None, name: str | None = None, id_type: str | None = None) -> Any`

Delete deletes a cluster.

`DELETE /api/v1/clusters/{id.value}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cluster_service_invalidate_cache(id_value: str) -> Any`

InvalidateCache invalidates cluster cache.

`POST /api/v1/clusters/{id.value}/invalidate-cache`

- Flags: neither
- A step that uses it is safe: no

### `cluster_service_rotate_auth(id_value: str) -> Any`

RotateAuth rotates the bearer token used for a cluster.

`POST /api/v1/clusters/{id.value}/rotate-auth`

- Flags: neither
- A step that uses it is safe: no

### `gpg_key_service_list(key_id: str | None = None) -> Any`

List all available repository certificates.

`GET /api/v1/gpgkeys`

- Flags: read-only
- A step that uses it is safe: yes

### `gpg_key_service_create(body: dict[str, typing.Any], upsert: bool | None = None) -> Any`

Create one or more GPG public keys in the server's configuration.

`POST /api/v1/gpgkeys`

- Flags: neither
- A step that uses it is safe: no

### `gpg_key_service_delete(key_id: str | None = None) -> Any`

Delete specified GPG public key from the server's configuration.

`DELETE /api/v1/gpgkeys`

- Flags: idempotent
- A step that uses it is safe: yes

### `gpg_key_service_get(key_id: str) -> Any`

Get information about specified GPG public key from the server.

`GET /api/v1/gpgkeys/{keyID}`

- Flags: read-only
- A step that uses it is safe: yes

### `notification_service_list_services() -> Any`

List returns list of services.

`GET /api/v1/notifications/services`

- Flags: read-only
- A step that uses it is safe: yes

### `notification_service_list_templates() -> Any`

List returns list of templates.

`GET /api/v1/notifications/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `notification_service_list_triggers() -> Any`

List returns list of triggers.

`GET /api/v1/notifications/triggers`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_list(name: str | None = None) -> Any`

List returns list of projects.

`GET /api/v1/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_create(body: dict[str, typing.Any]) -> Any`

Create a new project.

`POST /api/v1/projects`

- Flags: neither
- A step that uses it is safe: no

### `project_service_get(name: str) -> Any`

Get returns a project by name.

`GET /api/v1/projects/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_delete(name: str) -> Any`

Delete deletes a project.

`DELETE /api/v1/projects/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `project_service_get_detailed_project(name: str) -> Any`

GetDetailedProject returns a project that include project, global project and scoped resources by name.

`GET /api/v1/projects/{name}/detailed`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_list_events(name: str) -> Any`

ListEvents returns a list of project events.

`GET /api/v1/projects/{name}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_get_global_projects(name: str) -> Any`

Get returns a virtual project by name.

`GET /api/v1/projects/{name}/globalprojects`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_list_links(name: str) -> Any`

ListLinks returns all deep links for the particular project.

`GET /api/v1/projects/{name}/links`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_get_sync_windows_state(name: str) -> Any`

GetSchedulesState returns true if there are any active sync syncWindows.

`GET /api/v1/projects/{name}/syncwindows`

- Flags: read-only
- A step that uses it is safe: yes

### `project_service_update(project_metadata_name: str, body: dict[str, typing.Any]) -> Any`

Update updates a project.

`PUT /api/v1/projects/{project.metadata.name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `project_service_create_token(project: str, role: str, body: dict[str, typing.Any]) -> Any`

Create a new project token.

`POST /api/v1/projects/{project}/roles/{role}/token`

- Flags: neither
- A step that uses it is safe: no

### `project_service_delete_token(project: str, role: str, iat: str, id: str | None = None) -> Any`

Delete a new project token.

`DELETE /api/v1/projects/{project}/roles/{role}/token/{iat}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_creds_service_list_repository_credentials(url: str | None = None) -> Any`

ListRepositoryCredentials gets a list of all configured repository credential sets.

`GET /api/v1/repocreds`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_creds_service_create_repository_credentials(body: dict[str, typing.Any], upsert: bool | None = None) -> Any`

CreateRepositoryCredentials creates a new repository credential set.

`POST /api/v1/repocreds`

- Flags: neither
- A step that uses it is safe: no

### `repo_creds_service_update_repository_credentials(creds_url: str, body: dict[str, typing.Any]) -> Any`

UpdateRepositoryCredentials updates a repository credential set.

`PUT /api/v1/repocreds/{creds.url}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_creds_service_delete_repository_credentials(url: str) -> Any`

DeleteRepositoryCredentials deletes a repository credential set from the configuration.

`DELETE /api/v1/repocreds/{url}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_list_repositories(repo: str | None = None, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

ListRepositories gets a list of all configured repositories.

`GET /api/v1/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_create_repository(body: dict[str, typing.Any], upsert: bool | None = None, creds_only: bool | None = None) -> Any`

CreateRepository creates a new repository configuration.

`POST /api/v1/repositories`

- Flags: neither
- A step that uses it is safe: no

### `repository_service_update_repository(repo_repo: str, body: dict[str, typing.Any]) -> Any`

UpdateRepository updates a repository configuration.

`PUT /api/v1/repositories/{repo.repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_get(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

Get returns a repository or its credentials.

`GET /api/v1/repositories/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_delete_repository(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

DeleteRepository deletes a repository from the configuration.

`DELETE /api/v1/repositories/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_list_apps(repo: str, revision: str | None = None, app_name: str | None = None, app_project: str | None = None) -> Any`

ListApps returns list of apps in the repo.

`GET /api/v1/repositories/{repo}/apps`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_get_helm_charts(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

GetHelmCharts returns list of helm charts in the specified repository.

`GET /api/v1/repositories/{repo}/helmcharts`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_list_oci_tags(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

Repository service list oci tags.

`GET /api/v1/repositories/{repo}/oci-tags`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_list_refs(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

Repository service list refs.

`GET /api/v1/repositories/{repo}/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_validate_access(repo: str, body: str, username: str | None = None, password: str | None = None, ssh_private_key: str | None = None, insecure: bool | None = None, tls_client_cert_data: str | None = None, tls_client_cert_key: str | None = None, type: str | None = None, name: str | None = None, enable_oci: bool | None = None, github_app_private_key: str | None = None, github_app_id: str | None = None, github_app_installation_id: str | None = None, github_app_enterprise_base_url: str | None = None, proxy: str | None = None, project: str | None = None, gcp_service_account_key: str | None = None, force_http_basic_auth: bool | None = None, use_azure_workload_identity: bool | None = None, bearer_token: str | None = None, insecure_oci_force_http: bool | None = None, azure_service_principal_client_id: str | None = None, azure_service_principal_client_secret: str | None = None, azure_service_principal_tenant_id: str | None = None, azure_active_directory_endpoint: str | None = None) -> Any`

ValidateAccess validates access to a repository with given parameters.

`POST /api/v1/repositories/{repo}/validate`

- Flags: neither
- A step that uses it is safe: no

### `repository_service_get_app_details(source_repo_url: str, body: dict[str, typing.Any]) -> Any`

GetAppDetails returns application details by given path.

`POST /api/v1/repositories/{source.repoURL}/appdetails`

- Flags: neither
- A step that uses it is safe: no

### `session_service_create(body: dict[str, typing.Any]) -> Any`

Create a new JWT for authentication and set a cookie if using HTTP.

`POST /api/v1/session`

- Flags: neither
- A step that uses it is safe: no

### `session_service_delete() -> Any`

Delete an existing JWT cookie if using HTTP.

`DELETE /api/v1/session`

- Flags: idempotent
- A step that uses it is safe: yes

### `session_service_get_user_info() -> Any`

Get the current user's info.

`GET /api/v1/session/userinfo`

- Flags: read-only
- A step that uses it is safe: yes

### `settings_service_get() -> Any`

Get returns Argo CD settings.

`GET /api/v1/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `settings_service_get_plugins() -> Any`

Get returns Argo CD plugins.

`GET /api/v1/settings/plugins`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_creds_service_list_write_repository_credentials(url: str | None = None) -> Any`

ListWriteRepositoryCredentials gets a list of all configured repository credential sets that have write access.

`GET /api/v1/write-repocreds`

- Flags: read-only
- A step that uses it is safe: yes

### `repo_creds_service_create_write_repository_credentials(body: dict[str, typing.Any], upsert: bool | None = None) -> Any`

CreateWriteRepositoryCredentials creates a new repository credential set with write access.

`POST /api/v1/write-repocreds`

- Flags: neither
- A step that uses it is safe: no

### `repo_creds_service_update_write_repository_credentials(creds_url: str, body: dict[str, typing.Any]) -> Any`

UpdateWriteRepositoryCredentials updates a repository credential set with write access.

`PUT /api/v1/write-repocreds/{creds.url}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repo_creds_service_delete_write_repository_credentials(url: str) -> Any`

DeleteWriteRepositoryCredentials deletes a repository credential set with write access from the configuration.

`DELETE /api/v1/write-repocreds/{url}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_list_write_repositories(repo: str | None = None, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

ListWriteRepositories gets a list of all configured write repositories.

`GET /api/v1/write-repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_create_write_repository(body: dict[str, typing.Any], upsert: bool | None = None, creds_only: bool | None = None) -> Any`

CreateWriteRepository creates a new write repository configuration.

`POST /api/v1/write-repositories`

- Flags: neither
- A step that uses it is safe: no

### `repository_service_update_write_repository(repo_repo: str, body: dict[str, typing.Any]) -> Any`

UpdateWriteRepository updates a write repository configuration.

`PUT /api/v1/write-repositories/{repo.repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_get_write(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

GetWrite returns a repository or its write credentials.

`GET /api/v1/write-repositories/{repo}`

- Flags: read-only
- A step that uses it is safe: yes

### `repository_service_delete_write_repository(repo: str, force_refresh: bool | None = None, app_project: str | None = None) -> Any`

DeleteWriteRepository deletes a write repository from the configuration.

`DELETE /api/v1/write-repositories/{repo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `repository_service_validate_write_access(repo: str, body: str, username: str | None = None, password: str | None = None, ssh_private_key: str | None = None, insecure: bool | None = None, tls_client_cert_data: str | None = None, tls_client_cert_key: str | None = None, type: str | None = None, name: str | None = None, enable_oci: bool | None = None, github_app_private_key: str | None = None, github_app_id: str | None = None, github_app_installation_id: str | None = None, github_app_enterprise_base_url: str | None = None, proxy: str | None = None, project: str | None = None, gcp_service_account_key: str | None = None, force_http_basic_auth: bool | None = None, use_azure_workload_identity: bool | None = None, bearer_token: str | None = None, insecure_oci_force_http: bool | None = None, azure_service_principal_client_id: str | None = None, azure_service_principal_client_secret: str | None = None, azure_service_principal_tenant_id: str | None = None, azure_active_directory_endpoint: str | None = None) -> Any`

ValidateWriteAccess validates write access to a repository with given parameters.

`POST /api/v1/write-repositories/{repo}/validate`

- Flags: neither
- A step that uses it is safe: no

### `version_service_version() -> Any`

Version returns version information of the API server.

`GET /api/version`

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

### `ArgoCdApi`

Calls an Argo CD server.

```toml
[drivers.argo_cd]
use = "skein_drivers_argo_cd.driver:ArgoCdApi"
```

Install: `uv add "skein-drivers-argo-cd @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/argo_cd"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of Argo CD, such as https://argocd.example.com. | `base_url` | `SKEIN_DRIVERS__ARGO_CD__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__ARGO_CD__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__ARGO_CD__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__ARGO_CD__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__ARGO_CD__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__ARGO_CD__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__ARGO_CD__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__ARGO_CD__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__ARGO_CD__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__ARGO_CD__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__ARGO_CD__MAX_PAGES` |

### `ScriptedArgoCd`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.argo_cd]
use = "skein_drivers_argo_cd.driver:ScriptedArgoCd"
```

Install: `uv add "skein-drivers-argo-cd @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/argo_cd"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of ArgoCd.
# Real ones are in <capability>.json.
answers:
  account_service_list_accounts: {}
  account_service_can_i: {}
  account_service_update_password: {}
  account_service_get_account: {}
  account_service_create_token: {}
  account_service_delete_token: {}
  application_service_list: {}
  application_service_create: {}
  application_service_get_manifests_with_files: {}
  application_service_server_side_diff: {}
  application_service_update: {}
  application_service_managed_resources: {}
  application_service_resource_tree: {}
  application_service_get: {}
  application_service_delete: {}
  application_service_patch: {}
  application_service_list_resource_events: {}
  application_service_list_links: {}
  application_service_pod_logs2: {}
  application_service_get_manifests: {}
  application_service_terminate_operation: {}
  application_service_pod_logs: {}
  application_service_get_resource: {}
  application_service_patch_resource: {}
  application_service_delete_resource: {}
  application_service_list_resource_actions: {}
  application_service_run_resource_action: {}
  application_service_run_resource_action_v2: {}
  application_service_list_resource_links: {}
  application_service_revision_chart_details: {}
  application_service_revision_metadata: {}
  application_service_get_oci_metadata: {}
  application_service_rollback: {}
  application_service_update_spec: {}
  application_service_sync: {}
  application_service_get_application_sync_windows: {}
  application_set_service_list: {}
  application_set_service_create: {}
  application_set_service_generate: {}
  application_set_service_get: {}
  application_set_service_delete: {}
  application_set_service_list_resource_events: {}
  application_set_service_resource_tree: {}
  certificate_service_list_certificates: {}
  certificate_service_create_certificate: {}
  certificate_service_delete_certificate: {}
  cluster_service_list: {}
  cluster_service_create: {}
  cluster_service_get: {}
  cluster_service_update: {}
  cluster_service_delete: {}
  cluster_service_invalidate_cache: {}
  cluster_service_rotate_auth: {}
  gpg_key_service_list: {}
  gpg_key_service_create: {}
  gpg_key_service_delete: {}
  gpg_key_service_get: {}
  notification_service_list_services: {}
  notification_service_list_templates: {}
  notification_service_list_triggers: {}
  project_service_list: {}
  project_service_create: {}
  project_service_get: {}
  project_service_delete: {}
  project_service_get_detailed_project: {}
  project_service_list_events: {}
  project_service_get_global_projects: {}
  project_service_list_links: {}
  project_service_get_sync_windows_state: {}
  project_service_update: {}
  project_service_create_token: {}
  project_service_delete_token: {}
  repo_creds_service_list_repository_credentials: {}
  repo_creds_service_create_repository_credentials: {}
  repo_creds_service_update_repository_credentials: {}
  repo_creds_service_delete_repository_credentials: {}
  repository_service_list_repositories: {}
  repository_service_create_repository: {}
  repository_service_update_repository: {}
  repository_service_get: {}
  repository_service_delete_repository: {}
  repository_service_list_apps: {}
  repository_service_get_helm_charts: {}
  repository_service_list_oci_tags: {}
  repository_service_list_refs: {}
  repository_service_validate_access: {}
  repository_service_get_app_details: {}
  session_service_create: {}
  session_service_delete: {}
  session_service_get_user_info: {}
  settings_service_get: {}
  settings_service_get_plugins: {}
  repo_creds_service_list_write_repository_credentials: {}
  repo_creds_service_create_write_repository_credentials: {}
  repo_creds_service_update_write_repository_credentials: {}
  repo_creds_service_delete_write_repository_credentials: {}
  repository_service_list_write_repositories: {}
  repository_service_create_write_repository: {}
  repository_service_update_write_repository: {}
  repository_service_get_write: {}
  repository_service_delete_write_repository: {}
  repository_service_validate_write_access: {}
  version_service_version: {}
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
