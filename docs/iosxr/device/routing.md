# IOSXR: routing

Routing (Object)

Elements:
- bgp
- isis_processes
- ospf_processes
- static_routes

## Attributes

- **bgp** (`array`) - BGP (List - Object)

Elements:
- as_number (required)
- default_metric
- mvpn
- segment_routing_srv6
- neighbors
- grace...
  - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
  - **default_metric** (`object`) - Default Metric (Integer, String)
  - **mvpn** (`boolean`) - Mvpn (Boolean)
  - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
    - **locator** (`object`) - Locator (String, String)
    - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
  - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- remote_as
- maximum_peers
- remote_as_list
- as_path_loopche...
    - **address** (`object`) **(required)** - Address (String, String)
    - **remote_as** (`object`) - Remote AS (String, Integer, String)
    - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
    - **remote_as_list** (`object`) - Remote AS List (String, String)
    - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
    - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
    - **use_session_group** (`object`) - Use Session Group (String, String)
    - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
    - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
    - **description** (`object`) - Description (String, String)
    - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
    - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
    - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
    - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
    - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
    - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
    - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
    - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
    - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
    - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
    - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
      - **number** (`object`) **(required)** - Number (Integer, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
    - **keychain** (`object`) - Keychain (String, String)
    - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
    - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
    - **local_as** (`object`) - Local AS (String, Integer, String)
    - **local_as_mode** (`object`) - Local AS Mode (String, String)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **password** (`object`) - Password (String, String)
    - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
    - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
    - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
    - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
    - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
    - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
    - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
    - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
    - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
    - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
    - **local_address** (`object`) - Local Address (String, String)
    - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
    - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
    - **log_message_in** (`object`) - Log Message In (Integer, String)
    - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
    - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
    - **log_message_out** (`object`) - Log Message Out (Integer, String)
    - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
    - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
    - **update_source** (`object`) - Update Source (String, String)
    - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
    - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
    - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
    - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
    - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
    - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
    - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
    - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
    - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
    - **ttl_security** (`boolean`) - TTL Security (Boolean)
    - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
    - **session_open_mode** (`object`) - Session Open Mode (String, String)
    - **dscp** (`object`) - DSCP (Integer, String, String)
    - **precedence** (`object`) - Precedence (Integer, String, String)
    - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
    - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
    - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
    - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
    - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
    - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
    - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
    - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
    - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
    - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
    - **graceful_restart** (`object`) - Graceful Restart (String, String)
    - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
    - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
    - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
    - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
    - **enforce_first_as** (`object`) - Enforce First AS (String, String)
    - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
    - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
    - **allowas_in** (`object`) - Allowas In (Integer, String)
    - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
    - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
    - **evpn_link_bandwidth** (`boolean`) - Evpn Link Bandwidth (Boolean)
    - **evpn_link_bandwidth_per_path_number** (`object`) - Evpn Link Bandwidth Per Path Number (Integer, String)
    - **evpn_link_bandwidth_inheritance_disable** (`boolean`) - Evpn Link Bandwidth Inheritance Disable (Boolean)
    - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
      - **id** (`object`) **(required)** - ID (Integer, String)
    - **peer_node_sid_index** (`object`) - Peer Node Sid Index (Integer, String)
    - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
    - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
    - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
    - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
    - **dampening** (`object`) - Dampening (String, String)
    - **as_override** (`object`) - AS Override (String, String)
    - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
    - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
    - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
    - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
    - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
    - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
    - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
    - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
    - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
    - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
    - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
    - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
    - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
    - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
    - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
      - **activate** (`boolean`) - Activate (Boolean)
      - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
      - **local_preference** (`object`) - Local Preference (Integer, String)
      - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
      - **as_prepends** (`object`) - AS Prepends (Integer, String)
      - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
      - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
      - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
      - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
      - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
      - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
      - **name** (`object`) **(required)** - Name (String, String)
      - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
      - **weight** (`object`) - Weight (Integer, String)
      - **multipath** (`boolean`) - Multipath (Boolean)
      - **use_af_group** (`object`) - Use Af Group (String, String)
      - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
      - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
      - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
      - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
      - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
      - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
      - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
      - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
      - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
      - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
      - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
      - **route_policy_in** (`object`) - Route Policy In (String, String)
      - **route_policy_out** (`object`) - Route Policy Out (String, String)
      - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
      - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
      - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
      - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
      - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
      - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
      - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
      - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
      - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
      - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
      - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
      - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
      - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
      - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
      - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
      - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
      - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
      - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
      - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
      - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
      - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
      - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
      - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
      - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
      - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
      - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
      - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
      - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
      - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
      - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
      - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
      - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
      - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
      - **allowas_in** (`object`) - Allowas In (Integer, String)
      - **site_of_origin** (`object`) - Site Of Origin (String, String)
      - **as_override** (`boolean`) - AS Override (Boolean)
      - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
      - **aigp** (`boolean`) - Aigp (Boolean)
      - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
      - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
      - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
      - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
      - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
      - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
      - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
      - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
      - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
      - **accept_own** (`boolean`) - Accept Own (Boolean)
      - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
      - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
      - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
      - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
      - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
      - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
      - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
  - **graceful_maintenance_activate** (`object`) - Graceful Maintenance Activate (Object)

Elements:
- all_neighbors
- retain_routes
- interfaces
- locations
    - **all_neighbors** (`boolean`) - All Neighbors (Boolean)
    - **retain_routes** (`boolean`) - Retain Routes (Boolean)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **locations** (`array`) - Locations (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
  - **mpls_activate_interfaces** (`array`) - Mpls Activate Interfaces (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **as_league_peers** (`array`) - AS League Peers (List - Object)

Elements:
- as_number (required)
    - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
  - **attribute_filter_groups** (`array`) - Attribute Filter Groups (List - Object)

Elements:
- name (required)
- code_ranges
    - **name** (`object`) **(required)** - Name (String, String)
    - **code_ranges** (`array`) - Code Ranges (List - Object)

Elements:
- from (required)
- to (required)
- discard
- treat_as_withdraw
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
      - **discard** (`boolean`) - Discard (Boolean)
      - **treat_as_withdraw** (`boolean`) - Treat AS Withdraw (Boolean)
  - **as_lists** (`array`) - AS Lists (List - Object)

Elements:
- name (required)
- asns
    - **name** (`object`) **(required)** - Name (String, String)
    - **asns** (`array`) - Asns (List - Object)

Elements:
- as_number (required)
      - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
  - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
  - **socket_receive_buffer_size** (`object`) - Socket Receive Buffer Size (Integer, String)
  - **socket_receive_buffer_read_size** (`object`) - Socket Receive Buffer Read Size (Integer, String)
  - **socket_send_buffer_size** (`object`) - Socket Send Buffer Size (Integer, String)
  - **socket_send_buffer_write_size** (`object`) - Socket Send Buffer Write Size (Integer, String)
  - **nexthop_mpls_forwarding_ibgp** (`boolean`) - Nexthop Mpls Forwarding Ibgp (Boolean)
  - **nexthop_validation_color_extcomm** (`object`) - Nexthop Validation Color Extcomm (String, String)
  - **nexthop_resolution_allow_default** (`boolean`) - Nexthop Resolution Allow Default (Boolean)
  - **nexthop_srte_metric_disable** (`boolean`) - Nexthop Srte Metric Disable (Boolean)
  - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
  - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
  - **slow_peer_detection_disable** (`boolean`) - Slow Peer Detection Disable (Boolean)
  - **bgp_redistribute_internal** (`boolean`) - BGP Redistribute Internal (Boolean)
  - **bgp_router_id** (`object`) - BGP Router ID (String, String)
  - **bgp_unsafe_ebgp_policy** (`boolean`) - BGP Unsafe Ebgp Policy (Boolean)
  - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
  - **bgp_read_only** (`boolean`) - BGP Read Only (Boolean)
  - **bgp_lpts_secure_binding** (`boolean`) - BGP Lpts Secure Binding (Boolean)
  - **bgp_as_path_loopcheck** (`boolean`) - BGP AS Path Loopcheck (Boolean)
  - **bgp_auto_policy_soft_reset_disable** (`boolean`) - BGP Auto Policy Soft Reset Disable (Boolean)
  - **bgp_bestpath_cost_community_ignore** (`boolean`) - BGP Bestpath Cost Community Ignore (Boolean)
  - **bgp_bestpath_compare_routerid** (`boolean`) - BGP Bestpath Compare Routerid (Boolean)
  - **bgp_bestpath_aigp_ignore** (`boolean`) - BGP Bestpath Aigp Ignore (Boolean)
  - **bgp_bestpath_igp_metric_ignore** (`boolean`) - BGP Bestpath Igp Metric Ignore (Boolean)
  - **bgp_bestpath_igp_metric_sr_policy** (`boolean`) - BGP Bestpath Igp Metric Sr Policy (Boolean)
  - **bgp_bestpath_med_missing_as_worst** (`boolean`) - BGP Bestpath Med Missing AS Worst (Boolean)
  - **bgp_bestpath_med_always** (`boolean`) - BGP Bestpath Med Always (Boolean)
  - **bgp_bestpath_as_path_ignore** (`boolean`) - BGP Bestpath AS Path Ignore (Boolean)
  - **bgp_bestpath_as_path_multipath_relax** (`boolean`) - BGP Bestpath AS Path Multipath Relax (Boolean)
  - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
  - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
  - **bgp_bestpath_sr_policy** (`object`) - BGP Bestpath Sr Policy (String, String)
  - **bgp_cluster_id** (`object`) - BGP Cluster ID (Integer, String, String)
  - **bgp_default_local_preference** (`object`) - BGP Default Local Preference (Integer, String)
  - **bgp_enforce_first_as_disable** (`boolean`) - BGP Enforce First AS Disable (Boolean)
  - **bgp_fast_external_fallover_disable** (`boolean`) - BGP Fast External Fallover Disable (Boolean)
  - **bgp_log_neighbor_changes** (`object`) - BGP Log Neighbor Changes (String, String)
  - **bgp_log_message_disable** (`boolean`) - BGP Log Message Disable (Boolean)
  - **bgp_log_memory_threshold_warning** (`object`) - BGP Log Memory Threshold Warning (Integer, String)
  - **bgp_log_memory_threshold_critical** (`object`) - BGP Log Memory Threshold Critical (Integer, String)
  - **bgp_log_total_paths** (`object`) - BGP Log Total Paths (Integer, String)
  - **bgp_log_total_paths_warn_threshold** (`object`) - BGP Log Total Paths Warn Threshold (Integer, String)
  - **bgp_multipath_use_cluster_list_length** (`boolean`) - BGP Multipath Use Cluster List Length (Boolean)
  - **bgp_multipath_as_path_ignore_onwards** (`boolean`) - BGP Multipath AS Path Ignore Onwards (Boolean)
  - **bgp_confederation_identifier** (`object`) - BGP Confederation Identifier (String, Integer, String)
  - **bgp_confederation_peers** (`array`) - BGP Confederation Peers (List - Object)

Elements:
- as_number (required)
    - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
  - **bgp_graceful_restart_enable** (`boolean`) - BGP Graceful Restart Enable (Boolean)
  - **bgp_graceful_restart_purge_time** (`object`) - BGP Graceful Restart Purge Time (Integer, String)
  - **bgp_graceful_restart_restart_time** (`object`) - BGP Graceful Restart Restart Time (Integer, String)
  - **bgp_graceful_restart_stalepath_time** (`object`) - BGP Graceful Restart Stalepath Time (Integer, String)
  - **bgp_graceful_restart_graceful_reset** (`boolean`) - BGP Graceful Restart Graceful Reset (Boolean)
  - **bgp_graceful_restart_retain_nbr_routes_disable** (`boolean`) - BGP Graceful Restart Retain Nbr Routes Disable (Boolean)
  - **bgp_install_diversion** (`boolean`) - BGP Install Diversion (Boolean)
  - **bgp_update_delay** (`object`) - BGP Update Delay (Integer, String)
  - **bgp_update_delay_always** (`boolean`) - BGP Update Delay Always (Boolean)
  - **bgp_maximum_neighbor** (`object`) - BGP Maximum Neighbor (Integer, String)
  - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
  - **bgp_origin_as_validation_time** (`object`) - BGP Origin AS Validation Time (Integer, String, String)
  - **timers_bgp_keepalive_interval** (`object`) - Timers BGP Keepalive Interval (Integer, String)
  - **timers_bgp_holddown_zero** (`boolean`) - Timers BGP Holddown Zero (Boolean)
  - **timers_bgp_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers BGP Holddown Zero Minimum Acceptable Zero (Boolean)
  - **timers_bgp_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers BGP Holddown Zero Minimum Acceptable Holdtime (Integer, String)
  - **timers_bgp_holdtime** (`object`) - Timers BGP Holdtime (Integer, String)
  - **timers_bgp_holdtime_minimum_acceptable_holdtime** (`object`) - Timers BGP Holdtime Minimum Acceptable Holdtime (Integer, String)
  - **nsr** (`object`) - Nsr (String, String)
  - **ibgp_policy_out_enforce_modifications** (`boolean`) - Ibgp Policy Out Enforce Modifications (Boolean)
  - **openconfig_rib_telemetry** (`boolean`) - Openconfig Rib Telemetry (Boolean)
  - **update_limit** (`object`) - Update Limit (Integer, String)
  - **update_in_error_handling_basic_ebgp_disable** (`boolean`) - Update In Error Handling Basic Ebgp Disable (Boolean)
  - **update_in_error_handling_basic_ibgp_disable** (`boolean`) - Update In Error Handling Basic Ibgp Disable (Boolean)
  - **update_in_error_handling_extended_ebgp** (`boolean`) - Update In Error Handling Extended Ebgp (Boolean)
  - **update_in_error_handling_extended_ibgp** (`boolean`) - Update In Error Handling Extended Ibgp (Boolean)
  - **update_out_logging** (`boolean`) - Update Out Logging (Boolean)
  - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
  - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
  - **rpki_routes** (`array`) - Rpki Routes (List - Object)

Elements:
- prefix (required)
- length (required)
- max_length (required)
- origin_as (requ...
    - **prefix** (`object`) **(required)** - Prefix (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **max_length** (`object`) **(required)** - Max Length (Integer, String)
    - **origin_as** (`object`) **(required)** - Origin AS (Integer, String)
  - **rpki_servers** (`array`) - Rpki Servers (List - Object)

Elements:
- address (required)
- refresh_time
- refresh_time_off
- response_time
- respons...
    - **address** (`object`) **(required)** - Address (String, String)
    - **refresh_time** (`object`) - Refresh Time (Integer, String)
    - **refresh_time_off** (`boolean`) - Refresh Time Off (Boolean)
    - **response_time** (`object`) - Response Time (Integer, String)
    - **response_time_off** (`boolean`) - Response Time Off (Boolean)
    - **purge_time** (`object`) - Purge Time (Integer, String)
    - **username** (`object`) - Username (String, String)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **password** (`object`) - Password (String, String)
    - **transport_tcp_port** (`object`) - Transport Tcp Port (Integer, String)
    - **transport_ssh_port** (`object`) - Transport SSH Port (Integer, String)
    - **bind_source_interface** (`object`) - Bind Source Interface (String, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- vpnv4_unicast
- vpnv6_unicast
- vpnv4_multicast
- vpn...
    - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
      - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
      - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
      - **import_from_bridge_domain** (`boolean`) - Import From Bridge Domain (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
      - **permanent_network_route_policy** (`object`) - Permanent Network Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_labeled_unicast** (`boolean`) - Advertise Best External Labeled Unicast (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
      - **advertise_epe_bgp_labeled_unicast** (`boolean`) - Advertise Epe BGP Labeled Unicast (Boolean)
      - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
      - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
      - **allocate_label_route_policy** (`object`) - Allocate Label Route Policy (String, String)
      - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
      - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
      - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
      - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
      - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
      - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
      - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
      - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
      - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
      - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
      - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
      - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
      - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
      - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **label_mode** (`object`) - Label Mode (String, String)
      - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
      - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
      - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
      - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
      - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
      - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
      - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
      - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
      - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
      - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
      - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
      - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
      - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
      - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **match** (`object`) - Match (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **match** (`object`) - Match (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **table_policy** (`object`) - Table Policy (String, String)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
      - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
      - **prefix_ecmp_delay** (`object`) - Prefix Ecmp Delay (Integer, String)
      - **prefix_ecmp_delay_oor_threshold** (`object`) - Prefix Ecmp Delay Oor Threshold (Integer, String)
      - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
      - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
      - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
      - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
      - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
      - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
      - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
      - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
      - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **epe_backup_enable** (`boolean`) - Epe Backup Enable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
      - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
      - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
      - **segment_routing_prefix_sid_map** (`boolean`) - Segment Routing Prefix Sid Map (Boolean)
      - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
        - **locator** (`object`) - Locator (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
        - **alloc_mode** (`object`) - Alloc Mode (String, String)
        - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
      - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
        - **as_set** (`boolean`) - AS Set (Boolean)
        - **description** (`object`) - Description (String, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **set_tag** (`object`) - Set Tag (Integer, String)
        - **summary_only** (`boolean`) - Summary Only (Boolean)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **backdoor** (`boolean`) - Backdoor (Boolean)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **peer_set_ids** (`array`) - Peer Set Ids (List - Object)

Elements:
- peer_id (required)
- peer_sid_index
        - **peer_id** (`object`) **(required)** - Peer ID (Integer, String)
        - **peer_sid_index** (`object`) - Peer Sid Index (Integer, String)
    - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
      - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
      - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
      - **import_from_bridge_domain** (`boolean`) - Import From Bridge Domain (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
      - **permanent_network_route_policy** (`object`) - Permanent Network Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_labeled_unicast** (`boolean`) - Advertise Best External Labeled Unicast (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
      - **advertise_epe_bgp_labeled_unicast** (`boolean`) - Advertise Epe BGP Labeled Unicast (Boolean)
      - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
      - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
      - **allocate_label_route_policy** (`object`) - Allocate Label Route Policy (String, String)
      - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
      - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
      - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
      - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
      - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
      - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
      - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
      - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
      - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
      - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
      - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
      - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
      - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
      - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **label_mode** (`object`) - Label Mode (String, String)
      - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
      - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
      - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
      - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
      - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
      - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
      - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
      - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
      - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
      - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
      - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
      - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
      - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
      - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **match** (`object`) - Match (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **match** (`object`) - Match (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **table_policy** (`object`) - Table Policy (String, String)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
      - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
      - **prefix_ecmp_delay** (`object`) - Prefix Ecmp Delay (Integer, String)
      - **prefix_ecmp_delay_oor_threshold** (`object`) - Prefix Ecmp Delay Oor Threshold (Integer, String)
      - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
      - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
      - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
      - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
      - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
      - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
      - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
      - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **epe_backup_enable** (`boolean`) - Epe Backup Enable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
      - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
      - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
      - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
        - **locator** (`object`) - Locator (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
        - **alloc_mode** (`object`) - Alloc Mode (String, String)
        - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
      - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
        - **as_set** (`boolean`) - AS Set (Boolean)
        - **description** (`object`) - Description (String, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **set_tag** (`object`) - Set Tag (Integer, String)
        - **summary_only** (`boolean`) - Summary Only (Boolean)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **backdoor** (`boolean`) - Backdoor (Boolean)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **peer_set_ids** (`array`) - Peer Set Ids (List - Object)

Elements:
- peer_id (required)
- peer_sid_index
        - **peer_id** (`object`) **(required)** - Peer ID (Integer, String)
        - **peer_sid_index** (`object`) - Peer Sid Index (Integer, String)
    - **vpnv4_unicast** (`object`) - Vpnv4 Unicast (Object)

Elements:
- enable
- vrf_all
- additional_paths_send
- additional_paths_receive
- additional_pat...
      - **enable** (`boolean`) - Enable (Boolean)
      - **vrf_all** (`object`) - VRF All (Object)

Elements:
- segment_routing_srv6
- source_rt_import_policy
- label_mode
- label_mode_route_policy
- rn...
        - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
          - **locator** (`object`) - Locator (String, String)
          - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
          - **alloc_mode** (`object`) - Alloc Mode (String, String)
        - **source_rt_import_policy** (`boolean`) - Source Rt Import Policy (Boolean)
        - **label_mode** (`object`) - Label Mode (String, String)
        - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
        - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
        - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
        - **table_policy** (`object`) - Table Policy (String, String)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **label_mode_per_nexthop_received_label** (`boolean`) - Label Mode Per Nexthop Received Label (Boolean)
      - **label_mode_per_nexthop_received_label_allocate_secondary_label** (`boolean`) - Label Mode Per Nexthop Received Label Allocate Secondary Label (Boolean)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
      - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
      - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
      - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
      - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
      - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
      - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
      - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
        - **locator** (`object`) - Locator (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
    - **vpnv6_unicast** (`object`) - Vpnv6 Unicast (Object)

Elements:
- enable
- vrf_all
- additional_paths_send
- additional_paths_receive
- additional_pat...
      - **enable** (`boolean`) - Enable (Boolean)
      - **vrf_all** (`object`) - VRF All (Object)

Elements:
- segment_routing_srv6
- source_rt_import_policy
- label_mode
- label_mode_route_policy
- rn...
        - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
          - **locator** (`object`) - Locator (String, String)
          - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
          - **alloc_mode** (`object`) - Alloc Mode (String, String)
        - **source_rt_import_policy** (`boolean`) - Source Rt Import Policy (Boolean)
        - **label_mode** (`object`) - Label Mode (String, String)
        - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
        - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
        - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
        - **table_policy** (`object`) - Table Policy (String, String)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **label_mode_per_nexthop_received_label** (`boolean`) - Label Mode Per Nexthop Received Label (Boolean)
      - **label_mode_per_nexthop_received_label_allocate_secondary_label** (`boolean`) - Label Mode Per Nexthop Received Label Allocate Secondary Label (Boolean)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
      - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
      - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
      - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
      - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
      - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
      - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
        - **locator** (`object`) - Locator (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
    - **vpnv4_multicast** (`object`) - Vpnv4 Multicast (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_adver...
      - **enable** (`boolean`) - Enable (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
    - **vpnv6_multicast** (`object`) - Vpnv6 Multicast (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_adver...
      - **enable** (`boolean`) - Enable (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
    - **l2vpn_evpn** (`object`) - L2Vpn Evpn (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_advertise_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
      - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
      - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
      - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
      - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
      - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
      - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
      - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
      - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
      - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
      - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
      - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
      - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
        - **disable** (`boolean`) - Disable (Boolean)
        - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **disable** (`boolean`) **(required)** - Disable (Boolean)
      - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
      - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
      - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
      - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
      - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
      - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
      - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
      - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
      - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
      - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
      - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
      - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
      - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
      - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
  - **neighbor_groups** (`array`) - Neighbor Groups (List - Object)

Elements:
- name (required)
- remote_as
- remote_as_list
- maximum_peers
- as_path_loop...
    - **name** (`object`) **(required)** - Name (String, String)
    - **remote_as** (`object`) - Remote AS (String, Integer, String)
    - **remote_as_list** (`object`) - Remote AS List (String, String)
    - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
    - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
    - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
    - **use_session_group** (`object`) - Use Session Group (String, String)
    - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
    - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
    - **description** (`object`) - Description (String, String)
    - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
    - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
    - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
    - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
    - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
    - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
    - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
    - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
    - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
    - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
    - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
    - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
    - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
    - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
      - **number** (`object`) **(required)** - Number (Integer, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
    - **keychain** (`object`) - Keychain (String, String)
    - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
    - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
    - **local_as** (`object`) - Local AS (String, Integer, String)
    - **local_as_mode** (`object`) - Local AS Mode (String, String)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **password** (`object`) - Password (String, String)
    - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
    - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
    - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
    - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
    - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
    - **dampening** (`object`) - Dampening (String, String)
    - **as_override** (`object`) - AS Override (String, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
    - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
    - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
    - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
    - **local_address** (`object`) - Local Address (String, String)
    - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
    - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
    - **log_message_in** (`object`) - Log Message In (Integer, String)
    - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
    - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
    - **log_message_out** (`object`) - Log Message Out (Integer, String)
    - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
    - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
    - **update_source** (`object`) - Update Source (String, String)
    - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
    - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
    - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
    - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
    - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
    - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
    - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
    - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
    - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
    - **ttl_security** (`boolean`) - TTL Security (Boolean)
    - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
    - **session_open_mode** (`object`) - Session Open Mode (String, String)
    - **dscp** (`object`) - DSCP (Integer, String, String)
    - **precedence** (`object`) - Precedence (Integer, String, String)
    - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
    - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
    - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
    - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
    - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
    - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
    - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
    - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
    - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
    - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
    - **graceful_restart** (`object`) - Graceful Restart (String, String)
    - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
    - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
    - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
    - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
    - **enforce_first_as** (`object`) - Enforce First AS (String, String)
    - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
    - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
    - **allowas_in** (`object`) - Allowas In (Integer, String)
    - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
    - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
    - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
      - **id** (`object`) **(required)** - ID (Integer, String)
    - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
    - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
    - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
    - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
    - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
    - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
    - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
    - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
    - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
    - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
    - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
    - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
    - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
    - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
    - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
      - **activate** (`boolean`) - Activate (Boolean)
      - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
      - **local_preference** (`object`) - Local Preference (Integer, String)
      - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
      - **as_prepends** (`object`) - AS Prepends (Integer, String)
      - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
      - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
      - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
      - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
      - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
      - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
      - **name** (`object`) **(required)** - Name (String, String)
      - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
      - **weight** (`object`) - Weight (Integer, String)
      - **multipath** (`boolean`) - Multipath (Boolean)
      - **use_af_group** (`object`) - Use Af Group (String, String)
      - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
      - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
      - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
      - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
      - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
      - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
      - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
      - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
      - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
      - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
      - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
      - **route_policy_in** (`object`) - Route Policy In (String, String)
      - **route_policy_out** (`object`) - Route Policy Out (String, String)
      - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
      - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
      - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
      - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
      - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
      - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
      - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
      - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
      - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
      - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
      - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
      - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
      - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
      - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
      - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
      - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
      - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
      - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
      - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
      - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
      - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
      - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
      - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
      - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
      - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
      - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
      - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
      - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
      - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
      - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
      - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
      - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
      - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
      - **allowas_in** (`object`) - Allowas In (Integer, String)
      - **site_of_origin** (`object`) - Site Of Origin (String, String)
      - **as_override** (`boolean`) - AS Override (Boolean)
      - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
      - **aigp** (`boolean`) - Aigp (Boolean)
      - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
      - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
      - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
      - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
      - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
      - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
      - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
      - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
      - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
      - **accept_own** (`boolean`) - Accept Own (Boolean)
      - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
      - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
      - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
      - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
      - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
      - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
      - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
  - **session_groups** (`array`) - Session Groups (List - Object)

Elements:
- name (required)
- remote_as
- remote_as_list
- maximum_peers
- send_communit...
    - **name** (`object`) **(required)** - Name (String, String)
    - **remote_as** (`object`) - Remote AS (String, Integer, String)
    - **remote_as_list** (`object`) - Remote AS List (String, String)
    - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
    - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
    - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
    - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
    - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
    - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
    - **dampening** (`object`) - Dampening (String, String)
    - **as_override** (`object`) - AS Override (String, String)
    - **use_session_group** (`object`) - Use Session Group (String, String)
    - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
    - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
    - **description** (`object`) - Description (String, String)
    - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
    - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
    - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
    - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
    - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
    - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
    - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
    - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
    - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
    - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
    - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
    - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
      - **number** (`object`) **(required)** - Number (Integer, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
    - **keychain** (`object`) - Keychain (String, String)
    - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
    - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
    - **local_as** (`object`) - Local AS (String, Integer, String)
    - **local_as_mode** (`object`) - Local AS Mode (String, String)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **password** (`object`) - Password (String, String)
    - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
    - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
    - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
    - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
    - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
    - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
    - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
    - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
    - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
    - **local_address** (`object`) - Local Address (String, String)
    - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
    - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
    - **log_message_in** (`object`) - Log Message In (Integer, String)
    - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
    - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
    - **log_message_out** (`object`) - Log Message Out (Integer, String)
    - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
    - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
    - **update_source** (`object`) - Update Source (String, String)
    - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
    - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
    - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
    - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
    - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
    - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
    - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
    - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
    - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
    - **ttl_security** (`boolean`) - TTL Security (Boolean)
    - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
    - **session_open_mode** (`object`) - Session Open Mode (String, String)
    - **dscp** (`object`) - DSCP (Integer, String, String)
    - **precedence** (`object`) - Precedence (Integer, String, String)
    - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
    - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
    - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
    - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
    - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
    - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
    - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
    - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
    - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
    - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
    - **graceful_restart** (`object`) - Graceful Restart (String, String)
    - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
    - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
    - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
    - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
    - **enforce_first_as** (`object`) - Enforce First AS (String, String)
    - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
    - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
    - **allowas_in** (`object`) - Allowas In (Integer, String)
    - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
    - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
    - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
      - **id** (`object`) **(required)** - ID (Integer, String)
    - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
    - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
    - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
    - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
    - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
    - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
    - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
    - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
    - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
    - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
    - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
    - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
  - **af_groups** (`array`) - Af Groups (List - Object)

Elements:
- name (required)
- address_family
    - **name** (`object`) **(required)** - Name (String, String)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
      - **name** (`object`) **(required)** - Name (String, String)
      - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
      - **weight** (`object`) - Weight (Integer, String)
      - **multipath** (`boolean`) - Multipath (Boolean)
      - **use_af_group** (`object`) - Use Af Group (String, String)
      - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
      - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
      - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
      - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
      - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
      - **default_originate** (`boolean`) - Default Originate (Boolean)
      - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
      - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
      - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
      - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
      - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
      - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
      - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
      - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
      - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
      - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
      - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
      - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
      - **route_policy_in** (`object`) - Route Policy In (String, String)
      - **route_policy_out** (`object`) - Route Policy Out (String, String)
      - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
      - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
      - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
      - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
      - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
      - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
      - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
      - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
      - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
      - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
      - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
      - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
      - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
      - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
      - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
      - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
      - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
      - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
      - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
      - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
      - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
      - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
      - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
      - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
      - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
      - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
      - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
      - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
      - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
      - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
      - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
      - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
      - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
      - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
      - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
      - **allowas_in** (`object`) - Allowas In (Integer, String)
      - **site_of_origin** (`object`) - Site Of Origin (String, String)
      - **as_override** (`boolean`) - AS Override (Boolean)
      - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
      - **aigp** (`boolean`) - Aigp (Boolean)
      - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
      - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
      - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
      - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
      - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
      - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
      - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
      - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
      - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
      - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
      - **accept_own** (`boolean`) - Accept Own (Boolean)
      - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
      - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
      - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
      - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
      - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
      - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
      - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- mpls_activate_interfaces
- default_information_originate
- default_m...
    - **name** (`object`) **(required)** - Name (String, String)
    - **mpls_activate_interfaces** (`array`) - Mpls Activate Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
    - **default_metric** (`object`) - Default Metric (Integer, String)
    - **socket_receive_buffer_size** (`object`) - Socket Receive Buffer Size (Integer, String)
    - **socket_receive_buffer_read_size** (`object`) - Socket Receive Buffer Read Size (Integer, String)
    - **socket_send_buffer_size** (`object`) - Socket Send Buffer Size (Integer, String)
    - **socket_send_buffer_write_size** (`object`) - Socket Send Buffer Write Size (Integer, String)
    - **nexthop_mpls_forwarding_ibgp** (`boolean`) - Nexthop Mpls Forwarding Ibgp (Boolean)
    - **nexthop_resolution_allow_default** (`boolean`) - Nexthop Resolution Allow Default (Boolean)
    - **timers_bgp_keepalive_interval** (`object`) - Timers BGP Keepalive Interval (Integer, String)
    - **timers_bgp_holddown_zero** (`boolean`) - Timers BGP Holddown Zero (Boolean)
    - **timers_bgp_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers BGP Holddown Zero Minimum Acceptable Zero (Boolean)
    - **timers_bgp_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers BGP Holddown Zero Minimum Acceptable Holdtime (Integer, String)
    - **timers_bgp_holdtime** (`object`) - Timers BGP Holdtime (Integer, String)
    - **timers_bgp_holdtime_minimum_acceptable_holdtime** (`object`) - Timers BGP Holdtime Minimum Acceptable Holdtime (Integer, String)
    - **bgp_redistribute_internal** (`boolean`) - BGP Redistribute Internal (Boolean)
    - **bgp_router_id** (`object`) - BGP Router ID (String, String)
    - **bgp_unsafe_ebgp_policy** (`boolean`) - BGP Unsafe Ebgp Policy (Boolean)
    - **bgp_auto_policy_soft_reset_disable** (`boolean`) - BGP Auto Policy Soft Reset Disable (Boolean)
    - **bgp_bestpath_cost_community_ignore** (`boolean`) - BGP Bestpath Cost Community Ignore (Boolean)
    - **bgp_bestpath_compare_routerid** (`boolean`) - BGP Bestpath Compare Routerid (Boolean)
    - **bgp_bestpath_aigp_ignore** (`boolean`) - BGP Bestpath Aigp Ignore (Boolean)
    - **bgp_bestpath_igp_metric_ignore** (`boolean`) - BGP Bestpath Igp Metric Ignore (Boolean)
    - **bgp_bestpath_med_missing_as_worst** (`boolean`) - BGP Bestpath Med Missing AS Worst (Boolean)
    - **bgp_bestpath_med_always** (`boolean`) - BGP Bestpath Med Always (Boolean)
    - **bgp_bestpath_as_path_ignore** (`boolean`) - BGP Bestpath AS Path Ignore (Boolean)
    - **bgp_bestpath_as_path_multipath_relax** (`boolean`) - BGP Bestpath AS Path Multipath Relax (Boolean)
    - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
    - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
    - **bgp_bestpath_sr_policy** (`object`) - BGP Bestpath Sr Policy (String, String)
    - **bgp_default_local_preference** (`object`) - BGP Default Local Preference (Integer, String)
    - **bgp_enforce_first_as_disable** (`boolean`) - BGP Enforce First AS Disable (Boolean)
    - **bgp_fast_external_fallover_disable** (`boolean`) - BGP Fast External Fallover Disable (Boolean)
    - **bgp_log_neighbor_changes** (`object`) - BGP Log Neighbor Changes (String, String)
    - **bgp_log_message_disable** (`boolean`) - BGP Log Message Disable (Boolean)
    - **bgp_multipath_use_cluster_list_length** (`boolean`) - BGP Multipath Use Cluster List Length (Boolean)
    - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
    - **bgp_origin_as_validation_time** (`object`) - BGP Origin AS Validation Time (Integer, String, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **rd** (`object`) **(required)** - Rd (String, String)
    - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- remote_as
- maximum_peers
- remote_as_list
- as_path_loopche...
      - **address** (`object`) **(required)** - Address (String, String)
      - **remote_as** (`object`) - Remote AS (String, Integer, String)
      - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
      - **remote_as_list** (`object`) - Remote AS List (String, String)
      - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
      - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
      - **use_session_group** (`object`) - Use Session Group (String, String)
      - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
      - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
      - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
      - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
      - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
      - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
      - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
      - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
      - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
      - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
      - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
      - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
        - **number** (`object`) **(required)** - Number (Integer, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
      - **keychain** (`object`) - Keychain (String, String)
      - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
      - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
      - **local_as** (`object`) - Local AS (String, Integer, String)
      - **local_as_mode** (`object`) - Local AS Mode (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
      - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
      - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
      - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
      - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
      - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
      - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
      - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
      - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
      - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
      - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
      - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
      - **local_address** (`object`) - Local Address (String, String)
      - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
      - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
      - **log_message_in** (`object`) - Log Message In (Integer, String)
      - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
      - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
      - **log_message_out** (`object`) - Log Message Out (Integer, String)
      - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
      - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
      - **update_source** (`object`) - Update Source (String, String)
      - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
      - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
      - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
      - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
      - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
      - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
      - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
      - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
      - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
      - **ttl_security** (`boolean`) - TTL Security (Boolean)
      - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
      - **session_open_mode** (`object`) - Session Open Mode (String, String)
      - **dscp** (`object`) - DSCP (Integer, String, String)
      - **precedence** (`object`) - Precedence (Integer, String, String)
      - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
      - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
      - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
      - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
      - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
      - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
      - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
      - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
      - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
      - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
      - **graceful_restart** (`object`) - Graceful Restart (String, String)
      - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
      - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
      - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
      - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
      - **enforce_first_as** (`object`) - Enforce First AS (String, String)
      - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
      - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
      - **allowas_in** (`object`) - Allowas In (Integer, String)
      - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
      - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
      - **evpn_link_bandwidth** (`boolean`) - Evpn Link Bandwidth (Boolean)
      - **evpn_link_bandwidth_per_path_number** (`object`) - Evpn Link Bandwidth Per Path Number (Integer, String)
      - **evpn_link_bandwidth_inheritance_disable** (`boolean`) - Evpn Link Bandwidth Inheritance Disable (Boolean)
      - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
        - **id** (`object`) **(required)** - ID (Integer, String)
      - **peer_node_sid_index** (`object`) - Peer Node Sid Index (Integer, String)
      - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
      - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
      - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
      - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
      - **dampening** (`object`) - Dampening (String, String)
      - **as_override** (`object`) - AS Override (String, String)
      - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
      - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
      - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
      - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
      - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
      - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
      - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
      - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
      - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
      - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
      - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
      - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
      - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
      - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
      - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
        - **activate** (`boolean`) - Activate (Boolean)
        - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
        - **local_preference** (`object`) - Local Preference (Integer, String)
        - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
        - **as_prepends** (`object`) - AS Prepends (Integer, String)
        - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
        - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
        - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
        - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
        - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
        - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
      - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
        - **name** (`object`) **(required)** - Name (String, String)
        - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
        - **weight** (`object`) - Weight (Integer, String)
        - **multipath** (`boolean`) - Multipath (Boolean)
        - **use_af_group** (`object`) - Use Af Group (String, String)
        - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
        - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
        - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
        - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
        - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
        - **default_originate** (`boolean`) - Default Originate (Boolean)
        - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
        - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
        - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
        - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
        - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
        - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
        - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
        - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
        - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
        - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
        - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
        - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
        - **route_policy_in** (`object`) - Route Policy In (String, String)
        - **route_policy_out** (`object`) - Route Policy Out (String, String)
        - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
        - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
        - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
        - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
        - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
        - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
        - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
        - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
        - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
        - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
        - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
        - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
        - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
        - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
        - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
        - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
        - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
        - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
        - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
        - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
        - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
        - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
        - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
        - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
        - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
        - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
        - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
        - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
        - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
        - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
        - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
        - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
        - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
        - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
        - **allowas_in** (`object`) - Allowas In (Integer, String)
        - **site_of_origin** (`object`) - Site Of Origin (String, String)
        - **as_override** (`boolean`) - AS Override (Boolean)
        - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
        - **aigp** (`boolean`) - Aigp (Boolean)
        - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
        - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
        - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
        - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
        - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
        - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
        - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
        - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
        - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
        - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
        - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
        - **accept_own** (`boolean`) - Accept Own (Boolean)
        - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
        - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
        - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
        - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
        - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
        - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
        - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
    - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
      - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
        - **enable** (`boolean`) - Enable (Boolean)
        - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
        - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
        - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
        - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
        - **allow_vpn_default_originate** (`boolean`) - Allow VPN Default Originate (Boolean)
        - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
        - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
        - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
        - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
        - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
        - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
        - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
        - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
        - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
        - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
        - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
        - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
        - **allocate_label_route_policy_name** (`object`) - Allocate Label Route Policy Name (String, String)
        - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
        - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
        - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
        - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
        - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
        - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
        - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
        - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
        - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
        - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
        - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
        - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
        - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
        - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
        - **label_mode** (`object`) - Label Mode (String, String)
        - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
        - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
        - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
        - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
        - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
        - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
        - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
        - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
        - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
        - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
        - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
        - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
        - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
        - **table_policy** (`object`) - Table Policy (String, String)
        - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
        - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
        - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
        - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
        - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
        - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
        - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
        - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
        - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
        - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
        - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
        - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
        - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
        - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
        - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
          - **locator** (`object`) - Locator (String, String)
          - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
          - **alloc_mode** (`object`) - Alloc Mode (String, String)
          - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
          - **as_set** (`boolean`) - AS Set (Boolean)
          - **description** (`object`) - Description (String, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **set_tag** (`object`) - Set Tag (Integer, String)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **level** (`object`) - Level (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
      - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
        - **enable** (`boolean`) - Enable (Boolean)
        - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
        - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
        - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
        - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
        - **allow_vpn_default_originate** (`boolean`) - Allow VPN Default Originate (Boolean)
        - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
        - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
        - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
        - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
        - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
        - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
        - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
        - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
        - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
        - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
        - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
        - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
        - **allocate_label_route_policy_name** (`object`) - Allocate Label Route Policy Name (String, String)
        - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
        - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
        - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
        - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
        - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
        - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
        - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
        - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
        - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
        - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
        - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
        - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
        - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
        - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
        - **label_mode** (`object`) - Label Mode (String, String)
        - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
        - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
        - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
        - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
        - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
        - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
        - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
        - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
        - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
        - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
        - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
        - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
        - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
        - **table_policy** (`object`) - Table Policy (String, String)
        - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
        - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
        - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
        - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
        - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
        - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
        - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
        - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
        - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
        - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
        - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
        - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
        - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
        - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
        - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
          - **locator** (`object`) - Locator (String, String)
          - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
          - **alloc_mode** (`object`) - Alloc Mode (String, String)
          - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
          - **as_set** (`boolean`) - AS Set (Boolean)
          - **description** (`object`) - Description (String, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **set_tag** (`object`) - Set Tag (Integer, String)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **level** (`object`) - Level (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
      - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_l...
        - **enable** (`boolean`) - Enable (Boolean)
        - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
        - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
        - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
        - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
        - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
        - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
        - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
        - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
        - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
        - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
        - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
        - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
        - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
        - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
        - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
        - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
        - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
        - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
        - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
        - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
        - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
        - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
        - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
        - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
        - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
        - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
        - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
        - **table_policy** (`object`) - Table Policy (String, String)
        - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
        - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
        - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
        - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
        - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
        - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
        - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
        - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
        - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
          - **as_set** (`boolean`) - AS Set (Boolean)
          - **description** (`object`) - Description (String, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **set_tag** (`object`) - Set Tag (Integer, String)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **level** (`object`) - Level (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
      - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_l...
        - **enable** (`boolean`) - Enable (Boolean)
        - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
        - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
        - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
        - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
        - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
        - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
        - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
        - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
        - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
        - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
        - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
        - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
        - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
        - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
        - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
        - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
        - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
        - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
        - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
        - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
        - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
        - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
        - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
        - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
        - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
        - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
        - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
        - **table_policy** (`object`) - Table Policy (String, String)
        - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
        - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
        - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
        - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
        - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
        - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
        - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
        - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
        - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
          - **as_set** (`boolean`) - AS Set (Boolean)
          - **description** (`object`) - Description (String, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **set_tag** (`object`) - Set Tag (Integer, String)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **match** (`object`) - Match (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
        - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **process** (`object`) **(required)** - Process (String, String)
          - **level** (`object`) - Level (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **route_policy** (`object`) - Route Policy (String, String)
- **isis_processes** (`array`) - ISIS Processes (List - Object)

Elements:
- id (required)
- segment_routing
- receive_application_flex_algo_delay_app_on...
  - **id** (`object`) **(required)** - ID (String, String)
  - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- global_block_from
- global_block_to
    - **global_block_from** (`object`) - Global Block From (Integer, String)
    - **global_block_to** (`object`) - Global Block To (Integer, String)
  - **receive_application_flex_algo_delay_app_only** (`boolean`) - Receive Application Flex Algo Delay App Only (Boolean)
  - **lsp_refresh_interval** (`object`) - Lsp Refresh Interval (Integer, String)
  - **oor_set_overload_bit_disable** (`boolean`) - Oor Set Overload Bit Disable (Boolean)
  - **set_overload_bit** (`object`) - Set Overload Bit (Object)

Elements:
- enable
- on_startup
- advertise_external
- advertise_interlevel
    - **enable** (`boolean`) - Enable (Boolean)
    - **on_startup** (`object`) - On Startup (Integer, String, String)
    - **advertise_external** (`boolean`) - Advertise External (Boolean)
    - **advertise_interlevel** (`boolean`) - Advertise Interlevel (Boolean)
  - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
  - **extended_admin_group** (`object`) - Extended Admin Group (String, String)
  - **nsr** (`boolean`) - Nsr (Boolean)
  - **nsr_restart_time** (`object`) - Nsr Restart Time (Integer, String)
  - **nsf** (`object`) - Nsf (String, String)
  - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
  - **nsf_interface_timer** (`object`) - Nsf Interface Timer (Integer, String)
  - **nsf_interface_expires** (`object`) - Nsf Interface Expires (Integer, String)
  - **lsp_check_interval** (`object`) - Lsp Check Interval (Integer, String)
  - **lsp_gen_interval** (`object`) - Lsp Gen Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
    - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
    - **initial_wait** (`object`) - Initial Wait (Integer, String)
    - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
  - **adjacency_stagger** (`boolean`) - Adjacency Stagger (Boolean)
  - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
  - **adjacency_stagger_max_neighbors** (`object`) - Adjacency Stagger Max Neighbors (Integer, String)
  - **hostname_dynamic_disable** (`boolean`) - Hostname Dynamic Disable (Boolean)
  - **is_type** (`object`) - Is Type (String, String)
  - **multi_part_tlv_disable** (`object`) - Multi Part Tlv Disable (Object)

Elements:
- enable
- neighbor
- prefix_tlvs
- router_capability
    - **enable** (`boolean`) - Enable (Boolean)
    - **neighbor** (`boolean`) - Neighbor (Boolean)
    - **prefix_tlvs** (`boolean`) - Prefix Tlvs (Boolean)
    - **router_capability** (`boolean`) - Router Capability (Boolean)
  - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
  - **log_pdu_drops** (`boolean`) - Log Pdu Drops (Boolean)
  - **log_format_brief** (`boolean`) - Log Format Brief (Boolean)
  - **lsp_password** (`object`) - Lsp Password (Object)

Elements:
- accept_encrypted
- text
- hmac_md5
- keychain
    - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
    - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
    - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
    - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
- snp_send_only
- enable_poi
      - **name** (`object`) - Name (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
  - **authentication_check_disable** (`boolean`) - Authentication Check Disable (Boolean)
  - **iid_disable** (`boolean`) - Iid Disable (Boolean)
  - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
  - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
  - **protocol_shutdown** (`boolean`) - Protocol Shutdown (Boolean)
  - **min_lsp_arrival** (`object`) - Min Lsp Arrival (Object)

Elements:
- initial_wait
- secondary_wait
- maximum_wait
    - **initial_wait** (`object`) - Initial Wait (Integer, String)
    - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
    - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
  - **max_metric** (`object`) - Max Metric (Object)

Elements:
- enable
- on_startup
- external
- interlevel
- default_route
- srv6_locator
- te
- delay
    - **enable** (`boolean`) - Enable (Boolean)
    - **on_startup** (`object`) - On Startup (Integer, String, String)
    - **external** (`boolean`) - External (Boolean)
    - **interlevel** (`boolean`) - Interlevel (Boolean)
    - **default_route** (`boolean`) - Default Route (Boolean)
    - **srv6_locator** (`boolean`) - Srv6 Locator (Boolean)
    - **te** (`boolean`) - Te (Boolean)
    - **delay** (`boolean`) - Delay (Boolean)
  - **distribute_link_state** (`boolean`) - Distribute Link State (Boolean)
  - **distribute_link_state_level** (`object`) - Distribute Link State Level (Integer, String)
  - **distribute_link_state_instance_id** (`object`) - Distribute Link State Instance ID (Integer, String)
  - **distribute_link_state_throttle** (`object`) - Distribute Link State Throttle (Integer, String)
  - **distribute_link_state_exclude_interarea** (`boolean`) - Distribute Link State Exclude Interarea (Boolean)
  - **distribute_link_state_exclude_external** (`boolean`) - Distribute Link State Exclude External (Boolean)
  - **distribute_link_state_route_policy** (`object`) - Distribute Link State Route Policy (String, String)
  - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
  - **instance_id** (`object`) - Instance ID (Integer, String)
  - **hello_padding** (`object`) - Hello Padding (String, String)
  - **lsp_fast_flooding** (`boolean`) - Lsp Fast Flooding (Boolean)
  - **lsp_fast_flooding_max_lsp_tx** (`object`) - Lsp Fast Flooding Max Lsp TX (Integer, String)
  - **lsp_fast_flooding_remote_psnp_delay** (`object`) - Lsp Fast Flooding Remote Psnp Delay (Integer, String)
  - **psnp_interval** (`object`) - Psnp Interval (Integer, String)
  - **ignore_lsp_errors_disable** (`boolean`) - Ignore Lsp Errors Disable (Boolean)
  - **purge_transmit_strict** (`boolean`) - Purge Transmit Strict (Boolean)
  - **purge_transmit_strict_value** (`object`) - Purge Transmit Strict Value (String, String)
  - **srlg_admin_weight** (`object`) - Srlg Admin Weight (Integer, String)
  - **lsp_refresh_interval_per_level** (`array`) - Lsp Refresh Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_refresh_interval (required)
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **lsp_refresh_interval** (`object`) **(required)** - Lsp Refresh Interval (Integer, String)
  - **set_overload_bit_per_level** (`array`) - Set Overload Bit Per Level (List - Object)

Elements:
- level (required)
- on_startup
- advertise_external
- advertise_i...
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **on_startup** (`object`) - On Startup (Integer, String, String)
    - **advertise_external** (`boolean`) - Advertise External (Boolean)
    - **advertise_interlevel** (`boolean`) - Advertise Interlevel (Boolean)
  - **lsp_mtu_per_level** (`array`) - Lsp MTU Per Level (List - Object)

Elements:
- level (required)
- lsp_mtu (required)
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **lsp_mtu** (`object`) **(required)** - Lsp MTU (Integer, String)
  - **multi_part_tlv_disable_per_level** (`array`) - Multi Part Tlv Disable Per Level (List - Object)

Elements:
- level (required)
- neighbor
- prefix_tlvs
- router_capabil...
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **neighbor** (`boolean`) - Neighbor (Boolean)
    - **prefix_tlvs** (`boolean`) - Prefix Tlvs (Boolean)
    - **router_capability** (`boolean`) - Router Capability (Boolean)
  - **log_sizes** (`array`) - Log Sizes (List - Object)

Elements:
- type (required)
- entries (required)
    - **type** (`object`) **(required)** - Type (String, String)
    - **entries** (`object`) **(required)** - Entries (Integer, String)
  - **lsp_password_per_level** (`array`) - Lsp Password Per Level (List - Object)

Elements:
- level (required)
- accept_encrypted
- text
- hmac_md5
- keychain
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
    - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
    - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
    - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
- snp_send_only
- enable_poi
      - **name** (`object`) - Name (String, String)
      - **send_only** (`boolean`) - Send Only (Boolean)
      - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
      - **enable_poi** (`boolean`) - Enable Poi (Boolean)
  - **lsp_check_interval_per_level** (`array`) - Lsp Check Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_check_interval (required)
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **lsp_check_interval** (`object`) **(required)** - Lsp Check Interval (Integer, String)
  - **lsp_gen_interval_per_level** (`array`) - Lsp Gen Interval Per Level (List - Object)

Elements:
- level (required)
- initial_wait
- secondary_wait
- maximum_wait
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **initial_wait** (`object`) - Initial Wait (Integer, String)
    - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
    - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
  - **min_lsp_arrival_per_level** (`array`) - Min Lsp Arrival Per Level (List - Object)

Elements:
- level (required)
- initial_wait
- secondary_wait
- maximum_wait
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **initial_wait** (`object`) - Initial Wait (Integer, String)
    - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
    - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
  - **max_metric_per_level** (`array`) - Max Metric Per Level (List - Object)

Elements:
- level (required)
- on_startup
- external
- interlevel
- default_route
...
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **on_startup** (`object`) - On Startup (Integer, String, String)
    - **external** (`boolean`) - External (Boolean)
    - **interlevel** (`boolean`) - Interlevel (Boolean)
    - **default_route** (`boolean`) - Default Route (Boolean)
    - **srv6_locator** (`boolean`) - Srv6 Locator (Boolean)
    - **te** (`boolean`) - Te (Boolean)
    - **delay** (`boolean`) - Delay (Boolean)
  - **max_lsp_lifetime_per_level** (`array`) - Max Lsp Lifetime Per Level (List - Object)

Elements:
- level (required)
- max_lsp_lifetime (required)
    - **level** (`object`) **(required)** - Level (Integer, String)
    - **max_lsp_lifetime** (`object`) **(required)** - Max Lsp Lifetime (Integer, String)
  - **nets** (`array`) - Nets (List - Object)

Elements:
- id (required)
    - **id** (`object`) **(required)** - ID (String, String)
  - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position (required)
    - **name** (`object`) **(required)** - Name (String, String)
    - **bit_position** (`object`) **(required)** - Bit Position (Integer, String)
  - **srlgs** (`array`) - Srlgs (List - Object)

Elements:
- name (required)
- admin_weight
- static_ipv4_addresses
    - **name** (`object`) **(required)** - Name (String, String)
    - **admin_weight** (`object`) - Admin Weight (Integer, String)
    - **static_ipv4_addresses** (`array`) - Static Ipv4 Addresses (List - Object)

Elements:
- local_end_point (required)
- remote_end_point (required)
      - **local_end_point** (`object`) **(required)** - Local End Point (String, String)
      - **remote_end_point** (`object`) **(required)** - Remote End Point (String, String)
  - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- number (required)
- minimum_bandwidth
- maximum_delay
- priority
- metric_type
-...
    - **number** (`object`) **(required)** - Number (Integer, String)
    - **minimum_bandwidth** (`object`) - Minimum Bandwidth (Integer, String)
    - **maximum_delay** (`object`) - Maximum Delay (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **metric_type** (`object`) - Metric Type (String, String)
    - **advertise_definition** (`boolean`) - Advertise Definition (Boolean)
    - **prefix_metric** (`boolean`) - Prefix Metric (Boolean)
    - **auto_cost_reference_bandwidth** (`object`) **(required)** - Auto Cost Reference Bandwidth (Integer, String)
    - **auto_cost_reference_bandwidth_granularity** (`object`) - Auto Cost Reference Bandwidth Granularity (Integer, String)
    - **auto_cost_reference_group_mode** (`boolean`) - Auto Cost Reference Group Mode (Boolean)
    - **affinity_exclude_any** (`array`) - Affinity Exclude Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_include_any** (`array`) - Affinity Include Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_include_all** (`array`) - Affinity Include All (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_reverse_exclude_any** (`array`) - Affinity Reverse Exclude Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_reverse_include_any** (`array`) - Affinity Reverse Include Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_reverse_include_all** (`array`) - Affinity Reverse Include All (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **srlg_exclude_any** (`array`) - Srlg Exclude Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
    - **microloop_avoidance_disable** (`boolean`) - Microloop Avoidance Disable (Boolean)
    - **data_plane_segment_routing** (`boolean`) - Data Plane Segment Routing (Boolean)
    - **data_plane_ip** (`boolean`) - Data Plane IP (Boolean)
    - **ucmp_disable** (`boolean`) - Ucmp Disable (Boolean)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- type (required)
- maximum_paths
- maximum_paths_route_poli...
      - **name** (`object`) **(required)** - Name (String, String)
      - **type** (`object`) **(required)** - Type (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **maximum_paths_route_policy** (`object`) - Maximum Paths Route Policy (String, String)
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- mesh_group
- mesh_group_blocked
- passive
- shutdown
- suppres...
    - **name** (`object`) **(required)** - Name (String, String)
    - **mesh_group** (`object`) - Mesh Group (Integer, String)
    - **mesh_group_blocked** (`boolean`) - Mesh Group Blocked (Boolean)
    - **passive** (`boolean`) - Passive (Boolean)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **suppressed** (`boolean`) - Suppressed (Boolean)
    - **circuit_type** (`object`) - Circuit Type (String, String)
    - **csnp_interval** (`object`) - Csnp Interval (Integer, String)
    - **hello_padding** (`object`) - Hello Padding (String, String)
    - **hello_interval** (`object`) - Hello Interval (Integer, String)
    - **hello_multiplier** (`object`) - Hello Multiplier (Integer, String)
    - **lsp_interval** (`object`) - Lsp Interval (Integer, String)
    - **hello_password** (`object`) - Hello Password (Object)

Elements:
- accept_encrypted
- text
- hmac_md5
- keychain
      - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
      - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
      - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
      - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
        - **name** (`object`) - Name (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
    - **remote_psnp_delay** (`object`) - Remote Psnp Delay (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **point_to_point** (`boolean`) - Point To Point (Boolean)
    - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
    - **retransmit_throttle_interval** (`object`) - Retransmit Throttle Interval (Integer, String)
    - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
    - **affinity_flex_algos** (`array`) - Affinity Flex Algos (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_flex_algos_anomalies** (`array`) - Affinity Flex Algos Anomalies (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **override_metrics** (`object`) - Override Metrics (String, String)
    - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
    - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
    - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
    - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
    - **bfd_fast_detect_ipv4** (`boolean`) - BFD Fast Detect Ipv4 (Boolean)
    - **bfd_fast_detect_ipv6** (`boolean`) - BFD Fast Detect IPv6 (Boolean)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **csnp_interval_per_level** (`array`) - Csnp Interval Per Level (List - Object)

Elements:
- level (required)
- csnp_interval (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **csnp_interval** (`object`) **(required)** - Csnp Interval (Integer, String)
    - **hello_padding_per_level** (`array`) - Hello Padding Per Level (List - Object)

Elements:
- level (required)
- hello_padding (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **hello_padding** (`object`) **(required)** - Hello Padding (String, String)
    - **hello_interval_per_level** (`array`) - Hello Interval Per Level (List - Object)

Elements:
- level (required)
- hello_interval (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **hello_interval** (`object`) **(required)** - Hello Interval (Integer, String)
    - **hello_multiplier_per_level** (`array`) - Hello Multiplier Per Level (List - Object)

Elements:
- level (required)
- hello_multiplier (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **hello_multiplier** (`object`) **(required)** - Hello Multiplier (Integer, String)
    - **lsp_interval_per_level** (`array`) - Lsp Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_interval (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **lsp_interval** (`object`) **(required)** - Lsp Interval (Integer, String)
    - **hello_password_per_level** (`array`) - Hello Password Per Level (List - Object)

Elements:
- level (required)
- accept_encrypted
- text
- hmac_md5
- keychain
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
      - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
      - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
      - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
        - **name** (`object`) - Name (String, String)
        - **send_only** (`boolean`) - Send Only (Boolean)
    - **priority_per_level** (`array`) - Priority Per Level (List - Object)

Elements:
- level (required)
- priority (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **priority** (`object`) **(required)** - Priority (Integer, String)
    - **retransmit_interval_per_level** (`array`) - Retransmit Interval Per Level (List - Object)

Elements:
- level (required)
- retransmit_interval (required)
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **retransmit_interval** (`object`) **(required)** - Retransmit Interval (Integer, String)
    - **retransmit_throttle_interval_per_level** (`array`) - Retransmit Throttle Interval Per Level (List - Object)

Elements:
- level (required)
- retransmit_throttle_interval (req...
      - **level** (`object`) **(required)** - Level (Integer, String)
      - **retransmit_throttle_interval** (`object`) **(required)** - Retransmit Throttle Interval (Integer, String)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- type (required)
- metric_maximum
- metric
- te_metric_flex...
      - **name** (`object`) **(required)** - Name (String, String)
      - **type** (`object`) **(required)** - Type (String, String)
      - **metric_maximum** (`boolean`) - Metric Maximum (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **te_metric_flex_algo** (`object`) - Te Metric Flex Algo (Integer, String)
      - **bandwidth_metric_flex_algo** (`object`) - Bandwidth Metric Flex Algo (Integer, String)
      - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
      - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
      - **tag** (`object`) - Tag (Integer, String)
      - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
        - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
        - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- remote_lfa_maximum_metric
- remote_lfa_tunnel_mpls_ldp
- ti_lfa
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **remote_lfa_maximum_metric** (`object`) - Remote Lfa Maximum Metric (Integer, String)
        - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
        - **ti_lfa** (`object`) - Ti Lfa (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- default
- node_protecting_index
- srlg_disjoint_index
- lc_disjoint_index
          - **default** (`boolean`) - Default (Boolean)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
- level
          - **name** (`object`) **(required)** - Name (String, String)
          - **level** (`object`) - Level (Integer, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
- level
          - **name** (`object`) **(required)** - Name (String, String)
          - **level** (`object`) - Level (Integer, String)
        - **remote_lfa_maximum_metric_per_level** (`array`) - Remote Lfa Maximum Metric Per Level (List - Object)

Elements:
- level (required)
- maximum_metric (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **maximum_metric** (`object`) **(required)** - Maximum Metric (Integer, String)
        - **remote_lfa_tunnel_mpls_ldp_per_level** (`array`) - Remote Lfa Tunnel Mpls Ldp Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **ti_lfa_per_level** (`array`) - Ti Lfa Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **tiebreaker_default_per_level** (`array`) - Tiebreaker Default Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **tiebreaker_node_protecting_per_level** (`array`) - Tiebreaker Node Protecting Per Level (List - Object)

Elements:
- level (required)
- index (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **index** (`object`) **(required)** - Index (Integer, String)
        - **tiebreaker_srlg_disjoint_per_level** (`array`) - Tiebreaker Srlg Disjoint Per Level (List - Object)

Elements:
- level (required)
- index (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **index** (`object`) **(required)** - Index (Integer, String)
        - **tiebreaker_lc_disjoint_per_level** (`array`) - Tiebreaker Lc Disjoint Per Level (List - Object)

Elements:
- level (required)
- index (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **index** (`object`) **(required)** - Index (Integer, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- exclude_interfaces
- lfa_candidate_interfaces
        - **enable** (`boolean`) - Enable (Boolean)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
- level
          - **name** (`object`) **(required)** - Name (String, String)
          - **level** (`object`) - Level (Integer, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
- level
          - **name** (`object`) **(required)** - Name (String, String)
          - **level** (`object`) - Level (Integer, String)
      - **link_group** (`object`) - Link Group (String, String)
      - **link_group_level** (`object`) - Link Group Level (Integer, String)
      - **weight** (`object`) - Weight (Integer, String)
      - **auto_metric_proactive_protect_metric** (`object`) - Auto Metric Proactive Protect Metric (Integer, String)
      - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
      - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric
- metric_maximum
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **metric_maximum** (`boolean`) - Metric Maximum (Boolean)
      - **te_metric_flex_algo_per_level** (`array`) - Te Metric Flex Algo Per Level (List - Object)

Elements:
- level (required)
- flex_algo (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **flex_algo** (`object`) **(required)** - Flex Algo (Integer, String)
      - **bandwidth_metric_flex_algo_per_level** (`array`) - Bandwidth Metric Flex Algo Per Level (List - Object)

Elements:
- level (required)
- flex_algo (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **flex_algo** (`object`) **(required)** - Flex Algo (Integer, String)
      - **generic_metric_flex_algos** (`array`) - Generic Metric Flex Algos (List - Object)

Elements:
- type (required)
- metric (required)
        - **type** (`object`) **(required)** - Type (Integer, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **generic_metric_flex_algos_per_level** (`array`) - Generic Metric Flex Algos Per Level (List - Object)

Elements:
- level (required)
- flex_algos_types
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **flex_algos_types** (`array`) - Flex Algos Types (List - Object)

Elements:
- type (required)
- metric (required)
          - **type** (`object`) **(required)** - Type (Integer, String)
          - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **tag_per_level** (`array`) - Tag Per Level (List - Object)

Elements:
- level (required)
- tag (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) **(required)** - Tag (Integer, String)
      - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **id** (`object`) - ID (Integer, String)
          - **php_disable** (`boolean`) - Php Disable (Boolean)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
        - **index** (`array`) - Index (List - Object)

Elements:
- id (required)
- protected
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **protected** (`boolean`) - Protected (Boolean)
        - **absolute** (`array`) - Absolute (List - Object)

Elements:
- id (required)
- protected
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **protected** (`boolean`) - Protected (Boolean)
      - **fast_reroute_per_level** (`array`) - Fast Reroute Per Level (List - Object)

Elements:
- level (required)
- per_prefix
- per_link
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **per_prefix** (`boolean`) - Per Prefix (Boolean)
        - **per_link** (`boolean`) - Per Link (Boolean)
      - **weight_per_level** (`array`) - Weight Per Level (List - Object)

Elements:
- level (required)
- weight (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **weight** (`object`) **(required)** - Weight (Integer, String)
      - **auto_metric_proactive_protect_metric_per_level** (`array`) - Auto Metric Proactive Protect Metric Per Level (List - Object)

Elements:
- level (required)
- proactive_protect (requir...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **proactive_protect** (`object`) **(required)** - Proactive Protect (Integer, String)
      - **advertise_prefix_route_policy_per_level** (`array`) - Advertise Prefix Route Policy Per Level (List - Object)

Elements:
- level (required)
- route_policy
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
  - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv4_multicast
- ipv6_unicast
- ipv6_multicast
    - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_li...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance** (`object`) - Distance (Integer, String)
      - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **route_filter** (`object`) - Route Filter (String, String)
      - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
      - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
      - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
      - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
        - **asn** (`object`) **(required)** - Asn (String, Integer, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
- r...
        - **process** (`object`) **(required)** - Process (String, String)
        - **match_internal** (`boolean`) - Match Internal (Boolean)
        - **match_external** (`boolean`) - Match External (Boolean)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **router_id_interface** (`object`) - Router ID Interface (String, String)
      - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
      - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
      - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
      - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
      - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
      - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- algorithm
- explici...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **level** (`object`) - Level (Integer, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **explicit** (`boolean`) - Explicit (Boolean)
        - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
        - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
        - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
        - **partition_repair** (`boolean`) - Partition Repair (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **metric_style** (`object`) - Metric Style (String, String)
      - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric_style** (`object`) **(required)** - Metric Style (String, String)
      - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
      - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
      - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
        - **source_level** (`object`) **(required)** - Source Level (Integer, String)
        - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
      - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
      - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
      - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
      - **fast_reroute_delay_interval** (`object`) - Fast Reroute Delay Interval (Integer, String)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- priority_limit
- use_candidate_only
- srlg_protection_weighted_global
- re...
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
        - **remote_lfa_prefix_list** (`object`) - Remote Lfa Prefix List (String, String)
        - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- lc_disjoint_index
- lowest_backup_metric_index
- node_protecting_ind...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
        - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **priority_limit** (`object`) **(required)** - Priority Limit (String, String)
        - **srlg_protection_weighted_global_per_level** (`array`) - Srlg Protection Weighted Global Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **remote_lfa_prefix_list_per_level** (`array`) - Remote Lfa Prefix List Per Level (List - Object)

Elements:
- level (required)
- prefix_list (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **prefix_list** (`object`) **(required)** - Prefix List (String, String)
        - **load_sharing_disable_per_level** (`array`) - Load Sharing Disable Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- use_candidate_only
- priority_limit
- use_candidate_only_per_level
- priorit...
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only_per_level** (`array`) - Use Candidate Only Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **priority_limit** (`object`) **(required)** - Priority Limit (String, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
      - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- bundle_member_adj_sid
- labeled_only
- protected_adjacency_sid_delay
- mpls
- srv6
        - **bundle_member_adj_sid** (`boolean`) - Bundle Member Adj Sid (Boolean)
        - **labeled_only** (`boolean`) - Labeled Only (Boolean)
        - **protected_adjacency_sid_delay** (`object`) - Protected Adjacency Sid Delay (Integer, String)
        - **mpls** (`object`) - Mpls (Object)

Elements:
- enable
- sr_prefer
- unlabeled_protection_prefix_list
- unlabeled_protection_route_policy
- u...
          - **enable** (`boolean`) - Enable (Boolean)
          - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
          - **unlabeled_protection_prefix_list** (`object`) - Unlabeled Protection Prefix List (String, String)
          - **unlabeled_protection_route_policy** (`object`) - Unlabeled Protection Route Policy (String, String)
          - **unlabeled_protection_disable** (`boolean`) - Unlabeled Protection Disable (Boolean)
          - **prefix_sid_map_receive** (`object`) - Prefix Sid Map Receive (String, String)
          - **prefix_sid_map_advertise** (`object`) - Prefix Sid Map Advertise (String, String)
          - **connected_prefix_sid_map** (`object`) - Connected Prefix Sid Map (Object)

Elements:
- enabled
- prefixes
- flex_algos
- strict_spf
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- index_id
- index_interface
- index_php_di...
            - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- address (required)
- length (required)
- flex_algo (required)
- index_id
- index...
            - **strict_spf** (`array`) - Strict Spf (List - Object)

Elements:
- address (required)
- length (required)
- index_id
- index_interface
- index_php_...
        - **srv6** (`object`) - Srv6 (Object)

Elements:
- locators
          - **locators** (`array`) - Locators (List - Object)

Elements:
- name (required)
- level
- metric
- tag
- metric_per_level
- tag_per_level
            - **name** (`object`) **(required)** - Name (String, String)
            - **level** (`object`) - Level (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **tag_per_level** (`array`) - Tag Per Level (List - Object)

Elements:
- level (required)
- tag (required)
      - **partition_detect** (`object`) - Partition Detect (Object)

Elements:
- enable
- tracking
- tracking_external
        - **enable** (`boolean`) - Enable (Boolean)
        - **tracking** (`array`) - Tracking (List - Object)

Elements:
- address (required)
- ipv4
- ipv6
          - **address** (`object`) **(required)** - Address (String, String)
          - **ipv4** (`boolean`) - Ipv4 (Boolean)
          - **ipv6** (`boolean`) - IPv6 (Boolean)
        - **tracking_external** (`array`) - Tracking External (List - Object)

Elements:
- address (required)
- external_address (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **external_address** (`object`) **(required)** - External Address (String, String)
      - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
      - **mpls_traffic_eng** (`object`) - Mpls Traffic Eng (Object)

Elements:
- router_id
- router_id_interface
- igp_intact
- multicast_intact
- tunnel_restrict...
        - **router_id** (`object`) - Router ID (String, String)
        - **router_id_interface** (`object`) - Router ID Interface (String, String)
        - **igp_intact** (`boolean`) - Igp Intact (Boolean)
        - **multicast_intact** (`boolean`) - Multicast Intact (Boolean)
        - **tunnel_restricted** (`boolean`) - Tunnel Restricted (Boolean)
        - **tunnel_preferred** (`boolean`) - Tunnel Preferred (Boolean)
        - **tunnel_anycast_prefer_igp_cost** (`boolean`) - Tunnel Anycast Prefer Igp Cost (Boolean)
        - **tunnel_metric** (`object`) - Tunnel Metric (Integer, String)
        - **tunnel_metric_per_level** (`array`) - Tunnel Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **metric** (`object`) **(required)** - Metric (Integer, String)
        - **level** (`object`) - Level (String, String)
      - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
      - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
      - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
      - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
      - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
    - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance** (`object`) - Distance (Integer, String)
      - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **route_filter** (`object`) - Route Filter (String, String)
      - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
      - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
      - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
      - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
        - **asn** (`object`) **(required)** - Asn (String, Integer, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
- r...
        - **process** (`object`) **(required)** - Process (String, String)
        - **match_internal** (`boolean`) - Match Internal (Boolean)
        - **match_external** (`boolean`) - Match External (Boolean)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
      - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
      - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
      - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
      - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
      - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- adv_unreachable
- u...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **level** (`object`) - Level (Integer, String)
        - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
        - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
        - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
        - **partition_repair** (`boolean`) - Partition Repair (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **metric_style** (`object`) - Metric Style (String, String)
      - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric_style** (`object`) **(required)** - Metric Style (String, String)
      - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
      - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
      - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
        - **source_level** (`object`) **(required)** - Source Level (Integer, String)
        - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
      - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
      - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
      - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
      - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
      - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
      - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
      - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
      - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
    - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_li...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance** (`object`) - Distance (Integer, String)
      - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **route_filter** (`object`) - Route Filter (String, String)
      - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
      - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
      - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
      - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
        - **asn** (`object`) **(required)** - Asn (String, Integer, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
-...
        - **process** (`object`) **(required)** - Process (String, String)
        - **match_internal** (`boolean`) - Match Internal (Boolean)
        - **match_external** (`boolean`) - Match External (Boolean)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **router_id_interface** (`object`) - Router ID Interface (String, String)
      - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
      - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
      - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
      - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
      - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
      - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- algorithm
- explici...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **level** (`object`) - Level (Integer, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **explicit** (`boolean`) - Explicit (Boolean)
        - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
        - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
        - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
        - **partition_repair** (`boolean`) - Partition Repair (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **metric_style** (`object`) - Metric Style (String, String)
      - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric_style** (`object`) **(required)** - Metric Style (String, String)
      - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
      - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
      - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
        - **source_level** (`object`) **(required)** - Source Level (Integer, String)
        - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
      - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
      - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
      - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
      - **fast_reroute_delay_interval** (`object`) - Fast Reroute Delay Interval (Integer, String)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- priority_limit
- use_candidate_only
- srlg_protection_weighted_global
- re...
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
        - **remote_lfa_prefix_list** (`object`) - Remote Lfa Prefix List (String, String)
        - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- lc_disjoint_index
- lowest_backup_metric_index
- node_protecting_ind...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
        - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **priority_limit** (`object`) **(required)** - Priority Limit (String, String)
        - **srlg_protection_weighted_global_per_level** (`array`) - Srlg Protection Weighted Global Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **remote_lfa_prefix_list_per_level** (`array`) - Remote Lfa Prefix List Per Level (List - Object)

Elements:
- level (required)
- prefix_list (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **prefix_list** (`object`) **(required)** - Prefix List (String, String)
        - **load_sharing_disable_per_level** (`array`) - Load Sharing Disable Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- use_candidate_only
- priority_limit
- use_candidate_only_per_level
- priorit...
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only_per_level** (`array`) - Use Candidate Only Per Level (List - Object)

Elements:
- level (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
        - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **priority_limit** (`object`) **(required)** - Priority Limit (String, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
      - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- bundle_member_adj_sid
- labeled_only
- protected_adjacency_sid_delay
- mpls
- srv6
        - **bundle_member_adj_sid** (`boolean`) - Bundle Member Adj Sid (Boolean)
        - **labeled_only** (`boolean`) - Labeled Only (Boolean)
        - **protected_adjacency_sid_delay** (`object`) - Protected Adjacency Sid Delay (Integer, String)
        - **mpls** (`object`) - Mpls (Object)

Elements:
- enable
- sr_prefer
- unlabeled_protection_prefix_list
- unlabeled_protection_route_policy
- u...
          - **enable** (`boolean`) - Enable (Boolean)
          - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
          - **unlabeled_protection_prefix_list** (`object`) - Unlabeled Protection Prefix List (String, String)
          - **unlabeled_protection_route_policy** (`object`) - Unlabeled Protection Route Policy (String, String)
          - **unlabeled_protection_disable** (`boolean`) - Unlabeled Protection Disable (Boolean)
          - **prefix_sid_map_receive** (`object`) - Prefix Sid Map Receive (String, String)
          - **prefix_sid_map_advertise** (`object`) - Prefix Sid Map Advertise (String, String)
          - **connected_prefix_sid_map** (`object`) - Connected Prefix Sid Map (Object)

Elements:
- enabled
- prefixes
- flex_algos
- strict_spf
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- index_id
- index_interface
- index_php_di...
            - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- address (required)
- length (required)
- flex_algo (required)
- index_id
- index...
            - **strict_spf** (`array`) - Strict Spf (List - Object)

Elements:
- address (required)
- length (required)
- index_id
- index_interface
- index_php_...
        - **srv6** (`object`) - Srv6 (Object)

Elements:
- locators
          - **locators** (`array`) - Locators (List - Object)

Elements:
- name (required)
- level
- metric
- tag
- metric_per_level
- tag_per_level
            - **name** (`object`) **(required)** - Name (String, String)
            - **level** (`object`) - Level (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **tag_per_level** (`array`) - Tag Per Level (List - Object)

Elements:
- level (required)
- tag (required)
      - **partition_detect** (`object`) - Partition Detect (Object)

Elements:
- enable
- tracking
- tracking_external
        - **enable** (`boolean`) - Enable (Boolean)
        - **tracking** (`array`) - Tracking (List - Object)

Elements:
- address (required)
- ipv4
- ipv6
          - **address** (`object`) **(required)** - Address (String, String)
          - **ipv4** (`boolean`) - Ipv4 (Boolean)
          - **ipv6** (`boolean`) - IPv6 (Boolean)
        - **tracking_external** (`array`) - Tracking External (List - Object)

Elements:
- address (required)
- external_address (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **external_address** (`object`) **(required)** - External Address (String, String)
      - **mpls_traffic_eng** (`object`) - Mpls Traffic Eng (Object)

Elements:
- router_id
- router_id_interface
- igp_intact
- multicast_intact
- tunnel_restrict...
        - **router_id** (`object`) - Router ID (String, String)
        - **router_id_interface** (`object`) - Router ID Interface (String, String)
        - **igp_intact** (`boolean`) - Igp Intact (Boolean)
        - **multicast_intact** (`boolean`) - Multicast Intact (Boolean)
        - **tunnel_restricted** (`boolean`) - Tunnel Restricted (Boolean)
        - **tunnel_preferred** (`boolean`) - Tunnel Preferred (Boolean)
        - **tunnel_anycast_prefer_igp_cost** (`boolean`) - Tunnel Anycast Prefer Igp Cost (Boolean)
        - **tunnel_metric** (`object`) - Tunnel Metric (Integer, String)
        - **tunnel_metric_per_level** (`array`) - Tunnel Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **metric** (`object`) **(required)** - Metric (Integer, String)
        - **level** (`object`) - Level (String, String)
      - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
      - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
      - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
      - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
      - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
    - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **distance** (`object`) - Distance (Integer, String)
      - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **route_filter** (`object`) - Route Filter (String, String)
      - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
      - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
      - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
        - **process** (`object`) **(required)** - Process (String, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
      - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
        - **asn** (`object`) **(required)** - Asn (String, Integer, String)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
-...
        - **process** (`object`) **(required)** - Process (String, String)
        - **match_internal** (`boolean`) - Match Internal (Boolean)
        - **match_external** (`boolean`) - Match External (Boolean)
        - **level** (`object`) - Level (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
      - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
      - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
      - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
      - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
      - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- adv_unreachable
- u...
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **level** (`object`) - Level (Integer, String)
        - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
        - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
        - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
        - **partition_repair** (`boolean`) - Partition Repair (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **metric_style** (`object`) - Metric Style (String, String)
      - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **metric_style** (`object`) **(required)** - Metric Style (String, String)
      - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **ietf** (`boolean`) - Ietf (Boolean)
        - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
        - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
        - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
        - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
      - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **prefix_list** (`object`) - Prefix List (String, String)
      - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
      - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
      - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
        - **source_level** (`object`) **(required)** - Source Level (Integer, String)
        - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
      - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
      - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
      - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
      - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
      - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
      - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
      - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
      - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
      - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
- **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- id (required)
- mpls_traffic_eng_router_id
- mpls_traffic_eng_router_id_inte...
  - **id** (`object`) **(required)** - ID (String, String)
  - **mpls_traffic_eng_router_id** (`object`) - Mpls Traffic Eng Router ID (String, String)
  - **mpls_traffic_eng_router_id_interface** (`object`) - Mpls Traffic Eng Router ID Interface (String, String)
  - **mpls_traffic_eng_multicast_intact** (`boolean`) - Mpls Traffic Eng Multicast Intact (Boolean)
  - **mpls_traffic_eng_autoroute_exclude_route_policy** (`object`) - Mpls Traffic Eng Autoroute Exclude Route Policy (String, String)
  - **mpls_traffic_eng_igp_intact** (`boolean`) - Mpls Traffic Eng Igp Intact (Boolean)
  - **mpls_traffic_eng_ldp_sync_update** (`boolean`) - Mpls Traffic Eng Ldp Sync Update (Boolean)
  - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
  - **mpls_ldp_sync_igp_shortcuts** (`object`) - Mpls Ldp Sync Igp Shortcuts (String, String)
  - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
  - **cost** (`object`) - Cost (Integer, String)
  - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
    - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- te_metric_incremen...
      - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
      - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
      - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
      - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
      - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
      - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **dead_interval** (`object`) - Dead Interval (Integer, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
  - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
  - **flood_reduction** (`object`) - Flood Reduction (String, String)
  - **demand_circuit** (`object`) - Demand Circuit (String, String)
  - **mtu_ignore** (`object`) - MTU Ignore (String, String)
  - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
  - **passive** (`object`) - Passive (String, String)
  - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
  - **router_id** (`object`) - Router ID (String, String)
  - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
  - **redistribute_connected_tag** (`object`) - Redistribute Connected Tag (Integer, String)
  - **redistribute_connected_metric_type** (`object`) - Redistribute Connected Metric Type (Integer, String)
  - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
  - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
  - **redistribute_connected_metric_use_rib_metric** (`boolean`) - Redistribute Connected Metric Use Rib Metric (Boolean)
  - **redistribute_connected_lsa_type_summary** (`boolean`) - Redistribute Connected LSA Type Summary (Boolean)
  - **redistribute_connected_nssa_only** (`boolean`) - Redistribute Connected Nssa Only (Boolean)
  - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
  - **redistribute_static_tag** (`object`) - Redistribute Static Tag (Integer, String)
  - **redistribute_static_metric_type** (`object`) - Redistribute Static Metric Type (Integer, String)
  - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
  - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
  - **redistribute_static_metric_use_rib_metric** (`boolean`) - Redistribute Static Metric Use Rib Metric (Boolean)
  - **redistribute_static_lsa_type_summary** (`boolean`) - Redistribute Static LSA Type Summary (Boolean)
  - **redistribute_static_nssa_only** (`boolean`) - Redistribute Static Nssa Only (Boolean)
  - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- tag
- metric_type
- route_policy
- preserve_med
- metric
...
    - **asn** (`object`) **(required)** - Asn (String, Integer, String)
    - **tag** (`object`) - Tag (Integer, String)
    - **metric_type** (`object`) - Metric Type (Integer, String)
    - **route_policy** (`object`) - Route Policy (String, String)
    - **preserve_med** (`boolean`) - Preserve Med (Boolean)
    - **metric** (`object`) - Metric (Integer, String)
    - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
    - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
    - **nssa_only** (`boolean`) - Nssa Only (Boolean)
  - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level_1
- level_2
- level_1_2
- tag
- metric_type
- ...
    - **process** (`object`) **(required)** - Process (String, String)
    - **level_1** (`boolean`) - Level 1 (Boolean)
    - **level_2** (`boolean`) - Level 2 (Boolean)
    - **level_1_2** (`boolean`) - Level 1 2 (Boolean)
    - **tag** (`object`) - Tag (Integer, String)
    - **metric_type** (`object`) - Metric Type (Integer, String)
    - **route_policy** (`object`) - Route Policy (String, String)
    - **metric** (`object`) - Metric (Integer, String)
    - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
    - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
    - **nssa_only** (`boolean`) - Nssa Only (Boolean)
  - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- tag
- metric_type
- route_policy
- match_internal
- ...
    - **process** (`object`) **(required)** - Process (String, String)
    - **tag** (`object`) - Tag (Integer, String)
    - **metric_type** (`object`) - Metric Type (Integer, String)
    - **route_policy** (`object`) - Route Policy (String, String)
    - **match_internal** (`boolean`) - Match Internal (Boolean)
    - **match_external** (`boolean`) - Match External (Boolean)
    - **match_external_one** (`boolean`) - Match External One (Boolean)
    - **match_external_two** (`boolean`) - Match External Two (Boolean)
    - **match_nssa_external** (`boolean`) - Match Nssa External (Boolean)
    - **match_nssa_external_one** (`boolean`) - Match Nssa External One (Boolean)
    - **match_nssa_external_two** (`boolean`) - Match Nssa External Two (Boolean)
    - **metric** (`object`) - Metric (Integer, String)
    - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
    - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
    - **nssa_only** (`boolean`) - Nssa Only (Boolean)
  - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
  - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
  - **distribute_list_out_acl** (`object`) - Distribute List Out ACL (String, String)
  - **distribute_list_out_connected_acl** (`object`) - Distribute List Out Connected ACL (String, String)
  - **distribute_list_out_static_acl** (`object`) - Distribute List Out Static ACL (String, String)
  - **distribute_list_out_bgp_asn** (`object`) - Distribute List Out BGP Asn (String, Integer, String)
  - **distribute_list_out_bgp_acl** (`object`) - Distribute List Out BGP ACL (String, String)
  - **distribute_list_out_ospf_process** (`object`) - Distribute List Out OSPF Process (String, String)
  - **distribute_list_out_ospf_acl** (`object`) - Distribute List Out OSPF ACL (String, String)
  - **packet_size** (`object`) - Packet Size (Integer, String)
  - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
  - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
  - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
  - **security_ttl** (`object`) - Security TTL (String, String)
  - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
  - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
  - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
  - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
  - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
  - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
  - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
  - **default_metric** (`object`) - Default Metric (Integer, String)
  - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- wildcard (required)
- distance (required)
- acl
    - **address** (`object`) **(required)** - Address (String, String)
    - **wildcard** (`object`) **(required)** - Wildcard (String, String)
    - **distance** (`object`) **(required)** - Distance (Integer, String)
    - **acl** (`object`) - ACL (String, String)
  - **distance_ospf_intra_area** (`object`) - Distance OSPF Intra Area (Integer, String)
  - **distance_ospf_inter_area** (`object`) - Distance OSPF Inter Area (Integer, String)
  - **distance_ospf_external** (`object`) - Distance OSPF External (Integer, String)
  - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
  - **auto_cost_disable** (`boolean`) - Auto Cost Disable (Boolean)
  - **ignore_lsa_mospf** (`boolean`) - Ignore LSA Mospf (Boolean)
  - **capability_opaque_disable** (`boolean`) - Capability Opaque Disable (Boolean)
  - **capability_lls_disable** (`boolean`) - Capability Lls Disable (Boolean)
  - **capability_type7_prefer** (`boolean`) - Capability Type7 Prefer (Boolean)
  - **max_metric** (`object`) - Max Metric (Object)

Elements:
- router_lsa
    - **router_lsa** (`object`) - Router LSA (Object)

Elements:
- enable
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- external_lsa_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **include_stub** (`boolean`) - Include Stub (Boolean)
      - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
      - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
      - **external_lsa** (`boolean`) - External LSA (Boolean)
      - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
      - **on_startup** (`object`) - On Startup (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- ...
        - **time** (`object`) - Time (Integer, String)
        - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
        - **include_stub** (`boolean`) - Include Stub (Boolean)
        - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
        - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
        - **external_lsa** (`boolean`) - External LSA (Boolean)
        - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
      - **on_switchover** (`object`) - On Switchover (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa...
        - **time** (`object`) - Time (Integer, String)
        - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
        - **include_stub** (`boolean`) - Include Stub (Boolean)
        - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
        - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
        - **external_lsa** (`boolean`) - External LSA (Boolean)
        - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
      - **on_proc_restart** (`object`) - On Proc Restart (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_l...
        - **time** (`object`) - Time (Integer, String)
        - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
        - **include_stub** (`boolean`) - Include Stub (Boolean)
        - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
        - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
        - **external_lsa** (`boolean`) - External LSA (Boolean)
        - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
  - **max_lsa** (`object`) - Max LSA (Integer, String)
  - **max_lsa_threshold** (`object`) - Max LSA Threshold (Integer, String)
  - **max_lsa_warning_only** (`boolean`) - Max LSA Warning Only (Boolean)
  - **max_lsa_ignore_time** (`object`) - Max LSA Ignore Time (Integer, String)
  - **max_lsa_ignore_count** (`object`) - Max LSA Ignore Count (Integer, String)
  - **max_lsa_reset_time** (`object`) - Max LSA Reset Time (Integer, String)
  - **timers** (`object`) - Timers (Object)

Elements:
- throttle
- lsa
- pacing
- graceful_shutdown
    - **throttle** (`object`) - Throttle (Object)

Elements:
- spf_initial_delay
- spf_second_delay
- spf_maximum_delay
- lsa_all_initial_delay
- lsa_al...
      - **spf_initial_delay** (`object`) - Spf Initial Delay (Integer, String)
      - **spf_second_delay** (`object`) - Spf Second Delay (Integer, String)
      - **spf_maximum_delay** (`object`) - Spf Maximum Delay (Integer, String)
      - **lsa_all_initial_delay** (`object`) - LSA All Initial Delay (Integer, String)
      - **lsa_all_minimum_delay** (`object`) - LSA All Minimum Delay (Integer, String)
      - **lsa_all_maximum_delay** (`object`) - LSA All Maximum Delay (Integer, String)
      - **fast_reroute** (`object`) - Fast Reroute (Integer, String)
    - **lsa** (`object`) - LSA (Object)

Elements:
- group_pacing
- min_arrival
- refresh
      - **group_pacing** (`object`) - Group Pacing (Integer, String)
      - **min_arrival** (`object`) - Min Arrival (Integer, String)
      - **refresh** (`object`) - Refresh (Integer, String)
    - **pacing** (`object`) - Pacing (Object)

Elements:
- flood
      - **flood** (`object`) - Flood (Integer, String)
    - **graceful_shutdown** (`object`) - Graceful Shutdown (Object)

Elements:
- initial_delay
- retain_routes
      - **initial_delay** (`object`) - Initial Delay (Integer, String)
      - **retain_routes** (`object`) - Retain Routes (Integer, String)
  - **nsf_interval** (`object`) - Nsf Interval (Integer, String)
  - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
  - **nsf_flush_delay_time** (`object`) - Nsf Flush Delay Time (Integer, String)
  - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
  - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
  - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
  - **nsf_ietf_strict_lsa_checking** (`boolean`) - Nsf Ietf Strict LSA Checking (Boolean)
  - **nsf_ietf_helper_disable** (`boolean`) - Nsf Ietf Helper Disable (Boolean)
  - **address_family_ipv4_unicast** (`boolean`) - Address Family Ipv4 Unicast (Boolean)
  - **maximum_interfaces** (`object`) - Maximum Interfaces (Integer, String)
  - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
  - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
  - **maximum_redistributed_prefixes_threshold** (`object`) - Maximum Redistributed Prefixes Threshold (Integer, String)
  - **maximum_redistributed_prefixes_warning_only** (`boolean`) - Maximum Redistributed Prefixes Warning Only (Boolean)
  - **queue_limit_high** (`object`) - Queue Limit High (Integer, String)
  - **queue_limit_medium** (`object`) - Queue Limit Medium (Integer, String)
  - **queue_limit_low** (`object`) - Queue Limit Low (Integer, String)
  - **queue_dispatch_incoming** (`object`) - Queue Dispatch Incoming (Integer, String)
  - **queue_dispatch_rate_limited_lsa** (`object`) - Queue Dispatch Rate Limited LSA (Integer, String)
  - **queue_dispatch_flush_lsa** (`object`) - Queue Dispatch Flush LSA (Integer, String)
  - **queue_dispatch_spf_lsa_limit** (`object`) - Queue Dispatch Spf LSA Limit (Integer, String)
  - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- mask (required)
- not_advertise
- tag
    - **address** (`object`) **(required)** - Address (String, String)
    - **mask** (`object`) **(required)** - Mask (String, Integer, String)
    - **not_advertise** (`boolean`) - Not Advertise (Boolean)
    - **tag** (`object`) - Tag (Integer, String)
  - **spf_prefix_priority_route_policy** (`object`) - Spf Prefix Priority Route Policy (String, String)
  - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- srlg_protection_weighted_...
    - **enable** (`boolean`) - Enable (Boolean)
    - **priority_limit** (`object`) - Priority Limit (String, String)
    - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
    - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
    - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
    - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
    - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
    - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
    - **ti_lfa** (`object`) - Ti Lfa (String, String)
    - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
      - **downstream_index** (`object`) - Downstream Index (Integer, String)
      - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
      - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
      - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
      - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
      - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
      - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
      - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
      - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
      - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
      - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
      - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
      - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
      - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
      - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
      - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
    - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
  - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
    - **enable** (`boolean`) - Enable (Boolean)
    - **priority_limit** (`object`) - Priority Limit (String, String)
    - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
    - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
  - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
  - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
  - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
  - **weight** (`object`) - Weight (Integer, String)
  - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
  - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
  - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
  - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
  - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
    - **mode** (`object`) - Mode (String, String)
    - **global_block_from** (`object`) - Global Block From (Integer, String)
    - **global_block_to** (`object`) - Global Block To (Integer, String)
    - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
    - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
    - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
    - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
    - **forwarding** (`object`) - Forwarding (String, String)
  - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position
    - **name** (`object`) **(required)** - Name (String, String)
    - **bit_position** (`object`) - Bit Position (Integer, String)
  - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- number (required)
- priority
- microloop_avoidance_disable
- prefix_metric
- met...
    - **number** (`object`) **(required)** - Number (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **microloop_avoidance_disable** (`boolean`) - Microloop Avoidance Disable (Boolean)
    - **prefix_metric** (`boolean`) - Prefix Metric (Boolean)
    - **metric_type** (`object`) - Metric Type (String, String)
    - **advertise_definition** (`boolean`) - Advertise Definition (Boolean)
    - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
    - **affinity_exclude_any** (`array`) - Affinity Exclude Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_include_any** (`array`) - Affinity Include Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **affinity_include_all** (`array`) - Affinity Include All (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **srlg_exclude_any** (`array`) - Srlg Exclude Any (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
  - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
    - **type** (`object`) - Type (String, String)
    - **keychain** (`object`) - Keychain (String, String)
    - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **algorithm** (`object`) **(required)** - Algorithm (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) **(required)** - Password (String, String)
    - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
  - **network** (`object`) - Network (String, String)
  - **external_out** (`object`) - External Out (String, String)
  - **summary_in** (`object`) - Summary In (String, String)
  - **adjacency_stagger_disable** (`boolean`) - Adjacency Stagger Disable (Boolean)
  - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
  - **adjacency_stagger_simultaneous_neighbors** (`object`) - Adjacency Stagger Simultaneous Neighbors (Integer, String)
  - **snmp_context** (`object`) - SNMP Context (String, String)
  - **snmp_trap_rate_limit_min** (`object`) - SNMP Trap Rate Limit Min (Integer, String)
  - **snmp_trap_rate_limit_max** (`object`) - SNMP Trap Rate Limit Max (Integer, String)
  - **monitor_convergence** (`boolean`) - Monitor Convergence (Boolean)
  - **monitor_convergence_prefix_list** (`object`) - Monitor Convergence Prefix List (String, String)
  - **monitor_convergence_track_summary_routes** (`boolean`) - Monitor Convergence Track Summary Routes (Boolean)
  - **monitor_convergence_track_external_routes** (`boolean`) - Monitor Convergence Track External Routes (Boolean)
  - **monitor_convergence_track_ip_frr** (`boolean`) - Monitor Convergence Track IP Frr (Boolean)
  - **ucmp** (`boolean`) - Ucmp (Boolean)
  - **ucmp_variance** (`object`) - Ucmp Variance (Integer, String)
  - **ucmp_prefix_list** (`object`) - Ucmp Prefix List (String, String)
  - **ucmp_exclude_interfaces** (`array`) - Ucmp Exclude Interfaces (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **ucmp_delay_interval** (`object`) - Ucmp Delay Interval (Integer, String)
  - **srlg_admin_weight** (`object`) - Srlg Admin Weight (Integer, String)
  - **srlg_names** (`array`) - Srlg Names (List - Object)

Elements:
- name (required)
- admin_weight
    - **name** (`object`) **(required)** - Name (String, String)
    - **admin_weight** (`object`) - Admin Weight (Integer, String)
  - **max_external_lsa** (`object`) - Max External LSA (Integer, String)
  - **max_external_lsa_threshold** (`object`) - Max External LSA Threshold (Integer, String)
  - **max_external_lsa_suppress_neighbor** (`boolean`) - Max External LSA Suppress Neighbor (Boolean)
  - **max_external_lsa_warning_only** (`boolean`) - Max External LSA Warning Only (Boolean)
  - **exchange_timer** (`object`) - Exchange Timer (Integer, String)
  - **exchange_timer_hold_time** (`object`) - Exchange Timer Hold Time (Integer, String)
  - **exchange_timer_recovery_count** (`object`) - Exchange Timer Recovery Count (Integer, String)
  - **distribute_link_state** (`boolean`) - Distribute Link State (Boolean)
  - **distribute_link_state_instance_id** (`object`) - Distribute Link State Instance ID (Integer, String)
  - **distribute_link_state_throttle** (`object`) - Distribute Link State Throttle (Integer, String)
  - **distribute_link_state_excl_external** (`boolean`) - Distribute Link State Excl External (Boolean)
  - **distribute_link_state_allow_prefix_route_policy** (`object`) - Distribute Link State Allow Prefix Route Policy (String, String)
  - **distribute_link_state_follow_on** (`object`) - Distribute Link State Follow On (Integer, String)
  - **nsr** (`object`) - Nsr (String, String)
  - **protocol_shutdown** (`object`) - Protocol Shutdown (String, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- domain_id_type
- domain_id_value
- domain_id_secondaries
- domain_ta...
    - **name** (`object`) **(required)** - Name (String, String)
    - **domain_id_type** (`object`) - Domain ID Type (String, String)
    - **domain_id_value** (`object`) - Domain ID Value (String, String)
    - **domain_id_secondaries** (`array`) - Domain ID Secondaries (List - Object)

Elements:
- type (required)
- value (required)
      - **type** (`object`) **(required)** - Type (String, String)
      - **value** (`object`) **(required)** - Value (String, String)
    - **domain_tag** (`object`) - Domain Tag (Integer, String)
    - **disable_dn_bit_check** (`boolean`) - Disable Dn Bit Check (Boolean)
    - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
    - **router_id** (`object`) - Router ID (String, String)
    - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
    - **redistribute_connected_tag** (`object`) - Redistribute Connected Tag (Integer, String)
    - **redistribute_connected_metric_type** (`object`) - Redistribute Connected Metric Type (Integer, String)
    - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
    - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
    - **redistribute_connected_metric_use_rib_metric** (`boolean`) - Redistribute Connected Metric Use Rib Metric (Boolean)
    - **redistribute_connected_lsa_type_summary** (`boolean`) - Redistribute Connected LSA Type Summary (Boolean)
    - **redistribute_connected_nssa_only** (`boolean`) - Redistribute Connected Nssa Only (Boolean)
    - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
    - **redistribute_static_tag** (`object`) - Redistribute Static Tag (Integer, String)
    - **redistribute_static_metric_type** (`object`) - Redistribute Static Metric Type (Integer, String)
    - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
    - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
    - **redistribute_static_metric_use_rib_metric** (`boolean`) - Redistribute Static Metric Use Rib Metric (Boolean)
    - **redistribute_static_lsa_type_summary** (`boolean`) - Redistribute Static LSA Type Summary (Boolean)
    - **redistribute_static_nssa_only** (`boolean`) - Redistribute Static Nssa Only (Boolean)
    - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- tag
- metric_type
- route_policy
- preserve_med
- metric
...
      - **asn** (`object`) **(required)** - Asn (String, Integer, String)
      - **tag** (`object`) - Tag (Integer, String)
      - **metric_type** (`object`) - Metric Type (Integer, String)
      - **route_policy** (`object`) - Route Policy (String, String)
      - **preserve_med** (`boolean`) - Preserve Med (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
      - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
      - **nssa_only** (`boolean`) - Nssa Only (Boolean)
    - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level_1
- level_2
- level_1_2
- tag
- metric_type
- ...
      - **process** (`object`) **(required)** - Process (String, String)
      - **level_1** (`boolean`) - Level 1 (Boolean)
      - **level_2** (`boolean`) - Level 2 (Boolean)
      - **level_1_2** (`boolean`) - Level 1 2 (Boolean)
      - **tag** (`object`) - Tag (Integer, String)
      - **metric_type** (`object`) - Metric Type (Integer, String)
      - **route_policy** (`object`) - Route Policy (String, String)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
      - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
      - **nssa_only** (`boolean`) - Nssa Only (Boolean)
    - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- tag
- metric_type
- route_policy
- match_internal
- ...
      - **process** (`object`) **(required)** - Process (String, String)
      - **tag** (`object`) - Tag (Integer, String)
      - **metric_type** (`object`) - Metric Type (Integer, String)
      - **route_policy** (`object`) - Route Policy (String, String)
      - **match_internal** (`boolean`) - Match Internal (Boolean)
      - **match_external** (`boolean`) - Match External (Boolean)
      - **match_external_one** (`boolean`) - Match External One (Boolean)
      - **match_external_two** (`boolean`) - Match External Two (Boolean)
      - **match_nssa_external** (`boolean`) - Match Nssa External (Boolean)
      - **match_nssa_external_one** (`boolean`) - Match Nssa External One (Boolean)
      - **match_nssa_external_two** (`boolean`) - Match Nssa External Two (Boolean)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
      - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
      - **nssa_only** (`boolean`) - Nssa Only (Boolean)
    - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
    - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
    - **distribute_list_out_acl** (`object`) - Distribute List Out ACL (String, String)
    - **distribute_list_out_connected_acl** (`object`) - Distribute List Out Connected ACL (String, String)
    - **distribute_list_out_static_acl** (`object`) - Distribute List Out Static ACL (String, String)
    - **distribute_list_out_bgp_asn** (`object`) - Distribute List Out BGP Asn (String, Integer, String)
    - **distribute_list_out_bgp_acl** (`object`) - Distribute List Out BGP ACL (String, String)
    - **distribute_list_out_ospf_process** (`object`) - Distribute List Out OSPF Process (String, String)
    - **distribute_list_out_ospf_acl** (`object`) - Distribute List Out OSPF ACL (String, String)
    - **packet_size** (`object`) - Packet Size (Integer, String)
    - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **security_ttl** (`object`) - Security TTL (String, String)
    - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
    - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
    - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
    - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
    - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
    - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
    - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
    - **default_metric** (`object`) - Default Metric (Integer, String)
    - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- wildcard (required)
- distance (required)
- acl
      - **address** (`object`) **(required)** - Address (String, String)
      - **wildcard** (`object`) **(required)** - Wildcard (String, String)
      - **distance** (`object`) **(required)** - Distance (Integer, String)
      - **acl** (`object`) - ACL (String, String)
    - **distance_ospf_intra_area** (`object`) - Distance OSPF Intra Area (Integer, String)
    - **distance_ospf_inter_area** (`object`) - Distance OSPF Inter Area (Integer, String)
    - **distance_ospf_external** (`object`) - Distance OSPF External (Integer, String)
    - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
    - **auto_cost_disable** (`boolean`) - Auto Cost Disable (Boolean)
    - **ignore_lsa_mospf** (`boolean`) - Ignore LSA Mospf (Boolean)
    - **capability_opaque_disable** (`boolean`) - Capability Opaque Disable (Boolean)
    - **capability_lls_disable** (`boolean`) - Capability Lls Disable (Boolean)
    - **capability_type7_prefer** (`boolean`) - Capability Type7 Prefer (Boolean)
    - **max_metric** (`object`) - Max Metric (Object)

Elements:
- router_lsa
      - **router_lsa** (`object`) - Router LSA (Object)

Elements:
- enable
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- external_lsa_...
        - **enable** (`boolean`) - Enable (Boolean)
        - **include_stub** (`boolean`) - Include Stub (Boolean)
        - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
        - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
        - **external_lsa** (`boolean`) - External LSA (Boolean)
        - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
        - **on_startup** (`object`) - On Startup (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- ...
          - **time** (`object`) - Time (Integer, String)
          - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
          - **include_stub** (`boolean`) - Include Stub (Boolean)
          - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
          - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
          - **external_lsa** (`boolean`) - External LSA (Boolean)
          - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
        - **on_switchover** (`object`) - On Switchover (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa...
          - **time** (`object`) - Time (Integer, String)
          - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
          - **include_stub** (`boolean`) - Include Stub (Boolean)
          - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
          - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
          - **external_lsa** (`boolean`) - External LSA (Boolean)
          - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
        - **on_proc_restart** (`object`) - On Proc Restart (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_l...
          - **time** (`object`) - Time (Integer, String)
          - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
          - **include_stub** (`boolean`) - Include Stub (Boolean)
          - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
          - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
          - **external_lsa** (`boolean`) - External LSA (Boolean)
          - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
    - **max_lsa** (`object`) - Max LSA (Integer, String)
    - **max_lsa_threshold** (`object`) - Max LSA Threshold (Integer, String)
    - **max_lsa_warning_only** (`boolean`) - Max LSA Warning Only (Boolean)
    - **max_lsa_ignore_time** (`object`) - Max LSA Ignore Time (Integer, String)
    - **max_lsa_ignore_count** (`object`) - Max LSA Ignore Count (Integer, String)
    - **max_lsa_reset_time** (`object`) - Max LSA Reset Time (Integer, String)
    - **timers** (`object`) - Timers (Object)

Elements:
- throttle
- lsa
- pacing
      - **throttle** (`object`) - Throttle (Object)

Elements:
- spf_initial_delay
- spf_second_delay
- spf_maximum_delay
- lsa_all_initial_delay
- lsa_al...
        - **spf_initial_delay** (`object`) - Spf Initial Delay (Integer, String)
        - **spf_second_delay** (`object`) - Spf Second Delay (Integer, String)
        - **spf_maximum_delay** (`object`) - Spf Maximum Delay (Integer, String)
        - **lsa_all_initial_delay** (`object`) - LSA All Initial Delay (Integer, String)
        - **lsa_all_minimum_delay** (`object`) - LSA All Minimum Delay (Integer, String)
        - **lsa_all_maximum_delay** (`object`) - LSA All Maximum Delay (Integer, String)
        - **fast_reroute** (`object`) - Fast Reroute (Integer, String)
      - **lsa** (`object`) - LSA (Object)

Elements:
- group_pacing
- min_arrival
- refresh
        - **group_pacing** (`object`) - Group Pacing (Integer, String)
        - **min_arrival** (`object`) - Min Arrival (Integer, String)
        - **refresh** (`object`) - Refresh (Integer, String)
      - **pacing** (`object`) - Pacing (Object)

Elements:
- flood
        - **flood** (`object`) - Flood (Integer, String)
    - **nsf_interval** (`object`) - Nsf Interval (Integer, String)
    - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
    - **nsf_flush_delay_time** (`object`) - Nsf Flush Delay Time (Integer, String)
    - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
    - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
    - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
    - **nsf_ietf_strict_lsa_checking** (`boolean`) - Nsf Ietf Strict LSA Checking (Boolean)
    - **nsf_ietf_helper_disable** (`boolean`) - Nsf Ietf Helper Disable (Boolean)
    - **address_family_ipv4_unicast** (`boolean`) - Address Family Ipv4 Unicast (Boolean)
    - **maximum_interfaces** (`object`) - Maximum Interfaces (Integer, String)
    - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
    - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
    - **maximum_redistributed_prefixes_threshold** (`object`) - Maximum Redistributed Prefixes Threshold (Integer, String)
    - **maximum_redistributed_prefixes_warning_only** (`boolean`) - Maximum Redistributed Prefixes Warning Only (Boolean)
    - **queue_limit_high** (`object`) - Queue Limit High (Integer, String)
    - **queue_limit_medium** (`object`) - Queue Limit Medium (Integer, String)
    - **queue_limit_low** (`object`) - Queue Limit Low (Integer, String)
    - **queue_dispatch_incoming** (`object`) - Queue Dispatch Incoming (Integer, String)
    - **queue_dispatch_rate_limited_lsa** (`object`) - Queue Dispatch Rate Limited LSA (Integer, String)
    - **queue_dispatch_flush_lsa** (`object`) - Queue Dispatch Flush LSA (Integer, String)
    - **queue_dispatch_spf_lsa_limit** (`object`) - Queue Dispatch Spf LSA Limit (Integer, String)
    - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- mask (required)
- not_advertise
- tag
      - **address** (`object`) **(required)** - Address (String, String)
      - **mask** (`object`) **(required)** - Mask (String, Integer, String)
      - **not_advertise** (`boolean`) - Not Advertise (Boolean)
      - **tag** (`object`) - Tag (Integer, String)
    - **spf_prefix_priority_route_policy** (`object`) - Spf Prefix Priority Route Policy (String, String)
    - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
      - **enable** (`boolean`) - Enable (Boolean)
      - **priority_limit** (`object`) - Priority Limit (String, String)
      - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
      - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
      - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
        - **downstream_index** (`object`) - Downstream Index (Integer, String)
        - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
        - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
        - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
        - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
        - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
        - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
        - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
        - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
        - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
        - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
        - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
        - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
        - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
        - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
        - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
      - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
    - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
      - **enable** (`boolean`) - Enable (Boolean)
      - **priority_limit** (`object`) - Priority Limit (String, String)
      - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
      - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
    - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
    - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
    - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
    - **weight** (`object`) - Weight (Integer, String)
    - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
    - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
    - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
    - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
    - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
      - **type** (`object`) - Type (String, String)
      - **keychain** (`object`) - Keychain (String, String)
      - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **algorithm** (`object`) **(required)** - Algorithm (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) **(required)** - Password (String, String)
      - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
    - **network** (`object`) - Network (String, String)
    - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
    - **cost** (`object`) - Cost (Integer, String)
    - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
      - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- te_metric_incremen...
        - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
        - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
        - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
        - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
        - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
        - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
    - **hello_interval** (`object`) - Hello Interval (Integer, String)
    - **dead_interval** (`object`) - Dead Interval (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
    - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
    - **flood_reduction** (`object`) - Flood Reduction (String, String)
    - **demand_circuit** (`object`) - Demand Circuit (String, String)
    - **mtu_ignore** (`object`) - MTU Ignore (String, String)
    - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
    - **passive** (`object`) - Passive (String, String)
    - **external_out** (`object`) - External Out (String, String)
    - **summary_in** (`object`) - Summary In (String, String)
    - **adjacency_stagger_disable** (`boolean`) - Adjacency Stagger Disable (Boolean)
    - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
    - **adjacency_stagger_simultaneous_neighbors** (`object`) - Adjacency Stagger Simultaneous Neighbors (Integer, String)
    - **snmp_context** (`object`) - SNMP Context (String, String)
    - **snmp_trap** (`boolean`) - SNMP Trap (Boolean)
    - **ucmp** (`boolean`) - Ucmp (Boolean)
    - **ucmp_variance** (`object`) - Ucmp Variance (Integer, String)
    - **ucmp_prefix_list** (`object`) - Ucmp Prefix List (String, String)
    - **ucmp_exclude_interfaces** (`array`) - Ucmp Exclude Interfaces (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **ucmp_delay_interval** (`object`) - Ucmp Delay Interval (Integer, String)
    - **max_external_lsa** (`object`) - Max External LSA (Integer, String)
    - **max_external_lsa_threshold** (`object`) - Max External LSA Threshold (Integer, String)
    - **max_external_lsa_suppress_neighbor** (`boolean`) - Max External LSA Suppress Neighbor (Boolean)
    - **max_external_lsa_warning_only** (`boolean`) - Max External LSA Warning Only (Boolean)
    - **exchange_timer** (`object`) - Exchange Timer (Integer, String)
    - **exchange_timer_hold_time** (`object`) - Exchange Timer Hold Time (Integer, String)
    - **exchange_timer_recovery_count** (`object`) - Exchange Timer Recovery Count (Integer, String)
    - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- default_cost
- stub
- stub_no_summary
- nssa
- nssa_no_redistribution...
      - **id** (`object`) **(required)** - ID (String, Integer, String)
      - **default_cost** (`object`) - Default Cost (Integer, String)
      - **stub** (`boolean`) - Stub (Boolean)
      - **stub_no_summary** (`boolean`) - Stub No Summary (Boolean)
      - **nssa** (`boolean`) - Nssa (Boolean)
      - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
      - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
      - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
      - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
      - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
      - **nssa_translate_type7_always** (`boolean`) - Nssa Translate Type7 Always (Boolean)
      - **route_policy_in** (`object`) - Route Policy In (String, String)
      - **route_policy_out** (`object`) - Route Policy Out (String, String)
      - **external_out** (`object`) - External Out (String, String)
      - **summary_in** (`object`) - Summary In (String, String)
      - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
        - **type** (`object`) - Type (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **algorithm** (`object`) **(required)** - Algorithm (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) **(required)** - Password (String, String)
        - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
      - **network** (`object`) - Network (String, String)
      - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
      - **cost** (`object`) - Cost (Integer, String)
      - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
        - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
          - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
          - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
          - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
          - **igp_metric_disable** (`boolean`) - Igp Metric Disable (Boolean)
          - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
          - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
          - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
          - **te_metric_disable** (`boolean`) - Te Metric Disable (Boolean)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **dead_interval** (`object`) - Dead Interval (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
      - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
      - **flood_reduction** (`object`) - Flood Reduction (String, String)
      - **demand_circuit** (`object`) - Demand Circuit (String, String)
      - **mtu_ignore** (`object`) - MTU Ignore (String, String)
      - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
      - **passive** (`object`) - Passive (String, String)
      - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
      - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
      - **packet_size** (`object`) - Packet Size (Integer, String)
      - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **security_ttl** (`object`) - Security TTL (String, String)
      - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
      - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
      - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
        - **enable** (`boolean`) - Enable (Boolean)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
        - **enable** (`boolean`) - Enable (Boolean)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
          - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
          - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
          - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
      - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
      - **weight** (`object`) - Weight (Integer, String)
      - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
      - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- address (required)
- mask (required)
- advertise
        - **address** (`object`) **(required)** - Address (String, String)
        - **mask** (`object`) **(required)** - Mask (String, Integer, String)
        - **advertise** (`boolean`) - Advertise (Boolean)
      - **virtual_links** (`array`) - Virtual Links (List - Object)

Elements:
- address (required)
- hello_interval
- dead_interval
- retransmit_interval
- t...
        - **address** (`object`) **(required)** - Address (String, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
        - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **type** (`object`) - Type (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **algorithm** (`object`) **(required)** - Algorithm (String, String)
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) **(required)** - Password (String, String)
          - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
      - **sham_links** (`array`) - Sham Links (List - Object)

Elements:
- local_address (required)
- remote_address (required)
- cost
- hello_interval
- d...
        - **local_address** (`object`) **(required)** - Local Address (String, String)
        - **remote_address** (`object`) **(required)** - Remote Address (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
        - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **type** (`object`) - Type (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **algorithm** (`object`) **(required)** - Algorithm (String, String)
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) **(required)** - Password (String, String)
          - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
      - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- authentication
- network
- mpls_ldp_sync
- cost
- cost_fallbac...
        - **name** (`object`) **(required)** - Name (String, String)
        - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **type** (`object`) - Type (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **algorithm** (`object`) **(required)** - Algorithm (String, String)
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) **(required)** - Password (String, String)
          - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
        - **network** (`object`) - Network (String, String)
        - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
- anomaly_delay
          - **cost** (`object`) - Cost (Integer, String)
          - **threshold** (`object`) - Threshold (Integer, String)
          - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
            - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
            - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
            - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
            - **igp_metric_disable** (`boolean`) - Igp Metric Disable (Boolean)
            - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
            - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
            - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
            - **te_metric_disable** (`boolean`) - Te Metric Disable (Boolean)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
        - **flood_reduction** (`object`) - Flood Reduction (String, String)
        - **demand_circuit** (`object`) - Demand Circuit (String, String)
        - **mtu_ignore** (`object`) - MTU Ignore (String, String)
        - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
        - **passive** (`object`) - Passive (String, String)
        - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
        - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
        - **packet_size** (`object`) - Packet Size (Integer, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **security_ttl** (`object`) - Security TTL (String, String)
        - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
        - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
        - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
        - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
          - **enable** (`boolean`) - Enable (Boolean)
          - **priority_limit** (`object`) - Priority Limit (String, String)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
        - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
          - **enable** (`boolean`) - Enable (Boolean)
          - **priority_limit** (`object`) - Priority Limit (String, String)
          - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **downstream_index** (`object`) - Downstream Index (Integer, String)
            - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
            - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
            - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
            - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
            - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
            - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
            - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
            - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
            - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
            - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
            - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
            - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
            - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
            - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
            - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
        - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
        - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
        - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
          - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
          - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
          - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
          - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **weight** (`object`) - Weight (Integer, String)
        - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
        - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
        - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- priority
- poll_interval
- cost
          - **address** (`object`) **(required)** - Address (String, String)
          - **database_filter_all_out** (`boolean`) - Database Filter All Out (Boolean)
          - **priority** (`object`) - Priority (Integer, String)
          - **poll_interval** (`object`) - Poll Interval (Integer, String)
          - **cost** (`object`) - Cost (Integer, String)
        - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
          - **number** (`object`) **(required)** - Number (Integer, String)
          - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
          - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
          - **index** (`array`) - Index (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **protected** (`boolean`) - Protected (Boolean)
            - **neighbor_address** (`object`) - Neighbor Address (String, String)
          - **absolute** (`array`) - Absolute (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **protected** (`boolean`) - Protected (Boolean)
            - **neighbor_address** (`object`) - Neighbor Address (String, String)
  - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- default_cost
- stub
- stub_no_summary
- nssa
- nssa_no_redistribution...
    - **id** (`object`) **(required)** - ID (String, Integer, String)
    - **default_cost** (`object`) - Default Cost (Integer, String)
    - **stub** (`boolean`) - Stub (Boolean)
    - **stub_no_summary** (`boolean`) - Stub No Summary (Boolean)
    - **nssa** (`boolean`) - Nssa (Boolean)
    - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
    - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
    - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
    - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
    - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
    - **nssa_translate_type7_always** (`boolean`) - Nssa Translate Type7 Always (Boolean)
    - **mpls_traffic_eng** (`boolean`) - Mpls Traffic Eng (Boolean)
    - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
    - **mpls_ldp_sync_igp_shortcuts** (`object`) - Mpls Ldp Sync Igp Shortcuts (String, String)
    - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
    - **route_policy_in** (`object`) - Route Policy In (String, String)
    - **route_policy_out** (`object`) - Route Policy Out (String, String)
    - **external_out** (`object`) - External Out (String, String)
    - **summary_in** (`object`) - Summary In (String, String)
    - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
      - **mode** (`object`) - Mode (String, String)
      - **global_block_from** (`object`) - Global Block From (Integer, String)
      - **global_block_to** (`object`) - Global Block To (Integer, String)
      - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
      - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
      - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
      - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
      - **forwarding** (`object`) - Forwarding (String, String)
    - **distribute_link_state_disable** (`boolean`) - Distribute Link State Disable (Boolean)
    - **distribute_link_state_excl_nssa** (`boolean`) - Distribute Link State Excl Nssa (Boolean)
    - **distribute_link_state_excl_summary** (`boolean`) - Distribute Link State Excl Summary (Boolean)
    - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
      - **type** (`object`) - Type (String, String)
      - **keychain** (`object`) - Keychain (String, String)
      - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **algorithm** (`object`) **(required)** - Algorithm (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) **(required)** - Password (String, String)
      - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
    - **network** (`object`) - Network (String, String)
    - **cost** (`object`) - Cost (Integer, String)
    - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
      - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
        - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
        - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
        - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
        - **igp_metric_disable** (`boolean`) - Igp Metric Disable (Boolean)
        - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
        - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
        - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
        - **te_metric_disable** (`boolean`) - Te Metric Disable (Boolean)
    - **hello_interval** (`object`) - Hello Interval (Integer, String)
    - **dead_interval** (`object`) - Dead Interval (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
    - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
    - **flood_reduction** (`object`) - Flood Reduction (String, String)
    - **demand_circuit** (`object`) - Demand Circuit (String, String)
    - **mtu_ignore** (`object`) - MTU Ignore (String, String)
    - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
    - **passive** (`object`) - Passive (String, String)
    - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
    - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
    - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
    - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
    - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
    - **security_ttl** (`object`) - Security TTL (String, String)
    - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
    - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
    - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
    - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
      - **enable** (`boolean`) - Enable (Boolean)
      - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
      - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
      - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
      - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
      - **ti_lfa** (`object`) - Ti Lfa (String, String)
      - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
        - **downstream_index** (`object`) - Downstream Index (Integer, String)
        - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
        - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
        - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
        - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
        - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
        - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
        - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
        - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
        - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
        - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
        - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
        - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
        - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
        - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
        - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
      - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
    - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
      - **enable** (`boolean`) - Enable (Boolean)
      - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
      - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
    - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
    - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
    - **weight** (`object`) - Weight (Integer, String)
    - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
    - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- address (required)
- mask (required)
- advertise
      - **address** (`object`) **(required)** - Address (String, String)
      - **mask** (`object`) **(required)** - Mask (String, Integer, String)
      - **advertise** (`boolean`) - Advertise (Boolean)
    - **multi_area_interfaces** (`array`) - Multi Area Interfaces (List - Object)

Elements:
- name (required)
- authentication
- cost
- cost_fallback
- hello_inter...
      - **name** (`object`) **(required)** - Name (String, String)
      - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
        - **type** (`object`) - Type (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **algorithm** (`object`) **(required)** - Algorithm (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) **(required)** - Password (String, String)
        - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
      - **cost** (`object`) - Cost (Integer, String)
      - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
        - **cost** (`object`) - Cost (Integer, String)
        - **threshold** (`object`) - Threshold (Integer, String)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **dead_interval** (`object`) - Dead Interval (Integer, String)
      - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
      - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
      - **mtu_ignore** (`object`) - MTU Ignore (String, String)
      - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
      - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
      - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
      - **packet_size** (`object`) - Packet Size (Integer, String)
      - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
        - **enable** (`boolean`) - Enable (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
        - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
        - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
        - **ti_lfa** (`object`) - Ti Lfa (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
          - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
          - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
          - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
        - **enable** (`boolean`) - Enable (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
      - **passive** (`object`) - Passive (String, String)
      - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
      - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- poll_interval
- cost
        - **address** (`object`) **(required)** - Address (String, String)
        - **database_filter_all_out** (`boolean`) - Database Filter All Out (Boolean)
        - **poll_interval** (`object`) - Poll Interval (Integer, String)
        - **cost** (`object`) - Cost (Integer, String)
    - **virtual_links** (`array`) - Virtual Links (List - Object)

Elements:
- address (required)
- hello_interval
- dead_interval
- retransmit_interval
- t...
      - **address** (`object`) **(required)** - Address (String, String)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **dead_interval** (`object`) - Dead Interval (Integer, String)
      - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
      - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
      - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
        - **type** (`object`) - Type (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **algorithm** (`object`) **(required)** - Algorithm (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) **(required)** - Password (String, String)
        - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- authentication
- network
- mpls_ldp_sync
- cost
- cost_fallbac...
      - **name** (`object`) **(required)** - Name (String, String)
      - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
        - **type** (`object`) - Type (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **algorithm** (`object`) **(required)** - Algorithm (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) **(required)** - Password (String, String)
        - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
      - **network** (`object`) - Network (String, String)
      - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
      - **cost** (`object`) - Cost (Integer, String)
      - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
- anomaly_delay
        - **cost** (`object`) - Cost (Integer, String)
        - **threshold** (`object`) - Threshold (Integer, String)
        - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
          - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
          - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
          - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
          - **igp_metric_disable** (`boolean`) - Igp Metric Disable (Boolean)
          - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
          - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
          - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
          - **te_metric_disable** (`boolean`) - Te Metric Disable (Boolean)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **dead_interval** (`object`) - Dead Interval (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
      - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
      - **flood_reduction** (`object`) - Flood Reduction (String, String)
      - **demand_circuit** (`object`) - Demand Circuit (String, String)
      - **mtu_ignore** (`object`) - MTU Ignore (String, String)
      - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
      - **passive** (`object`) - Passive (String, String)
      - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
      - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
      - **packet_size** (`object`) - Packet Size (Integer, String)
      - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **security_ttl** (`object`) - Security TTL (String, String)
      - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
      - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
      - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
        - **enable** (`boolean`) - Enable (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
        - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
        - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
        - **ti_lfa** (`object`) - Ti Lfa (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
          - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
          - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
          - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
        - **enable** (`boolean`) - Enable (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
      - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
      - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
      - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
        - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
        - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
        - **mode** (`object`) - Mode (String, String)
        - **global_block_from** (`object`) - Global Block From (Integer, String)
        - **global_block_to** (`object`) - Global Block To (Integer, String)
        - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
        - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
        - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
        - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
        - **forwarding** (`object`) - Forwarding (String, String)
      - **weight** (`object`) - Weight (Integer, String)
      - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
      - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
      - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
      - **affinity_flex_algos** (`array`) - Affinity Flex Algos (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- priority
- poll_interval
- cost
        - **address** (`object`) **(required)** - Address (String, String)
        - **database_filter_all_out** (`boolean`) - Database Filter All Out (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
        - **poll_interval** (`object`) - Poll Interval (Integer, String)
        - **cost** (`object`) - Cost (Integer, String)
      - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
        - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **explicit_null** (`boolean`) - Explicit Null (Boolean)
          - **n_flag_clear** (`boolean`) - N Flag Clear (Boolean)
      - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
        - **index** (`array`) - Index (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **protected** (`boolean`) - Protected (Boolean)
          - **neighbor_address** (`object`) - Neighbor Address (String, String)
        - **absolute** (`array`) - Absolute (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **protected** (`boolean`) - Protected (Boolean)
          - **neighbor_address** (`object`) - Neighbor Address (String, String)
- **static_routes** (`object`) - Static Routes (Object)

Elements:
- address_family
- vrfs
  - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
    - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- prefixes
      - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
          - **interface** (`object`) - Interface (String, String)
          - **ip** (`object`) - IP (String, String)
          - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
          - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
          - **description** (`object`) - Description (String, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
          - **track** (`object`) - Track (String, String)
        - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
          - **name** (`object`) **(required)** - Name (String, String)
          - **description** (`object`) - Description (String, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **track** (`object`) - Track (String, String)
          - **metric** (`object`) - Metric (Integer, String)
        - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
          - **name** (`object`) **(required)** - Name (String, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
    - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- prefixes
      - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
          - **interface** (`object`) - Interface (String, String)
          - **ip** (`object`) - IP (String, String)
          - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
          - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
          - **description** (`object`) - Description (String, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
          - **track** (`object`) - Track (String, String)
        - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
          - **name** (`object`) **(required)** - Name (String, String)
          - **description** (`object`) - Description (String, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **track** (`object`) - Track (String, String)
          - **metric** (`object`) - Metric (Integer, String)
        - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
          - **name** (`object`) **(required)** - Name (String, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
    - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- prefixes
      - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
          - **interface** (`object`) - Interface (String, String)
          - **ip** (`object`) - IP (String, String)
          - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
          - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
          - **description** (`object`) - Description (String, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
          - **track** (`object`) - Track (String, String)
        - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
          - **name** (`object`) **(required)** - Name (String, String)
          - **description** (`object`) - Description (String, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **track** (`object`) - Track (String, String)
          - **metric** (`object`) - Metric (Integer, String)
        - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
          - **name** (`object`) **(required)** - Name (String, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
    - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- prefixes
      - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
          - **interface** (`object`) - Interface (String, String)
          - **ip** (`object`) - IP (String, String)
          - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
          - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
          - **description** (`object`) - Description (String, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
          - **track** (`object`) - Track (String, String)
        - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
          - **name** (`object`) **(required)** - Name (String, String)
          - **description** (`object`) - Description (String, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **permanent** (`boolean`) - Permanent (Boolean)
          - **track** (`object`) - Track (String, String)
          - **metric** (`object`) - Metric (Integer, String)
        - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
          - **name** (`object`) **(required)** - Name (String, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family
    - **name** (`object`) **(required)** - Name (String, String)
    - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
      - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- prefixes
        - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
            - **name** (`object`) **(required)** - Name (String, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
      - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- prefixes
        - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
            - **name** (`object`) **(required)** - Name (String, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
      - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- prefixes
        - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
            - **name** (`object`) **(required)** - Name (String, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
      - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- prefixes
        - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **interface** (`object`) - Interface (String, String)
            - **ip** (`object`) - IP (String, String)
            - **bfd_fast_detect_minimum_interval** (`object`) - BFD Fast Detect Minimum Interval (Integer, String)
            - **bfd_fast_detect_multiplier** (`object`) - BFD Fast Detect Multiplier (Integer, String)
            - **description** (`object`) - Description (String, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **tag** (`object`) - Tag (Integer, String)
            - **track** (`object`) - Track (String, String)
          - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **name** (`object`) **(required)** - Name (String, String)
            - **description** (`object`) - Description (String, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **distance** (`object`) - Distance (Integer, String)
            - **permanent** (`boolean`) - Permanent (Boolean)
            - **track** (`object`) - Track (String, String)
            - **metric** (`object`) - Metric (Integer, String)
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
            - **name** (`object`) **(required)** - Name (String, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric