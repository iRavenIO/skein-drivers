# Drivers made from an OpenAPI description

Package `skein-drivers-openapi`, import `skein_drivers_openapi`. It is not a driver itself, and its `pyproject.toml` says so (`[tool.skein] library = true`), so `skein lint` asks for no entry point. It holds two things: a generator that writes the contract of a driver from the official OpenAPI description of a service, and what every generated driver shares: `OpenApiDriver`, which turns a capability into an HTTP request, follows pages and gives errors their kind, and `ScriptedOpenApi`, its fake.

A generated driver has two classes:

| Class | Where | What it is |
|---|---|---|
| the contract, such as `Pets` | `generated.py` | one capability for each operation of the service, and the raw calls. Written by the generator, never by hand |
| the driver, such as `PetsApi(Pets, OpenApiDriver)` | `driver.py` | a few lines written by hand: how this service pages, and what it does in its own way |

## A driver for a service of your own

The example is a bookshop. Its description is [templates/generated/vendor/openapi.yaml](../templates/generated/vendor/openapi.yaml), and the finished package is [templates/generated/](../templates/generated/README.md).

1. **Get the description** from the provider: one file, Swagger 2.0 or OpenAPI 3.0, 3.1 or 3.2. Note its address and the day.

2. **Make the package**, in a clone of this repository:

   ```console
   uv sync --all-extras
   uv run python scripts/new.py driver bookshop --generated templates/generated/vendor/openapi.yaml \
       --url https://api.bookshop.example/openapi.yaml --fetched 2026-12-23
   ```

   `packages/bookshop/` now holds the contract `Bookshop`, the driver `BookshopApi`, the fake `ScriptedBookshop` and the tests. `--class BookShop` changes the name of the classes. `--only` and `--skip` choose the operations. For a real package, add its names to `pyproject.toml` too ([CONTRIBUTING.md](../CONTRIBUTING.md), step 2).

   More than one file makes one contract: name them all, with one `--url` for each. `--query NAME` leaves out a query parameter that the driver sends itself, as `--header` does for a header. A paging style sees the headers of each page, and a body of a `+json` media type is sent under that name.

3. **Say how the service pages**, in `driver.py`. The bookshop has numbered pages:

   ```python
   class BookshopApi(Bookshop, OpenApiDriver):
       paging = PagePaging()          # the parameters `page` and `per_page`
   ```

   What else can differ goes here too: `headers` for a header with every request, `idempotency_header`, `auth` in `Config`, or a capability written by hand. In a capability written by hand, call `self._operation("list_books", {...})` with every argument for the generated request. A path argument is one part of the path; `slashed = frozenset({"path"})` lets the argument `path` hold `/`, as for a file in a repository.

4. **Record answers** for the operations that steps use. Write `fixtures/list_books.json` by hand, from the provider's documentation:

   ```json
   [{"isbn": "9780142437247", "title": "Moby-Dick"}, {"isbn": "9780141186160", "title": "The Sea, the Sea"}]
   ```

5. **Read the table of flags** in `tests/test_flags.py`, then run `make check`.

6. **Use it** in a step of a project:

   ```python
   from skein import Result, given


   @given(
       "the books about {subject}",
       drivers={"bookshop": ["list_books"]},
       outputs={"titles": list},
   )
   def books_about(ctx, subject):
       """The titles of the books about a subject."""
       found = ctx.drivers.bookshop.list_books(subject=subject)
       return Result(0, outputs={"titles": [book["title"] for book in found]})
   ```

   ```skein
   FLOW: Books

     SCENARIO: Main
       GIVEN the books about {input.subject}
         AS [found]
   ```

   ```toml
   # skein.toml
   [drivers.bookshop]
   use = "skein_drivers_bookshop:ScriptedBookshop"     # then BookshopApi, with the token in the environment
   ```

   With `--input subject=sea` the fake gives both titles.

For a new version of the description, see "A new description" in the README of the package.

## The generator

