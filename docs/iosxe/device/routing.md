# IOSXE: routing

Routing (Object)

Elements:
- bgp
- eigrp_processes
- ospf_processes
- isis_processes
- static_routes

## Attributes

- **bgp** (`object`) - BGP (Object)

Elements:
- as_number (required)
- router_id
- router_id_interface_type
- router_id_interface_id
- templat...
  - **as_number** (`object`) **(required)** - AS Number (Integer, String)
  - **router_id** (`object`) - Router ID (String, String)
  - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
  - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
  - **template_peer_policies** (`array`) - Template Peer Policies (List - Object)

Elements:
- name (required)
- send_community
- route_maps
- route_reflector_clie...
    - **name** (`object`) **(required)** - Name (String, String)
    - **send_community** (`object`) - Send Community (String, String)
    - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- route_map_name (required)
      - **direction** (`object`) **(required)** - Direction (String, String)
      - **route_map_name** (`object`) **(required)** - Route Map Name (String, String)
    - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
    - **allowas_in_as_number** (`object`) - Allowas In AS Number (Integer, String)
    - **as_override_split_horizon** (`boolean`) - AS Override Split Horizon (Boolean)
  - **default_ipv4_unicast** (`boolean`) - Default Ipv4 Unicast (Boolean)
  - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
  - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv4_mvpn
- ipv6_unicast
- vpnv4_unicast
- vpnv6_unicast
- l2vpn_evp...
    - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- aggregate_addresses
