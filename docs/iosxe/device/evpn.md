# IOSXE: evpn

Evpn (Object)

Elements:
- instances
- ethernet_segments
- replication_type
- mac_duplication_limit
- mac_duplication_time
- ip_duplication_limit
- ip_duplication_time
- router_id_interface_type
- router_id_interface_id
- default_gateway_advertise
- logging_peer_state
- route_target_auto_vni
- anycast_gateway_mac_auto
- multicast_advertise
- flooding_suppression_address_resolution_disable

## Attributes

- **instances** (`array`) - Instances (List - Object)

Elements:
- number
- vlan_based
  - **number** (`object`) - Number (Integer, String)
  - **vlan_based** (`object`) - Vlan Based (Object)

Elements:
- replication_type
- encapsulation
- auto_route_target
- rd
- route_target_imports
- rout...
    - **replication_type** (`object`) - Replication Type (String, String)
    - **encapsulation** (`object`) - Encapsulation (String, String)
    - **auto_route_target** (`boolean`) - Auto Route Target (Boolean)
    - **rd** (`string`) - Rd (String)
    - **route_target_imports** (`array`) - Route Target Imports (List - String)
    - **route_target_exports** (`array`) - Route Target Exports (List - String)
    - **ip_local_learning_disable** (`boolean`) - IP Local Learning Disable (Boolean)
    - **ip_local_learning_enable** (`boolean`) - IP Local Learning Enable (Boolean)
    - **default_gateway_advertise** (`boolean`) - Default Gateway Advertise (Boolean)
    - **re_originate_route_type5** (`boolean`) - Re Originate Route Type5 (Boolean)
    - **multicast_advertise** (`object`) - Multicast Advertise (String, String)
- **ethernet_segments** (`array`) - Ethernet Segments (List - Object)

Elements:
- es_value (required)
- df_election_wait_time
- redundancy
- identifier
  - **es_value** (`object`) **(required)** - Es Value (Integer, String)
  - **df_election_wait_time** (`object`) - Df Election Wait Time (Integer, String)
  - **redundancy** (`object`) - Redundancy (String, String)
  - **identifier** (`object`) - Identifier (String, String, String, String, String)
- **replication_type** (`object`) - Replication Type (String, String)
- **mac_duplication_limit** (`object`) - MAC Duplication Limit (Integer, String)
- **mac_duplication_time** (`object`) - MAC Duplication Time (Integer, String)
- **ip_duplication_limit** (`object`) - IP Duplication Limit (Integer, String)
- **ip_duplication_time** (`object`) - IP Duplication Time (Integer, String)
- **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
- **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
- **default_gateway_advertise** (`boolean`) - Default Gateway Advertise (Boolean)
- **logging_peer_state** (`boolean`) - Logging Peer State (Boolean)
- **route_target_auto_vni** (`boolean`) - Route Target Auto Vni (Boolean)
- **anycast_gateway_mac_auto** (`boolean`) - Anycast Gateway MAC Auto (Boolean)
- **multicast_advertise** (`boolean`) - Multicast Advertise (Boolean)
- **flooding_suppression_address_resolution_disable** (`boolean`) - Flooding Suppression Address Resolution Disable (Boolean)