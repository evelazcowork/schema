# HYPERFABRIC: fabrics

Fabrics (List - Object)

Elements:
- name (required)
- topology
- description
- address
- city
- country
- location
- labels
- annotations
- nodes
- connections
- vrfs
- vnis

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **topology** (`string`) - Topology (String)
- Default value: MESH
- Allowed values: MESH, SPINE_LEAF
  - Allowed: `MESH`, `SPINE_LEAF` | Default: `MESH`
- **description** (`string`) - Description (String)
- **address** (`string`) - Address (String)
- **city** (`string`) - City (String)
- **country** (`string`) - Country (String)
- **location** (`string`) - Location (String)
- **labels** (`array`) - Labels (List - String)
- **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
- **nodes** (`array`) - Nodes (List - Object)

Elements:
- name (required)
- model (required)
- roles (required)
- description
- serial_number
-...
  - **name** (`string`) **(required)** - Name (String)
  - **model** (`string`) **(required)** - Model (String)
- Allowed values: HF6100-32D, HF6100-60L4D
    - Allowed: `HF6100-32D`, `HF6100-60L4D`
  - **roles** (`array`) **(required)** - Roles (List - String)
  - **description** (`string`) - Description (String)
  - **serial_number** (`string`) - Serial Number (String)
  - **location** (`string`) - Location (String)
  - **labels** (`array`) - Labels (List - String)
  - **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
  - **management_port** (`object`) - Management Port (Object)

Elements:
- name
- description
- cloud_urls
- ipv4_address
- ipv4_gateway
- ipv6_address
- ipv...
    - **name** (`string`) - Name (String)
    - **description** (`string`) - Description (String)
    - **cloud_urls** (`array`) - Cloud URLs (List - String)
    - **ipv4_address** (`string`) - Ipv4 Address (String)
- IPv4 or IPv6 address
    - **ipv4_gateway** (`string`) - Ipv4 Gateway (String)
- IPv4 or IPv6 address
    - **ipv6_address** (`string`) - IPv6 Address (String)
- IPv4 or IPv6 address
    - **ipv6_gateway** (`string`) - IPv6 Gateway (String)
- IPv4 or IPv6 address
    - **dns_addresses** (`array`) - DNS Addresses (List - String)
    - **ntp_addresses** (`array`) - NTP Addresses (List - String)
    - **no_proxy** (`array`) - No Proxy (List - String)
    - **proxy_address** (`string`) - Proxy Address (String)
    - **proxy_username** (`string`) - Proxy Username (String)
    - **proxy_password** (`string`) - Proxy Password (String)
  - **loopbacks** (`array`) - Loopbacks (List - Object)

Elements:
- name (required)
- ipv4_address
- ipv6_address
- description
- vrf
- labels
- anno...
    - **name** (`string`) **(required)** - Name (String)
    - **ipv4_address** (`string`) - Ipv4 Address (String)
- IPv4 or IPv6 address
    - **ipv6_address** (`string`) - IPv6 Address (String)
- IPv4 or IPv6 address
    - **description** (`string`) - Description (String)
    - **vrf** (`string`) - VRF (String)
    - **labels** (`array`) - Labels (List - String)
    - **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
  - **ports** (`array`) - Ports (List - Object)

Elements:
- name (required)
- roles (required)
- description
- enabled
- ipv4_addresses
- ipv6_ad...
    - **name** (`string`) **(required)** - Name (String)
    - **roles** (`array`) **(required)** - Roles (List - String)
    - **description** (`string`) - Description (String)
    - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: true
      - Default: `true`
    - **ipv4_addresses** (`array`) - Ipv4 Addresses (List - String)
    - **ipv6_addresses** (`array`) - IPv6 Addresses (List - String)
    - **prevent_forwarding** (`boolean`) - Prevent Forwarding (Boolean)
    - **vrf** (`string`) - VRF (String)
    - **labels** (`array`) - Labels (List - String)
    - **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
    - **sub_interfaces** (`array`) - Sub Interfaces (List - Object)

Elements:
- id (required)
- description
- enabled
- ipv4_addresses
- ipv6_addresses
- vl...
      - **id** (`integer`) **(required)** - ID (Integer)
      - **description** (`string`) - Description (String)
      - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: true
        - Default: `true`
      - **ipv4_addresses** (`array`) - Ipv4 Addresses (List - String)
      - **ipv6_addresses** (`array`) - IPv6 Addresses (List - String)
      - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 1
- Maximum value: 4094
        - Range: 1 - 4094
      - **vrf** (`string`) - VRF (String)
      - **labels** (`array`) - Labels (List - String)
      - **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
- **connections** (`array`) - Connections (List - Object)

Elements:
- local_node (required)
- local_port (required)
- remote_node (required)
- remote...
  - **local_node** (`string`) **(required)** - Local Node (String)
  - **local_port** (`string`) **(required)** - Local Port (String)
  - **remote_node** (`string`) **(required)** - Remote Node (String)
  - **remote_port** (`string`) **(required)** - Remote Port (String)
  - **description** (`string`) - Description (String)
  - **pluggable** (`string`) - Pluggable (String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- description
- asn
- vni
- labels
- annotations
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **asn** (`integer`) - Asn (Integer)
  - **vni** (`integer`) - Vni (Integer)
  - **labels** (`array`) - Labels (List - String)
  - **annotations** (`object`) - Annotations (Object)
- Map (key-value pairs)
- **vnis** (`array`) - Vnis (List - Object)

Elements:
- name (required)
- vni
- svi
- members
  - **name** (`string`) **(required)** - Name (String)
  - **vni** (`integer`) - Vni (Integer)
  - **svi** (`object`) - SVI (Object)

Elements:
- enabled
- ipv4_addresses
- ipv6_addresses
    - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: true
      - Default: `true`
    - **ipv4_addresses** (`array`) - Ipv4 Addresses (List - String)
    - **ipv6_addresses** (`array`) - IPv6 Addresses (List - String)
  - **members** (`array`) - Members (List - Object)

Elements:
- node
- nodes
- port
- ports
- vlan_id
    - **node** (`string`) - Node (String)
    - **nodes** (`array`) - Nodes (List - String)
    - **port** (`string`) - Port (String)
    - **ports** (`array`) - Ports (List - String)
    - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 2
- Maximum value: 3600
      - Range: 2 - 3600