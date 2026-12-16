# Example extension (content package)

Complete example content package for the Coasti Planner: a React extension in
`src/frontend/` and Python extension modules in `src/backend/` (`tables/`,
`filters/`, `actions/`, `outlets/`, and `ingestions/`). Everything in this
repository is a working example: source code, configuration files, scripts, and
demo databases are checked in as reference content.

## Run in Docker

### Make changes using the dev container

1. Install Docker and the VS Code Dev Containers extension.
2. Open [`coasti_planner_content_example.code-workspace`](coasti_planner_content_example.code-workspace)
3. Create a .env to hold the REGISTRY_RO_TOKEN needed for framework
   installation.
4. Run **Dev Containers: Open Workspace in Container...**.
5. Once attached, start the backend and the extension in two terminals:

```bash
# terminal 1
coasti-planner --config config.dev.yml run

# terminal 2
pnpm dev
```

Open `http://localhost:8000`. See [`docker/README.md`](docker/README.md) for the
production compose file, checks, and container details.

### To start in production

```bash
docker compose -f docker/docker-compose.prod.yaml up --build
```

## Run on Host

Open [`coasti_planner_content_example.code-workspace`](coasti_planner_content_example.code-workspace)
for the same editor settings. The dev container supplies the Python interpreter; on the
host, select `.venv/bin/python` if the Python extension does not discover it.

### Install

**Frontend**

Install node >= 24 and pnpm >= 11. A read-only registry token is required until
the `@coasti` packages are public; see
[`docker/README.md`](docker/README.md#prerequisites). Export it before
installing:

```bash
export REGISTRY_RO_TOKEN="$(sed -n 's/^REGISTRY_RO_TOKEN=//p' .env | tail -n 1)"
pnpm config set "//git.linkfish.eu/api/packages/coasti/npm/:_authToken" "$REGISTRY_RO_TOKEN"
pnpm install
```

**Backend**

Install uv and create one environment containing the framework and the checks,
so mypy can resolve the framework types. The versions come from the `dev`
dependency group in [`pyproject.toml`](pyproject.toml):

```bash
uv venv .venv
uv pip install --python .venv/bin/python --group dev
source .venv/bin/activate
```

The example database `data/dummy.sqlite` is checked in. Regenerate it with:

```bash
python ./scripts/generate_dummy_database.py
```

### Configs

The backend is always started with a runtime config. This example checks in
both example configurations in the extension root:

- `config.dev.yml` — development mode with the extension Vite dev server
- `config.prod.yml` — production mode serving the built extension

Relative paths such as `extensions[].path` and `database` resolve against the
config file. Start the backend with one of these files directly, or pass your
own config path.

### Run

**Production (serves the prebuilt extension)**

```bash
pnpm build
coasti-planner --config config.prod.yml run
```

**Development (backend reload + Vite dev server)**

```bash
# terminal 1
coasti-planner --config config.dev.yml run

# terminal 2
pnpm dev
```

Visit `localhost:8000`; the extension hot-reloads from `http://localhost:5174`.

## Example CSV ingestion

`src/backend/ingestions/read_csv.py` declares the `ingest_table` table and an
ingestion that imports CSV rows into it. With the backend running, open the
extension's **Import CSV** screen, upload `data/ingest_valid.csv`, and the table
below the dropzone refreshes with the imported rows. The optional `id` column is
not required; the ingestion generates an ID when the column is missing.
**Download test CSV** generates a 2 MB file in the browser and downloads it as
`ingest_test.csv`. `data/ingest_invalid.csv` uses `planned` instead of the
required `soll` header and is rejected.

## Update from the template

This example content package was generated from the Coasti Planner framework's
Copier template; the upstream template is recorded in `.copier-answers.yml`.
Before updating, have a look at the
[framework changelog](https://git.linkfish.eu/coasti/coasti_planner/src/branch/main/CHANGELOG.md).
In our current early development phase, expect breaking changes.

```bash
copier update --trust --skip-answered
```

To pin a specific framework tag, pass it explicitly:

```bash
copier update --trust --vcs-ref <framework-tag>
```

## Development users

The backend seeds these accounts the first time it starts against an empty meta
database (`data/coasti_planner.sqlite`). The password is always the username;
they exist to exercise roles and cell permissions and must not be used outside
local development.

| Username     | Password     | Roles                             |
| ------------ | ------------ | --------------------------------- |
| `admin`      | `admin`      | `admin` (framework), `controller` |
| `bearbeiter` | `bearbeiter` | `bearbeiter`                      |
| `politiker`  | `politiker`  | `politiker`                       |

The `bearbeiter`, `controller`, and `politiker` roles belong to this example
extension's `src/backend/tables/dummy_table.py`: a user may edit a `betrag` or
`is_active` cell only when the row's `can_edit_roles` column contains one of
their roles and the row is in `draft` status. The framework-owned `admin` role
stays internal and is not exposed to extensions.

Seeding only runs while the users table is empty. Delete the meta database (or
its Docker volume) to seed again. The accounts are hardcoded in the framework's
`coasti_planner/db/seed.py` until user management exists.
