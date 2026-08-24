# NXOS: routing

Routing (Object)

Elements:
- ospf_processes
- ospfv3_processes
- isis_instances
- pim
- bgp
- ip_routes
- ipv6_routes

## Attributes

- **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- name (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_refer...
  - **name** (`string`) **(required)** - Name (String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
  - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **capability_vrf_lite** (`object`) - Capability VRF Lite (String, String)
  - **default_metric** (`object`) - Default Metric (Integer, String)
  - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
  - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
  - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
  - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
  - **distance** (`object`) - Distance (Integer, String)
  - **down_bit_ignore** (`boolean`) - Down Bit Ignore (Boolean)
  - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
  - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
  - **name_lookup** (`boolean`) - Name Lookup (Boolean)
  - **name_lookup_use_vrf** (`string`) - Name Lookup Use VRF (String)
  - **rfc1583compatibility** (`boolean`) - Rfc1583Compatibility (Boolean)
  - **router_id** (`object`) - Router ID (String, String)
  - **max_metric_router_lsa** (`object`) - Max Metric Router LSA (Object)

Elements:
- on_startup_wait_for_bgp
- external_lsa
- external_lsa_max_metric
- include_s...
    - **on_startup_wait_for_bgp** (`string`) - On Startup Wait For BGP (String)
    - **external_lsa** (`boolean`) - External LSA (Boolean)
    - **external_lsa_max_metric** (`object`) - External LSA Max Metric (Integer, String)
    - **include_stub** (`boolean`) - Include Stub (Boolean)
    - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
    - **summary_lsa_max_metric** (`object`) - Summary LSA Max Metric (Integer, String)
    - **on_startup** (`boolean`) - On Startup (Boolean)
    - **on_startup_timeout** (`object`) - On Startup Timeout (Integer, String)
  - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- authentication
- default_cost
- nssa_no_redistribution
- no_summary
-...
    - **id** (`object`) **(required)** - ID (String, Integer)
    - **authentication** (`object`) - Authentication (String, String)
    - **default_cost** (`object`) - Default Cost (Integer, String)
    - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
    - **no_summary** (`boolean`) - No Summary (Boolean)
    - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
    - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
    - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
    - **type** (`object`) - Type (String, String)
  - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- asn
- route_map
    - **protocol** (`object`) **(required)** - Protocol (String, String)
    - **protocol_instance** (`string`) - Protocol Instance (String)
    - **asn** (`object`) - Asn (String, Integer)
    - **route_map** (`string`) - Route Map (String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_reference_bandwi...
    - **vrf** (`string`) **(required)** - VRF (String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
    - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **capability_vrf_lite** (`object`) - Capability VRF Lite (String, String)
    - **default_metric** (`object`) - Default Metric (Integer, String)
    - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
    - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
    - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
    - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
    - **distance** (`object`) - Distance (Integer, String)
    - **down_bit_ignore** (`boolean`) - Down Bit Ignore (Boolean)
    - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
    - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
    - **name_lookup** (`boolean`) - Name Lookup (Boolean)
    - **name_lookup_use_vrf** (`string`) - Name Lookup Use VRF (String)
    - **rfc1583compatibility** (`boolean`) - Rfc1583Compatibility (Boolean)
    - **router_id** (`object`) - Router ID (String, String)
    - **max_metric_router_lsa** (`object`) - Max Metric Router LSA (Object)

Elements:
- on_startup_wait_for_bgp
- external_lsa
- external_lsa_max_metric
- include_s...
      - **on_startup_wait_for_bgp** (`string`) - On Startup Wait For BGP (String)
      - **external_lsa** (`boolean`) - External LSA (Boolean)
      - **external_lsa_max_metric** (`object`) - External LSA Max Metric (Integer, String)
      - **include_stub** (`boolean`) - Include Stub (Boolean)
      - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
      - **summary_lsa_max_metric** (`object`) - Summary LSA Max Metric (Integer, String)
      - **on_startup** (`boolean`) - On Startup (Boolean)
      - **on_startup_timeout** (`object`) - On Startup Timeout (Integer, String)
    - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- authentication
- default_cost
- nssa_no_redistribution
- no_summary
-...
      - **id** (`object`) **(required)** - ID (String, Integer)
      - **authentication** (`object`) - Authentication (String, String)
      - **default_cost** (`object`) - Default Cost (Integer, String)
      - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
      - **no_summary** (`boolean`) - No Summary (Boolean)
      - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
      - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
      - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
      - **type** (`object`) - Type (String, String)
    - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- asn
- route_map
      - **protocol** (`object`) **(required)** - Protocol (String, String)
      - **protocol_instance** (`string`) - Protocol Instance (String)
      - **asn** (`object`) - Asn (String, Integer)
      - **route_map** (`string`) - Route Map (String)
- **ospfv3_processes** (`array`) - Ospfv3 Processes (List - Object)

Elements:
- name (required)
- flush_routes
- isolate
- shutdown
- auto_cost_reference_...
  - **name** (`string`) **(required)** - Name (String)
  - **flush_routes** (`boolean`) - Flush Routes (Boolean)
  - **isolate** (`boolean`) - Isolate (Boolean)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
  - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
  - **router_id** (`object`) - Router ID (String, String)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
  - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
  - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
  - **name_lookup** (`boolean`) - Name Lookup (Boolean)
  - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
  - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- type
- redistribute
- nssa_translate_type7
- summary
- nssa_translate...
    - **id** (`object`) **(required)** - ID (String, Integer)
    - **type** (`object`) - Type (String, String)
    - **redistribute** (`boolean`) - Redistribute (Boolean)
    - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
    - **summary** (`boolean`) - Summary (Boolean)
    - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
  - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- distance
- default_metric
- default_route_nssa...
    - **address_family** (`object`) **(required)** - Address Family (String, String)
    - **distance** (`object`) - Distance (Integer, String)
    - **default_metric** (`object`) - Default Metric (Integer, String)
    - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
    - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_reference_bandwi...
    - **vrf** (`string`) **(required)** - VRF (String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
    - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
    - **router_id** (`object`) - Router ID (String, String)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
    - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
    - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
    - **name_lookup** (`boolean`) - Name Lookup (Boolean)
    - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
    - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- type
- redistribute
- nssa_translate_type7
- summary
- nssa_translate...
      - **id** (`object`) **(required)** - ID (String, Integer)
      - **type** (`object`) - Type (String, String)
      - **redistribute** (`boolean`) - Redistribute (Boolean)
      - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
      - **summary** (`boolean`) - Summary (Boolean)
      - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- distance
- default_metric
- default_route_nssa...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **distance** (`object`) - Distance (Integer, String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
- **isis_instances** (`array`) - ISIS Instances (List - Object)

Elements:
- name (required)
- flush_routes
- isolate
- shutdown
- authentication_check_l...
  - **name** (`string`) **(required)** - Name (String)
  - **flush_routes** (`boolean`) - Flush Routes (Boolean)
  - **isolate** (`boolean`) - Isolate (Boolean)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **authentication_check_level_1** (`boolean`) - Authentication Check Level 1 (Boolean)
  - **authentication_check_level_2** (`boolean`) - Authentication Check Level 2 (Boolean)
  - **authentication_key_chain_level_1** (`string`) - Authentication Key Chain Level 1 (String)
  - **authentication_key_chain_level_2** (`string`) - Authentication Key Chain Level 2 (String)
  - **authentication_type_level_1** (`object`) - Authentication Type Level 1 (String, String)
  - **authentication_type_level_2** (`object`) - Authentication Type Level 2 (String, String)
  - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
  - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
  - **is_type** (`object`) - Is Type (String, String)
  - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
  - **metric_style** (`object`) - Metric Style (String, String)
  - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
  - **net** (`string`) - Net (String)
  - **passive_interface_default** (`object`) - Passive Interface Default (String, String)
  - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
  - **queue_limit** (`object`) - Queue Limit (Integer, String)
  - **set_overload_bit** (`object`) - Set Overload Bit (String, String)
  - **set_overload_bit_on_startup** (`object`) - Set Overload Bit On Startup (Integer, String)
  - **set_overload_bit_wait_for_bgp** (`object`) - Set Overload Bit Wait For BGP (Integer, String)
  - **set_overload_bit_suppress** (`object`) - Set Overload Bit Suppress (String, String)
  - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- segment_routing_mpls
- bfd
- advertise_passive...
    - **address_family** (`object`) **(required)** - Address Family (String, String)
    - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **advertise_passive_only_level_1** (`boolean`) - Advertise Passive Only Level 1 (Boolean)
    - **advertise_passive_only_level_2** (`boolean`) - Advertise Passive Only Level 2 (Boolean)
    - **adjacency_check** (`boolean`) - Adjacency Check (Boolean)
    - **default_information_originate** (`object`) - Default Information Originate (String, String)
    - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
    - **distance** (`object`) - Distance (Integer, String)
    - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
    - **multi_topology** (`object`) - Multi Topology (String, String)
    - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
    - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
    - **router_id_ip_address** (`object`) - Router ID IP Address (String, String)
    - **table_map** (`string`) - Table Map (String)
    - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- authentication_check_level_1
- authentication_check_level_...
    - **vrf** (`string`) **(required)** - VRF (String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **authentication_check_level_1** (`boolean`) - Authentication Check Level 1 (Boolean)
    - **authentication_check_level_2** (`boolean`) - Authentication Check Level 2 (Boolean)
    - **authentication_key_chain_level_1** (`string`) - Authentication Key Chain Level 1 (String)
    - **authentication_key_chain_level_2** (`string`) - Authentication Key Chain Level 2 (String)
    - **authentication_type_level_1** (`object`) - Authentication Type Level 1 (String, String)
    - **authentication_type_level_2** (`object`) - Authentication Type Level 2 (String, String)
    - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
    - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
    - **is_type** (`object`) - Is Type (String, String)
    - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
    - **metric_style** (`object`) - Metric Style (String, String)
    - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
    - **net** (`string`) - Net (String)
    - **passive_interface_default** (`object`) - Passive Interface Default (String, String)
    - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
    - **queue_limit** (`object`) - Queue Limit (Integer, String)
    - **set_overload_bit** (`object`) - Set Overload Bit (String, String)
    - **set_overload_bit_on_startup** (`object`) - Set Overload Bit On Startup (Integer, String)
    - **set_overload_bit_wait_for_bgp** (`object`) - Set Overload Bit Wait For BGP (Integer, String)
    - **set_overload_bit_suppress** (`object`) - Set Overload Bit Suppress (String, String)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- segment_routing_mpls
- bfd
- advertise_passive...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **advertise_passive_only_level_1** (`boolean`) - Advertise Passive Only Level 1 (Boolean)
      - **advertise_passive_only_level_2** (`boolean`) - Advertise Passive Only Level 2 (Boolean)
      - **adjacency_check** (`boolean`) - Adjacency Check (Boolean)
      - **default_information_originate** (`object`) - Default Information Originate (String, String)
      - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
      - **distance** (`object`) - Distance (Integer, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **multi_topology** (`object`) - Multi Topology (String, String)
      - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
      - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
      - **router_id_ip_address** (`object`) - Router ID IP Address (String, String)
      - **table_map** (`string`) - Table Map (String)
      - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
- **pim** (`object`) - Pim (Object)

Elements:
- evpn_border_leaf
- extranet
- bfd
- auto_enable
- flush_routes
- log_neighbor_changes
- mtu
- ...
  - **evpn_border_leaf** (`boolean`) - Evpn Border Leaf (Boolean)
  - **extranet** (`boolean`) - Extranet (Boolean)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **auto_enable** (`boolean`) - Auto Enable (Boolean)
  - **flush_routes** (`boolean`) - Flush Routes (Boolean)
  - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
  - **mtu** (`object`) - MTU (Integer, String)
  - **register_rate_limit** (`object`) - Register Rate Limit (Integer, String)
  - **strict_rfc_compliant** (`boolean`) - Strict Rfc Compliant (Boolean)
  - **spt_switch_graceful** (`boolean`) - Spt Switch Graceful (Boolean)
  - **ssm** (`object`) - Ssm (Object)

Elements:
- range_1
- range_2
- range_3
- range_4
- prefix_list
- none
- route_map
    - **range_1** (`string`) - Range 1 (String)
    - **range_2** (`string`) - Range 2 (String)
    - **range_3** (`string`) - Range 3 (String)
    - **range_4** (`string`) - Range 4 (String)
    - **prefix_list** (`string`) - Prefix List (String)
    - **none** (`boolean`) - None (Boolean)
    - **route_map** (`string`) - Route Map (String)
  - **rps** (`array`) - Rps (List - Object)

Elements:
- address (required)
- group_list
- bidir
- override
    - **address** (`object`) **(required)** - Address (String, String)
    - **group_list** (`object`) - Group List (String, String)
    - **bidir** (`boolean`) - Bidir (Boolean)
    - **override** (`boolean`) - Override (Boolean)
  - **anycast_rps** (`array`) - Anycast Rps (List - Object)

Elements:
- address (required)
- set_address (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **set_address** (`object`) **(required)** - Set Address (String, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- bfd
- auto_enable
- flush_routes
- log_neighbor_changes
- mtu
- regis...
    - **vrf** (`string`) **(required)** - VRF (String)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **auto_enable** (`boolean`) - Auto Enable (Boolean)
    - **flush_routes** (`boolean`) - Flush Routes (Boolean)
    - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
    - **register_rate_limit** (`object`) - Register Rate Limit (Integer, String)
    - **strict_rfc_compliant** (`boolean`) - Strict Rfc Compliant (Boolean)
    - **spt_switch_graceful** (`boolean`) - Spt Switch Graceful (Boolean)
    - **ssm** (`object`) - Ssm (Object)

Elements:
- range_1
- range_2
- range_3
- range_4
- prefix_list
- none
- route_map
      - **range_1** (`string`) - Range 1 (String)
      - **range_2** (`string`) - Range 2 (String)
      - **range_3** (`string`) - Range 3 (String)
      - **range_4** (`string`) - Range 4 (String)
      - **prefix_list** (`string`) - Prefix List (String)
      - **none** (`boolean`) - None (Boolean)
      - **route_map** (`string`) - Route Map (String)
    - **rps** (`array`) - Rps (List - Object)

Elements:
- address (required)
- group_list
- bidir
- override
      - **address** (`object`) **(required)** - Address (String, String)
      - **group_list** (`object`) - Group List (String, String)
      - **bidir** (`boolean`) - Bidir (Boolean)
      - **override** (`boolean`) - Override (Boolean)
    - **anycast_rps** (`array`) - Anycast Rps (List - Object)

Elements:
- address (required)
- set_address (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **set_address** (`object`) **(required)** - Set Address (String, String)
- **bgp** (`object`) - BGP (Object)

Elements:
- asn
- shutdown
- disable_policy_batching
- disable_policy_batching_nexthop
- disable_policy_ba...
  - **asn** (`object`) - Asn (String, Integer)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **disable_policy_batching** (`boolean`) - Disable Policy Batching (Boolean)
  - **disable_policy_batching_nexthop** (`boolean`) - Disable Policy Batching Nexthop (Boolean)
  - **disable_policy_batching_ipv4_prefix_list** (`string`) - Disable Policy Batching Ipv4 Prefix List (String)
  - **disable_policy_batching_ipv6_prefix_list** (`string`) - Disable Policy Batching IPv6 Prefix List (String)
  - **fabric_soo** (`string`) - Fabric Soo (String)
  - **flush_routes** (`boolean`) - Flush Routes (Boolean)
  - **isolate** (`object`) - Isolate (String, String)
  - **isolate_route_map** (`string`) - Isolate Route Map (String)
  - **med_dampening_interval** (`object`) - Med Dampening Interval (Integer, String)
  - **nexthop_suppress_default_resolution** (`boolean`) - Nexthop Suppress Default Resolution (Boolean)
  - **rd_dual** (`boolean`) - Rd Dual (Boolean)
  - **rd_dual_id** (`object`) - Rd Dual ID (Integer, String)
  - **peer_templates** (`array`) - Peer Templates (List - Object)

Elements:
- name (required)
- remote_as
- description
- peer_type
- update_source_interf...
    - **name** (`string`) **(required)** - Name (String)
    - **remote_as** (`object`) - Remote AS (String, Integer)
    - **description** (`string`) - Description (String)
    - **peer_type** (`object`) - Peer Type (String, String)
    - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
    - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **affinity_group** (`object`) - Affinity Group (Integer, String)
    - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
    - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
    - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
    - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
    - **connection_mode** (`object`) - Connection Mode (String, String)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
    - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
    - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
    - **hold_time** (`object`) - Hold Time (Integer, String)
    - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
    - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
    - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
    - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
    - **password_type** (`object`) - Password Type (String, String)
    - **password** (`string`) - Password (String)
    - **remove_private_as** (`object`) - Remove Private AS (String, String)
    - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
    - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
    - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
      - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
      - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
      - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
      - **allowas_in** (`boolean`) - Allowas In (Boolean)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
      - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
      - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
      - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
      - **aigp** (`boolean`) - Aigp (Boolean)
      - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
      - **as_override** (`boolean`) - AS Override (Boolean)
      - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
      - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
      - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
      - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
      - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
      - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
      - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
      - **soo** (`string`) - Soo (String)
      - **unsuppress_map** (`string`) - Unsuppress Map (String)
      - **weight** (`object`) - Weight (Integer, String)
      - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
        - **number** (`object`) - Number (Integer, String)
        - **action** (`object`) - Action (String, String)
        - **restart_time** (`object`) - Restart Time (Integer, String)
        - **threshold** (`object`) - Threshold (Integer, String)
  - **router_id** (`object`) - Router ID (String, String)
  - **allocate_index** (`object`) - Allocate Index (Integer, String)
  - **bestpath_limit_always** (`boolean`) - Bestpath Limit Always (Boolean)
  - **bestpath_limit** (`object`) - Bestpath Limit (Integer, String)
  - **bandwidth_reference** (`object`) - Bandwidth Reference (Integer, String)
  - **bandwidth_reference_unit** (`object`) - Bandwidth Reference Unit (String, String)
  - **cluster_id** (`object`) - Cluster ID (String, Integer, String)
  - **hold_time** (`object`) - Hold Time (Integer, String)
  - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
  - **local_as** (`object`) - Local AS (String, Integer)
  - **maxas_limit** (`object`) - Maxas Limit (Integer, String)
  - **mode** (`object`) - Mode (String, String)
  - **prefix_peer_timeout** (`object`) - Prefix Peer Timeout (Integer, String)
  - **prefix_peer_wait** (`object`) - Prefix Peer Wait (Integer, String)
  - **reconnect_interval** (`object`) - Reconnect Interval (Integer, String)
  - **router_id_auto** (`boolean`) - Router ID Auto (Boolean)
  - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
  - **enforce_first_as** (`boolean`) - Enforce First AS (Boolean)
  - **neighbor_down_fib_accelerate** (`boolean`) - Neighbor Down Fib Accelerate (Boolean)
  - **suppress_fib_pending** (`boolean`) - Suppress Fib Pending (Boolean)
  - **graceful_restart** (`object`) - Graceful Restart (String, String)
  - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
  - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
  - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip
- interface_type
- interface_id
- remote_as
- description
- inherit_peer
- pee...
    - **ip** (`object`) - IP (String, String)
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **remote_as** (`object`) - Remote AS (String, Integer)
    - **description** (`string`) - Description (String)
    - **inherit_peer** (`string`) - Inherit Peer (String)
    - **peer_type** (`object`) - Peer Type (String, String)
    - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
    - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
    - **hold_time** (`object`) - Hold Time (Integer, String)
    - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
    - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
    - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
    - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
    - **password_type** (`object`) - Password Type (String, String)
    - **password** (`string`) - Password (String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **affinity_group** (`object`) - Affinity Group (Integer, String)
    - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
    - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
    - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
    - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
    - **transport_connection_mode** (`object`) - Transport Connection Mode (String, String)
    - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
    - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
    - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
    - **remove_private_as** (`object`) - Remove Private AS (String, String)
    - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
    - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
    - **local_as** (`object`) - Local AS (String, Integer)
    - **local_as_propagation** (`object`) - Local AS Propagation (String, String)
    - **dscp** (`object`) - DSCP (Integer, String)
    - **dynamic_route_map** (`string`) - Dynamic Route Map (String)
    - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
    - **egress_engineering_peer_set** (`string`) - Egress Engineering Peer Set (String)
    - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
      - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
      - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
      - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
      - **allowas_in** (`boolean`) - Allowas In (Boolean)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
      - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
      - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
      - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
      - **aigp** (`boolean`) - Aigp (Boolean)
      - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
      - **as_override** (`boolean`) - AS Override (Boolean)
      - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
      - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
      - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
      - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
      - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
      - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
      - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
      - **soo** (`string`) - Soo (String)
      - **unsuppress_map** (`string`) - Unsuppress Map (String)
      - **weight** (`object`) - Weight (Integer, String)
      - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
        - **number** (`object`) - Number (Integer, String)
        - **action** (`object`) - Action (String, String)
        - **restart_time** (`object`) - Restart Time (Integer, String)
        - **threshold** (`object`) - Threshold (Integer, String)
      - **route_map_in** (`string`) - Route Map In (String)
      - **route_map_out** (`string`) - Route Map Out (String)
      - **prefix_list_in** (`string`) - Prefix List In (String)
      - **prefix_list_out** (`string`) - Prefix List Out (String)
  - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- advertise_l2vpn_evpn
- advertise_only_active_r...
    - **address_family** (`object`) **(required)** - Address Family (String, String)
    - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
    - **advertise_only_active_routes** (`boolean`) - Advertise Only Active Routes (Boolean)
    - **advertise_pip** (`boolean`) - Advertise Pip (Boolean)
    - **advertise_system_mac** (`boolean`) - Advertise System MAC (Boolean)
    - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
    - **allocate_label_option_b** (`boolean`) - Allocate Label Option B (Boolean)
    - **allocate_label_route_map** (`string`) - Allocate Label Route Map (String)
    - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
    - **bestpath_origin_as_use_validity** (`boolean`) - Bestpath Origin AS Use Validity (Boolean)
    - **client_to_client_reflection** (`boolean`) - Client To Client Reflection (Boolean)
    - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
    - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
    - **default_information_originate_always_rd** (`string`) - Default Information Originate Always Rd (String)
    - **default_information_originate_always_route_target** (`string`) - Default Information Originate Always Route Target (String)
    - **default_metric** (`object`) - Default Metric (Integer, String)
    - **export_gateway_ip** (`boolean`) - Export Gateway IP (Boolean)
    - **dampen_igp_metric** (`object`) - Dampen Igp Metric (Integer, String)
    - **label_allocation_mode** (`boolean`) - Label Allocation Mode (Boolean)
    - **load_balance_egress_filter_policy_route_map** (`string`) - Load Balance Egress Filter Policy Route Map (String)
    - **load_balance_egress_multipath_auto_policy_route_map** (`string`) - Load Balance Egress Multipath Auto Policy Route Map (String)
    - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
    - **maximum_paths_eibgp** (`object`) - Maximum Paths Eibgp (Integer, String)
    - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
    - **maximum_paths_local** (`object`) - Maximum Paths Local (Integer, String)
    - **maximum_paths_mixed** (`object`) - Maximum Paths Mixed (Integer, String)
    - **maximum_paths_unequal_cost** (`boolean`) - Maximum Paths Unequal Cost (Boolean)
    - **nexthop_route_map** (`string`) - Nexthop Route Map (String)
    - **nexthop_load_balance_egress_multisite** (`boolean`) - Nexthop Load Balance Egress Multisite (Boolean)
    - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
    - **originate_map** (`string`) - Originate Map (String)
    - **origin_as_validate** (`boolean`) - Origin AS Validate (Boolean)
    - **origin_as_validate_signal_ibgp** (`boolean`) - Origin AS Validate Signal Ibgp (Boolean)
    - **prefix_priority** (`object`) - Prefix Priority (String, String)
    - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
    - **retain_route_target_route_map** (`string`) - Retain Route Target Route Map (String)
    - **table_map** (`string`) - Table Map (String)
    - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
    - **timers_bestpath_defer** (`object`) - Timers Bestpath Defer (Integer, String)
    - **timers_bestpath_defer_maximum** (`object`) - Timers Bestpath Defer Maximum (Integer, String)
    - **allow_vni_in_ethertag** (`boolean`) - Allow Vni In Ethertag (Boolean)
    - **wait_igp_convergence** (`boolean`) - Wait Igp Convergence (Boolean)
    - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
    - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
    - **additional_paths_install_backup** (`boolean`) - Additional Paths Install Backup (Boolean)
    - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
    - **networks** (`array`) - Networks (List - Object)

Elements:
- prefix (required)
- evpn
- route_map
      - **prefix** (`string`) **(required)** - Prefix (String)
      - **evpn** (`boolean`) - Evpn (Boolean)
      - **route_map** (`string`) - Route Map (String)
    - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- route_map
- asn
      - **protocol** (`object`) **(required)** - Protocol (String, String)
      - **protocol_instance** (`string`) - Protocol Instance (String)
      - **route_map** (`string`) - Route Map (String)
      - **asn** (`object`) - Asn (String, Integer)
    - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- prefix (required)
- as_set
- summary_only
- advertise_map
- attribute_m...
      - **prefix** (`string`) **(required)** - Prefix (String)
      - **as_set** (`boolean`) - AS Set (Boolean)
      - **summary_only** (`boolean`) - Summary Only (Boolean)
      - **advertise_map** (`string`) - Advertise Map (String)
      - **attribute_map** (`string`) - Attribute Map (String)
      - **suppress_map** (`string`) - Suppress Map (String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- router_id
- allocate_index
- bestpath_limit_always
- bestpath_limit
-...
    - **vrf** (`string`) **(required)** - VRF (String)
    - **router_id** (`object`) - Router ID (String, String)
    - **allocate_index** (`object`) - Allocate Index (Integer, String)
    - **bestpath_limit_always** (`boolean`) - Bestpath Limit Always (Boolean)
    - **bestpath_limit** (`object`) - Bestpath Limit (Integer, String)
    - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
    - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
    - **cluster_id** (`object`) - Cluster ID (String, Integer, String)
    - **hold_time** (`object`) - Hold Time (Integer, String)
    - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
    - **local_as** (`object`) - Local AS (String, Integer)
    - **maxas_limit** (`object`) - Maxas Limit (Integer, String)
    - **mode** (`object`) - Mode (String, String)
    - **prefix_peer_timeout** (`object`) - Prefix Peer Timeout (Integer, String)
    - **prefix_peer_wait** (`object`) - Prefix Peer Wait (Integer, String)
    - **reconnect_interval** (`object`) - Reconnect Interval (Integer, String)
    - **router_id_auto** (`boolean`) - Router ID Auto (Boolean)
    - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
    - **enforce_first_as** (`boolean`) - Enforce First AS (Boolean)
    - **neighbor_down_fib_accelerate** (`boolean`) - Neighbor Down Fib Accelerate (Boolean)
    - **suppress_fib_pending** (`boolean`) - Suppress Fib Pending (Boolean)
    - **graceful_restart** (`object`) - Graceful Restart (String, String)
    - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
    - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
    - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip
- interface_type
- interface_id
- remote_as
- description
- inherit_peer
- pee...
      - **ip** (`object`) - IP (String, String)
      - **interface_type** (`object`) - Interface Type (String, String)
      - **interface_id** (`object`) - Interface ID (String, Integer)
      - **remote_as** (`object`) - Remote AS (String, Integer)
      - **description** (`string`) - Description (String)
      - **inherit_peer** (`string`) - Inherit Peer (String)
      - **peer_type** (`object`) - Peer Type (String, String)
      - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
      - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
      - **hold_time** (`object`) - Hold Time (Integer, String)
      - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
      - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
      - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
      - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
      - **password_type** (`object`) - Password Type (String, String)
      - **password** (`string`) - Password (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **affinity_group** (`object`) - Affinity Group (Integer, String)
      - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
      - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
      - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
      - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
      - **transport_connection_mode** (`object`) - Transport Connection Mode (String, String)
      - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
      - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
      - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
      - **remove_private_as** (`object`) - Remove Private AS (String, String)
      - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
      - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **local_as** (`object`) - Local AS (String, Integer)
      - **local_as_propagation** (`object`) - Local AS Propagation (String, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **dynamic_route_map** (`string`) - Dynamic Route Map (String)
      - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
      - **egress_engineering_peer_set** (`string`) - Egress Engineering Peer Set (String)
      - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
      - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
        - **address_family** (`object`) **(required)** - Address Family (String, String)
        - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
        - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
        - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
        - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
        - **allowas_in** (`boolean`) - Allowas In (Boolean)
        - **default_originate** (`boolean`) - Default Originate (Boolean)
        - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
        - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
        - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
        - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
        - **aigp** (`boolean`) - Aigp (Boolean)
        - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
        - **as_override** (`boolean`) - AS Override (Boolean)
        - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
        - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
        - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
        - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
        - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
        - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
        - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
        - **soo** (`string`) - Soo (String)
        - **unsuppress_map** (`string`) - Unsuppress Map (String)
        - **weight** (`object`) - Weight (Integer, String)
        - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
          - **number** (`object`) - Number (Integer, String)
          - **action** (`object`) - Action (String, String)
          - **restart_time** (`object`) - Restart Time (Integer, String)
          - **threshold** (`object`) - Threshold (Integer, String)
        - **route_map_in** (`string`) - Route Map In (String)
        - **route_map_out** (`string`) - Route Map Out (String)
        - **prefix_list_in** (`string`) - Prefix List In (String)
        - **prefix_list_out** (`string`) - Prefix List Out (String)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- advertise_l2vpn_evpn
- advertise_only_active_r...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
      - **advertise_only_active_routes** (`boolean`) - Advertise Only Active Routes (Boolean)
      - **advertise_pip** (`boolean`) - Advertise Pip (Boolean)
      - **advertise_system_mac** (`boolean`) - Advertise System MAC (Boolean)
      - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
      - **allocate_label_option_b** (`boolean`) - Allocate Label Option B (Boolean)
      - **allocate_label_route_map** (`string`) - Allocate Label Route Map (String)
      - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
      - **bestpath_origin_as_use_validity** (`boolean`) - Bestpath Origin AS Use Validity (Boolean)
      - **client_to_client_reflection** (`boolean`) - Client To Client Reflection (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_always_rd** (`string`) - Default Information Originate Always Rd (String)
      - **default_information_originate_always_route_target** (`string`) - Default Information Originate Always Route Target (String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **export_gateway_ip** (`boolean`) - Export Gateway IP (Boolean)
      - **dampen_igp_metric** (`object`) - Dampen Igp Metric (Integer, String)
      - **label_allocation_mode** (`boolean`) - Label Allocation Mode (Boolean)
      - **load_balance_egress_filter_policy_route_map** (`string`) - Load Balance Egress Filter Policy Route Map (String)
      - **load_balance_egress_multipath_auto_policy_route_map** (`string`) - Load Balance Egress Multipath Auto Policy Route Map (String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **maximum_paths_eibgp** (`object`) - Maximum Paths Eibgp (Integer, String)
      - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
      - **maximum_paths_local** (`object`) - Maximum Paths Local (Integer, String)
      - **maximum_paths_mixed** (`object`) - Maximum Paths Mixed (Integer, String)
      - **maximum_paths_unequal_cost** (`boolean`) - Maximum Paths Unequal Cost (Boolean)
      - **nexthop_route_map** (`string`) - Nexthop Route Map (String)
      - **nexthop_load_balance_egress_multisite** (`boolean`) - Nexthop Load Balance Egress Multisite (Boolean)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **originate_map** (`string`) - Originate Map (String)
      - **origin_as_validate** (`boolean`) - Origin AS Validate (Boolean)
      - **origin_as_validate_signal_ibgp** (`boolean`) - Origin AS Validate Signal Ibgp (Boolean)
      - **prefix_priority** (`object`) - Prefix Priority (String, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_map** (`string`) - Retain Route Target Route Map (String)
      - **table_map** (`string`) - Table Map (String)
      - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
      - **timers_bestpath_defer** (`object`) - Timers Bestpath Defer (Integer, String)
      - **timers_bestpath_defer_maximum** (`object`) - Timers Bestpath Defer Maximum (Integer, String)
      - **allow_vni_in_ethertag** (`boolean`) - Allow Vni In Ethertag (Boolean)
      - **wait_igp_convergence** (`boolean`) - Wait Igp Convergence (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_install_backup** (`boolean`) - Additional Paths Install Backup (Boolean)
      - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- prefix (required)
- evpn
- route_map
        - **prefix** (`string`) **(required)** - Prefix (String)
        - **evpn** (`boolean`) - Evpn (Boolean)
        - **route_map** (`string`) - Route Map (String)
      - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- route_map
- asn
        - **protocol** (`object`) **(required)** - Protocol (String, String)
        - **protocol_instance** (`string`) - Protocol Instance (String)
        - **route_map** (`string`) - Route Map (String)
        - **asn** (`object`) - Asn (String, Integer)
      - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- prefix (required)
- as_set
- summary_only
- advertise_map
- attribute_m...
        - **prefix** (`string`) **(required)** - Prefix (String)
        - **as_set** (`boolean`) - AS Set (Boolean)
        - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **advertise_map** (`string`) - Advertise Map (String)
        - **attribute_map** (`string`) - Attribute Map (String)
        - **suppress_map** (`string`) - Suppress Map (String)
- **ip_routes** (`array`) - IP Routes (List - Object)

Elements:
- vrf
- prefix (required)
- preference
- tag
- bfd
- next_hops
  - **vrf** (`string`) - VRF (String)
  - **prefix** (`string`) **(required)** - Prefix (String)
  - **preference** (`object`) - Preference (Integer, String)
  - **tag** (`object`) - Tag (Integer, String)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface_type
- interface_id
- address
- vrf
- track
- preference
- tag
- name
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **address** (`object`) - Address (String, String)
    - **vrf** (`string`) - VRF (String)
    - **track** (`object`) - Track (Integer, String)
    - **preference** (`object`) - Preference (Integer, String)
    - **tag** (`object`) - Tag (Integer, String)
    - **name** (`string`) - Name (String)
- **ipv6_routes** (`array`) - IPv6 Routes (List - Object)

Elements:
- vrf
- prefix (required)
- preference
- tag
- next_hops
  - **vrf** (`string`) - VRF (String)
  - **prefix** (`string`) **(required)** - Prefix (String)
  - **preference** (`object`) - Preference (Integer, String)
  - **tag** (`object`) - Tag (Integer, String)
  - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface_type
- interface_id
- address
- vrf
- track
- preference
- tag
- name
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **address** (`object`) - Address (String, String)
    - **vrf** (`string`) - VRF (String)
    - **track** (`object`) - Track (Integer, String)
    - **preference** (`object`) - Preference (Integer, String)
    - **tag** (`object`) - Tag (Integer, String)
    - **name** (`string`) - Name (String)