# IOSXE: Interface - ranges

_Generated: 2026-08-18 11:22_

Ranges (Object)

Elements:
- ethernets
- port_channels

## Attributes

- **ethernets** (`array`) - Ethernets (List - Object)

Elements:
- type (required)
- from (required)
- to (required)
- managed
- interface_groups
- ...
  - **type** (`object`) **(required)** - Type (String, String)
  - **from** (`string`) **(required)** - From (String)
  - **to** (`string`) **(required)** - To (String)
  - **managed** (`boolean`) - Managed (Boolean)
  - **interface_groups** (`object`) - Interface Groups (Array, String)
  - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
- **port_channels** (`array`) - Port Channels (List - Object)

Elements:
- from (required)
- to (required)
- managed
- interface_groups
- interface_grou...
  - **from** (`object`) **(required)** - From (Integer, String)
  - **to** (`object`) **(required)** - To (Integer, String)
  - **managed** (`boolean`) - Managed (Boolean)
  - **interface_groups** (`object`) - Interface Groups (Array, String)
  - **interface_group_policy** (`object`) - Interface Group Policy (String, String)