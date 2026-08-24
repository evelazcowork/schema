# IOSXE: spanning_tree

Spanning Tree (Object)

Elements:
- mode
- logging
- loopguard_default
- portfast_default
- portfast_bpduguard_default
- extend_system_id
- mst_instances
- vlans
- disabled

## Attributes

- **mode** (`object`) - Mode (String, String)
- **logging** (`boolean`) - Logging (Boolean)
- **loopguard_default** (`boolean`) - Loopguard Default (Boolean)
- **portfast_default** (`boolean`) - Portfast Default (Boolean)
- **portfast_bpduguard_default** (`boolean`) - Portfast Bpduguard Default (Boolean)
- **extend_system_id** (`boolean`) - Extend System ID (Boolean)
- **mst_instances** (`array`) - MST Instances (List - Object)

Elements:
- id (required)
- vlans
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
- **vlans** (`array`) - Vlans (List - Object)

Elements:
- id
- vlans
- priority
  - **id** (`object`) - ID (Integer, String)
  - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
  - **priority** (`object`) - Priority (Integer, String)
- **disabled** (`object`) - Disabled (Object)

Elements:
- vlans
  - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)