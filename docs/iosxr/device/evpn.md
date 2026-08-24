# IOSXR: evpn

Evpn (Object)

Elements:
- bgp
- cost_out
- duplicate_detection
- ethernet_segment
- evis
- groups
- mtu_match
- interfaces
- load_balancing
- logging_df_election
- source_interface
- srv6
- staggered_bringup_timer
- startup_cost_in
- timers
- transmit_mtu
- virtual

## Attributes

- **bgp** (`object`) - BGP (Object)

Elements:
- rd
  - **rd** (`object`) - Rd (String, String)
- **cost_out** (`boolean`) - Cost Out (Boolean)
- **duplicate_detection** (`object`) - Duplicate Detection (Object)

Elements:
- ipv4
- ipv6
  - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- disable
- freeze_time
- move_count
- move_interval
- reset_freeze_count_interval
- retry_coun...
    - **disable** (`boolean`) - Disable (Boolean)
    - **freeze_time** (`object`) - Freeze Time (Integer, String)
    - **move_count** (`object`) - Move Count (Integer, String)
    - **move_interval** (`object`) - Move Interval (Integer, String)
    - **reset_freeze_count_interval** (`object`) - Reset Freeze Count Interval (Integer, String)
    - **retry_count** (`object`) - Retry Count (Integer, String, String)
  - **ipv6** (`object`) - IPv6 (Object)

Elements:
- disable
- freeze_time
- move_count
- move_interval
- reset_freeze_count_interval
- retry_coun...
    - **disable** (`boolean`) - Disable (Boolean)
    - **freeze_time** (`object`) - Freeze Time (Integer, String)
    - **move_count** (`object`) - Move Count (Integer, String)
    - **move_interval** (`object`) - Move Interval (Integer, String)
    - **reset_freeze_count_interval** (`object`) - Reset Freeze Count Interval (Integer, String)
    - **retry_count** (`object`) - Retry Count (Integer, String, String)
- **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- type_one_auto_generation_disable
  - **type_one_auto_generation_disable** (`boolean`) - Type One Auto Generation Disable (Boolean)
- **evis** (`array`) - Evis (List - Object)

Elements:
- id (required)
- advertise_mac
- bgp
- control_word_disable
- description
- etree
- loa...
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **advertise_mac** (`boolean`) - Advertise MAC (Boolean)
  - **bgp** (`object`) - BGP (Object)

Elements:
- export_route_policy
- route_target_exports
- import_route_policy
- route_target_imports
- rd
    - **export_route_policy** (`object`) - Export Route Policy (String, String)
    - **route_target_exports** (`array`) - Route Target Exports (List - String)
    - **import_route_policy** (`object`) - Import Route Policy (String, String)
    - **route_target_imports** (`array`) - Route Target Imports (List - String)
    - **rd** (`object`) - Rd (String, String)
  - **control_word_disable** (`boolean`) - Control Word Disable (Boolean)
  - **description** (`object`) - Description (String, String)
  - **etree** (`boolean`) - Etree (Boolean)
  - **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- enabled
- flow_label_static
    - **enabled** (`boolean`) - Enabled (Boolean)
    - **flow_label_static** (`boolean`) - Flow Label Static (Boolean)
  - **unknown_unicast_suppression** (`boolean`) - Unknown Unicast Suppression (Boolean)
- **groups** (`array`) - Groups (List - Object)

