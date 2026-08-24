# NDO: system_config

System Config (Object)

Elements:
- banner

## Attributes

- **banner** (`object`) - Banner (Object)

Elements:
- alias
- type
- message
- state
  - **alias** (`string`) - Alias (String)
  - **type** (`string`) - Type (String)
- Default value: informational
- Allowed values: informational, warning, critical
    - Allowed: `informational`, `warning`, `critical` | Default: `informational`
  - **message** (`string`) - Message (String)
  - **state** (`string`) - State (String)
- Default value: active
- Allowed values: active, inactive
    - Allowed: `active`, `inactive` | Default: `active`