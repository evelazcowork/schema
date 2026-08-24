# NXOS: security_group

Security Group (Object)

Elements:
- mac_segmentation
- security_groups
- class_maps
- policy_maps

## Attributes

- **mac_segmentation** (`object`) - MAC Segmentation (String, String)
- **security_groups** (`array`) - Security Groups (List - Object)

Elements:
- id (required)
- name
- match_connected_endpoints_ipv4
- match_connected_end...
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **name** (`string`) - Name (String)
  - **match_connected_endpoints_ipv4** (`array`) - Match Connected Endpoints Ipv4 (List - Object)

Elements:
- vrf (required)
- address (required)
    - **vrf** (`string`) **(required)** - VRF (String)
    - **address** (`object`) **(required)** - Address (String, String)
  - **match_connected_endpoints_ipv6** (`array`) - Match Connected Endpoints IPv6 (List - Object)

Elements:
- vrf (required)
- address (required)
    - **vrf** (`string`) **(required)** - VRF (String)
    - **address** (`object`) **(required)** - Address (String, String)
  - **match_vlans** (`object`) - Match Vlans (Object)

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
- **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- description
- filter_entries
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **filter_entries** (`array`) - Filter Entries (List - Object)

Elements:
- name (required)
- dscp
- fragments
- icmpv4_type
- icmpv6_type
    - **name** (`string`) **(required)** - Name (String)
    - **dscp** (`object`) - DSCP (Integer, String)
    - **fragments** (`boolean`) - Fragments (Boolean)
    - **icmpv4_type** (`object`) - Icmpv4 Type (Integer, String)
    - **icmpv6_type** (`object`) - Icmpv6 Type (Integer, String)
- **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- description
- classes
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **classes** (`array`) - Classes (List - Object)

Elements:
- class (required)
- action
- count
- log
- redirect
    - **class** (`string`) **(required)** - Class (String)
    - **action** (`object`) - Action (String, String)
    - **count** (`boolean`) - Count (Boolean)
    - **log** (`boolean`) - Log (Boolean)
    - **redirect** (`string`) - Redirect (String)