Elements:
- id (required)
- core_interfaces
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **core_interfaces** (`array`) - Core Interfaces (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
- **mtu_match** (`object`) - MTU Match (String, String)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- access_signal_bundle_down
- core_isolation_group
- ethernet_se...
  - **name** (`object`) **(required)** - Name (String, String)
  - **access_signal_bundle_down** (`boolean`) - Access Signal Bundle Down (Boolean)
  - **core_isolation_group** (`object`) - Core Isolation Group (Integer, String)
  - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- convergence
- esi_zero
- force_single_homed
- load_balancing_mode
...
    - **route_target** (`object`) - Route Target (String, String)
    - **convergence** (`object`) - Convergence (Object)

Elements:
- mac_mobility
- nexthop_tracking
- reroute
      - **mac_mobility** (`boolean`) - MAC Mobility (Boolean)
      - **nexthop_tracking** (`boolean`) - Nexthop Tracking (Boolean)
      - **reroute** (`boolean`) - Reroute (Boolean)
    - **esi_zero** (`object`) - Esi Zero (String, String)
    - **force_single_homed** (`boolean`) - Force Single Homed (Boolean)
    - **load_balancing_mode** (`object`) - Load Balancing Mode (String, String)
    - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
    - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
      - **primary** (`object`) - Primary (String, String)
      - **secondary** (`object`) - Secondary (String, String)
    - **service_carving_multicast** (`object`) - Service Carving Multicast (Object)

Elements:
- hrw_g
- hrw_s_g
      - **hrw_g** (`boolean`) - Hrw G (Boolean)
      - **hrw_s_g** (`boolean`) - Hrw S G (Boolean)
    - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
      - **access_driven** (`boolean`) - Access Driven (Boolean)
      - **weight** (`object`) - Weight (Integer, String)
  - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
    - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
    - **carving** (`object`) - Carving (Integer, String)
    - **peering** (`object`) - Peering (Integer, String)
    - **recovery** (`object`) - Recovery (Integer, String)
- **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- flow_label_static
  - **flow_label_static** (`boolean`) - Flow Label Static (Boolean)
- **logging_df_election** (`boolean`) - Logging Df Election (Boolean)
- **source_interface** (`object`) - Source Interface (String, String)
- **srv6** (`object`) - Srv6 (Object)

Elements:
- enabled
- locators
- usid_allocation_wide_local_id_block
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **locators** (`array`) - Locators (List - Object)

Elements:
- name (required)
- usid_allocation_wide_local_id_block
    - **name** (`object`) **(required)** - Name (String, String)
    - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
  - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
- **staggered_bringup_timer** (`object`) - Staggered Bringup Timer (Integer, String)
- **startup_cost_in** (`object`) - Startup Cost In (Integer, String)
- **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- backup_replacement_delay
- carving
- mac_postpone
- peering
- recovery
  - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
  - **backup_replacement_delay** (`object`) - Backup Replacement Delay (Integer, String)
  - **carving** (`object`) - Carving (Integer, String)
  - **mac_postpone** (`object`) - MAC Postpone (Integer, String)
  - **peering** (`object`) - Peering (Integer, String)
  - **recovery** (`object`) - Recovery (Integer, String)
- **transmit_mtu** (`object`) - Transmit MTU (String, String)
- **virtual** (`object`) - Virtual (Object)

Elements:
- access_evi
- neighbors
- vfis
  - **access_evi** (`object`) - Access Evi (Object)

Elements:
- ethernet_segment
    - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
      - **route_target** (`object`) - Route Target (String, String)
      - **esi_zero** (`object`) - Esi Zero (String, String)
  - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- pw_id (required)
- ethernet_segment
- timers
    - **address** (`object`) **(required)** - Address (String, String)
    - **pw_id** (`object`) **(required)** - Pw ID (Integer, String)
    - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
- service_carving_hrw
- service_carving_manual
- service_...
      - **route_target** (`object`) - Route Target (String, String)
      - **esi_zero** (`object`) - Esi Zero (String, String)
      - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
      - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
        - **primary** (`object`) - Primary (String, String)
        - **secondary** (`object`) - Secondary (String, String)
      - **service_carving_multicast** (`object`) - Service Carving Multicast (Object)

Elements:
- hrw_g
- hrw_s_g
        - **hrw_g** (`boolean`) - Hrw G (Boolean)
        - **hrw_s_g** (`boolean`) - Hrw S G (Boolean)
      - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
        - **access_driven** (`boolean`) - Access Driven (Boolean)
        - **weight** (`object`) - Weight (Integer, String)
    - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
      - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
      - **carving** (`object`) - Carving (Integer, String)
      - **peering** (`object`) - Peering (Integer, String)
      - **recovery** (`object`) - Recovery (Integer, String)
  - **vfis** (`array`) - Vfis (List - Object)

Elements:
- name (required)
- ethernet_segment
- timers
    - **name** (`object`) **(required)** - Name (String, String)
    - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
- service_carving_hrw
- service_carving_manual
- service_...
      - **route_target** (`object`) - Route Target (String, String)
      - **esi_zero** (`object`) - Esi Zero (String, String)
      - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
      - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
        - **primary** (`object`) - Primary (String, String)
        - **secondary** (`object`) - Secondary (String, String)
      - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
        - **access_driven** (`boolean`) - Access Driven (Boolean)
        - **weight** (`object`) - Weight (Integer, String)
    - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
      - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
      - **carving** (`object`) - Carving (Integer, String)
      - **peering** (`object`) - Peering (Integer, String)
      - **recovery** (`object`) - Recovery (Integer, String)