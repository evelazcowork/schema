# IOSXR: Interface - tunnel_tes

_Generated: 2026-08-18 11:22_

Tunnel Tes (List - Object)

Elements:
- id (required)
- interface_groups
- affinity_mask
- affinity_value
- auto_bw
- autoroute_announce
- autoroute_announce_exclude_traffic_segment_routing
- autoroute_announce_include_ipv6
- autoroute_announce_metric
- autoroute_announce_metric_absolute
- autoroute_announce_metric_relative
- autoroute_destinations
- backup_bw_class_type
- backup_bw_pool_type
- backup_bw_unlimited
- backup_bw_value
- bandwidth
- bfd_bringup_timeout
- bfd_dampening_initial_wait
- bfd_dampening_maximum_wait
- bfd_dampening_secondary_wait
- bfd_encap_gal
- bfd_fast_detect
- bfd_lsp_ping
- bfd_minimum_interval
- bfd_multiplier
- bfd_sbfd
- bidirectional
- binding_sid_mpls_label
- description
- destination
- fast_reroute
- fast_reroute_protect_bandwidth
- fast_reroute_protect_node
- forward_class
- forwarding_adjacency
- forwarding_adjacency_holdtime
- forwarding_adjacency_include_ipv6
- ipv4
- ipv6
- load_interval
- load_share
- logging_events_all
- logging_events_bfd_status
- logging_events_link_status
- logging_events_lsp_bw_change
- logging_events_lsp_insufficient_bw
- logging_events_lsp_record_route
- logging_events_lsp_reoptimize
- logging_events_lsp_reoptimize_attempts
- logging_events_lsp_reroute
- logging_events_lsp_state
- logging_events_lsp_switchover
- logging_events_pcalc_failure
- mpls_mtu
- path_options
- path_protection
- path_protection_non_revertive
- path_protection_srlg_diverse
- path_selection
- policy_classes
- priority_hold
- priority_setup
- record_route
- shutdown
- signalled_bandwidth
- signalled_bandwidth_class_type
- signalled_bandwidth_sub_pool
- signalled_name
- soft_preemption

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **affinity_mask** (`object`) - Affinity Mask (String, String)
- **affinity_value** (`object`) - Affinity Value (String, String)
- **auto_bw** (`object`) - Auto Bw (Object)

Elements:
- adjustment_threshold_min
- adjustment_threshold_percent
- collect_only
- limit_max
- limit...
  - **adjustment_threshold_min** (`object`) - Adjustment Threshold Min (Integer, String)
  - **adjustment_threshold_percent** (`object`) - Adjustment Threshold Percent (Integer, String)
  - **collect_only** (`boolean`) - Collect Only (Boolean)
  - **limit_max** (`object`) - Limit Max (Integer, String)
  - **limit_min** (`object`) - Limit Min (Integer, String)
  - **overflow_limit** (`object`) - Overflow Limit (Integer, String)
  - **overflow_min** (`object`) - Overflow Min (Integer, String)
  - **overflow_threshold** (`object`) - Overflow Threshold (Integer, String)
  - **resignal_last_bandwidth_timeout** (`object`) - Resignal Last Bandwidth Timeout (Integer, String)
  - **underflow_limit** (`object`) - Underflow Limit (Integer, String)
  - **underflow_min** (`object`) - Underflow Min (Integer, String)
  - **underflow_threshold** (`object`) - Underflow Threshold (Integer, String)
- **autoroute_announce** (`boolean`) - Autoroute Announce (Boolean)
- **autoroute_announce_exclude_traffic_segment_routing** (`boolean`) - Autoroute Announce Exclude Traffic Segment Routing (Boolean)
- **autoroute_announce_include_ipv6** (`boolean`) - Autoroute Announce Include IPv6 (Boolean)
- **autoroute_announce_metric** (`object`) - Autoroute Announce Metric (Integer, String)
- **autoroute_announce_metric_absolute** (`object`) - Autoroute Announce Metric Absolute (Integer, String)
- **autoroute_announce_metric_relative** (`object`) - Autoroute Announce Metric Relative (Integer, String)
- **autoroute_destinations** (`array`) - Autoroute Destinations (List - Object)

Elements:
- address (required)
  - **address** (`object`) **(required)** - Address (String, String)
- **backup_bw_class_type** (`object`) - Backup Bw Class Type (String, Integer, String)
- **backup_bw_pool_type** (`object`) - Backup Bw Pool Type (String, String)
- **backup_bw_unlimited** (`boolean`) - Backup Bw Unlimited (Boolean)
- **backup_bw_value** (`object`) - Backup Bw Value (Integer, String)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **bfd_bringup_timeout** (`object`) - BFD Bringup Timeout (Integer, String)
- **bfd_dampening_initial_wait** (`object`) - BFD Dampening Initial Wait (Integer, String)
- **bfd_dampening_maximum_wait** (`object`) - BFD Dampening Maximum Wait (Integer, String)
- **bfd_dampening_secondary_wait** (`object`) - BFD Dampening Secondary Wait (Integer, String)
- **bfd_encap_gal** (`boolean`) - BFD Encap Gal (Boolean)
- **bfd_fast_detect** (`boolean`) - BFD Fast Detect (Boolean)
- **bfd_lsp_ping** (`object`) - BFD Lsp Ping (Integer, String, String)
- **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
- **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
- **bfd_sbfd** (`boolean`) - BFD Sbfd (Boolean)
- **bidirectional** (`object`) - Bidirectional (Object)