```console
python -m skein_drivers_openapi.generate vendor/openapi.yaml --package . --name pets \
    --url https://pets.example/openapi.yaml --fetched 2026-12-23
```

It reads Swagger 2.0 and OpenAPI 3.0, 3.1 and 3.2 ([Versions](#versions)), as JSON or YAML, from a file; it never uses the network. It needs the extra `generate` (`ruff` formats the code). It writes:

| File | What it is |
|---|---|
| `src/skein_drivers_<name>/generated.py` | the contract |
| `fixtures/<class>.yaml` | a script for a fake, with an empty answer for every capability |
| `vendor/<description>` | the description, byte for byte |
| `vendor/VERSION` | its file, SHA-256, title, version, URL and day, and the choices below |

| Option | Meaning |
|---|---|
| `--name` | the driver's name, such as `github` |
| `--class` | the contract's name when capitals are not enough, such as `GitHub` |
| `--url`, `--fetched` | where the description came from, and the day. Without them `VERSION` says `not given` |
| `--names` | `id`, the usual one, or `path`: name the operations after their method and path ([Names](#names)) |
| `--header` | a header that the driver sends itself, such as `Notion-Version`, so no capability asks for it |
| `--prefix` | what stands before every path of the description, such as `/wiki/api/v2`. Generated calls send it, and a raw call to a path that is not safe to repeat is refused with it |
| `--graphql` | the path of GraphQL, such as `/graphql`, for a service that has it too ([GraphQL](#graphql)) |
| `--only`, `--skip` | keep or leave out operations by tag, `operationId` or capability. A pattern may hold `*`; both may be given more than once |
| `--unsafe` | take the flag away from operations that are not safe to repeat, by `operationId` or capability ([Flags](#flags)). `*` and more than once, as above |

- The output is checked in, so a review sees what changed. The same input gives the same bytes.
- A choice in `VERSION` is used again when the option is not given. `--only '*'` takes everything back in.
- The URL and the day are kept only while the description is the same file.
- A `$ref` to another file is refused: bundle the description first.
- Everything in the description is treated as text. None of it can become code.
- It ends with one line, such as `pets: 12 operations`. A failure has three lines on the error stream: what happened, why, and what to do now. The exit status is then 1, or 2 for a mistake in the arguments.
- It writes through `skein.look` of the core, which came with core 0.10.0, so this package asks for `skein-core>=0.10.0,<2`. The drivers it makes do not import it.

### Versions

| Version | How it is read |
|---|---|
| OpenAPI 3.0, 3.1 | as it is |
| Swagger 2.0 | turned into the shape of 3.0 first, in memory. The same service gives the same contract, byte for byte. The server is `https` when `schemes` has it; without a `host` there is no server in the description, and `base_url` says it |
| OpenAPI 3.2 | with the method `query`, and a media type behind a `$ref` |

- Every other version is refused.
- An operation that the runtime cannot send is refused by name, unless `--skip` leaves it out: a method under `additionalOperations`, a parameter in `querystring`, and in 2.0 `collectionFormat: tsv`.
- `QUERY` only reads by the standard, and still has no flag: only `GET` and `HEAD` are `read_only`.
- A list in a form (`formData` in 2.0) is sent as the forms of 3.0 are: `collectionFormat` is not looked at there.
- The file in `vendor/` stays the provider's own.

### Names

- A capability is named after the `operationId` in snake case: `repos/list-for-org` is `repos_list_for_org`.
- An operation without an id, or whose id gives the same name as another one, is named after its method and path: `GET /pets/{petId}` is `get_pets_by_pet_id`. If two are still the same, the later path gets `_2`.
- With `--names path` the ids are not used, because those of some services are only the path in one word. The name is the method and the words of the path. A start such as `/api/v4` and a value inside the path are left out; a value at the end is `by_<name>`: `GET /api/v4/projects/{id}/issues/{iid}` is `get_projects_issues_by_iid`. When two operations have one name, both keep every value: `post_todos_by_id_mark_as_done`. If two paths differ only in `/-/`, that part is `dash`.
- A name depends on the other operations only when two are the same. So a new description can change a name when it brings such a pair; the diff shows it.
- A name that Python or the driver uses itself gets `_op`: `import_op`, `settings_op`. One that starts with a digit starts with `op_`.
- The names come from the whole description, so `--only` and `--skip` never change them.
- An argument is named the same way. A Python keyword, `self` and `body` get `_`: `from_`. The second of two equal names gets its place: `id_query`.

### What an operation becomes

- A part of a path that may be left out, `(-/)` in the description of GitLab, is left out.
- Arguments: the path, then what is required, then the rest with the default `None`. Path, query and header parameters are there. Cookies are not, and neither are `Accept`, `Content-Type` and `Authorization`, as the standard says.
- The request body is the argument `body`. JSON is taken when there is a choice, then a form.
- Types are simple ones: `str`, `int`, `float`, `bool`, `list[…]`, `dict[str, Any]`, a union of these, or `Any`. Allowed values and formats are not checked; the service does that.
- Every capability gives `Any`: the answer is not checked against the description.
- The docstring is the summary with the method and the path. The docstring of the class lists the operations by their first tag.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the service: `https://…`, `http://…` or `unix:///path/to/socket` | none, needed; a generated driver gives the one of the description |
| `token` | A secret, from the environment. With `basic`: `name:password` | none; needed unless `auth` is `none` |
| `auth` | `bearer`, `basic`, `header:<name>` (the token in that header) or `none` | `bearer` |
| `timeout` | Seconds without an answer before a request gives up | 30 |
| `max_answer_mb` | An answer above this many MB is refused; `api_download` saves a file | 64 |
| `page_size` | Entries of one page of a list. 0 leaves it to the service | 100 |
| `max_pages` | Pages of one list at most | 100 |
| `user_agent` | The name the service sees | `skein-drivers-openapi/<version>` |
| `ca_file` | A file with certificates that are trusted beside the public ones ([Certificates and sockets](#certificates-and-sockets)) | none |
| `client_certificate` | A file with the certificate that shows the server who asks | none |
| `client_key` | A secret: the key of `client_certificate`, as text | none: the key is in that file |

- Without a token, any `auth` but `none` stops the step before a request. A forgotten token never becomes a request without one. The core cannot tell before the run, because the need depends on `auth`.
- A driver of a service that needs no token sets `auth` to `none` in its `Config`: `auth: str = setting("none", doc="…")`.
- A way in of its own, such as an app that signs, overrides `_check_auth` in the `Config` and `_auth` in the driver ([github.md](github.md)).
- A driver that makes a token calls `self.secret(token)` before it uses it. From then on the core masks the token in the whole job: outputs, log, call records and errors ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md)). The driver masks it in its own messages too, because it cuts a long message, and the core does not find half a token.
- A driver of a service that always needs one makes the secret required: `token: str = setting(secret=True, doc="…")`. A missing token is then a plan problem.
- A driver without lists takes `RequestConfig` for its `Config`, which has no `page_size` and `max_pages`.

### Certificates and sockets

- **An authority of your own.** Name its certificate, in PEM, in `ca_file`. It is trusted beside the public ones. A failed check is `unavailable` with `sent: False`, and the message names `ca_file`.
- **There is no setting that turns the check off.** Who wants one has the wrong certificate.
- **A client certificate** goes to the scheme, host and port of `base_url` only. Another host that a redirect or a list leads to does not get it. The library takes the key from a file only, so the driver writes `client_key` to a file that only its user can read, and removes it at once. A key with a password is refused.
- **Files** are paths relative to the project. A worker on another machine needs the files too: put them in the project, or mount them at the same path. A key never belongs in the project: give it as the secret `client_key`.
- **A Unix socket.** With `base_url: unix:///var/run/service.sock` every request goes to the socket, without a proxy. A redirect or a next page that names another host than `localhost` is refused. `graphql` asks at `/`.

## Short-lived tokens

Microsoft and Google give a program a token for about an hour. `skein_drivers_openapi.login` has a class for each way.

| Way | Class | What the driver gives it |
|---|---|---|
| Client credentials of Microsoft Entra | `ClientCredentials` | `tenant`, `client_id`, `client_secret`, the `scope`. [The standard](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-client-creds-grant-flow) |
| Service account of Google | `ServiceAccount` | the JSON text of the key, the `scopes`, a `subject` if it acts for a user. [The standard](https://developers.google.com/identity/protocols/oauth2/service-account). It needs the extra `skein-drivers-openapi[sign]` |

A driver adds the settings to its `Config`, each secret optional and with `secret=True`, and names the way:

```python
class Config(OpenApiConfig):
    tenant: str = setting(doc="The tenant.")
    client_id: str = setting(doc="The id of the app.")
    client_secret: str | None = setting(None, secret=True, doc="The secret of the app.")

    def _check_auth(self) -> None:
        login.require(self, "client_secret")

def _login(self) -> login.Login:
    c = self.config
    return login.ClientCredentials(c.tenant, c.client_id, c.client_secret, "https://graph.microsoft.com/.default")
```

`_login` gives `None` when the settings ask for another way, such as a `token`.

- **Where the token goes.** To the scheme, host and port of `base_url` only, as `Authorization: Bearer`.
- **How long it lives.** It is kept in the driver object, never in the store. It is renewed five minutes before it ends. After a 401 on a `read_only` or `idempotent` call, a new one is asked for once and the call is sent again.
- **Masking.** The token, the secret, the key and the signed request go to `self.secret` before they are used.
- **The key of Google** names the address that gives the token. Only `https://oauth2.googleapis.com/token` is taken.
- **Failures** of the login have `sent: False`, because the request of the step did not go out: a refusal is `auth` (429: `rate_limit`), no answer or a server error is `unavailable`.
- The request for a token uses `ca_file` and the proxy of the environment. It gets no client certificate.

## Arguments

- An argument that is `None` is not sent.
- A value in a path is encoded, a `/` too. An empty value, `.` and `..` are refused, because they would mean another operation.
- A list or an object in the query is written in the style of the description.
- `body` is data: an object for JSON and for a form. In a `multipart/form-data` body, `bytes` or `(name, bytes)` is a file. Any other media type takes `bytes` or text.

The answer is data: JSON as it is, a text as `str`, anything else as `bytes`, and `None` when the service sends nothing. `HEAD` gives `{"status": …, "headers": {…}}`.

## The raw call

The description of a service can lack an operation. Six capabilities send one request to any path below `base_url`, and `api_download` saves what `api_get` reads into a file ([Files](#files)):

| Capability | Flag |
|---|---|
| `api_get(path, params)`, `api_head(path, params)` | `read_only` |
| `api_put(path, params, body)`, `api_delete(path, params, body)` | `idempotent` |
| `api_post(path, params, body)`, `api_patch(path, params, body)` | none |
| `api_download(path, to, query, sha256)` | `idempotent` |

The path starts with `/`; the query goes in `params`. A raw call is one request: it does not follow pages. In Python code outside a step, `driver.api("GET", "/path")` picks the capability. A step names the one it needs, because a step may only call what it declares.

## GraphQL

A driver generated with `--graphql <path>` has two more capabilities. Both send a document and give the `data` of the answer; its errors become driver errors, as in the driver [`graphql`](graphql.md).

| Capability | Flag |
|---|---|
| `graphql(query, variables)` | none, because the document may hold a mutation |
| `graphql_read(query, variables)` | `read_only`; a document with a mutation is refused before it is sent |

## Flags

The flag of a capability comes from the HTTP method, and it is a safety rule: `GET` and `HEAD` are `read_only`, `PUT` and `DELETE` are `idempotent`, and every other method has no flag. The core tries only the first two kinds again. `flags(Contract)` gives all of them, for the test that each package has.

### A method with another meaning

Some services do not keep to the meaning of their methods: a `PUT` starts a new run, a `GET` makes a new login. `--unsafe` takes the flag away. It can never give one.

- A pattern that fits no operation is an error. So is one that fits a `POST` or a `PATCH`, which have no flag.
- The choice is stored in `vendor/VERSION`. To take it back, remove its line there.
- The docstring of the capability says `Not safe to repeat.`, and the table `operations` holds the mark. So `flags`, `openapi_contract` and the key of `ONCE` follow it. No pages are followed for such a `GET`.
- The raw calls keep the flag of their method, so they refuse the path: `api_get`, `api_head`, `api_put` and `api_delete` give `invalid_request` with `sent: False` and name the capability. This is also so for an operation that `--skip` leaves out.
- The path is compared loosely: other values, encoded letters, `%2F`, capitals, a `/` at the end, empty and `-` parts, `;` parts and an ending such as `.json` make no difference. It is better to refuse a path too many.

## Files

Every driver with `api_get` has `api_download(path, to, query=None, sha256=None)`. It is one `GET` with all the rules of `api_get`: the same paths are refused, the same headers and login are used, and the token goes to the service's own host only. The answer streams into the file `to`, and the call gives `path`, `size` and `sha256`.

```python
found = ctx.drivers.github.api_download("/repos/octocat/Hello-World/tarball/main", "source.tar.gz")
```

- The flag is `idempotent`: the core may repeat the call, and a dry run does not write the file.
- A relative `to` is below the project's folder; one that leads out is refused. An absolute one is taken as it is, so a step can give a path in `ctx.workdir`.
- A `to` that is a link stays one: its target is written.
- With `sha256`, the file gets its name only when it has that sum.
- The content goes into a part file that only the owner can read. The new file has the mode of the file it replaces, else that of the umask. After a drop, a timeout or a failed connection the old file stays and no part is left.

Other answers are read into memory. One above the setting `max_answer_mb` (64) is an error of the kind `invalid_request`. An answer to a `POST` that is a file is only kept in memory, so this limit holds for it: raise the setting for a large one.

A driver that refuses a good status, such as the sign-in page of a proxy, does it in `_check_answer`, not after `_send`: it runs for data and for files, before a file gets its name.

A driver's own download calls `_save`, which writes the same way and does not take a file for a login page because of its name. One that reads a long text piece by piece calls `_stream`.

## Secrets and logins

A driver says where its secrets are. Nothing is guessed.

| Attribute | What it names |
|---|---|
| `fresh_secrets` | the operations, or `POST /path/{id}` for a raw call, whose answer holds a new secret, and the fields, each a name or `parent.name`. A driver that knows them by the path of the answer overrides `_secret_names`. No other answer is looked at, because an outsider who writes into one could choose what gets masked. A value shorter than 8 characters is never taken. |
| `secret_path` | a path that holds a secret, from its first group to the end. The path is read as a server may read it (`%XX` decoded once, `//` as `/`, capitals ignored, a missing first `/` added). Records and errors show `***`. |
| `login_paths` | the pages where one logs in. A redirect there is an error of the kind `auth`. The content of a file is not judged this way. |

A body that is a file is sent again from its start after a new token. If it cannot be read twice, the call fails with `auth`. A file must be opened as bytes.

## Pages

A driver names the style of its service in `paging`:

| Style | How it finds the next page |
|---|---|
| `LinkPaging()` | the address with `rel="next"` in the `Link` header; one marked `results="false"` is none |
| `NextPaging(answer="next")` | the address at that place of the answer. One on another host is refused |
| `CursorPaging(param="cursor", answer="meta.next")` | the value at that place of the answer, sent back in `param`. `last` is the place of a flag that is true on the last page |
| `OffsetPaging(param="offset", last="isLast", total="total")` | the number of entries so far, until the answer says that it is the last page, or that there are no more than `total`, or until a page is empty |
| `PagePaging(param="page")` | the next number, until a page is empty or shorter than the first one |

A service with more than one style overrides `_paging_of(name, given)`, which gives the style of an operation, or `None` when a call is one request ([jira.md](jira.md#pages)). One with better pages for some of its lists overrides `_first_page` ([gitlab.md](gitlab.md#pages)).

`size_param` is the parameter that takes `page_size`, `max_size` the largest page the service allows, and `items` is the place of the list when an answer has more than one.

- A `GET` operation gives all pages as one answer. An answer that is an object is the last page, with the entries of all pages.
- A caller that gives the parameter of the page (`param`) gets that page only.
- After `max_pages` the driver stops, writes a warning to the log, and puts `truncated` in the call record.
- The address of a next page on another host is refused, because the token would go there.

## Errors

A request that fails is a `DriverError` of the core. Its `data` is a dict, which a step reads as `error.data`; the call record has it too, masked, as `error_data`:

| What happened | Kind | `data` |
|---|---|---|
| status 401, 403 | `auth` | `status` |
| status 403 with `Retry-After`, or with no request left | `rate_limit` | `status` |
| status 404 | `not_found` | `status` |
| status 409, 422 and every other 4xx | `invalid_request` | `status` |
| status 408 | `timeout` | `status` |
| status 429 | `rate_limit` | `status` |
| status 5xx | `unavailable` | `status` |
| no answer in time | `timeout` | |
| the connection was never made, or a proxy refused to make it | `unavailable` | `sent: False` |
| a call that the driver refuses: a wrong path, a header that cannot be, a GraphQL document it cannot use | `invalid_request` | `sent: False` |
| a token that no header may hold | `auth` | `sent: False` |
| the connection broke later | `unavailable` | |

**`sent: False` means that nothing went out**, so nothing can have happened. Without it, nobody knows. This matters for a line with `ONCE` and a value: after a `timeout` or an `unavailable` without `sent: False`, the core keeps its record, the line fails with `interrupted`, and no later run does it again ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#a-lost-answer)). `skein once forget` frees it.

`retry_after_s` comes from `Retry-After`, or for a rate limit from `X-RateLimit-Reset` and `RateLimit-Reset`. The driver has no retry loop: the core tries again. The token never appears in a message.

`GET` and `HEAD` follow up to five redirects. The token goes along only on the same host. Any other method is not redirected; the error names the new address.

## ONCE

When the service takes an idempotency key, its driver names the header in `idempotency_header`. A capability without a flag then sends the key of the line's `ONCE`. A second such call in the same step sends the key with `-2`, because it is another change. The core gives the key as `self.once_key`: a hash, the same one in every run for the same value. Outside a line with `ONCE` and a value it is `None`, and nothing is sent.

## The record of a call

Each call record holds the method, the path without the query, and the status; `pages` when there was more than one, and `truncated`.

## The fake

`ScriptedOpenApi` is the fake of any generated driver. A driver package ships one in one line, and step packages use it in their tests:

```python
class ScriptedPets(Pets, ScriptedOpenApi):
    """The fake."""
```

- It answers from `fixtures/<capability>.json`. The file holds the answer as the capability gives it, with all pages joined. The answers are written by hand from the provider's documentation, never copied from a real account.
- A file may hold a script of the core's fakes instead: `{"$sequence": [...]}` or `{"$raise": "message"}`.
- `ScriptedPets(answers={"get_pet": {"id": 1}})` gives an answer in the test itself; it wins over the file.
- `ScriptedPets(folder="...")` reads another folder.
- A capability without an answer raises an error that names it. With `empty=True` it gives `None`.
- `calls` holds every call with its arguments.

A binding can use it, so a whole flow runs without the service: `use = "skein_drivers_pets:ScriptedPets"`.

## Testing a driver

```python
from skein_drivers_openapi import flags
from skein_drivers_openapi.testing import openapi_contract

TestPets = openapi_contract(ScriptedPets)
```

The class that `openapi_contract` gives runs the core's contract suite over the fake, reads every recorded answer, and checks that every flag follows from the HTTP method. Each package also has a test that lists its capabilities with `flags(Pets)`.
