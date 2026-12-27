# Driver `gitlab`: Integrations

[All groups](driver-gitlab.md)

## Capabilities

### `post_integrations_slack_options() -> Any`

Get Slack interactive component options.

`POST /api/v4/integrations/slack/options`

- Flags: neither
- A step that uses it is safe: no

### `post_integrations_slack_interactions() -> Any`

Process Slack interaction events.

`POST /api/v4/integrations/slack/interactions`

- Flags: neither
- A step that uses it is safe: no

### `post_integrations_slack_events(body: dict[str, typing.Any] | None = None) -> Any`

Receive Slack events.

`POST /api/v4/integrations/slack/events`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_services(id: str | int) -> Any`

List all active integrations.

`GET /api/v4/projects/{id}/services`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_services_apple_app_store(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Apple App Store integration.

`PUT /api/v4/projects/{id}/services/apple-app-store`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_asana(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Asana integration.

`PUT /api/v4/projects/{id}/services/asana`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_assembla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Assembla integration.

`PUT /api/v4/projects/{id}/services/assembla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_bamboo(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bamboo integration.

`PUT /api/v4/projects/{id}/services/bamboo`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_bugzilla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bugzilla integration.

`PUT /api/v4/projects/{id}/services/bugzilla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_buildkite(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Buildkite integration.

`PUT /api/v4/projects/{id}/services/buildkite`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_campfire(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Campfire integration.

`PUT /api/v4/projects/{id}/services/campfire`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_confluence(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Confluence integration.

`PUT /api/v4/projects/{id}/services/confluence`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_custom_issue_tracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Custom Issue Tracker integration.

`PUT /api/v4/projects/{id}/services/custom-issue-tracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_datadog(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Datadog integration.

`PUT /api/v4/projects/{id}/services/datadog`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_diffblue_cover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Diffblue Cover integration.

`PUT /api/v4/projects/{id}/services/diffblue-cover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_discord(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Discord integration.

`PUT /api/v4/projects/{id}/services/discord`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_drone_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Drone Ci integration.

`PUT /api/v4/projects/{id}/services/drone-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_emails_on_push(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Emails On Push integration.

`PUT /api/v4/projects/{id}/services/emails-on-push`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_external_wiki(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the External Wiki integration.

`PUT /api/v4/projects/{id}/services/external-wiki`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_gitlab_slack_application(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Gitlab Slack Application integration.

`PUT /api/v4/projects/{id}/services/gitlab-slack-application`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_google_play(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Play integration.

`PUT /api/v4/projects/{id}/services/google-play`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_hangouts_chat(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Hangouts Chat integration.

`PUT /api/v4/projects/{id}/services/hangouts-chat`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_harbor(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Harbor integration.

`PUT /api/v4/projects/{id}/services/harbor`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_irker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Irker integration.

`PUT /api/v4/projects/{id}/services/irker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_jenkins(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jenkins integration.

`PUT /api/v4/projects/{id}/services/jenkins`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_jira(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jira integration.

`PUT /api/v4/projects/{id}/services/jira`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_jira_cloud_app(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Jira Cloud App integration.

`PUT /api/v4/projects/{id}/services/jira-cloud-app`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_linear(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Linear integration.

`PUT /api/v4/projects/{id}/services/linear`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_matrix(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Matrix integration.

`PUT /api/v4/projects/{id}/services/matrix`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_mattermost_slash_commands(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost Slash Commands integration.

`PUT /api/v4/projects/{id}/services/mattermost-slash-commands`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_packagist(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Packagist integration.

`PUT /api/v4/projects/{id}/services/packagist`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_phorge(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Phorge integration.

`PUT /api/v4/projects/{id}/services/phorge`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_pipelines_email(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pipelines Email integration.

`PUT /api/v4/projects/{id}/services/pipelines-email`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_pivotaltracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pivotaltracker integration.

`PUT /api/v4/projects/{id}/services/pivotaltracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_pumble(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pumble integration.

`PUT /api/v4/projects/{id}/services/pumble`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_pushover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pushover integration.

`PUT /api/v4/projects/{id}/services/pushover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_redmine(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Redmine integration.

`PUT /api/v4/projects/{id}/services/redmine`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_ewm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Ewm integration.

`PUT /api/v4/projects/{id}/services/ewm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_youtrack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Youtrack integration.

`PUT /api/v4/projects/{id}/services/youtrack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_clickup(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Clickup integration.

`PUT /api/v4/projects/{id}/services/clickup`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_slack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Slack integration.

`PUT /api/v4/projects/{id}/services/slack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_microsoft_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Microsoft Teams integration.

`PUT /api/v4/projects/{id}/services/microsoft-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_mattermost(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost integration.

`PUT /api/v4/projects/{id}/services/mattermost`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_teamcity(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Teamcity integration.

`PUT /api/v4/projects/{id}/services/teamcity`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_telegram(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Telegram integration.

`PUT /api/v4/projects/{id}/services/telegram`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_unify_circuit(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Unify Circuit integration.

`PUT /api/v4/projects/{id}/services/unify-circuit`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_webex_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Webex Teams integration.

`PUT /api/v4/projects/{id}/services/webex-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_zentao(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Zentao integration.

`PUT /api/v4/projects/{id}/services/zentao`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_squash_tm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Squash Tm integration.

`PUT /api/v4/projects/{id}/services/squash-tm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_github(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Github integration.

`PUT /api/v4/projects/{id}/services/github`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_git_guardian(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Git Guardian integration.

`PUT /api/v4/projects/{id}/services/git-guardian`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_google_cloud_platform_artifact_registry(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Artifact Registry integration.

`PUT /api/v4/projects/{id}/services/google-cloud-platform-artifact-registry`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_google_cloud_platform_workload_identity_federation(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Workload Identity Federation integration.

`PUT /api/v4/projects/{id}/services/google-cloud-platform-workload-identity-federation`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_workday(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Workday integration.

`PUT /api/v4/projects/{id}/services/workday`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_mock_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mock Ci integration.

`PUT /api/v4/projects/{id}/services/mock-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_services_mock_monitoring(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Mock Monitoring integration.

`PUT /api/v4/projects/{id}/services/mock-monitoring`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_services_by_slug(id: str | int, slug: str) -> Any`

Disable an integration.

`DELETE /api/v4/projects/{id}/services/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_services_by_slug(id: str | int, slug: str) -> Any`

Retrieve integration settings.

`GET /api/v4/projects/{id}/services/{slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_services_mattermost_slash_commands_trigger(id: str | int, body: dict[str, typing.Any]) -> Any`

Trigger a slash command for mattermost-slash-commands.

`POST /api/v4/projects/{id}/services/mattermost_slash_commands/trigger`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_integrations(id: str | int) -> Any`

List all active integrations.

`GET /api/v4/projects/{id}/integrations`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_integrations_apple_app_store(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Apple App Store integration.

`PUT /api/v4/projects/{id}/integrations/apple-app-store`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_asana(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Asana integration.

`PUT /api/v4/projects/{id}/integrations/asana`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_assembla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Assembla integration.

`PUT /api/v4/projects/{id}/integrations/assembla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_bamboo(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bamboo integration.

`PUT /api/v4/projects/{id}/integrations/bamboo`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_bugzilla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bugzilla integration.

`PUT /api/v4/projects/{id}/integrations/bugzilla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_buildkite(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Buildkite integration.

`PUT /api/v4/projects/{id}/integrations/buildkite`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_campfire(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Campfire integration.

`PUT /api/v4/projects/{id}/integrations/campfire`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_confluence(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Confluence integration.

`PUT /api/v4/projects/{id}/integrations/confluence`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_custom_issue_tracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Custom Issue Tracker integration.

`PUT /api/v4/projects/{id}/integrations/custom-issue-tracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_datadog(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Datadog integration.

`PUT /api/v4/projects/{id}/integrations/datadog`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_diffblue_cover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Diffblue Cover integration.

`PUT /api/v4/projects/{id}/integrations/diffblue-cover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_discord(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Discord integration.

`PUT /api/v4/projects/{id}/integrations/discord`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_drone_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Drone Ci integration.

`PUT /api/v4/projects/{id}/integrations/drone-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_emails_on_push(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Emails On Push integration.

`PUT /api/v4/projects/{id}/integrations/emails-on-push`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_external_wiki(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the External Wiki integration.

`PUT /api/v4/projects/{id}/integrations/external-wiki`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_gitlab_slack_application(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Gitlab Slack Application integration.

`PUT /api/v4/projects/{id}/integrations/gitlab-slack-application`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_google_play(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Play integration.

`PUT /api/v4/projects/{id}/integrations/google-play`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_hangouts_chat(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Hangouts Chat integration.

`PUT /api/v4/projects/{id}/integrations/hangouts-chat`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_harbor(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Harbor integration.

`PUT /api/v4/projects/{id}/integrations/harbor`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_irker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Irker integration.

`PUT /api/v4/projects/{id}/integrations/irker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_jenkins(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jenkins integration.

`PUT /api/v4/projects/{id}/integrations/jenkins`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_jira(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jira integration.

`PUT /api/v4/projects/{id}/integrations/jira`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_jira_cloud_app(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Jira Cloud App integration.

`PUT /api/v4/projects/{id}/integrations/jira-cloud-app`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_linear(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Linear integration.

`PUT /api/v4/projects/{id}/integrations/linear`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_matrix(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Matrix integration.

`PUT /api/v4/projects/{id}/integrations/matrix`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_mattermost_slash_commands(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost Slash Commands integration.

`PUT /api/v4/projects/{id}/integrations/mattermost-slash-commands`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_packagist(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Packagist integration.

`PUT /api/v4/projects/{id}/integrations/packagist`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_phorge(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Phorge integration.

`PUT /api/v4/projects/{id}/integrations/phorge`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_pipelines_email(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pipelines Email integration.

`PUT /api/v4/projects/{id}/integrations/pipelines-email`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_pivotaltracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pivotaltracker integration.

`PUT /api/v4/projects/{id}/integrations/pivotaltracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_pumble(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pumble integration.

`PUT /api/v4/projects/{id}/integrations/pumble`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_pushover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pushover integration.

`PUT /api/v4/projects/{id}/integrations/pushover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_redmine(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Redmine integration.

`PUT /api/v4/projects/{id}/integrations/redmine`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_ewm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Ewm integration.

`PUT /api/v4/projects/{id}/integrations/ewm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_youtrack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Youtrack integration.

`PUT /api/v4/projects/{id}/integrations/youtrack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_clickup(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Clickup integration.

`PUT /api/v4/projects/{id}/integrations/clickup`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_slack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Slack integration.

`PUT /api/v4/projects/{id}/integrations/slack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_microsoft_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Microsoft Teams integration.

`PUT /api/v4/projects/{id}/integrations/microsoft-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_mattermost(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost integration.

`PUT /api/v4/projects/{id}/integrations/mattermost`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_teamcity(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Teamcity integration.

`PUT /api/v4/projects/{id}/integrations/teamcity`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_telegram(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Telegram integration.

`PUT /api/v4/projects/{id}/integrations/telegram`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_unify_circuit(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Unify Circuit integration.

`PUT /api/v4/projects/{id}/integrations/unify-circuit`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_webex_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Webex Teams integration.

`PUT /api/v4/projects/{id}/integrations/webex-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_zentao(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Zentao integration.

`PUT /api/v4/projects/{id}/integrations/zentao`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_squash_tm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Squash Tm integration.

`PUT /api/v4/projects/{id}/integrations/squash-tm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_github(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Github integration.

`PUT /api/v4/projects/{id}/integrations/github`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_git_guardian(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Git Guardian integration.

`PUT /api/v4/projects/{id}/integrations/git-guardian`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_google_cloud_platform_artifact_registry(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Artifact Registry integration.

`PUT /api/v4/projects/{id}/integrations/google-cloud-platform-artifact-registry`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_google_cloud_platform_workload_identity_federation(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Workload Identity Federation integration.

`PUT /api/v4/projects/{id}/integrations/google-cloud-platform-workload-identity-federation`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_workday(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Workday integration.

`PUT /api/v4/projects/{id}/integrations/workday`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_mock_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mock Ci integration.

`PUT /api/v4/projects/{id}/integrations/mock-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_integrations_mock_monitoring(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Mock Monitoring integration.

`PUT /api/v4/projects/{id}/integrations/mock-monitoring`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_integrations_by_slug(id: str | int, slug: str) -> Any`

Disable an integration.

`DELETE /api/v4/projects/{id}/integrations/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_integrations_by_slug(id: str | int, slug: str) -> Any`

Retrieve integration settings.

`GET /api/v4/projects/{id}/integrations/{slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_integrations_mattermost_slash_commands_trigger(id: str | int, body: dict[str, typing.Any]) -> Any`

Trigger a slash command for mattermost-slash-commands.

`POST /api/v4/projects/{id}/integrations/mattermost_slash_commands/trigger`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_integrations(id: str | int) -> Any`

List all active integrations.

`GET /api/v4/groups/{id}/integrations`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_integrations_apple_app_store(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Apple App Store integration.

`PUT /api/v4/groups/{id}/integrations/apple-app-store`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_asana(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Asana integration.

`PUT /api/v4/groups/{id}/integrations/asana`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_assembla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Assembla integration.

`PUT /api/v4/groups/{id}/integrations/assembla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_bamboo(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bamboo integration.

`PUT /api/v4/groups/{id}/integrations/bamboo`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_bugzilla(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Bugzilla integration.

`PUT /api/v4/groups/{id}/integrations/bugzilla`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_buildkite(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Buildkite integration.

`PUT /api/v4/groups/{id}/integrations/buildkite`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_campfire(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Campfire integration.

`PUT /api/v4/groups/{id}/integrations/campfire`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_confluence(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Confluence integration.

`PUT /api/v4/groups/{id}/integrations/confluence`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_custom_issue_tracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Custom Issue Tracker integration.

`PUT /api/v4/groups/{id}/integrations/custom-issue-tracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_datadog(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Datadog integration.

`PUT /api/v4/groups/{id}/integrations/datadog`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_diffblue_cover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Diffblue Cover integration.

`PUT /api/v4/groups/{id}/integrations/diffblue-cover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_discord(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Discord integration.

`PUT /api/v4/groups/{id}/integrations/discord`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_drone_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Drone Ci integration.

`PUT /api/v4/groups/{id}/integrations/drone-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_emails_on_push(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Emails On Push integration.

`PUT /api/v4/groups/{id}/integrations/emails-on-push`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_external_wiki(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the External Wiki integration.

`PUT /api/v4/groups/{id}/integrations/external-wiki`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_gitlab_slack_application(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Gitlab Slack Application integration.

`PUT /api/v4/groups/{id}/integrations/gitlab-slack-application`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_google_play(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Play integration.

`PUT /api/v4/groups/{id}/integrations/google-play`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_hangouts_chat(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Hangouts Chat integration.

`PUT /api/v4/groups/{id}/integrations/hangouts-chat`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_harbor(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Harbor integration.

`PUT /api/v4/groups/{id}/integrations/harbor`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_irker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Irker integration.

`PUT /api/v4/groups/{id}/integrations/irker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_jenkins(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jenkins integration.

`PUT /api/v4/groups/{id}/integrations/jenkins`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_jira(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Jira integration.

`PUT /api/v4/groups/{id}/integrations/jira`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_jira_cloud_app(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Jira Cloud App integration.

`PUT /api/v4/groups/{id}/integrations/jira-cloud-app`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_linear(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Linear integration.

`PUT /api/v4/groups/{id}/integrations/linear`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_matrix(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Matrix integration.

`PUT /api/v4/groups/{id}/integrations/matrix`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_mattermost_slash_commands(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost Slash Commands integration.

`PUT /api/v4/groups/{id}/integrations/mattermost-slash-commands`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_packagist(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Packagist integration.

`PUT /api/v4/groups/{id}/integrations/packagist`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_phorge(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Phorge integration.

`PUT /api/v4/groups/{id}/integrations/phorge`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_pipelines_email(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pipelines Email integration.

`PUT /api/v4/groups/{id}/integrations/pipelines-email`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_pivotaltracker(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pivotaltracker integration.

`PUT /api/v4/groups/{id}/integrations/pivotaltracker`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_pumble(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pumble integration.

`PUT /api/v4/groups/{id}/integrations/pumble`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_pushover(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Pushover integration.

`PUT /api/v4/groups/{id}/integrations/pushover`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_redmine(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Redmine integration.

`PUT /api/v4/groups/{id}/integrations/redmine`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_ewm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Ewm integration.

`PUT /api/v4/groups/{id}/integrations/ewm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_youtrack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Youtrack integration.

`PUT /api/v4/groups/{id}/integrations/youtrack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_clickup(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Clickup integration.

`PUT /api/v4/groups/{id}/integrations/clickup`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_slack(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Slack integration.

`PUT /api/v4/groups/{id}/integrations/slack`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_microsoft_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Microsoft Teams integration.

`PUT /api/v4/groups/{id}/integrations/microsoft-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_mattermost(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mattermost integration.

`PUT /api/v4/groups/{id}/integrations/mattermost`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_teamcity(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Teamcity integration.

`PUT /api/v4/groups/{id}/integrations/teamcity`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_telegram(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Telegram integration.

`PUT /api/v4/groups/{id}/integrations/telegram`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_unify_circuit(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Unify Circuit integration.

`PUT /api/v4/groups/{id}/integrations/unify-circuit`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_webex_teams(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Webex Teams integration.

`PUT /api/v4/groups/{id}/integrations/webex-teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_zentao(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Zentao integration.

`PUT /api/v4/groups/{id}/integrations/zentao`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_squash_tm(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Squash Tm integration.

`PUT /api/v4/groups/{id}/integrations/squash-tm`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_github(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Github integration.

`PUT /api/v4/groups/{id}/integrations/github`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_git_guardian(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Git Guardian integration.

`PUT /api/v4/groups/{id}/integrations/git-guardian`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_google_cloud_platform_artifact_registry(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Artifact Registry integration.

`PUT /api/v4/groups/{id}/integrations/google-cloud-platform-artifact-registry`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_google_cloud_platform_workload_identity_federation(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Google Cloud Platform Workload Identity Federation integration.

`PUT /api/v4/groups/{id}/integrations/google-cloud-platform-workload-identity-federation`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_workday(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Workday integration.

`PUT /api/v4/groups/{id}/integrations/workday`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_mock_ci(id: str | int, body: dict[str, typing.Any]) -> Any`

Create or update the Mock Ci integration.

`PUT /api/v4/groups/{id}/integrations/mock-ci`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_integrations_mock_monitoring(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update the Mock Monitoring integration.

`PUT /api/v4/groups/{id}/integrations/mock-monitoring`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_integrations_by_slug(id: str | int, slug: str) -> Any`

Disable an integration.

`DELETE /api/v4/groups/{id}/integrations/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_integrations_by_slug(id: str | int, slug: str) -> Any`

Retrieve integration settings.

`GET /api/v4/groups/{id}/integrations/{slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_slack_trigger(body: dict[str, typing.Any]) -> Any`

Trigger a global slack command.

`POST /api/v4/slack/trigger`

- Flags: neither
- A step that uses it is safe: no
