# HYPERFABRIC: users

Users (List - Object)

Elements:
- email (required)
- enabled
- role (required)
- labels

## Attributes

- **email** (`string`) **(required)** - Email (String)
- **enabled** (`boolean`) - Enabled (Boolean)
- Default value: true
  - Default: `true`
- **role** (`string`) **(required)** - Role (String)
- Default value: READ_ONLY
- Allowed values: ADMIN, READ_WRITE, READ_ONLY
  - Allowed: `ADMIN`, `READ_WRITE`, `READ_ONLY` | Default: `READ_ONLY`
- **labels** (`array`) - Labels (List - String)