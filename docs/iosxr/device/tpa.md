# IOSXR: tpa

Tpa (Object)

Elements:
- logging
- statistics
- vrfs

## Attributes

- **logging** (`object`) - Logging (Object)

Elements:
- file_max_size_kb
- rotation_max_files
  - **file_max_size_kb** (`object`) - File Max Size Kb (Integer, String)
  - **rotation_max_files** (`object`) - Rotation Max Files (Integer, String)
- **statistics** (`object`) - Statistics (Object)

Elements:
- disable
- max_intf_events
- max_lpts_events
- update_frequency
  - **disable** (`boolean`) - Disable (Boolean)
  - **max_intf_events** (`object`) - Max Intf Events (Integer, String)
  - **max_lpts_events** (`object`) - Max Lpts Events (Integer, String)
  - **update_frequency** (`object`) - Update Frequency (Integer, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family_ipv4
- address_family_ipv6
- east_west_interfaces
  - **name** (`object`) **(required)** - Name (String, String)
  - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- default_route_mgmt
- update_source
- update_source_active_management
    - **default_route_mgmt** (`boolean`) - Default Route MGMT (Boolean)
    - **update_source** (`object`) - Update Source (String, String)
    - **update_source_active_management** (`boolean`) - Update Source Active Management (Boolean)
  - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- default_route_mgmt
- update_source
- update_source_active_management
    - **default_route_mgmt** (`boolean`) - Default Route MGMT (Boolean)
    - **update_source** (`object`) - Update Source (String, String)
    - **update_source_active_management** (`boolean`) - Update Source Active Management (Boolean)
  - **east_west_interfaces** (`array`) - East West Interfaces (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)