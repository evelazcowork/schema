# IOSXR: segment_routing

Segment Routing (Object)

Elements:
- enable
- global_block_from
- global_block_to
- local_block_from
- local_block_to
- mapping_server
- srv6
- traffic_engineering

## Attributes

- **enable** (`boolean`) - Enable (Boolean)
- **global_block_from** (`object`) - Global Block From (Integer, String)
- **global_block_to** (`object`) - Global Block To (Integer, String)
- **local_block_from** (`object`) - Local Block From (Integer, String)
- **local_block_to** (`object`) - Local Block To (Integer, String)
- **mapping_server** (`array`) - Mapping Server (List - Object)

Elements:
- address_family (required)
- prefix_sid_maps
  - **address_family** (`object`) **(required)** - Address Family (String, String)
  - **prefix_sid_maps** (`array`) - Prefix Sid Maps (List - Object)

Elements:
- prefix (required)
- length (required)
- sid_index (required)
- range
- atta...
    - **prefix** (`object`) **(required)** - Prefix (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **sid_index** (`object`) **(required)** - Sid Index (Integer, String)
    - **range** (`object`) - Range (Integer, String)
    - **attached** (`boolean`) - Attached (Boolean)
- **srv6** (`object`) - Srv6 (Object)

Elements:
- enable
- encapsulation
- formats
- locators
- logging_locator_status
- sid_holdtime
  - **enable** (`boolean`) - Enable (Boolean)
  - **encapsulation** (`object`) - Encapsulation (Object)

Elements:
- hop_limit
- source_address
- traffic_class
    - **hop_limit** (`object`) - Hop Limit (Integer, String, String)
    - **source_address** (`object`) - Source Address (String, String)
    - **traffic_class** (`object`) - Traffic Class (Integer, String, String)
  - **formats** (`array`) - Formats (List - Object)

Elements:
- name (required)
- usid_local_id_block_explicit_from
- usid_local_id_block_explicit_...
    - **name** (`object`) **(required)** - Name (String, String)
    - **usid_local_id_block_explicit_from** (`object`) - Usid Local ID Block Explicit From (Integer, String)
    - **usid_local_id_block_explicit_to** (`object`) - Usid Local ID Block Explicit To (Integer, String)
    - **usid_wide_local_id_block_start** (`object`) - Usid Wide Local ID Block Start (Integer, String)
  - **locators** (`array`) - Locators (List - Object)

Elements:
- algorithm
- anycast
- length
- micro_segment_behavior_unode
- name (required)
- pr...
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **anycast** (`boolean`) - Anycast (Boolean)
    - **length** (`object`) - Length (Integer, String)
    - **micro_segment_behavior_unode** (`object`) - Micro Segment Behavior Unode (String, String)
    - **name** (`object`) **(required)** - Name (String, String)
    - **prefix** (`object`) - Prefix (String, String)
  - **logging_locator_status** (`boolean`) - Logging Locator Status (Boolean)
  - **sid_holdtime** (`object`) - Sid Holdtime (Integer, String)
- **traffic_engineering** (`object`) - Traffic Engineering (Object)

Elements:
- affinity_maps
- bfd_session_bringup
- binding_sids
- candidate_paths
- cspf_ca...
  - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position (required)
    - **name** (`object`) **(required)** - Name (String, String)
    - **bit_position** (`object`) **(required)** - Bit Position (Integer, String)
  - **bfd_session_bringup** (`object`) - BFD Session Bringup (Integer, String)
  - **binding_sids** (`object`) - Binding Sids (Object)

Elements:
- dynamic
- explicit
    - **dynamic** (`object`) - Dynamic (String, String)
    - **explicit** (`object`) - Explicit (String, String)
  - **candidate_paths** (`array`) - Candidate Paths (List - Object)

Elements:
- type (required)
- source_address (required)
    - **type** (`object`) **(required)** - Type (String, String)
    - **source_address** (`object`) **(required)** - Source Address (String, String)
  - **cspf_cache_size** (`object`) - Cspf Cache Size (Integer, String)
  - **distribute_link_state** (`object`) - Distribute Link State (Object)

Elements:
- enable
- report_candidate_path_inactive
- throttle
    - **enable** (`boolean`) - Enable (Boolean)
    - **report_candidate_path_inactive** (`boolean`) - Report Candidate Path Inactive (Boolean)
    - **throttle** (`object`) - Throttle (Integer, String)
  - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- admin_distances
- flex_algos
    - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- type (required)
- distance (required)
      - **type** (`object`) **(required)** - Type (String, String)
      - **distance** (`object`) **(required)** - Distance (Integer, String)
    - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- type (required)
- distance (required)
      - **type** (`object`) **(required)** - Type (String, Integer, String)
      - **distance** (`object`) **(required)** - Distance (Integer, String)
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- affinities
- metric
    - **name** (`object`) **(required)** - Name (String, String)
    - **affinities** (`array`) - Affinities (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **metric** (`object`) - Metric (Integer, String)
  - **kshortest_paths** (`object`) - Kshortest Paths (Integer, String)
  - **logging** (`object`) - Logging (Object)

Elements:
- pcep_peer_status
- policy_status
    - **pcep_peer_status** (`boolean`) - Pcep Peer Status (Boolean)
    - **policy_status** (`boolean`) - Policy Status (Boolean)
  - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
  - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
  - **path_disable_algo_checks** (`object`) - Path Disable Algo Checks (Object)

Elements:
- strict_spf
    - **strict_spf** (`object`) - Strict Spf (Object)

Elements:
- all_areas
- areas
      - **all_areas** (`boolean`) - All Areas (Boolean)
      - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- protocol (required)
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **protocol** (`object`) **(required)** - Protocol (String, String)
  - **pcc** (`object`) - Pcc (Object)

Elements:
- dead_timer
- delegation_timeout
- initiated_orphan
- initiated_state
- keepalive_timer
- pces
...
    - **dead_timer** (`object`) - Dead Timer (Integer, String)
    - **delegation_timeout** (`object`) - Delegation Timeout (Integer, String)
    - **initiated_orphan** (`object`) - Initiated Orphan (Integer, String)
    - **initiated_state** (`object`) - Initiated State (Integer, String)
    - **keepalive_timer** (`object`) - Keepalive Timer (Integer, String)
    - **pces** (`array`) - Pces (List - Object)

Elements:
- address (required)
- password
- password_type
- pce_group
- precedence
- tcp_ao_includ...
      - **address** (`object`) **(required)** - Address (String, String, String)
      - **password** (`object`) - Password (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **pce_group** (`object`) - Pce Group (String, String)
      - **precedence** (`object`) - Precedence (Integer, String)
      - **tcp_ao_include_tcp_options** (`boolean`) - Tcp Ao Include Tcp Options (Boolean)
      - **tcp_ao_keychain** (`object`) - Tcp Ao Keychain (String, String)
    - **profiles** (`array`) - Profiles (List - Object)

Elements:
- id (required)
- auto_route
- steering_invalidation_drop
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **auto_route** (`object`) - Auto Route (Object)

Elements:
- force_sr_include
- forward_class
- include_all_ipv4
- include_all_ipv6
- metric
- metri...
        - **force_sr_include** (`boolean`) - Force Sr Include (Boolean)
        - **forward_class** (`object`) - Forward Class (Integer, String)
        - **include_all_ipv4** (`boolean`) - Include All Ipv4 (Boolean)
        - **include_all_ipv6** (`boolean`) - Include All IPv6 (Boolean)
        - **metric** (`object`) - Metric (Integer, String)
        - **metric_type** (`object`) - Metric Type (String, String)
      - **steering_invalidation_drop** (`boolean`) - Steering Invalidation Drop (Boolean)
    - **redundancy** (`object`) - Redundancy (String, String)
    - **report_all** (`boolean`) - Report All (Boolean)
    - **source_address_ipv4** (`object`) - Source Address Ipv4 (String, String)
    - **source_address_ipv6** (`object`) - Source Address IPv6 (String, String)
  - **resource_lists** (`array`) - Resource Lists (List - Object)

Elements:
- name (required)
- entries
    - **name** (`object`) **(required)** - Name (String, String)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- type
      - **index** (`object`) **(required)** - Index (Integer, String)
      - **address** (`object`) - Address (String, String)
      - **type** (`object`) - Type (String, String)
  - **segment_lists** (`object`) - Segment Lists (Object)

Elements:
- mpls
- srv6
    - **mpls** (`object`) - Mpls (Object)

Elements:
- explicit_segments
      - **explicit_segments** (`array`) - Explicit Segments (List - Object)

Elements:
- name (required)
- entries
        - **name** (`object`) **(required)** - Name (String, String)
        - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- interface_identifier
- label
- type
          - **index** (`object`) **(required)** - Index (Integer, String)
          - **address** (`object`) - Address (String, String)
          - **interface_identifier** (`object`) - Interface Identifier (Integer, String)
          - **label** (`object`) - Label (Integer, String)
          - **type** (`object`) - Type (String, String)
    - **srv6** (`object`) - Srv6 (Object)

Elements:
- explicit_segments
- sid_format
- topology_check
      - **explicit_segments** (`array`) - Explicit Segments (List - Object)

Elements:
- name (required)
- entries
- topology_check
        - **name** (`object`) **(required)** - Name (String, String)
        - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- type
          - **index** (`object`) **(required)** - Index (Integer, String)
          - **address** (`object`) - Address (String, String)
          - **type** (`object`) - Type (String, String)
        - **topology_check** (`boolean`) - Topology Check (Boolean)
      - **sid_format** (`object`) - Sid Format (String, String)
      - **topology_check** (`boolean`) - Topology Check (Boolean)
  - **separate_next_hop** (`boolean`) - Separate Next Hop (Boolean)
  - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- binding_sid_type
- locator
- maximum_sid_depth
    - **behavior** (`object`) - Behavior (String, String)
    - **binding_sid_type** (`object`) - Binding Sid Type (String, String)
    - **locator** (`object`) - Locator (String, String)
    - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
  - **steering** (`object`) - Steering (Object)

Elements:
- labeled_services
    - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable_all
- disable_bgp_sr_te
- disable_local
- disable_on_demand
- disable_pce...
      - **disable_all** (`boolean`) - Disable All (Boolean)
      - **disable_bgp_sr_te** (`boolean`) - Disable BGP Sr Te (Boolean)
      - **disable_local** (`boolean`) - Disable Local (Boolean)
      - **disable_on_demand** (`boolean`) - Disable On Demand (Boolean)
      - **disable_pcep** (`boolean`) - Disable Pcep (Boolean)
  - **te_latency** (`boolean`) - Te Latency (Boolean)
  - **timers** (`object`) - Timers (Object)

Elements:
- candidate_path_cleanup_delay
- cleanup_delay
- delete_delay
- initial_verify_restart
- init...
    - **candidate_path_cleanup_delay** (`object`) - Candidate Path Cleanup Delay (Integer, String)
    - **cleanup_delay** (`object`) - Cleanup Delay (Integer, String)
    - **delete_delay** (`object`) - Delete Delay (Integer, String)
    - **initial_verify_restart** (`object`) - Initial Verify Restart (Integer, String)
    - **initial_verify_startup** (`object`) - Initial Verify Startup (Integer, String)
    - **initial_verify_switchover** (`object`) - Initial Verify Switchover (Integer, String)
    - **install_delay** (`object`) - Install Delay (Integer, String)
    - **periodic_reoptimization** (`object`) - Periodic Reoptimization (Integer, String)
  - **on_demand** (`array`) - On Demand (List - Object)

Elements:
- bandwidth
- bfd
- color (required)
- constraints
- dynamic
- effective_metric
- m...
    - **bandwidth** (`object`) - Bandwidth (Integer, String)
    - **bfd** (`object`) - BFD (Object)

Elements:
- enable
- invalidation_action
- logging_session_state_change
- minimum_interval
- multiplier
- ...
      - **enable** (`boolean`) - Enable (Boolean)
      - **invalidation_action** (`object`) - Invalidation Action (String, String)
      - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
      - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
      - **multiplier** (`object`) - Multiplier (Integer, String)
      - **reverse_path_binding_label** (`object`) - Reverse Path Binding Label (Integer, String)
    - **color** (`object`) **(required)** - Color (Integer, String)
    - **constraints** (`object`) - Constraints (Object)

Elements:
- segments
      - **segments** (`object`) - Segments (Object)

Elements:
- protection_type
- sid_algorithm
        - **protection_type** (`object`) - Protection Type (String, String)
        - **sid_algorithm** (`object`) - Sid Algorithm (Integer, String)
    - **dynamic** (`object`) - Dynamic (Object)

Elements:
- affinities
- anycast_sid_inclusion
- bounds
- disjoint_path
- metric_margin
- metric_margi...
      - **affinities** (`array`) - Affinities (List - Object)

Elements:
- entries
- type (required)
        - **entries** (`array`) - Entries (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **type** (`object`) **(required)** - Type (String, String)
      - **anycast_sid_inclusion** (`boolean`) - Anycast Sid Inclusion (Boolean)
      - **bounds** (`array`) - Bounds (List - Object)

Elements:
- scope (required)
- type (required)
- metric (required)
        - **scope** (`object`) **(required)** - Scope (String, String)
        - **type** (`object`) **(required)** - Type (String, String)
        - **metric** (`object`) **(required)** - Metric (Integer, String)
      - **disjoint_path** (`object`) - Disjoint Path (Object)

Elements:
- fallback_disable
- group_id
- shortest_path
- sub_id
- type
        - **fallback_disable** (`boolean`) - Fallback Disable (Boolean)
        - **group_id** (`object`) - Group ID (Integer, String)
        - **shortest_path** (`boolean`) - Shortest Path (Boolean)
        - **sub_id** (`object`) - Sub ID (Integer, String)
        - **type** (`object`) - Type (String, String)
      - **metric_margin** (`object`) - Metric Margin (Integer, String)
      - **metric_margin_type** (`object`) - Metric Margin Type (String, String)
      - **metric_type** (`object`) - Metric Type (String, String)
      - **pcep** (`boolean`) - Pcep (Boolean)
    - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
      - **type** (`object`) - Type (String, String)
      - **value** (`object`) - Value (Integer, String)
    - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
    - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
    - **pce_group** (`object`) - Pce Group (String, String)
    - **per_flow** (`object`) - Per Flow (Object)

Elements:
- default_class
- enable
- forward_classes
      - **default_class** (`object`) - Default Class (Integer, String)
      - **enable** (`boolean`) - Enable (Boolean)
      - **forward_classes** (`array`) - Forward Classes (List - Object)

Elements:
- color (required)
- id (required)
        - **color** (`object`) **(required)** - Color (Integer, String)
        - **id** (`object`) **(required)** - ID (Integer, String)
    - **performance_measurement** (`object`) - Performance Measurement (Object)

Elements:
- delay
- liveness
- reverse_path_label
- reverse_path_segment_list
      - **delay** (`object`) - Delay (Object)

Elements:
- logging_delay_exceeded
- profile
        - **logging_delay_exceeded** (`boolean`) - Logging Delay Exceeded (Boolean)
        - **profile** (`object`) - Profile (String, String)
      - **liveness** (`object`) - Liveness (Object)

Elements:
- backup_profile
- invalidation_action
- logging_session_state_change
- profile
        - **backup_profile** (`object`) - Backup Profile (String, String)
        - **invalidation_action** (`object`) - Invalidation Action (String, String)
        - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
        - **profile** (`object`) - Profile (String, String)
      - **reverse_path_label** (`object`) - Reverse Path Label (Integer, String)
      - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
    - **source_address** (`object`) - Source Address (String, String)
    - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- locator
      - **behavior** (`object`) - Behavior (String, String)
      - **locator** (`object`) - Locator (String, String)
    - **steering** (`object`) - Steering (Object)

Elements:
- invalidation_drop
- labeled_services
      - **invalidation_drop** (`boolean`) - Invalidation Drop (Boolean)
      - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable
        - **disable** (`boolean`) - Disable (Boolean)
  - **policies** (`array`) - Policies (List - Object)

Elements:
- auto_route
- bandwidth
- bfd
- binding_sid_mpls_label
- binding_sid_type
- candida...
    - **auto_route** (`object`) - Auto Route (Object)

Elements:
- force_sr_include
- forward_class
- include_all_ipv4
- include_all_ipv6
- include_prefix...
      - **force_sr_include** (`boolean`) - Force Sr Include (Boolean)
      - **forward_class** (`object`) - Forward Class (Integer, String)
      - **include_all_ipv4** (`boolean`) - Include All Ipv4 (Boolean)
      - **include_all_ipv6** (`boolean`) - Include All IPv6 (Boolean)
      - **include_prefixes** (`array`) - Include Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- type (required)
        - **address** (`object`) **(required)** - Address (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **type** (`object`) **(required)** - Type (String, String)
      - **metric** (`object`) - Metric (Integer, String)
      - **metric_type** (`object`) - Metric Type (String, String)
    - **bandwidth** (`object`) - Bandwidth (Integer, String)
    - **bfd** (`object`) - BFD (Object)

Elements:
- disable
- enable
- invalidation_action
- logging_session_state_change
- minimum_interval
- mul...
      - **disable** (`boolean`) - Disable (Boolean)
      - **enable** (`boolean`) - Enable (Boolean)
      - **invalidation_action** (`object`) - Invalidation Action (String, String)
      - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
      - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
      - **multiplier** (`object`) - Multiplier (Integer, String)
      - **reverse_path_binding_label** (`object`) - Reverse Path Binding Label (Integer, String)
    - **binding_sid_mpls_label** (`object`) - Binding Sid Mpls Label (Integer, String)
    - **binding_sid_type** (`object`) - Binding Sid Type (String, String)
    - **candidate_paths** (`array`) - Candidate Paths (List - Object)

Elements:
- backup_ineligible
- bidirectional_association_id
- bidirectional_corouted
-...
      - **backup_ineligible** (`boolean`) - Backup Ineligible (Boolean)
      - **bidirectional_association_id** (`object`) - Bidirectional Association ID (Integer, String)
      - **bidirectional_corouted** (`boolean`) - Bidirectional Corouted (Boolean)
      - **constraints** (`object`) - Constraints (Object)

Elements:
- affinities
- bounds
- disjoint_path
- segments
        - **affinities** (`array`) - Affinities (List - Object)

Elements:
- entries
- type (required)
          - **entries** (`array`) - Entries (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **type** (`object`) **(required)** - Type (String, String)
        - **bounds** (`array`) - Bounds (List - Object)

Elements:
- scope (required)
- type (required)
- metric (required)
          - **scope** (`object`) **(required)** - Scope (String, String)
          - **type** (`object`) **(required)** - Type (String, String)
          - **metric** (`object`) **(required)** - Metric (Integer, String)
        - **disjoint_path** (`object`) - Disjoint Path (Object)

Elements:
- fallback_disable
- group_id
- shortest_path
- sub_id
- type
          - **fallback_disable** (`boolean`) - Fallback Disable (Boolean)
          - **group_id** (`object`) - Group ID (Integer, String)
          - **shortest_path** (`boolean`) - Shortest Path (Boolean)
          - **sub_id** (`object`) - Sub ID (Integer, String)
          - **type** (`object`) - Type (String, String)
        - **segments** (`object`) - Segments (Object)

Elements:
- adjacency_sid_only
- protection_type
- sid_algorithm
          - **adjacency_sid_only** (`boolean`) - Adjacency Sid Only (Boolean)
          - **protection_type** (`object`) - Protection Type (String, String)
          - **sid_algorithm** (`object`) - Sid Algorithm (Integer, String)
      - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
        - **type** (`object`) - Type (String, String)
        - **value** (`object`) - Value (Integer, String)
      - **preference** (`object`) **(required)** - Preference (Integer, String)
      - **lock_duration** (`object`) - Lock Duration (Integer, String)
      - **paths** (`array`) - Paths (List - Object)

Elements:
- anycast_sid_inclusion
- hop_type
- metric_margin
- metric_margin_type
- metric_sid_li...
        - **anycast_sid_inclusion** (`boolean`) - Anycast Sid Inclusion (Boolean)
        - **hop_type** (`object`) - Hop Type (String, String)
        - **metric_margin** (`object`) - Metric Margin (Integer, String)
        - **metric_margin_type** (`object`) - Metric Margin Type (String, String)
        - **metric_sid_limit** (`object`) - Metric Sid Limit (Integer, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **pcep** (`boolean`) - Pcep (Boolean)
        - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
        - **segment_list** (`object`) - Segment List (String, String)
        - **type** (`object`) **(required)** - Type (String, String)
        - **weight** (`object`) - Weight (Integer, String)
      - **pce_group** (`object`) - Pce Group (String, String)
      - **per_flow** (`object`) - Per Flow (Object)

Elements:
- default_class
- enable
- forward_classes
        - **default_class** (`object`) - Default Class (Integer, String)
        - **enable** (`boolean`) - Enable (Boolean)
        - **forward_classes** (`array`) - Forward Classes (List - Object)

Elements:
- color (required)
- id (required)
          - **color** (`object`) **(required)** - Color (Integer, String)
          - **id** (`object`) **(required)** - ID (Integer, String)
    - **color** (`object`) **(required)** - Color (Integer, String)
    - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
      - **type** (`object`) - Type (String, String)
      - **value** (`object`) - Value (Integer, String)
    - **endpoint_address** (`object`) - Endpoint Address (String, String)
    - **ipv6_disable** (`boolean`) - IPv6 Disable (Boolean)
    - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
    - **name** (`object`) **(required)** - Name (String, String)
    - **path_protection** (`boolean`) - Path Protection (Boolean)
    - **pce_group** (`object`) - Pce Group (String, String)
    - **performance_measurement** (`object`) - Performance Measurement (Object)

Elements:
- delay
- liveness
- reverse_path_label
- reverse_path_segment_list
      - **delay** (`object`) - Delay (Object)

Elements:
- logging_delay_exceeded
- profile
        - **logging_delay_exceeded** (`boolean`) - Logging Delay Exceeded (Boolean)
        - **profile** (`object`) - Profile (String, String)
      - **liveness** (`object`) - Liveness (Object)

Elements:
- backup_profile
- invalidation_action
- logging_session_state_change
- profile
        - **backup_profile** (`object`) - Backup Profile (String, String)
        - **invalidation_action** (`object`) - Invalidation Action (String, String)
        - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
        - **profile** (`object`) - Profile (String, String)
      - **reverse_path_label** (`object`) - Reverse Path Label (Integer, String)
      - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **source_address** (`object`) - Source Address (String, String)
    - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- locator
      - **behavior** (`object`) - Behavior (String, String)
      - **locator** (`object`) - Locator (String, String)
    - **steering** (`object`) - Steering (Object)

Elements:
- invalidation_drop
- labeled_services
      - **invalidation_drop** (`boolean`) - Invalidation Drop (Boolean)
      - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable
        - **disable** (`boolean`) - Disable (Boolean)
    - **transit_eligible** (`boolean`) - Transit Eligible (Boolean)
  - **traces** (`array`) - Traces (List - Object)

Elements:
- buffer (required)
- count (required)
    - **buffer** (`object`) **(required)** - Buffer (String, String)
    - **count** (`object`) **(required)** - Count (Integer, String)