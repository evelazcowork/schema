# IOSXR: linux_networking

Linux Networking (Object)

Elements:
- exposed_interfaces
- linux_owned_vrf
- statistics_synchronization
- vrfs

## Attributes

- **exposed_interfaces** (`array`) - Exposed Interfaces (List - Object)

Elements:
- name (required)
- linux_managed
- statistics_synchronization
  - **name** (`object`) **(required)** - Name (String, String)
  - **linux_managed** (`object`) - Linux Managed (String, String)
  - **statistics_synchronization** (`object`) - Statistics Synchronization (String, String)
- **linux_owned_vrf** (`object`) - Linux Owned VRF (String, String)
- **statistics_synchronization** (`object`) - Statistics Synchronization (String, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family_ipv4
- address_family_ipv6
- disable
- east_west_inte...
  - **name** (`object`) **(required)** - Name (String, String)
  - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- default_route
- management_route
- software_forwarding
    - **default_route** (`object`) - Default Route (Object)

Elements:
- active_management
- interface
      - **active_management** (`boolean`) - Active Management (Boolean)
      - **interface** (`object`) - Interface (String, String)
    - **management_route** (`object`) - Management Route (Object)

Elements:
- interface
      - **interface** (`object`) - Interface (String, String)
    - **software_forwarding** (`boolean`) - Software Forwarding (Boolean)
  - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- default_route
- management_route
- software_forwarding
    - **default_route** (`object`) - Default Route (Object)

Elements:
- active_management
- interface
      - **active_management** (`boolean`) - Active Management (Boolean)
      - **interface** (`object`) - Interface (String, String)
    - **management_route** (`object`) - Management Route (Object)

Elements:
- interface
      - **interface** (`object`) - Interface (String, String)
    - **software_forwarding** (`boolean`) - Software Forwarding (Boolean)
  - **disable** (`boolean`) - Disable (Boolean)
  - **east_west_interfaces** (`array`) - East West Interfaces (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)