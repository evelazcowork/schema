# VXLAN: Overlay Extensions - vrf_lites

_Generated: 2026-08-18 11:29_

VRF Lites (List - Object)

Elements:
- name (required)
- vrf (required)
- ospf
- bgp
- redistribution
- switches

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **vrf** (`string`) **(required)** - VRF (String)
- **ospf** (`object`) - OSPF (Object)

Elements:
- process (required)
- default_area
- areas
- distance
- bfd
  - **process** (`string`) **(required)** - Process (String)
    - Pattern: `^[A-Za-z0-9-_]{1,20}$`
  - **default_area** (`object`) - Default Area (Integer, String)
  - **areas** (`array`) - Areas (List - Object)

Elements:
- id
- area_type
- area_cost
- nssa
- default_information_originate
    - **id** (`object`) - ID (Integer, String)
    - **area_type** (`string`) - Area Type (String)
- Default value: standard
- Allowed values: standard, stub, nssa, totally_stub
      - Allowed: `standard`, `stub`, `nssa`, `totally_stub` | Default: `standard`
    - **area_cost** (`integer`) - Area Cost (Integer)
- Minimum value: 1
- Maximum value: 16777215
      - Range: 1 - 16777215
    - **nssa** (`object`) - Nssa (Object)

Elements:
- default_information_originate
- route_map
- no_redistribution
- no_summary
- translate
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **route_map** (`string`) - Route Map (String)
      - **no_redistribution** (`boolean`) - No Redistribution (Boolean)
      - **no_summary** (`boolean`) - No Summary (Boolean)
      - **translate** (`object`) - Translate (Object)

Elements:
- always
- never
- supress_fa
        - **always** (`boolean`) - Always (Boolean)
        - **never** (`boolean`) - Never (Boolean)
        - **supress_fa** (`boolean`) - Supress Fa (Boolean)
    - **default_information_originate** (`object`) - Default Information Originate (Object)

Elements:
- always
- route_map
      - **always** (`boolean`) - Always (Boolean)
      - **route_map** (`string`) - Route Map (String)
  - **distance** (`integer`) - Distance (Integer)
- Default value: 110
- Minimum value: 1
- Maximum value: 255
    - Default: `110` | Range: 1 - 255
  - **bfd** (`object`) - BFD (Object)

Elements:
- enabled
    - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: false
      - Default: `false`
- **bgp** (`object`) - BGP (Object)

Elements:
- best_path_as_path_relax
- graceful_restart
- graceful_restart_helper
- local_as
- address_fami...
  - **best_path_as_path_relax** (`boolean`) - Best Path AS Path Relax (Boolean)
- Default value: false
    - Default: `false`
  - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
- Default value: true
    - Default: `true`
  - **graceful_restart_helper** (`boolean`) - Graceful Restart Helper (Boolean)
- Default value: false
    - Default: `false`
  - **local_as** (`integer`) - Local AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
    - Range: 1 - 4294967295
  - **address_family_ipv4_unicast** (`object`) - Address Family Ipv4 Unicast (Object)

Elements:
- additional_paths_send
- additional_paths_receive
- additional_paths_se...
    - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
- Default value: false
      - Default: `false`
    - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
- Default value: false
      - Default: `false`
    - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
    - **default_originate** (`boolean`) - Default Originate (Boolean)
- Default value: false
      - Default: `false`
    - **ebgp_distance** (`integer`) - Ebgp Distance (Integer)
- Default value: 20
- Minimum value: 1
- Maximum value: 255
      - Default: `20` | Range: 1 - 255
    - **ibgp_distance** (`integer`) - Ibgp Distance (Integer)
- Default value: 200
- Minimum value: 1
- Maximum value: 255
      - Default: `200` | Range: 1 - 255
    - **local_distance** (`integer`) - Local Distance (Integer)
- Default value: 220
- Minimum value: 1
- Maximum value: 255
      - Default: `220` | Range: 1 - 255
  - **address_family_ipv6_unicast** (`object`) - Address Family IPv6 Unicast (Object)

Elements:
- additional_paths_send
- additional_paths_receive
- additional_paths_se...
    - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
