"""The contract: issues and comments of Linear, and GraphQL for the rest. It holds the documents
that the driver sends. No I/O here (docs/linear.md)."""

from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

FIELDS = (
    "id identifier title description priority url createdAt updatedAt "
    "state { id name type } team { id key name } assignee { id name email } "
    "labels { nodes { id name } }"
)
CHANGED = "success issue { " + FIELDS + " }"
ISSUE_QUERY = "query Issue($id: String!) { issue(id: $id) { " + FIELDS + " } }"
ISSUES_QUERY = (
    "query Issues($filter: IssueFilter, $first: Int, $after: String) "
    "{ issues(filter: $filter, first: $first, after: $after) "
    "{ nodes { " + FIELDS + " } pageInfo { hasNextPage endCursor } } }"
)
TEAM_QUERY = "query Team($key: String!) { teams(filter: {key: {eq: $key}}) { nodes { id } } }"
CREATE_ISSUE_QUERY = (
    "mutation Create($input: IssueCreateInput!) { issueCreate(input: $input) { " + CHANGED + " } }"
)
UPDATE_ISSUE_QUERY = (
    "mutation Update($id: String!, $input: IssueUpdateInput!) "
    "{ issueUpdate(id: $id, input: $input) { " + CHANGED + " } }"
)
CREATE_COMMENT_QUERY = (
    "mutation Comment($input: CommentCreateInput!) { commentCreate(input: $input) "
    "{ success comment { id body url createdAt } } }"
)
NAMES = ("issue", "issues", "create_issue", "update_issue", "create_comment")


class Linear(Driver):
    """Read, open and change the issues of Linear, and comment on them.

    An issue has the fields it has in Linear's schema."""

    server: ClassVar[str] = "https://api.linear.app"
    graphql_path: ClassVar[str] = "/graphql"
    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "POST", "path": "/graphql"} for name in NAMES
    }

    @capability(read_only=True)
    def issue(self, id: str) -> Any:
        """One issue, by its id or its identifier such as ENG-123."""
        raise NotImplementedError

    @capability(read_only=True)
    def issues(self, filter: dict[str, Any] | None = None, limit: int | None = None) -> Any:
        """The issues that match Linear's `IssueFilter`, such as
        `{"team": {"key": {"eq": "ENG"}}}`. All of them, or with `limit` at most so many."""
        raise NotImplementedError

    @capability()
    def create_issue(
        self,
        team: str,
        title: str,
        description: str | None = None,
        state: str | None = None,
        assignee: str | None = None,
        priority: int | None = None,
        labels: list[str] | None = None,
        project: str | None = None,
    ) -> Any:
        """Open an issue. `team` is the key of the team, such as ENG, or its id. `state`,
        `assignee`, `labels` and `project` are ids. Doing it twice opens two."""
        raise NotImplementedError

    @capability()
    def update_issue(self, id: str, changes: dict[str, Any]) -> Any:
        """Change an issue. `changes` are the fields of Linear's `IssueUpdateInput`, such as
        `{"stateId": "..."}`."""
        raise NotImplementedError

    @capability()
    def create_comment(self, issue: str, body: str) -> Any:
        """Post a comment, in Markdown, on an issue. Doing it twice posts two."""
        raise NotImplementedError

    @capability(read_only=True)
    def graphql_read(self, query: str, variables: dict[str, Any] | None = None) -> Any:
        """A GraphQL document that only reads. One with a mutation is refused."""
        raise NotImplementedError

    @capability()
    def graphql(self, query: str, variables: dict[str, Any] | None = None) -> Any:
        """Any GraphQL document."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        limit = params.get("limit")
        if capability == "issues" and limit is not None and limit < 1:
            text = "limit is 1 or more"
            raise DriverError(text, kind="invalid_request", data={"sent": False})
        # The driver and the fake check a GraphQL document there.
        super().precheck(capability, params)
