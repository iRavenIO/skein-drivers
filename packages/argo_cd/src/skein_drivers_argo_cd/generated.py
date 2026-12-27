"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class ArgoCd(Driver):
    """Consolidate Services, version version not set.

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
    """

    server: ClassVar[str] = ""

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "account_service_list_accounts": {"method": "GET", "path": "/api/v1/account"},
        "account_service_can_i": {
            "method": "GET",
            "path": "/api/v1/account/can-i/{resource}/{action}/{subresource}",
            "params": {
                "resource": "path resource",
                "action": "path action",
                "subresource": "path subresource",
            },
        },
        "account_service_update_password": {
            "method": "PUT",
            "path": "/api/v1/account/password",
            "body": "application/json",
        },
        "account_service_get_account": {
            "method": "GET",
            "path": "/api/v1/account/{name}",
            "params": {"name": "path name"},
        },
        "account_service_create_token": {
            "method": "POST",
            "path": "/api/v1/account/{name}/token",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "account_service_delete_token": {
            "method": "DELETE",
            "path": "/api/v1/account/{name}/token/{id}",
            "params": {"name": "path name", "id": "path id"},
        },
        "application_service_list": {
            "method": "GET",
            "path": "/api/v1/applications",
            "params": {
                "name": "query name",
                "refresh": "query refresh",
                "projects": "query projects",
                "resource_version": "query resourceVersion",
                "selector": "query selector",
                "repo": "query repo",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "names": "query names",
            },
        },
        "application_service_create": {
            "method": "POST",
            "path": "/api/v1/applications",
            "params": {"upsert": "query upsert", "validate": "query validate"},
            "body": "application/json",
        },
        "application_service_get_manifests_with_files": {
            "method": "POST",
            "path": "/api/v1/applications/manifestsWithFiles",
            "body": "application/json",
        },
        "application_service_server_side_diff": {
            "method": "GET",
            "path": "/api/v1/applications/{appName}/server-side-diff",
            "params": {
                "app_name": "path appName",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "target_manifests": "query targetManifests",
            },
        },
        "application_service_update": {
            "method": "PUT",
            "path": "/api/v1/applications/{application.metadata.name}",
            "params": {
                "application_metadata_name": "path application.metadata.name",
                "validate": "query validate",
                "project": "query project",
            },
            "body": "application/json",
        },
        "application_service_managed_resources": {
            "method": "GET",
            "path": "/api/v1/applications/{applicationName}/managed-resources",
            "params": {
                "application_name": "path applicationName",
                "namespace": "query namespace",
                "name": "query name",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_resource_tree": {
            "method": "GET",
            "path": "/api/v1/applications/{applicationName}/resource-tree",
            "params": {
                "application_name": "path applicationName",
                "namespace": "query namespace",
                "name": "query name",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_get": {
            "method": "GET",
            "path": "/api/v1/applications/{name}",
            "params": {
                "name": "path name",
                "refresh": "query refresh",
                "projects": "query projects",
                "resource_version": "query resourceVersion",
                "selector": "query selector",
                "repo": "query repo",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "names": "query names",
            },
        },
        "application_service_delete": {
            "method": "DELETE",
            "path": "/api/v1/applications/{name}",
            "params": {
                "name": "path name",
                "cascade": "query cascade",
                "propagation_policy": "query propagationPolicy",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_patch": {
            "method": "PATCH",
            "path": "/api/v1/applications/{name}",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "application_service_list_resource_events": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/events",
            "params": {
                "name": "path name",
                "resource_namespace": "query resourceNamespace",
                "resource_name": "query resourceName",
                "resource_uid": "query resourceUID",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_list_links": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/links",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "project": "query project",
            },
        },
        "application_service_pod_logs2": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/logs",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "pod_name": "query podName",
                "container": "query container",
                "since_seconds": "query sinceSeconds",
                "since_time_seconds": "query sinceTime.seconds",
                "since_time_nanos": "query sinceTime.nanos",
                "tail_lines": "query tailLines",
                "follow": "query follow",
                "until_time": "query untilTime",
                "filter": "query filter",
                "kind": "query kind",
                "group": "query group",
                "resource_name": "query resourceName",
                "previous": "query previous",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "match_case": "query matchCase",
            },
        },
        "application_service_get_manifests": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/manifests",
            "params": {
                "name": "path name",
                "revision": "query revision",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "source_positions": "query sourcePositions",
                "revisions": "query revisions",
                "no_cache": "query noCache",
            },
        },
        "application_service_terminate_operation": {
            "method": "DELETE",
            "path": "/api/v1/applications/{name}/operation",
            "params": {
                "name": "path name",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
            "unsafe": True,
        },
        "application_service_pod_logs": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/pods/{podName}/logs",
            "params": {
                "name": "path name",
                "pod_name": "path podName",
                "namespace": "query namespace",
                "container": "query container",
                "since_seconds": "query sinceSeconds",
                "since_time_seconds": "query sinceTime.seconds",
                "since_time_nanos": "query sinceTime.nanos",
                "tail_lines": "query tailLines",
                "follow": "query follow",
                "until_time": "query untilTime",
                "filter": "query filter",
                "kind": "query kind",
                "group": "query group",
                "resource_name": "query resourceName",
                "previous": "query previous",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "match_case": "query matchCase",
            },
        },
        "application_service_get_resource": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/resource",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_patch_resource": {
            "method": "POST",
            "path": "/api/v1/applications/{name}/resource",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "patch_type": "query patchType",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
            "body": "application/json",
        },
        "application_service_delete_resource": {
            "method": "DELETE",
            "path": "/api/v1/applications/{name}/resource",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "force": "query force",
                "orphan": "query orphan",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
            "unsafe": True,
        },
        "application_service_list_resource_actions": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/resource/actions",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_run_resource_action": {
            "method": "POST",
            "path": "/api/v1/applications/{name}/resource/actions",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
            "body": "application/json",
        },
        "application_service_run_resource_action_v2": {
            "method": "POST",
            "path": "/api/v1/applications/{name}/resource/actions/v2",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "application_service_list_resource_links": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/resource/links",
            "params": {
                "name": "path name",
                "namespace": "query namespace",
                "resource_name": "query resourceName",
                "version": "query version",
                "group": "query group",
                "kind": "query kind",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_service_revision_chart_details": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/revisions/{revision}/chartdetails",
            "params": {
                "name": "path name",
                "revision": "path revision",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "source_index": "query sourceIndex",
                "version_id": "query versionId",
            },
        },
        "application_service_revision_metadata": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/revisions/{revision}/metadata",
            "params": {
                "name": "path name",
                "revision": "path revision",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "source_index": "query sourceIndex",
                "version_id": "query versionId",
            },
        },
        "application_service_get_oci_metadata": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/revisions/{revision}/ocimetadata",
            "params": {
                "name": "path name",
                "revision": "path revision",
                "app_namespace": "query appNamespace",
                "project": "query project",
                "source_index": "query sourceIndex",
                "version_id": "query versionId",
            },
        },
        "application_service_rollback": {
            "method": "POST",
            "path": "/api/v1/applications/{name}/rollback",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "application_service_update_spec": {
            "method": "PUT",
            "path": "/api/v1/applications/{name}/spec",
            "params": {
                "name": "path name",
                "validate": "query validate",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
            "body": "application/json",
        },
        "application_service_sync": {
            "method": "POST",
            "path": "/api/v1/applications/{name}/sync",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "application_service_get_application_sync_windows": {
            "method": "GET",
            "path": "/api/v1/applications/{name}/syncwindows",
            "params": {
                "name": "path name",
                "app_namespace": "query appNamespace",
                "project": "query project",
            },
        },
        "application_set_service_list": {
            "method": "GET",
            "path": "/api/v1/applicationsets",
            "params": {
                "projects": "query projects",
                "selector": "query selector",
                "appset_namespace": "query appsetNamespace",
            },
        },
        "application_set_service_create": {
            "method": "POST",
            "path": "/api/v1/applicationsets",
            "params": {"upsert": "query upsert", "dry_run": "query dryRun"},
            "body": "application/json",
        },
        "application_set_service_generate": {
            "method": "POST",
            "path": "/api/v1/applicationsets/generate",
            "body": "application/json",
        },
        "application_set_service_get": {
            "method": "GET",
            "path": "/api/v1/applicationsets/{name}",
            "params": {"name": "path name", "appset_namespace": "query appsetNamespace"},
        },
        "application_set_service_delete": {
            "method": "DELETE",
            "path": "/api/v1/applicationsets/{name}",
            "params": {"name": "path name", "appset_namespace": "query appsetNamespace"},
        },
        "application_set_service_list_resource_events": {
            "method": "GET",
            "path": "/api/v1/applicationsets/{name}/events",
            "params": {"name": "path name", "appset_namespace": "query appsetNamespace"},
        },
        "application_set_service_resource_tree": {
            "method": "GET",
            "path": "/api/v1/applicationsets/{name}/resource-tree",
            "params": {"name": "path name", "appset_namespace": "query appsetNamespace"},
        },
        "certificate_service_list_certificates": {
            "method": "GET",
            "path": "/api/v1/certificates",
            "params": {
                "host_name_pattern": "query hostNamePattern",
                "cert_type": "query certType",
                "cert_sub_type": "query certSubType",
            },
        },
        "certificate_service_create_certificate": {
            "method": "POST",
            "path": "/api/v1/certificates",
            "params": {"upsert": "query upsert"},
            "body": "application/json",
        },
        "certificate_service_delete_certificate": {
            "method": "DELETE",
            "path": "/api/v1/certificates",
            "params": {
                "host_name_pattern": "query hostNamePattern",
                "cert_type": "query certType",
                "cert_sub_type": "query certSubType",
            },
        },
        "cluster_service_list": {
            "method": "GET",
            "path": "/api/v1/clusters",
            "params": {
                "server": "query server",
                "name": "query name",
                "id_type": "query id.type",
                "id_value": "query id.value",
            },
        },
        "cluster_service_create": {
            "method": "POST",
            "path": "/api/v1/clusters",
            "params": {"upsert": "query upsert"},
            "body": "application/json",
        },
        "cluster_service_get": {
            "method": "GET",
            "path": "/api/v1/clusters/{id.value}",
            "params": {
                "id_value": "path id.value",
                "server": "query server",
                "name": "query name",
                "id_type": "query id.type",
            },
        },
        "cluster_service_update": {
            "method": "PUT",
            "path": "/api/v1/clusters/{id.value}",
            "params": {
                "id_value": "path id.value",
                "updated_fields": "query updatedFields",
                "id_type": "query id.type",
            },
            "body": "application/json",
        },
        "cluster_service_delete": {
            "method": "DELETE",
            "path": "/api/v1/clusters/{id.value}",
            "params": {
                "id_value": "path id.value",
                "server": "query server",
                "name": "query name",
                "id_type": "query id.type",
            },
        },
        "cluster_service_invalidate_cache": {
            "method": "POST",
            "path": "/api/v1/clusters/{id.value}/invalidate-cache",
            "params": {"id_value": "path id.value"},
        },
        "cluster_service_rotate_auth": {
            "method": "POST",
            "path": "/api/v1/clusters/{id.value}/rotate-auth",
            "params": {"id_value": "path id.value"},
        },
        "gpg_key_service_list": {
            "method": "GET",
            "path": "/api/v1/gpgkeys",
            "params": {"key_id": "query keyID"},
        },
        "gpg_key_service_create": {
            "method": "POST",
            "path": "/api/v1/gpgkeys",
            "params": {"upsert": "query upsert"},
            "body": "application/json",
        },
        "gpg_key_service_delete": {
            "method": "DELETE",
            "path": "/api/v1/gpgkeys",
            "params": {"key_id": "query keyID"},
        },
        "gpg_key_service_get": {
            "method": "GET",
            "path": "/api/v1/gpgkeys/{keyID}",
            "params": {"key_id": "path keyID"},
        },
        "notification_service_list_services": {
            "method": "GET",
            "path": "/api/v1/notifications/services",
        },
        "notification_service_list_templates": {
            "method": "GET",
            "path": "/api/v1/notifications/templates",
        },
        "notification_service_list_triggers": {
            "method": "GET",
            "path": "/api/v1/notifications/triggers",
        },
        "project_service_list": {
            "method": "GET",
            "path": "/api/v1/projects",
            "params": {"name": "query name"},
        },
        "project_service_create": {
            "method": "POST",
            "path": "/api/v1/projects",
            "body": "application/json",
        },
        "project_service_get": {
            "method": "GET",
            "path": "/api/v1/projects/{name}",
            "params": {"name": "path name"},
        },
        "project_service_delete": {
            "method": "DELETE",
            "path": "/api/v1/projects/{name}",
            "params": {"name": "path name"},
        },
        "project_service_get_detailed_project": {
            "method": "GET",
            "path": "/api/v1/projects/{name}/detailed",
            "params": {"name": "path name"},
        },
        "project_service_list_events": {
            "method": "GET",
            "path": "/api/v1/projects/{name}/events",
            "params": {"name": "path name"},
        },
        "project_service_get_global_projects": {
            "method": "GET",
            "path": "/api/v1/projects/{name}/globalprojects",
            "params": {"name": "path name"},
        },
        "project_service_list_links": {
            "method": "GET",
            "path": "/api/v1/projects/{name}/links",
            "params": {"name": "path name"},
        },
        "project_service_get_sync_windows_state": {
            "method": "GET",
            "path": "/api/v1/projects/{name}/syncwindows",
            "params": {"name": "path name"},
        },
        "project_service_update": {
            "method": "PUT",
            "path": "/api/v1/projects/{project.metadata.name}",
            "params": {"project_metadata_name": "path project.metadata.name"},
            "body": "application/json",
        },
        "project_service_create_token": {
            "method": "POST",
            "path": "/api/v1/projects/{project}/roles/{role}/token",
            "params": {"project": "path project", "role": "path role"},
            "body": "application/json",
        },
        "project_service_delete_token": {
            "method": "DELETE",
            "path": "/api/v1/projects/{project}/roles/{role}/token/{iat}",
            "params": {
                "project": "path project",
                "role": "path role",
                "iat": "path iat",
                "id": "query id",
            },
        },
        "repo_creds_service_list_repository_credentials": {
            "method": "GET",
            "path": "/api/v1/repocreds",
            "params": {"url": "query url"},
        },
        "repo_creds_service_create_repository_credentials": {
            "method": "POST",
            "path": "/api/v1/repocreds",
            "params": {"upsert": "query upsert"},
            "body": "application/json",
        },
        "repo_creds_service_update_repository_credentials": {
            "method": "PUT",
            "path": "/api/v1/repocreds/{creds.url}",
            "params": {"creds_url": "path creds.url"},
            "body": "application/json",
        },
        "repo_creds_service_delete_repository_credentials": {
            "method": "DELETE",
            "path": "/api/v1/repocreds/{url}",
            "params": {"url": "path url"},
        },
        "repository_service_list_repositories": {
            "method": "GET",
            "path": "/api/v1/repositories",
            "params": {
                "repo": "query repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_create_repository": {
            "method": "POST",
            "path": "/api/v1/repositories",
            "params": {"upsert": "query upsert", "creds_only": "query credsOnly"},
            "body": "application/json",
        },
        "repository_service_update_repository": {
            "method": "PUT",
            "path": "/api/v1/repositories/{repo.repo}",
            "params": {"repo_repo": "path repo.repo"},
            "body": "application/json",
        },
        "repository_service_get": {
            "method": "GET",
            "path": "/api/v1/repositories/{repo}",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_delete_repository": {
            "method": "DELETE",
            "path": "/api/v1/repositories/{repo}",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_list_apps": {
            "method": "GET",
            "path": "/api/v1/repositories/{repo}/apps",
            "params": {
                "repo": "path repo",
                "revision": "query revision",
                "app_name": "query appName",
                "app_project": "query appProject",
            },
        },
        "repository_service_get_helm_charts": {
            "method": "GET",
            "path": "/api/v1/repositories/{repo}/helmcharts",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_list_oci_tags": {
            "method": "GET",
            "path": "/api/v1/repositories/{repo}/oci-tags",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_list_refs": {
            "method": "GET",
            "path": "/api/v1/repositories/{repo}/refs",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_validate_access": {
            "method": "POST",
            "path": "/api/v1/repositories/{repo}/validate",
            "params": {
                "repo": "path repo",
                "username": "query username",
                "password": "query password",
                "ssh_private_key": "query sshPrivateKey",
                "insecure": "query insecure",
                "tls_client_cert_data": "query tlsClientCertData",
                "tls_client_cert_key": "query tlsClientCertKey",
                "type": "query type",
                "name": "query name",
                "enable_oci": "query enableOci",
                "github_app_private_key": "query githubAppPrivateKey",
                "github_app_id": "query githubAppID",
                "github_app_installation_id": "query githubAppInstallationID",
                "github_app_enterprise_base_url": "query githubAppEnterpriseBaseUrl",
                "proxy": "query proxy",
                "project": "query project",
                "gcp_service_account_key": "query gcpServiceAccountKey",
                "force_http_basic_auth": "query forceHttpBasicAuth",
                "use_azure_workload_identity": "query useAzureWorkloadIdentity",
                "bearer_token": "query bearerToken",
                "insecure_oci_force_http": "query insecureOciForceHttp",
                "azure_service_principal_client_id": "query azureServicePrincipalClientId",
                "azure_service_principal_client_secret": "query azureServicePrincipalClientSecret",
                "azure_service_principal_tenant_id": "query azureServicePrincipalTenantId",
                "azure_active_directory_endpoint": "query azureActiveDirectoryEndpoint",
            },
            "body": "application/json",
        },
        "repository_service_get_app_details": {
            "method": "POST",
            "path": "/api/v1/repositories/{source.repoURL}/appdetails",
            "params": {"source_repo_url": "path source.repoURL"},
            "body": "application/json",
        },
        "session_service_create": {
            "method": "POST",
            "path": "/api/v1/session",
            "body": "application/json",
        },
        "session_service_delete": {"method": "DELETE", "path": "/api/v1/session"},
        "session_service_get_user_info": {"method": "GET", "path": "/api/v1/session/userinfo"},
        "settings_service_get": {"method": "GET", "path": "/api/v1/settings"},
        "settings_service_get_plugins": {"method": "GET", "path": "/api/v1/settings/plugins"},
        "repo_creds_service_list_write_repository_credentials": {
            "method": "GET",
            "path": "/api/v1/write-repocreds",
            "params": {"url": "query url"},
        },
        "repo_creds_service_create_write_repository_credentials": {
            "method": "POST",
            "path": "/api/v1/write-repocreds",
            "params": {"upsert": "query upsert"},
            "body": "application/json",
        },
        "repo_creds_service_update_write_repository_credentials": {
            "method": "PUT",
            "path": "/api/v1/write-repocreds/{creds.url}",
            "params": {"creds_url": "path creds.url"},
            "body": "application/json",
        },
        "repo_creds_service_delete_write_repository_credentials": {
            "method": "DELETE",
            "path": "/api/v1/write-repocreds/{url}",
            "params": {"url": "path url"},
        },
        "repository_service_list_write_repositories": {
            "method": "GET",
            "path": "/api/v1/write-repositories",
            "params": {
                "repo": "query repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_create_write_repository": {
            "method": "POST",
            "path": "/api/v1/write-repositories",
            "params": {"upsert": "query upsert", "creds_only": "query credsOnly"},
            "body": "application/json",
        },
        "repository_service_update_write_repository": {
            "method": "PUT",
            "path": "/api/v1/write-repositories/{repo.repo}",
            "params": {"repo_repo": "path repo.repo"},
            "body": "application/json",
        },
        "repository_service_get_write": {
            "method": "GET",
            "path": "/api/v1/write-repositories/{repo}",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_delete_write_repository": {
            "method": "DELETE",
            "path": "/api/v1/write-repositories/{repo}",
            "params": {
                "repo": "path repo",
                "force_refresh": "query forceRefresh",
                "app_project": "query appProject",
            },
        },
        "repository_service_validate_write_access": {
            "method": "POST",
            "path": "/api/v1/write-repositories/{repo}/validate",
            "params": {
                "repo": "path repo",
                "username": "query username",
                "password": "query password",
                "ssh_private_key": "query sshPrivateKey",
                "insecure": "query insecure",
                "tls_client_cert_data": "query tlsClientCertData",
                "tls_client_cert_key": "query tlsClientCertKey",
                "type": "query type",
                "name": "query name",
                "enable_oci": "query enableOci",
                "github_app_private_key": "query githubAppPrivateKey",
                "github_app_id": "query githubAppID",
                "github_app_installation_id": "query githubAppInstallationID",
                "github_app_enterprise_base_url": "query githubAppEnterpriseBaseUrl",
                "proxy": "query proxy",
                "project": "query project",
                "gcp_service_account_key": "query gcpServiceAccountKey",
                "force_http_basic_auth": "query forceHttpBasicAuth",
                "use_azure_workload_identity": "query useAzureWorkloadIdentity",
                "bearer_token": "query bearerToken",
                "insecure_oci_force_http": "query insecureOciForceHttp",
                "azure_service_principal_client_id": "query azureServicePrincipalClientId",
                "azure_service_principal_client_secret": "query azureServicePrincipalClientSecret",
                "azure_service_principal_tenant_id": "query azureServicePrincipalTenantId",
                "azure_active_directory_endpoint": "query azureActiveDirectoryEndpoint",
            },
            "body": "application/json",
        },
        "version_service_version": {"method": "GET", "path": "/api/version"},
    }

    @capability(read_only=True)
    def account_service_list_accounts(self) -> Any:
        """ListAccounts returns the list of accounts.

        `GET /api/v1/account`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def account_service_can_i(self, resource: str, action: str, subresource: str) -> Any:
        """CanI checks if the current account has permission to perform an action.

        `GET /api/v1/account/can-i/{resource}/{action}/{subresource}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def account_service_update_password(self, body: dict[str, Any]) -> Any:
        """UpdatePassword updates an account's password to a new value.

        `PUT /api/v1/account/password`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def account_service_get_account(self, name: str) -> Any:
        """GetAccount returns an account.

        `GET /api/v1/account/{name}`
        """
        raise NotImplementedError

    @capability()
    def account_service_create_token(self, name: str, body: dict[str, Any]) -> Any:
        """CreateToken creates a token.

        `POST /api/v1/account/{name}/token`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def account_service_delete_token(self, name: str, id: str) -> Any:
        """DeleteToken deletes a token.

        `DELETE /api/v1/account/{name}/token/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_list(
        self,
        name: str | None = None,
        refresh: str | None = None,
        projects: list[str] | None = None,
        resource_version: str | None = None,
        selector: str | None = None,
        repo: str | None = None,
        app_namespace: str | None = None,
        project: list[str] | None = None,
        names: list[str] | None = None,
    ) -> Any:
        """List returns list of applications.

        `GET /api/v1/applications`
        """
        raise NotImplementedError

    @capability()
    def application_service_create(
        self, body: dict[str, Any], upsert: bool | None = None, validate: bool | None = None
    ) -> Any:
        """Create creates an application.

        `POST /api/v1/applications`
        """
        raise NotImplementedError

    @capability()
    def application_service_get_manifests_with_files(self, body: dict[str, Any]) -> Any:
        """GetManifestsWithFiles returns application manifests using provided files to generate them.

        `POST /api/v1/applications/manifestsWithFiles`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_server_side_diff(
        self,
        app_name: str,
        app_namespace: str | None = None,
        project: str | None = None,
        target_manifests: list[str] | None = None,
    ) -> Any:
        """ServerSideDiff performs server-side diff calculation using dry-run apply.

        `GET /api/v1/applications/{appName}/server-side-diff`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def application_service_update(
        self,
        application_metadata_name: str,
        body: dict[str, Any],
        validate: bool | None = None,
        project: str | None = None,
    ) -> Any:
        """Update updates an application.

        `PUT /api/v1/applications/{application.metadata.name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_managed_resources(
        self,
        application_name: str,
        namespace: str | None = None,
        name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """ManagedResources returns list of managed resources.

        `GET /api/v1/applications/{applicationName}/managed-resources`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_resource_tree(
        self,
        application_name: str,
        namespace: str | None = None,
        name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """ResourceTree returns resource tree.

        `GET /api/v1/applications/{applicationName}/resource-tree`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_get(
        self,
        name: str,
        refresh: str | None = None,
        projects: list[str] | None = None,
        resource_version: str | None = None,
        selector: str | None = None,
        repo: str | None = None,
        app_namespace: str | None = None,
        project: list[str] | None = None,
        names: list[str] | None = None,
    ) -> Any:
        """Get returns an application by name.

        `GET /api/v1/applications/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def application_service_delete(
        self,
        name: str,
        cascade: bool | None = None,
        propagation_policy: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """Delete deletes an application.

        `DELETE /api/v1/applications/{name}`
        """
        raise NotImplementedError

    @capability()
    def application_service_patch(self, name: str, body: dict[str, Any]) -> Any:
        """Patch patch an application.

        `PATCH /api/v1/applications/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_list_resource_events(
        self,
        name: str,
        resource_namespace: str | None = None,
        resource_name: str | None = None,
        resource_uid: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """ListResourceEvents returns a list of event resources.

        `GET /api/v1/applications/{name}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_list_links(
        self, name: str, namespace: str | None = None, project: str | None = None
    ) -> Any:
        """ListLinks returns the list of all application deep links.

        `GET /api/v1/applications/{name}/links`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_pod_logs2(
        self,
        name: str,
        namespace: str | None = None,
        pod_name: str | None = None,
        container: str | None = None,
        since_seconds: str | None = None,
        since_time_seconds: str | None = None,
        since_time_nanos: int | None = None,
        tail_lines: str | None = None,
        follow: bool | None = None,
        until_time: str | None = None,
        filter: str | None = None,
        kind: str | None = None,
        group: str | None = None,
        resource_name: str | None = None,
        previous: bool | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
        match_case: bool | None = None,
    ) -> Any:
        """PodLogs returns stream of log entries for the specified pod. Pod.

        `GET /api/v1/applications/{name}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_get_manifests(
        self,
        name: str,
        revision: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
        source_positions: list[str] | None = None,
        revisions: list[str] | None = None,
        no_cache: bool | None = None,
    ) -> Any:
        """GetManifests returns application manifests.

        `GET /api/v1/applications/{name}/manifests`
        """
        raise NotImplementedError

    @capability()
    def application_service_terminate_operation(
        self, name: str, app_namespace: str | None = None, project: str | None = None
    ) -> Any:
        """TerminateOperation terminates the currently running operation.

        `DELETE /api/v1/applications/{name}/operation`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_pod_logs(
        self,
        name: str,
        pod_name: str,
        namespace: str | None = None,
        container: str | None = None,
        since_seconds: str | None = None,
        since_time_seconds: str | None = None,
        since_time_nanos: int | None = None,
        tail_lines: str | None = None,
        follow: bool | None = None,
        until_time: str | None = None,
        filter: str | None = None,
        kind: str | None = None,
        group: str | None = None,
        resource_name: str | None = None,
        previous: bool | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
        match_case: bool | None = None,
    ) -> Any:
        """PodLogs returns stream of log entries for the specified pod. Pod.

        `GET /api/v1/applications/{name}/pods/{podName}/logs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_get_resource(
        self,
        name: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """GetResource returns single application resource.

        `GET /api/v1/applications/{name}/resource`
        """
        raise NotImplementedError

    @capability()
    def application_service_patch_resource(
        self,
        name: str,
        body: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        patch_type: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """PatchResource patch single application resource.

        `POST /api/v1/applications/{name}/resource`
        """
        raise NotImplementedError

    @capability()
    def application_service_delete_resource(
        self,
        name: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        force: bool | None = None,
        orphan: bool | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """DeleteResource deletes a single application resource.

        `DELETE /api/v1/applications/{name}/resource`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_list_resource_actions(
        self,
        name: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """ListResourceActions returns list of resource actions.

        `GET /api/v1/applications/{name}/resource/actions`
        """
        raise NotImplementedError

    @capability()
    def application_service_run_resource_action(
        self,
        name: str,
        body: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """RunResourceAction runs a resource action.

        `POST /api/v1/applications/{name}/resource/actions`
        """
        raise NotImplementedError

    @capability()
    def application_service_run_resource_action_v2(self, name: str, body: dict[str, Any]) -> Any:
        """RunResourceActionV2 runs a resource action with parameters.

        `POST /api/v1/applications/{name}/resource/actions/v2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_list_resource_links(
        self,
        name: str,
        namespace: str | None = None,
        resource_name: str | None = None,
        version: str | None = None,
        group: str | None = None,
        kind: str | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """ListResourceLinks returns the list of all resource deep links.

        `GET /api/v1/applications/{name}/resource/links`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_revision_chart_details(
        self,
        name: str,
        revision: str,
        app_namespace: str | None = None,
        project: str | None = None,
        source_index: int | None = None,
        version_id: int | None = None,
    ) -> Any:
        """Get the chart metadata (description, maintainers, home) for a specific revision of the application.

        `GET /api/v1/applications/{name}/revisions/{revision}/chartdetails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_revision_metadata(
        self,
        name: str,
        revision: str,
        app_namespace: str | None = None,
        project: str | None = None,
        source_index: int | None = None,
        version_id: int | None = None,
    ) -> Any:
        """Get the meta-data (author, date, tags, message) for a specific revision of the application.

        `GET /api/v1/applications/{name}/revisions/{revision}/metadata`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_get_oci_metadata(
        self,
        name: str,
        revision: str,
        app_namespace: str | None = None,
        project: str | None = None,
        source_index: int | None = None,
        version_id: int | None = None,
    ) -> Any:
        """Get the chart metadata (description, maintainers, home) for a specific revision of the application.

        `GET /api/v1/applications/{name}/revisions/{revision}/ocimetadata`
        """
        raise NotImplementedError

    @capability()
    def application_service_rollback(self, name: str, body: dict[str, Any]) -> Any:
        """Rollback syncs an application to its target state.

        `POST /api/v1/applications/{name}/rollback`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def application_service_update_spec(
        self,
        name: str,
        body: dict[str, Any],
        validate: bool | None = None,
        app_namespace: str | None = None,
        project: str | None = None,
    ) -> Any:
        """UpdateSpec updates an application spec.

        `PUT /api/v1/applications/{name}/spec`
        """
        raise NotImplementedError

    @capability()
    def application_service_sync(self, name: str, body: dict[str, Any]) -> Any:
        """Sync syncs an application to its target state.

        `POST /api/v1/applications/{name}/sync`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_service_get_application_sync_windows(
        self, name: str, app_namespace: str | None = None, project: str | None = None
    ) -> Any:
        """Get returns sync windows of the application.

        `GET /api/v1/applications/{name}/syncwindows`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_set_service_list(
        self,
        projects: list[str] | None = None,
        selector: str | None = None,
        appset_namespace: str | None = None,
    ) -> Any:
        """List returns list of applicationset.

        `GET /api/v1/applicationsets`
        """
        raise NotImplementedError

    @capability()
    def application_set_service_create(
        self, body: dict[str, Any], upsert: bool | None = None, dry_run: bool | None = None
    ) -> Any:
        """Create creates an applicationset.

        `POST /api/v1/applicationsets`
        """
        raise NotImplementedError

    @capability()
    def application_set_service_generate(self, body: dict[str, Any]) -> Any:
        """Generate generates.

        `POST /api/v1/applicationsets/generate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_set_service_get(self, name: str, appset_namespace: str | None = None) -> Any:
        """Get returns an applicationset by name.

        `GET /api/v1/applicationsets/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def application_set_service_delete(self, name: str, appset_namespace: str | None = None) -> Any:
        """Delete deletes an application set.

        `DELETE /api/v1/applicationsets/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_set_service_list_resource_events(
        self, name: str, appset_namespace: str | None = None
    ) -> Any:
        """ListResourceEvents returns a list of event resources.

        `GET /api/v1/applicationsets/{name}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def application_set_service_resource_tree(
        self, name: str, appset_namespace: str | None = None
    ) -> Any:
        """ResourceTree returns resource tree.

        `GET /api/v1/applicationsets/{name}/resource-tree`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def certificate_service_list_certificates(
        self,
        host_name_pattern: str | None = None,
        cert_type: str | None = None,
        cert_sub_type: str | None = None,
    ) -> Any:
        """List all available repository certificates.

        `GET /api/v1/certificates`
        """
        raise NotImplementedError

    @capability()
    def certificate_service_create_certificate(
        self, body: dict[str, Any], upsert: bool | None = None
    ) -> Any:
        """Creates repository certificates on the server.

        `POST /api/v1/certificates`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def certificate_service_delete_certificate(
        self,
        host_name_pattern: str | None = None,
        cert_type: str | None = None,
        cert_sub_type: str | None = None,
    ) -> Any:
        """Delete the certificates that match the RepositoryCertificateQuery.

        `DELETE /api/v1/certificates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cluster_service_list(
        self,
        server: str | None = None,
        name: str | None = None,
        id_type: str | None = None,
        id_value: str | None = None,
    ) -> Any:
        """List returns list of clusters.

        `GET /api/v1/clusters`
        """
        raise NotImplementedError

    @capability()
    def cluster_service_create(self, body: dict[str, Any], upsert: bool | None = None) -> Any:
        """Create creates a cluster.

        `POST /api/v1/clusters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cluster_service_get(
        self,
        id_value: str,
        server: str | None = None,
        name: str | None = None,
        id_type: str | None = None,
    ) -> Any:
        """Get returns a cluster by server address.

        `GET /api/v1/clusters/{id.value}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cluster_service_update(
        self,
        id_value: str,
        body: dict[str, Any],
        updated_fields: list[str] | None = None,
        id_type: str | None = None,
    ) -> Any:
        """Update updates a cluster.

        `PUT /api/v1/clusters/{id.value}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cluster_service_delete(
        self,
        id_value: str,
        server: str | None = None,
        name: str | None = None,
        id_type: str | None = None,
    ) -> Any:
        """Delete deletes a cluster.

        `DELETE /api/v1/clusters/{id.value}`
        """
        raise NotImplementedError

    @capability()
    def cluster_service_invalidate_cache(self, id_value: str) -> Any:
        """InvalidateCache invalidates cluster cache.

        `POST /api/v1/clusters/{id.value}/invalidate-cache`
        """
        raise NotImplementedError

    @capability()
    def cluster_service_rotate_auth(self, id_value: str) -> Any:
        """RotateAuth rotates the bearer token used for a cluster.

        `POST /api/v1/clusters/{id.value}/rotate-auth`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gpg_key_service_list(self, key_id: str | None = None) -> Any:
        """List all available repository certificates.

        `GET /api/v1/gpgkeys`
        """
        raise NotImplementedError

    @capability()
    def gpg_key_service_create(self, body: dict[str, Any], upsert: bool | None = None) -> Any:
        """Create one or more GPG public keys in the server's configuration.

        `POST /api/v1/gpgkeys`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def gpg_key_service_delete(self, key_id: str | None = None) -> Any:
        """Delete specified GPG public key from the server's configuration.

        `DELETE /api/v1/gpgkeys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def gpg_key_service_get(self, key_id: str) -> Any:
        """Get information about specified GPG public key from the server.

        `GET /api/v1/gpgkeys/{keyID}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notification_service_list_services(self) -> Any:
        """List returns list of services.

        `GET /api/v1/notifications/services`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notification_service_list_templates(self) -> Any:
        """List returns list of templates.

        `GET /api/v1/notifications/templates`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def notification_service_list_triggers(self) -> Any:
        """List returns list of triggers.

        `GET /api/v1/notifications/triggers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_list(self, name: str | None = None) -> Any:
        """List returns list of projects.

        `GET /api/v1/projects`
        """
        raise NotImplementedError

    @capability()
    def project_service_create(self, body: dict[str, Any]) -> Any:
        """Create a new project.

        `POST /api/v1/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_get(self, name: str) -> Any:
        """Get returns a project by name.

        `GET /api/v1/projects/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def project_service_delete(self, name: str) -> Any:
        """Delete deletes a project.

        `DELETE /api/v1/projects/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_get_detailed_project(self, name: str) -> Any:
        """GetDetailedProject returns a project that include project, global project and scoped resources by name.

        `GET /api/v1/projects/{name}/detailed`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_list_events(self, name: str) -> Any:
        """ListEvents returns a list of project events.

        `GET /api/v1/projects/{name}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_get_global_projects(self, name: str) -> Any:
        """Get returns a virtual project by name.

        `GET /api/v1/projects/{name}/globalprojects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_list_links(self, name: str) -> Any:
        """ListLinks returns all deep links for the particular project.

        `GET /api/v1/projects/{name}/links`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def project_service_get_sync_windows_state(self, name: str) -> Any:
        """GetSchedulesState returns true if there are any active sync syncWindows.

        `GET /api/v1/projects/{name}/syncwindows`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def project_service_update(self, project_metadata_name: str, body: dict[str, Any]) -> Any:
        """Update updates a project.

        `PUT /api/v1/projects/{project.metadata.name}`
        """
        raise NotImplementedError

    @capability()
    def project_service_create_token(self, project: str, role: str, body: dict[str, Any]) -> Any:
        """Create a new project token.

        `POST /api/v1/projects/{project}/roles/{role}/token`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def project_service_delete_token(
        self, project: str, role: str, iat: str, id: str | None = None
    ) -> Any:
        """Delete a new project token.

        `DELETE /api/v1/projects/{project}/roles/{role}/token/{iat}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_creds_service_list_repository_credentials(self, url: str | None = None) -> Any:
        """ListRepositoryCredentials gets a list of all configured repository credential sets.

        `GET /api/v1/repocreds`
        """
        raise NotImplementedError

    @capability()
    def repo_creds_service_create_repository_credentials(
        self, body: dict[str, Any], upsert: bool | None = None
    ) -> Any:
        """CreateRepositoryCredentials creates a new repository credential set.

        `POST /api/v1/repocreds`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_creds_service_update_repository_credentials(
        self, creds_url: str, body: dict[str, Any]
    ) -> Any:
        """UpdateRepositoryCredentials updates a repository credential set.

        `PUT /api/v1/repocreds/{creds.url}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_creds_service_delete_repository_credentials(self, url: str) -> Any:
        """DeleteRepositoryCredentials deletes a repository credential set from the configuration.

        `DELETE /api/v1/repocreds/{url}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_list_repositories(
        self,
        repo: str | None = None,
        force_refresh: bool | None = None,
        app_project: str | None = None,
    ) -> Any:
        """ListRepositories gets a list of all configured repositories.

        `GET /api/v1/repositories`
        """
        raise NotImplementedError

    @capability()
    def repository_service_create_repository(
        self, body: dict[str, Any], upsert: bool | None = None, creds_only: bool | None = None
    ) -> Any:
        """CreateRepository creates a new repository configuration.

        `POST /api/v1/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repository_service_update_repository(self, repo_repo: str, body: dict[str, Any]) -> Any:
        """UpdateRepository updates a repository configuration.

        `PUT /api/v1/repositories/{repo.repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_get(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """Get returns a repository or its credentials.

        `GET /api/v1/repositories/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repository_service_delete_repository(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """DeleteRepository deletes a repository from the configuration.

        `DELETE /api/v1/repositories/{repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_list_apps(
        self,
        repo: str,
        revision: str | None = None,
        app_name: str | None = None,
        app_project: str | None = None,
    ) -> Any:
        """ListApps returns list of apps in the repo.

        `GET /api/v1/repositories/{repo}/apps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_get_helm_charts(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """GetHelmCharts returns list of helm charts in the specified repository.

        `GET /api/v1/repositories/{repo}/helmcharts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_list_oci_tags(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """Repository service list oci tags.

        `GET /api/v1/repositories/{repo}/oci-tags`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_list_refs(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """Repository service list refs.

        `GET /api/v1/repositories/{repo}/refs`
        """
        raise NotImplementedError

    @capability()
    def repository_service_validate_access(
        self,
        repo: str,
        body: str,
        username: str | None = None,
        password: str | None = None,
        ssh_private_key: str | None = None,
        insecure: bool | None = None,
        tls_client_cert_data: str | None = None,
        tls_client_cert_key: str | None = None,
        type: str | None = None,
        name: str | None = None,
        enable_oci: bool | None = None,
        github_app_private_key: str | None = None,
        github_app_id: str | None = None,
        github_app_installation_id: str | None = None,
        github_app_enterprise_base_url: str | None = None,
        proxy: str | None = None,
        project: str | None = None,
        gcp_service_account_key: str | None = None,
        force_http_basic_auth: bool | None = None,
        use_azure_workload_identity: bool | None = None,
        bearer_token: str | None = None,
        insecure_oci_force_http: bool | None = None,
        azure_service_principal_client_id: str | None = None,
        azure_service_principal_client_secret: str | None = None,
        azure_service_principal_tenant_id: str | None = None,
        azure_active_directory_endpoint: str | None = None,
    ) -> Any:
        """ValidateAccess validates access to a repository with given parameters.

        `POST /api/v1/repositories/{repo}/validate`
        """
        raise NotImplementedError

    @capability()
    def repository_service_get_app_details(self, source_repo_url: str, body: dict[str, Any]) -> Any:
        """GetAppDetails returns application details by given path.

        `POST /api/v1/repositories/{source.repoURL}/appdetails`
        """
        raise NotImplementedError

    @capability()
    def session_service_create(self, body: dict[str, Any]) -> Any:
        """Create a new JWT for authentication and set a cookie if using HTTP.

        `POST /api/v1/session`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def session_service_delete(self) -> Any:
        """Delete an existing JWT cookie if using HTTP.

        `DELETE /api/v1/session`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def session_service_get_user_info(self) -> Any:
        """Get the current user's info.

        `GET /api/v1/session/userinfo`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def settings_service_get(self) -> Any:
        """Get returns Argo CD settings.

        `GET /api/v1/settings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def settings_service_get_plugins(self) -> Any:
        """Get returns Argo CD plugins.

        `GET /api/v1/settings/plugins`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repo_creds_service_list_write_repository_credentials(self, url: str | None = None) -> Any:
        """ListWriteRepositoryCredentials gets a list of all configured repository credential sets that have write access.

        `GET /api/v1/write-repocreds`
        """
        raise NotImplementedError

    @capability()
    def repo_creds_service_create_write_repository_credentials(
        self, body: dict[str, Any], upsert: bool | None = None
    ) -> Any:
        """CreateWriteRepositoryCredentials creates a new repository credential set with write access.

        `POST /api/v1/write-repocreds`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_creds_service_update_write_repository_credentials(
        self, creds_url: str, body: dict[str, Any]
    ) -> Any:
        """UpdateWriteRepositoryCredentials updates a repository credential set with write access.

        `PUT /api/v1/write-repocreds/{creds.url}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repo_creds_service_delete_write_repository_credentials(self, url: str) -> Any:
        """DeleteWriteRepositoryCredentials deletes a repository credential set with write access from the configuration.

        `DELETE /api/v1/write-repocreds/{url}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_list_write_repositories(
        self,
        repo: str | None = None,
        force_refresh: bool | None = None,
        app_project: str | None = None,
    ) -> Any:
        """ListWriteRepositories gets a list of all configured write repositories.

        `GET /api/v1/write-repositories`
        """
        raise NotImplementedError

    @capability()
    def repository_service_create_write_repository(
        self, body: dict[str, Any], upsert: bool | None = None, creds_only: bool | None = None
    ) -> Any:
        """CreateWriteRepository creates a new write repository configuration.

        `POST /api/v1/write-repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repository_service_update_write_repository(
        self, repo_repo: str, body: dict[str, Any]
    ) -> Any:
        """UpdateWriteRepository updates a write repository configuration.

        `PUT /api/v1/write-repositories/{repo.repo}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def repository_service_get_write(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """GetWrite returns a repository or its write credentials.

        `GET /api/v1/write-repositories/{repo}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def repository_service_delete_write_repository(
        self, repo: str, force_refresh: bool | None = None, app_project: str | None = None
    ) -> Any:
        """DeleteWriteRepository deletes a write repository from the configuration.

        `DELETE /api/v1/write-repositories/{repo}`
        """
        raise NotImplementedError

    @capability()
    def repository_service_validate_write_access(
        self,
        repo: str,
        body: str,
        username: str | None = None,
        password: str | None = None,
        ssh_private_key: str | None = None,
        insecure: bool | None = None,
        tls_client_cert_data: str | None = None,
        tls_client_cert_key: str | None = None,
        type: str | None = None,
        name: str | None = None,
        enable_oci: bool | None = None,
        github_app_private_key: str | None = None,
        github_app_id: str | None = None,
        github_app_installation_id: str | None = None,
        github_app_enterprise_base_url: str | None = None,
        proxy: str | None = None,
        project: str | None = None,
        gcp_service_account_key: str | None = None,
        force_http_basic_auth: bool | None = None,
        use_azure_workload_identity: bool | None = None,
        bearer_token: str | None = None,
        insecure_oci_force_http: bool | None = None,
        azure_service_principal_client_id: str | None = None,
        azure_service_principal_client_secret: str | None = None,
        azure_service_principal_tenant_id: str | None = None,
        azure_active_directory_endpoint: str | None = None,
    ) -> Any:
        """ValidateWriteAccess validates write access to a repository with given parameters.

        `POST /api/v1/write-repositories/{repo}/validate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def version_service_version(self) -> Any:
        """Version returns version information of the API server.

        `GET /api/version`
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