- Default value: false
      - Default: `false`
    - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
- Default value: false
      - Default: `false`
    - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
    - **default_originate** (`boolean`) - Default Originate (Boolean)
- Default value: false
      - Default: `false`
    - **ebgp_distance** (`integer`) - Ebgp Distance (Integer)
- Default value: 20
- Minimum value: 1
- Maximum value: 255
      - Default: `20` | Range: 1 - 255
    - **ibgp_distance** (`integer`) - Ibgp Distance (Integer)
- Default value: 200
- Minimum value: 1
- Maximum value: 255
      - Default: `200` | Range: 1 - 255
    - **local_distance** (`integer`) - Local Distance (Integer)
- Default value: 220
- Minimum value: 1
- Maximum value: 255
      - Default: `220` | Range: 1 - 255
- **redistribution** (`array`) - Redistribution (List - Object)

Elements:
- source
- protocol_tag
- route_map_ipv4
- route_map_ipv6
  - **source** (`string`) - Source (String)
- Allowed values: bgp, ospf, static, direct
    - Allowed: `bgp`, `ospf`, `static`, `direct`
  - **protocol_tag** (`string`) - Protocol Tag (String)
  - **route_map_ipv4** (`string`) - Route Map Ipv4 (String)
  - **route_map_ipv6** (`string`) - Route Map IPv6 (String)
- **switches** (`array`) - Switches (List - Object)

Elements:
- name (required)
- router_id
- loopback_id
- static_routes
- interfaces
- bgp
- osp...
  - **name** (`string`) **(required)** - Name (String)
  - **router_id** (`string`) - Router ID (String)
- IPv4 or IPv6 address
  - **loopback_id** (`integer`) - Loopback ID (Integer)
- Maximum value: 1023
    - Range: .. - 1023
  - **static_routes** (`object`) - Static Routes (Object)

Elements:
- static_ipv4
- static_ipv6
    - **static_ipv4** (`array`) - Static Ipv4 (List - Object)

Elements:
- prefix
- route_tag
- next_hops
      - **prefix** (`string`) - Prefix (String)
- IPv4 or IPv6 address
      - **route_tag** (`integer`) - Route Tag (Integer)
- Maximum value: 4294967295
        - Range: .. - 4294967295
      - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- ip
- name
- track
- route_preference
        - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
        - **name** (`string`) - Name (String)
        - **track** (`integer`) - Track (Integer)
