# APIC: pod_policies

Pod Policies (Object)

Elements:
- pods

## Attributes

- **pods** (`array`) - Pods (List - Object)

Elements:
- id (required)
- tep_pool
- data_plane_tep
- unicast_tep
- policy
- external_tep_pools
...
  - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 255
    - Range: 1 - 255
  - **tep_pool** (`string`) - TEP Pool (String)
- IPv4 or IPv6 address
  - **data_plane_tep** (`string`) - Data Plane TEP (String)
- IPv4 or IPv6 address
  - **unicast_tep** (`string`) - Unicast TEP (String)
- IPv4 or IPv6 address
  - **policy** (`string`) - Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **external_tep_pools** (`array`) - External TEP Pools (List - Object)

Elements:
- prefix (required)
- reserved_address_count (required)
    - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
    - **reserved_address_count** (`integer`) **(required)** - Reserved Address Count (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
  - **remote_pools** (`array`) - Remote Pools (List - Object)

Elements:
- id (required)
- remote_pool (required)
    - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 255
      - Range: 1 - 255
    - **remote_pool** (`string`) **(required)** - Remote Pool (String)
- IPv4 or IPv6 address
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
  - **resiliency_groups** (`array`) - Resiliency Groups (List - Object)

Elements:
- name (required)
- description
- remote_pool_ids
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **remote_pool_ids** (`array`) - Remote Pool Ids (List - Integer)