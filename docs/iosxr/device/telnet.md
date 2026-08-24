# IOSXR: telnet

Telnet (Object)

Elements:
- source_interface_ipv4
- source_interface_ipv6
- vrfs

## Attributes

- **source_interface_ipv4** (`object`) - Source Interface Ipv4 (String, String)
- **source_interface_ipv6** (`object`) - Source Interface IPv6 (String, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv4_dscp
- ipv4_max_servers
- ipv6_access_list
-...
  - **name** (`object`) **(required)** - Name (String, String)
  - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
  - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String)
  - **ipv4_max_servers** (`object`) - Ipv4 Max Servers (Integer, String)
  - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
  - **ipv6_max_servers** (`object`) - IPv6 Max Servers (Integer, String)