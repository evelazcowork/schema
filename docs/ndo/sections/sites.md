# NDO: sites

Sites (List - Object)

Elements:
- name (required)
- apic_urls (required)
- username
- password
- id
- fabric_id
- location
- multisite
- multicast_tep
- bgp
- ospf
- routed_domain
- ospf_policies
- pods

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **apic_urls** (`array`) **(required)** - APIC URLs (List - String)
- **username** (`string`) - Username (String)
- **password** (`object`) - Password (String, Null)
- **id** (`integer`) - ID (Integer)
- Minimum value: 1
  - Range: 1 - ..
- **fabric_id** (`integer`) - Fabric ID (Integer)
- Default value: 1
- Minimum value: 1
  - Default: `1` | Range: 1 - ..
- **location** (`object`) - Location (Object)

Elements:
- long (required)
- lat (required)
  - **long** (`string`) **(required)** - Long (String)
  - **lat** (`string`) **(required)** - Lat (String)
- **multisite** (`boolean`) - Multisite (Boolean)
- Default value: true
  - Default: `true`
- **multicast_tep** (`string`) - Multicast TEP (String)
- IPv4 or IPv6 address
- **bgp** (`object`) - BGP (Object)

Elements:
- as
- password
  - **as** (`integer`) - AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
    - Range: 1 - 4294967295
  - **password** (`object`) - Password (String, Null)
- **ospf** (`object`) - OSPF (Object)

Elements:
- area_id
- area_type
  - **area_id** (`object`) - Area ID (Integer, String, String)
  - **area_type** (`string`) - Area Type (String)
- Default value: regular
- Allowed values: regular, stub, nssa
    - Allowed: `regular`, `stub`, `nssa` | Default: `regular`
- **routed_domain** (`string`) - Routed Domain (String)
  - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **ospf_policies** (`array`) - OSPF Policies (List - Object)

Elements:
- name (required)
- network_type
- priority
- interface_cost
- passive_interfac...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **network_type** (`string`) - Network Type (String)
- Default value: point-to-point
- Allowed values: point-to-point, broadcast
    - Allowed: `point-to-point`, `broadcast` | Default: `point-to-point`
  - **priority** (`integer`) - Priority (Integer)
- Default value: 1
- Maximum value: 255
    - Default: `1` | Range: .. - 255
  - **interface_cost** (`integer`) - Interface Cost (Integer)
- Maximum value: 65535
    - Range: .. - 65535
  - **passive_interface** (`boolean`) - Passive Interface (Boolean)
- Default value: false
    - Default: `false`
  - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
- Default value: false
    - Default: `false`
  - **advertise_subnet** (`boolean`) - Advertise Subnet (Boolean)
- Default value: false
    - Default: `false`
  - **bfd** (`boolean`) - BFD (Boolean)
- Default value: false
    - Default: `false`
  - **hello_interval** (`integer`) - Hello Interval (Integer)
- Default value: 10
- Minimum value: 1
- Maximum value: 65535
    - Default: `10` | Range: 1 - 65535
  - **dead_interval** (`integer`) - Dead Interval (Integer)
- Default value: 40
- Minimum value: 1
- Maximum value: 65535
    - Default: `40` | Range: 1 - 65535
  - **retransmit_interval** (`integer`) - Retransmit Interval (Integer)
- Default value: 5
- Minimum value: 1
- Maximum value: 65535
    - Default: `5` | Range: 1 - 65535
  - **retransmit_delay** (`integer`) - Retransmit Delay (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 450
    - Default: `1` | Range: 1 - 450
- **pods** (`array`) - Pods (List - Object)

Elements:
- id (required)
- unicast_tep
- spines
- external_tep_pools
  - **id** (`integer`) **(required)** - ID (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 255
    - Default: `1` | Range: 1 - 255
  - **unicast_tep** (`string`) - Unicast TEP (String)
- IPv4 or IPv6 address
  - **spines** (`array`) - Spines (List - Object)

Elements:
- id (required)
- name (required)
- bgp_peering
- bgp_route_reflector
- control_plane_...
    - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 4000
      - Range: 1 - 4000
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **bgp_peering** (`boolean`) - BGP Peering (Boolean)
- Default value: true
      - Default: `true`
    - **bgp_route_reflector** (`boolean`) - BGP Route Reflector (Boolean)
- Default value: false
      - Default: `false`
    - **control_plane_tep** (`string`) - Control Plane TEP (String)
- IPv4 or IPv6 address
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- port (required)
- module
- ip (required)
- mtu
- ospf
      - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **module** (`integer`) - Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
      - **mtu** (`object`) - MTU (String, Integer)
- Default value: inherit
        - Default: `inherit`
      - **ospf** (`object`) - OSPF (Object)

Elements:
- policy (required)
- authentication_type
- authentication_key
- authentication_key_id
        - **policy** (`string`) **(required)** - Policy (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **authentication_type** (`string`) - Authentication Type (String)
- Default value: none
- Allowed values: none, simple, md5
          - Allowed: `none`, `simple`, `md5` | Default: `none`
        - **authentication_key** (`object`) - Authentication Key (String, Null)
        - **authentication_key_id** (`integer`) - Authentication Key ID (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 255
          - Default: `1` | Range: 1 - 255
  - **external_tep_pools** (`array`) - External TEP Pools (List - Object)

Elements:
- ip (required)
    - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address