- Minimum value: 1
- Maximum value: 512
          - Range: 1 - 512
        - **route_preference** (`integer`) - Route Preference (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
    - **static_ipv6** (`array`) - Static IPv6 (List - Object)

Elements:
- prefix
- route_tag
- next_hops
      - **prefix** (`string`) - Prefix (String)
- IPv4 or IPv6 address
      - **route_tag** (`integer`) - Route Tag (Integer)
- Maximum value: 4294967295
        - Range: .. - 4294967295
      - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- ip
- name
- track
- route_preference
        - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
        - **name** (`string`) - Name (String)
        - **track** (`integer`) - Track (Integer)
- Minimum value: 1
- Maximum value: 512
          - Range: 1 - 512
        - **route_preference** (`integer`) - Route Preference (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- ospf
    - **name** (`object`) **(required)** - Name (String, String, String, String, String)
    - **ospf** (`object`) - OSPF (Object)

Elements:
- area
- auth_type
- auth_key_id
- auth_key
- cost
- passive_interface
- mtu_ignore
- advertise...
      - **area** (`object`) - Area (Integer, String)
      - **auth_type** (`string`) - Auth Type (String)
- Default value: none
- Allowed values: none, simple, md5
        - Allowed: `none`, `simple`, `md5` | Default: `none`
      - **auth_key_id** (`integer`) - Auth Key ID (Integer)
- Maximum value: 255
        - Range: .. - 255
      - **auth_key** (`string`) - Auth Key (String)
      - **cost** (`integer`) - Cost (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 65535
        - Default: `1` | Range: 1 - 65535
      - **passive_interface** (`boolean`) - Passive Interface (Boolean)
- Default value: false
        - Default: `false`
      - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
- Default value: false
        - Default: `false`
      - **advertise_subnet** (`boolean`) - Advertise Subnet (Boolean)
- Default value: false
        - Default: `false`
      - **bfd** (`object`) - BFD (Object)

Elements:
- enabled
        - **enabled** (`boolean`) - Enabled (Boolean)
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
      - **network_type** (`string`) - Network Type (String)
- Default value: broadcast
- Allowed values: point-to-point, broadcast
        - Allowed: `point-to-point`, `broadcast` | Default: `broadcast`
      - **priority** (`integer`) - Priority (Integer)
- Default value: 1
- Maximum value: 255
        - Default: `1` | Range: .. - 255
      - **lsa_retransmit_interval** (`integer`) - LSA Retransmit Interval (Integer)
- Default value: 5
- Minimum value: 1
- Maximum value: 65535
        - Default: `5` | Range: 1 - 65535
      - **lsa_transmit_delay** (`integer`) - LSA Transmit Delay (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 65535
        - Default: `1` | Range: 1 - 65535
  - **bgp** (`object`) - BGP (Object)

Elements:
- best_path_as_path_relax
- graceful_restart
- graceful_restart_helper
- local_as
- address_fami...
    - **best_path_as_path_relax** (`boolean`) - Best Path AS Path Relax (Boolean)
    - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
    - **graceful_restart_helper** (`boolean`) - Graceful Restart Helper (Boolean)
    - **local_as** (`integer`) - Local AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **address_family_ipv4_unicast** (`object`) - Address Family Ipv4 Unicast (Object)

Elements:
- additional_paths_send
- additional_paths_receive
- additional_paths_se...
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **ebgp_distance** (`integer`) - Ebgp Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
      - **ibgp_distance** (`integer`) - Ibgp Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
      - **local_distance** (`integer`) - Local Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
    - **address_family_ipv6_unicast** (`object`) - Address Family IPv6 Unicast (Object)

Elements:
- additional_paths_send
- additional_paths_receive
- additional_paths_se...
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **ebgp_distance** (`integer`) - Ebgp Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
      - **ibgp_distance** (`integer`) - Ibgp Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
      - **local_distance** (`integer`) - Local Distance (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
  - **ospf** (`object`) - OSPF (Object)

Elements:
- process (required)
- default_area
- areas
- distance
- bfd
    - **process** (`string`) **(required)** - Process (String)
      - Pattern: `^[A-Za-z0-9-_]{1,20}$`
    - **default_area** (`object`) - Default Area (Integer, String)
    - **areas** (`array`) - Areas (List - Object)

Elements:
- id
- area_type
- area_cost
- nssa
- default_information_originate
      - **id** (`object`) - ID (Integer, String)
      - **area_type** (`string`) - Area Type (String)
- Allowed values: standard, stub, nssa, totally_stub
        - Allowed: `standard`, `stub`, `nssa`, `totally_stub`
      - **area_cost** (`integer`) - Area Cost (Integer)
- Minimum value: 1
- Maximum value: 16777215
        - Range: 1 - 16777215
      - **nssa** (`object`) - Nssa (Object)

Elements:
- default_information_originate
- route_map
- no_redistribution
- no_summary
- translate
        - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
        - **route_map** (`string`) - Route Map (String)
        - **no_redistribution** (`boolean`) - No Redistribution (Boolean)
        - **no_summary** (`boolean`) - No Summary (Boolean)
        - **translate** (`object`) - Translate (Object)

Elements:
- always
- never
- supress_fa
          - **always** (`boolean`) - Always (Boolean)
          - **never** (`boolean`) - Never (Boolean)
          - **supress_fa** (`boolean`) - Supress Fa (Boolean)
      - **default_information_originate** (`object`) - Default Information Originate (Object)

Elements:
- always
- route_map
        - **always** (`boolean`) - Always (Boolean)
        - **route_map** (`string`) - Route Map (String)
    - **distance** (`integer`) - Distance (Integer)
- Minimum value: 1
- Maximum value: 255
      - Range: 1 - 255
    - **bfd** (`object`) - BFD (Object)

Elements:
- enabled
      - **enabled** (`boolean`) - Enabled (Boolean)
  - **bgp_peers** (`array`) - BGP Peers (List - Object)

Elements:
- address (required)
- remote_as
- local_as
- update_source
- description
- passwor...
    - **address** (`string`) **(required)** - Address (String)
- IPv4 or IPv6 address
    - **remote_as** (`integer`) - Remote AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **local_as** (`integer`) - Local AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **update_source** (`object`) - Update Source (String, String, String, String, String)
    - **description** (`string`) - Description (String)
    - **password** (`string`) - Password (String)
    - **bfd** (`object`) - BFD (Object)

Elements:
- enabled
      - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: false
        - Default: `false`
    - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
- Default value: false
      - Default: `false`
    - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
- Default value: false
      - Default: `false`
    - **remove_private_as_all** (`boolean`) - Remove Private AS All (Boolean)
- Default value: false
      - Default: `false`
    - **ebgp_multihop** (`integer`) - Ebgp Multihop (Integer)
- Minimum value: 2
- Maximum value: 255
      - Range: 2 - 255
    - **address_family_ipv4_unicast** (`object`) - Address Family Ipv4 Unicast (Object)

Elements:
- send_community
- send_ext_community
- allow_as_in
- allow_as_in_number...
      - **send_community** (`boolean`) - Send Community (Boolean)
- Default value: false
        - Default: `false`
      - **send_ext_community** (`boolean`) - Send EXT Community (Boolean)
- Default value: false
        - Default: `false`
      - **allow_as_in** (`boolean`) - Allow AS In (Boolean)
- Default value: false
        - Default: `false`
      - **allow_as_in_number** (`integer`) - Allow AS In Number (Integer)
- Default value: 3
- Minimum value: 1
- Maximum value: 10
        - Default: `3` | Range: 1 - 10
      - **as_override** (`boolean`) - AS Override (Boolean)
- Default value: false
        - Default: `false`
      - **default_originate** (`boolean`) - Default Originate (Boolean)
- Default value: false
        - Default: `false`
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
- Default value: false
        - Default: `false`
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
- Default value: false
        - Default: `false`
      - **weight** (`integer`) - Weight (Integer)
- Maximum value: 65535
        - Range: .. - 65535
      - **route_map_in** (`string`) - Route Map In (String)
      - **route_map_out** (`string`) - Route Map Out (String)
    - **address_family_ipv6_unicast** (`object`) - Address Family IPv6 Unicast (Object)

Elements:
- send_community
- send_ext_community
- allow_as_in
- allow_as_in_number...
      - **send_community** (`boolean`) - Send Community (Boolean)
- Default value: false
        - Default: `false`
      - **send_ext_community** (`boolean`) - Send EXT Community (Boolean)
- Default value: false
        - Default: `false`
      - **allow_as_in** (`boolean`) - Allow AS In (Boolean)
- Default value: false
        - Default: `false`
      - **allow_as_in_number** (`integer`) - Allow AS In Number (Integer)
- Default value: 3
- Minimum value: 1
- Maximum value: 10
        - Default: `3` | Range: 1 - 10
      - **as_override** (`boolean`) - AS Override (Boolean)
- Default value: false
        - Default: `false`
      - **default_originate** (`boolean`) - Default Originate (Boolean)
- Default value: false
        - Default: `false`
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
- Default value: false
        - Default: `false`
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
- Default value: false
        - Default: `false`
      - **weight** (`integer`) - Weight (Integer)
- Maximum value: 65535
        - Range: .. - 65535
      - **route_map_in** (`string`) - Route Map In (String)
      - **route_map_out** (`string`) - Route Map Out (String)
  - **redistribution** (`array`) - Redistribution (List - Object)

Elements:
- source
- protocol_tag
- route_map_ipv4
- route_map_ipv6
    - **source** (`string`) - Source (String)
- Allowed values: bgp, ospf, static, direct
      - Allowed: `bgp`, `ospf`, `static`, `direct`
    - **protocol_tag** (`string`) - Protocol Tag (String)
    - **route_map_ipv4** (`string`) - Route Map Ipv4 (String)
    - **route_map_ipv6** (`string`) - Route Map IPv6 (String)