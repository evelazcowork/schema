# IOSXR: tftp

Tftp (Object)

Elements:
- client
- server

## Attributes

- **client** (`object`) - Client (Object)

Elements:
- vrfs
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- dscp
- retries
- source_interface
- timeout
    - **name** (`object`) **(required)** - Name (String, String)
    - **dscp** (`object`) - DSCP (String, Integer, String)
    - **retries** (`object`) - Retries (Integer, String)
    - **source_interface** (`object`) - Source Interface (String, String)
    - **timeout** (`object`) - Timeout (Integer, String)
- **server** (`object`) - Server (Object)

Elements:
- vrfs
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv4_dscp
- ipv4_homedir
- ipv4_max_servers
- ipv...
    - **name** (`object`) **(required)** - Name (String, String)
    - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (String, Integer, String)
    - **ipv4_homedir** (`object`) - Ipv4 Homedir (String, String)
    - **ipv4_max_servers** (`object`) - Ipv4 Max Servers (String, Integer, String)
    - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (String, Integer, String)
    - **ipv6_homedir** (`object`) - IPv6 Homedir (String, String)
    - **ipv6_max_servers** (`object`) - IPv6 Max Servers (String, Integer, String)