- networks
- neighbors
- vrfs
- redistribute
- admin_distances
- ...
      - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- mask (required)
        - **address** (`object`) **(required)** - Address (String, String)
        - **mask** (`object`) **(required)** - Mask (String, String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- mask
- route_map
- backdoor
        - **network** (`object`) **(required)** - Network (String, String)
        - **mask** (`object`) - Mask (String, String)
        - **route_map** (`string`) - Route Map (String)
        - **backdoor** (`boolean`) - Backdoor (Boolean)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
        - **ip** (`object`) **(required)** - IP (String, String)
        - **activate** (`boolean`) - Activate (Boolean)
        - **send_community** (`object`) - Send Community (String, String)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
        - **default_originate** (`boolean`) - Default Originate (Boolean)
        - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
        - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- name (required)
          - **direction** (`object`) **(required)** - Direction (String, String)
          - **name** (`string`) **(required)** - Name (String)
        - **inherit_peer_policy** (`string`) - Inherit Peer Policy (String)
          - Pattern: `^[a-zA-Z0-9_-]+$`
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- advertise_l2vpn_evpn
- router_id
- router_id_interface_type
- router_...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
        - **router_id** (`object`) - Router ID (String, String)
        - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
        - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- mask (required)
- summary_only
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, String)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- mask
- route_map
- backdoor
          - **network** (`object`) **(required)** - Network (String, String)
          - **mask** (`object`) - Mask (String, String)
          - **route_map** (`string`) - Route Map (String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- remote_as (required)
- description
- shutdown
- cluster_id
- log_...
          - **ip** (`object`) **(required)** - IP (String, String)
          - **remote_as** (`object`) **(required)** - Remote AS (Integer, String)
          - **description** (`string`) - Description (String)
          - **shutdown** (`boolean`) - Shutdown (Boolean)
          - **cluster_id** (`object`) - Cluster ID (String, String)
          - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`string`) - Password (String)
          - **timers_keepalive** (`object`) - Timers Keepalive (Integer, String)
          - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
          - **timers_minimum_holdtime** (`object`) - Timers Minimum Holdtime (Integer, String)
          - **fall_over_default_route_map** (`string`) - Fall Over Default Route Map (String)
          - **fall_over_bfd** (`boolean`) - Fall Over BFD (Boolean)
          - **fall_over_bfd_multi_hop** (`boolean`) - Fall Over BFD Multi Hop (Boolean)
          - **fall_over_bfd_single_hop** (`boolean`) - Fall Over BFD Single Hop (Boolean)
          - **fall_over_bfd_check_control_plane_failure** (`boolean`) - Fall Over BFD Check Control Plane Failure (Boolean)
          - **fall_over_bfd_strict_mode** (`boolean`) - Fall Over BFD Strict Mode (Boolean)
          - **fall_over_maximum_metric_route_map** (`string`) - Fall Over Maximum Metric Route Map (String)
          - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
          - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
          - **local_as** (`object`) - Local AS (Integer, String)
          - **local_as_no_prepend** (`boolean`) - Local AS No Prepend (Boolean)
          - **local_as_replace_as** (`boolean`) - Local AS Replace AS (Boolean)
          - **local_as_dual_as** (`boolean`) - Local AS Dual AS (Boolean)
          - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
          - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
          - **activate** (`boolean`) - Activate (Boolean)
          - **send_community** (`object`) - Send Community (String, String)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
          - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- name (required)
            - **direction** (`object`) **(required)** - Direction (String, String)
            - **name** (`string`) **(required)** - Name (String)
          - **ebgp_multihop** (`boolean`) - Ebgp Multihop (Boolean)
          - **ebgp_multihop_max_hop** (`object`) - Ebgp Multihop Max Hop (Integer, String)
          - **ha_mode_graceful_restart** (`boolean`) - Ha Mode Graceful Restart (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
          - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
        - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
          - **connected** (`boolean`) - Connected (Boolean)
          - **connected_route_map** (`string`) - Connected Route Map (String)
          - **connected_metric** (`object`) - Connected Metric (Integer, String)
          - **static** (`boolean`) - Static (Boolean)
          - **static_route_map** (`string`) - Static Route Map (String)
          - **static_metric** (`object`) - Static Metric (Integer, String)
        - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- distance (required)
- source_ip (required)
- wildcard (required)
- acl
          - **distance** (`object`) **(required)** - Distance (Integer, String)
          - **source_ip** (`object`) **(required)** - Source IP (String, String)
          - **wildcard** (`object`) **(required)** - Wildcard (String, String)
          - **acl** (`string`) - ACL (String)
        - **distance_bgp_external** (`object`) - Distance BGP External (Integer, String)
        - **distance_bgp_internal** (`object`) - Distance BGP Internal (Integer, String)
        - **distance_bgp_local** (`object`) - Distance BGP Local (Integer, String)
        - **maximum_paths_ebgp** (`object`) - Maximum Paths Ebgp (Integer, String)
        - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
        - **import_path_selection_all** (`boolean`) - Import Path Selection All (Boolean)
      - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
        - **connected** (`boolean`) - Connected (Boolean)
        - **connected_route_map** (`string`) - Connected Route Map (String)
        - **connected_metric** (`object`) - Connected Metric (Integer, String)
        - **static** (`boolean`) - Static (Boolean)
        - **static_route_map** (`string`) - Static Route Map (String)
        - **static_metric** (`object`) - Static Metric (Integer, String)
      - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- distance (required)
- source_ip (required)
- wildcard (required)
- acl
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **source_ip** (`object`) **(required)** - Source IP (String, String)
        - **wildcard** (`object`) **(required)** - Wildcard (String, String)
        - **acl** (`string`) - ACL (String)
      - **distance_bgp_external** (`object`) - Distance BGP External (Integer, String)
      - **distance_bgp_internal** (`object`) - Distance BGP Internal (Integer, String)
      - **distance_bgp_local** (`object`) - Distance BGP Local (Integer, String)
      - **maximum_paths_ebgp** (`object`) - Maximum Paths Ebgp (Integer, String)
      - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
    - **ipv4_mvpn** (`object`) - Ipv4 Mvpn (Object)

Elements:
- neighbors
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
        - **ip** (`object`) **(required)** - IP (String, String)
        - **activate** (`boolean`) - Activate (Boolean)
        - **send_community** (`object`) - Send Community (String, String)
    - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- networks
- vrfs
- neighbors
- redistribute
      - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- route_map
- backdoor
        - **network** (`object`) **(required)** - Network (String, String)
        - **route_map** (`string`) - Route Map (String)
        - **backdoor** (`boolean`) - Backdoor (Boolean)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- advertise_l2vpn_evpn
- networks
- redistribute
        - **vrf** (`string`) **(required)** - VRF (String)
        - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- route_map
- backdoor
- evpn
          - **network** (`object`) **(required)** - Network (String, String)
          - **route_map** (`string`) - Route Map (String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **evpn** (`boolean`) - Evpn (Boolean)
        - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
          - **connected** (`boolean`) - Connected (Boolean)
          - **connected_route_map** (`string`) - Connected Route Map (String)
          - **connected_metric** (`object`) - Connected Metric (Integer, String)
          - **static** (`boolean`) - Static (Boolean)
          - **static_route_map** (`string`) - Static Route Map (String)
          - **static_metric** (`object`) - Static Metric (Integer, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
        - **ip** (`object`) **(required)** - IP (String, String)
        - **activate** (`boolean`) - Activate (Boolean)
        - **send_community** (`object`) - Send Community (String, String)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
        - **default_originate** (`boolean`) - Default Originate (Boolean)
        - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
        - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- name (required)
          - **direction** (`object`) **(required)** - Direction (String, String)
          - **name** (`string`) **(required)** - Name (String)
      - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
        - **connected** (`boolean`) - Connected (Boolean)
        - **connected_route_map** (`string`) - Connected Route Map (String)
        - **connected_metric** (`object`) - Connected Metric (Integer, String)
        - **static** (`boolean`) - Static (Boolean)
        - **static_route_map** (`string`) - Static Route Map (String)
        - **static_metric** (`object`) - Static Metric (Integer, String)
    - **vpnv4_unicast** (`object`) - Vpnv4 Unicast (Object)

Elements:
- enable
      - **enable** (`boolean`) - Enable (Boolean)
    - **vpnv6_unicast** (`object`) - Vpnv6 Unicast (Object)

Elements:
- enable
      - **enable** (`boolean`) - Enable (Boolean)
    - **l2vpn_evpn** (`object`) - L2Vpn Evpn (Object)

Elements:
- rewrite_evpn_rt_asn
- bgp_nexthop_trigger_delay
- neighbors
      - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
      - **bgp_nexthop_trigger_delay** (`object`) - BGP Nexthop Trigger Delay (Integer, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
        - **ip** (`object`) **(required)** - IP (String, String)
        - **activate** (`boolean`) - Activate (Boolean)
        - **send_community** (`object`) - Send Community (String, String)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
        - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- in_out (required)
- name (required)
          - **in_out** (`object`) **(required)** - In Out (String, String)
          - **name** (`string`) **(required)** - Name (String)
        - **inherit_peer_policy** (`string`) - Inherit Peer Policy (String)
          - Pattern: `^[a-zA-Z0-9_-]+$`
  - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- remote_as
- description
- shutdown
- cluster_id
- disable_connect...
    - **ip** (`object`) **(required)** - IP (String, String)
    - **remote_as** (`object`) - Remote AS (Integer, String)
    - **description** (`string`) - Description (String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **cluster_id** (`object`) - Cluster ID (String, String)
    - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
    - **fall_over_default_enable** (`boolean`) - Fall Over Default Enable (Boolean)
    - **fall_over_default_route_map** (`string`) - Fall Over Default Route Map (String)
    - **fall_over_bfd** (`boolean`) - Fall Over BFD (Boolean)
    - **fall_over_bfd_multi_hop** (`boolean`) - Fall Over BFD Multi Hop (Boolean)
    - **fall_over_bfd_single_hop** (`boolean`) - Fall Over BFD Single Hop (Boolean)
    - **fall_over_bfd_check_control_plane_failure** (`boolean`) - Fall Over BFD Check Control Plane Failure (Boolean)
    - **fall_over_bfd_strict_mode** (`boolean`) - Fall Over BFD Strict Mode (Boolean)
    - **fall_over_maximum_metric_route_map** (`string`) - Fall Over Maximum Metric Route Map (String)
    - **local_as** (`object`) - Local AS (Integer, String)
    - **local_as_no_prepend** (`boolean`) - Local AS No Prepend (Boolean)
    - **local_as_replace_as** (`boolean`) - Local AS Replace AS (Boolean)
    - **local_as_dual_as** (`boolean`) - Local AS Dual AS (Boolean)
    - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **password** (`string`) - Password (String)
    - **peer_group** (`string`) - Peer Group (String)
    - **timers_keepalive** (`object`) - Timers Keepalive (Integer, String)
    - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
    - **timers_minimum_neighbor_holdtime** (`object`) - Timers Minimum Neighbor Holdtime (Integer, String)
    - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
    - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
    - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
    - **ebgp_multihop** (`boolean`) - Ebgp Multihop (Boolean)
    - **ebgp_multihop_max_hop** (`object`) - Ebgp Multihop Max Hop (Integer, String)
    - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
      - Pattern: `^[a-zA-Z0-9_-]+$`
    - **ao_keychain** (`string`) - Ao Keychain (String)
    - **ao_include_tcp_options** (`boolean`) - Ao Include Tcp Options (Boolean)
    - **ao_accept_mismatch_connections** (`boolean`) - Ao Accept Mismatch Connections (Boolean)
  - **peer_session_templates** (`array`) - Peer Session Templates (List - Object)

Elements:
- template_name (required)
- remote_as
- description
- disable_connect...
    - **template_name** (`string`) **(required)** - Template Name (String)
      - Pattern: `^[a-zA-Z0-9_-]+$`
    - **remote_as** (`object`) - Remote AS (Integer, String)
    - **description** (`string`) - Description (String)
    - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
    - **ebgp_multihop** (`boolean`) - Ebgp Multihop (Boolean)
    - **ebgp_multihop_max_hop** (`object`) - Ebgp Multihop Max Hop (Integer, String)
    - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
    - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
    - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
      - Pattern: `^[a-zA-Z0-9_-]+$`
    - **ao_keychain** (`string`) - Ao Keychain (String)
    - **ao_include_tcp_options** (`boolean`) - Ao Include Tcp Options (Boolean)
    - **ao_accept_mismatch_connections** (`boolean`) - Ao Accept Mismatch Connections (Boolean)
  - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
  - **update_delay** (`object`) - Update Delay (Integer, String)
- **eigrp_processes** (`array`) - Eigrp Processes (List - Object)

Elements:
- name (required)
- autonomous_system (required)
- vrf
- router_id
- networks...
  - **name** (`object`) **(required)** - Name (String, String)
  - **autonomous_system** (`object`) **(required)** - Autonomous System (Integer, String)
  - **vrf** (`string`) - VRF (String)
  - **router_id** (`object`) - Router ID (String, String)
  - **networks** (`array`) - Networks (List - Object)

Elements:
- ip (required)
- wildcard (required)
    - **ip** (`object`) **(required)** - IP (String, String)
    - **wildcard** (`object`) **(required)** - Wildcard (String, String)
  - **auto_summary** (`boolean`) - Auto Summary (Boolean)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
- **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- id
- vrf
- bfd_all_interfaces
- default_information_originate
- default_info...
  - **id** (`object`) - ID (Integer, String)
  - **vrf** (`string`) - VRF (String)
  - **bfd_all_interfaces** (`boolean`) - BFD All Interfaces (Boolean)
  - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
  - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
  - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
  - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
  - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
  - **default_metric** (`object`) - Default Metric (Integer, String)
  - **distance** (`object`) - Distance (Integer, String)
  - **domain_tag** (`object`) - Domain Tag (Integer, String)
  - **fast_reroute_per_prefix_enable_prefix_priority** (`object`) - Fast Reroute Per Prefix Enable Prefix Priority (String, String)
  - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
  - **log_adjacency_changes_detail** (`boolean`) - Log Adjacency Changes Detail (Boolean)
  - **max_metric_router_lsa** (`boolean`) - Max Metric Router LSA (Boolean)
  - **max_metric_router_lsa_external_lsa_metric** (`object`) - Max Metric Router LSA External LSA Metric (Integer, String)
  - **max_metric_router_lsa_include_stub** (`boolean`) - Max Metric Router LSA Include Stub (Boolean)
  - **max_metric_router_lsa_on_startup_time** (`object`) - Max Metric Router LSA On Startup Time (Integer, String)
  - **max_metric_router_lsa_on_startup_wait_for_bgp** (`boolean`) - Max Metric Router LSA On Startup Wait For BGP (Boolean)
  - **max_metric_router_lsa_summary_lsa_metric** (`object`) - Max Metric Router LSA Summary LSA Metric (Integer, String)
  - **mpls_ldp_autoconfig** (`boolean`) - Mpls Ldp Autoconfig (Boolean)
  - **mpls_ldp_sync** (`boolean`) - Mpls Ldp Sync (Boolean)
  - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- priority
- cost
    - **ip** (`object`) **(required)** - IP (String, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **cost** (`object`) - Cost (Integer, String)
  - **networks** (`array`) - Networks (List - Object)

Elements:
- ip (required)
- wildcard
- area
    - **ip** (`object`) **(required)** - IP (String, String)
    - **wildcard** (`object`) - Wildcard (String, String)
    - **area** (`object`) - Area (String, Integer)
  - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
  - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
  - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
  - **nsf_ietf_restart_interval** (`object`) - Nsf Ietf Restart Interval (Integer, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_metric
- connected_metric_type
- connected_route_map
- connecte...
    - **connected** (`boolean`) - Connected (Boolean)
    - **connected_metric** (`object`) - Connected Metric (Integer, String)
    - **connected_metric_type** (`object`) - Connected Metric Type (Integer, String)
    - **connected_route_map** (`string`) - Connected Route Map (String)
    - **connected_tag** (`object`) - Connected Tag (Integer, String)
    - **static** (`boolean`) - Static (Boolean)
    - **static_metric** (`object`) - Static Metric (Integer, String)
    - **static_metric_type** (`object`) - Static Metric Type (Integer, String)
    - **static_route_map** (`string`) - Static Route Map (String)
    - **static_tag** (`object`) - Static Tag (Integer, String)
    - **ospf** (`array`) - OSPF (List - Object)

Elements:
- process_id (required)
- match_internal
- match_external_1
- match_external_2
- match_n...
      - **process_id** (`object`) **(required)** - Process ID (Integer, String)
      - **match_internal** (`boolean`) - Match Internal (Boolean)
      - **match_external_1** (`boolean`) - Match External 1 (Boolean)
      - **match_external_2** (`boolean`) - Match External 2 (Boolean)
      - **match_nssa_external_1** (`boolean`) - Match Nssa External 1 (Boolean)
      - **match_nssa_external_2** (`boolean`) - Match Nssa External 2 (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_type** (`object`) - Metric Type (Integer, String)
      - **route_map** (`string`) - Route Map (String)
      - **tag** (`object`) - Tag (Integer, String)
      - **vrf** (`string`) - VRF (String)
  - **router_id** (`object`) - Router ID (String, String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **summary_addresses** (`array`) - Summary Addresses (List - Object)

Elements:
- ip (required)
- mask
    - **ip** (`object`) **(required)** - IP (String, String)
    - **mask** (`object`) - Mask (String, String)
  - **areas** (`array`) - Areas (List - Object)

Elements:
- id
- authentication_message_digest
- nssa
- nssa_default_information_originate
- nssa...
    - **id** (`object`) - ID (String, Integer)
    - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
    - **nssa** (`boolean`) - Nssa (Boolean)
    - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
    - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
    - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
    - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
    - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
  - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
  - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
  - **passive_interfaces** (`array`) - Passive Interfaces (List - Object)

Elements:
- interface_type
- interface_id
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
  - **non_passive_interfaces** (`array`) - Non Passive Interfaces (List - Object)

Elements:
- interface_type
- interface_id
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
  - **distribute_list_in** (`string`) - Distribute List In (String)
  - **distribute_list_out** (`string`) - Distribute List Out (String)
- **isis_processes** (`array`) - ISIS Processes (List - Object)

Elements:
- area_tag (required)
- nets
- metric_style_wide
- metric_style_narrow
- metri...
  - **area_tag** (`object`) **(required)** - Area Tag (String, String)
  - **nets** (`array`) - Nets (List - Object)

Elements:
- tag (required)
    - **tag** (`object`) **(required)** - Tag (String, String)
  - **metric_style_wide** (`boolean`) - Metric Style Wide (Boolean)
  - **metric_style_narrow** (`boolean`) - Metric Style Narrow (Boolean)
  - **metric_style_transition** (`boolean`) - Metric Style Transition (Boolean)
  - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
  - **log_adjacency_changes_all** (`boolean`) - Log Adjacency Changes All (Boolean)
- **static_routes** (`array`) - Static Routes (List - Object)

Elements:
- prefix (required)
- mask (required)
- vrf
- next_hops
  - **prefix** (`object`) **(required)** - Prefix (String, String)
  - **mask** (`object`) **(required)** - Mask (String, String)
  - **vrf** (`string`) - VRF (String)
  - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- ip (required)
- interface_type
- interface_id
- distance
- global
- name
- perman...
    - **ip** (`object`) **(required)** - IP (String, String)
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **distance** (`object`) - Distance (Integer, String)
    - **global** (`boolean`) - Global (Boolean)
    - **name** (`string`) - Name (String)
    - **permanent** (`boolean`) - Permanent (Boolean)
    - **tag** (`object`) - Tag (Integer, String)
    - **track_id** (`object`) - Track ID (Integer, String)