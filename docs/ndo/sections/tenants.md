# NDO: tenants

Tenants (List - Object)

Elements:
- name (required)
- description
- sites
- users
- orchestrator_only

## Attributes

- **name** (`string`) **(required)** - Name (String)
  - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **description** (`string`) - Description (String)
  - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
- **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- azure_subscription_id
- azure_shared_tenant
  - **name** (`string`) **(required)** - Name (String)
  - **azure_subscription_id** (`string`) - Azure Subscription ID (String)
  - **azure_shared_tenant** (`string`) - Azure Shared Tenant (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- domain
  - **name** (`string`) **(required)** - Name (String)
  - **domain** (`string`) - Domain (String)
- **orchestrator_only** (`boolean`) - Orchestrator Only (Boolean)
- Default value: true
  - Default: `true`