Elements:
- association_id
- corouted_fault_oam
- corouted_signaling_protection_object_disable
-...
  - **association_id** (`object`) - Association ID (Integer, String)
  - **corouted_fault_oam** (`boolean`) - Corouted Fault Oam (Boolean)
  - **corouted_signaling_protection_object_disable** (`boolean`) - Corouted Signaling Protection Object Disable (Boolean)
  - **corouted_wrap_protection** (`boolean`) - Corouted Wrap Protection (Boolean)
  - **global_id** (`object`) - Global ID (Integer, String)
  - **source_address** (`object`) - Source Address (String, String)
  - **type** (`object`) - Type (String, String)
- **binding_sid_mpls_label** (`object`) - Binding Sid Mpls Label (Integer, String)
- **description** (`object`) - Description (String, String)
- **destination** (`object`) - Destination (String, String)
- **fast_reroute** (`boolean`) - Fast Reroute (Boolean)
- **fast_reroute_protect_bandwidth** (`boolean`) - Fast Reroute Protect Bandwidth (Boolean)
- **fast_reroute_protect_node** (`boolean`) - Fast Reroute Protect Node (Boolean)
- **forward_class** (`object`) - Forward Class (Integer, String)
- **forwarding_adjacency** (`boolean`) - Forwarding Adjacency (Boolean)
- **forwarding_adjacency_holdtime** (`object`) - Forwarding Adjacency Holdtime (Integer, String)
- **forwarding_adjacency_include_ipv6** (`boolean`) - Forwarding Adjacency Include IPv6 (Boolean)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- forwarding_enable
- mask
- ttl_propagate_disable
- unnumbered
  - **address** (`object`) - Address (String, String)
  - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
  - **mask** (`object`) - Mask (String, String)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **unnumbered** (`object`) - Unnumbered (String, String)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- ttl_propagate_disable
  - **enable** (`boolean`) - Enable (Boolean)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **load_share** (`object`) - Load Share (Integer, String)
- **logging_events_all** (`boolean`) - Logging Events All (Boolean)
- **logging_events_bfd_status** (`boolean`) - Logging Events BFD Status (Boolean)
- **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
- **logging_events_lsp_bw_change** (`boolean`) - Logging Events Lsp Bw Change (Boolean)
- **logging_events_lsp_insufficient_bw** (`boolean`) - Logging Events Lsp Insufficient Bw (Boolean)
- **logging_events_lsp_record_route** (`boolean`) - Logging Events Lsp Record Route (Boolean)
- **logging_events_lsp_reoptimize** (`boolean`) - Logging Events Lsp Reoptimize (Boolean)
- **logging_events_lsp_reoptimize_attempts** (`boolean`) - Logging Events Lsp Reoptimize Attempts (Boolean)
- **logging_events_lsp_reroute** (`boolean`) - Logging Events Lsp Reroute (Boolean)
- **logging_events_lsp_state** (`boolean`) - Logging Events Lsp State (Boolean)
- **logging_events_lsp_switchover** (`boolean`) - Logging Events Lsp Switchover (Boolean)
- **logging_events_pcalc_failure** (`boolean`) - Logging Events Pcalc Failure (Boolean)
- **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
- **path_options** (`array`) - Path Options (List - Object)

Elements:
- preference (required)
- attribute_set
- dynamic
- explicit_path_id
- explicit_...
  - **preference** (`object`) **(required)** - Preference (Integer, String)
  - **attribute_set** (`object`) - Attribute Set (String, String)
  - **dynamic** (`boolean`) - Dynamic (Boolean)
  - **explicit_path_id** (`object`) - Explicit Path ID (Integer, String)
  - **explicit_path_name** (`object`) - Explicit Path Name (String, String)
  - **explicit_path_verbatim** (`boolean`) - Explicit Path Verbatim (Boolean)
  - **isis_level** (`object`) - ISIS Level (Integer, String)
  - **isis_process** (`object`) - ISIS Process (String, String)
  - **lockdown** (`boolean`) - Lockdown (Boolean)
  - **lockdown_sticky** (`boolean`) - Lockdown Sticky (Boolean)
  - **ospf_area** (`object`) - OSPF Area (Integer, String, String)
  - **ospf_process** (`object`) - OSPF Process (String, String)
  - **protected_by_index** (`object`) - Protected By Index (Integer, String)
  - **protected_by_index_secondary** (`object`) - Protected By Index Secondary (Integer, String)
- **path_protection** (`boolean`) - Path Protection (Boolean)
- **path_protection_non_revertive** (`boolean`) - Path Protection Non Revertive (Boolean)
- **path_protection_srlg_diverse** (`boolean`) - Path Protection Srlg Diverse (Boolean)
- **path_selection** (`object`) - Path Selection (Object)

Elements:
- cost_limit
- delay_limit
- hop_limit
- metric
- tiebreaker
  - **cost_limit** (`object`) - Cost Limit (Integer, String)
  - **delay_limit** (`object`) - Delay Limit (Integer, String)
  - **hop_limit** (`object`) - Hop Limit (Integer, String)
  - **metric** (`object`) - Metric (String, String)
  - **tiebreaker** (`object`) - Tiebreaker (String, String)
- **policy_classes** (`object`) - Policy Classes (Array, String)
- **priority_hold** (`object`) - Priority Hold (Integer, String)
- **priority_setup** (`object`) - Priority Setup (Integer, String)
- **record_route** (`boolean`) - Record Route (Boolean)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **signalled_bandwidth** (`object`) - Signalled Bandwidth (Integer, String)
- **signalled_bandwidth_class_type** (`object`) - Signalled Bandwidth Class Type (Integer, String)
- **signalled_bandwidth_sub_pool** (`boolean`) - Signalled Bandwidth Sub Pool (Boolean)
- **signalled_name** (`object`) - Signalled Name (String, String)
- **soft_preemption** (`boolean`) - Soft Preemption (Boolean)