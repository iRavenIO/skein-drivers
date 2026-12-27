# `packages/vectors/vendor`

A copy of SQLite's vector extension vec1 and the two SQLite headers it needs. The build of [`skein-drivers-vectors`](../README.md) compiles it.

- **What:** vec1 0.8.
- **From:** SQLite 3.55.0, check-in `c63252be05c68d554991a6c822b67595ea358916c16f2c27d1c611000e56a985`. `vec1.c` is `ext/vec1/vec1.c` of <https://sqlite.org/2026/sqlite-src-3550000.zip>. The headers come from <https://sqlite.org/2026/sqlite-amalgamation-3550000.zip>.
- **Licence:** public domain ([LICENSE](LICENSE), <https://sqlite.org/copyright.html>).

## Contents

| File | What it is |
|---|---|
| [vec1.c](vec1.c) | The extension |
| [sqlite3.h](sqlite3.h) | SQLite's public header |
| [sqlite3ext.h](sqlite3ext.h) | SQLite's header for extensions |
| [VERSION](VERSION) | Version, source addresses and the SHA-256 sum of each of the three files |
| [LICENSE](LICENSE) | The public domain notice |

## How to use it

Installing the package runs [hatch_build.py](../hatch_build.py), which compiles `vec1.c` with `$CC` or `cc` into `src/skein_drivers_vectors/`. On x86-64 it builds the file twice, with and without AVX2. To check the files against their sums:

```console
cd packages/vectors/vendor && grep -v '^#' VERSION | shasum -a 256 -c
```

## Dependencies

- A C compiler at build time. Without one the package installs without the library, and the driver says so on first use.
- [sqlite.py](../src/skein_drivers_vectors/sqlite.py) loads the compiled library.

## Rules here

- Do not edit these files. To take a new version, replace all three and update `VERSION`; a test compares the sums.
- A library built elsewhere can be named in the setting `extension_path`.

## Test

```console
uv run pytest packages/vectors/tests/test_library.py -q
```
