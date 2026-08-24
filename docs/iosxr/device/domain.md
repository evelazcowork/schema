# IOSXR: domain

Domain (Object)

Elements:
- default_flows_disable
- ipv4_hosts
- ipv6_hosts
- lists
- lookup_disable
- source_interface
- multicast
- name
- name_servers
- vrfs

## Attributes

- **default_flows_disable** (`boolean`) - Default Flows Disable (Boolean)
- **ipv4_hosts** (`array`) - Ipv4 Hosts (List - Object)

Elements:
- name (required)
- addresses
  - **name** (`object`) **(required)** - Name (String, String)
  - **addresses** (`array`) - Addresses (List - String)
- **ipv6_hosts** (`array`) - IPv6 Hosts (List - Object)

Elements:
- name (required)
- addresses
  - **name** (`object`) **(required)** - Name (String, String)
  - **addresses** (`array`) - Addresses (List - String)
- **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
  - **name** (`object`) **(required)** - Name (String, String)
- **lookup_disable** (`boolean`) - Lookup Disable (Boolean)
- **source_interface** (`object`) - Source Interface (String, String)
- **multicast** (`object`) - Multicast (String, String)
- **name** (`object`) - Name (String, String)
- **name_servers** (`array`) - Name Servers (List - Object)

Elements:
- address (required)
  - **address** (`object`) **(required)** - Address (String, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- ipv4_hosts
- ipv6_hosts
- lists
- lookup_disable
- source_interface
-...
  - **vrf** (`object`) **(required)** - VRF (String, String)
  - **ipv4_hosts** (`array`) - Ipv4 Hosts (List - Object)

Elements:
- name (required)
- addresses
    - **name** (`object`) **(required)** - Name (String, String)
    - **addresses** (`array`) - Addresses (List - String)
  - **ipv6_hosts** (`array`) - IPv6 Hosts (List - Object)

Elements:
- name (required)
- addresses
    - **name** (`object`) **(required)** - Name (String, String)
    - **addresses** (`array`) - Addresses (List - String)
  - **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **lookup_disable** (`boolean`) - Lookup Disable (Boolean)
  - **source_interface** (`object`) - Source Interface (String, String)
  - **multicast** (`object`) - Multicast (String, String)
  - **name** (`object`) - Name (String, String)
  - **name_servers** (`array`) - Name Servers (List - Object)

Elements:
- address (required)
    - **address** (`object`) **(required)** - Address (String, String)