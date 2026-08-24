# VXLAN: Policy - groups

_Generated: 2026-08-18 11:29_

Groups (List - Object)

Elements:
- name (required)
- priority
- policies

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **priority** (`integer`) - Priority (Integer)
- Minimum value: 1
- Maximum value: 1000
  - Range: 1 - 1000
- **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- priority
  - **name** (`string`) **(required)** - Name (String)
  - **priority** (`integer`) - Priority (Integer)
- Minimum value: 1
- Maximum value: 1000
    - Range: 1 - 1000