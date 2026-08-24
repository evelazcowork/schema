# IOSXR: snmp_server

SNMP Server (Object)

Elements:
- communities
- contact
- groups
- hosts
- location
- chassis_id
- packetsize
- trap_timeout
- queue_length
- throttle_time
- overload_control
- overload_throttle_rate
- trap_source
- trap_source_ipv4
- trap_source_ipv6
- trap_source_port
- trap_throttle_time
- trap_authentication_vrf_disable
- trap_delay_timer
- ipv4_dscp
- ipv6_dscp
- drop_unknown_user
- drop_report_acl_ipv4
- drop_report_acl_ipv6
- engine_ids
- interfaces
- mibs
- oid_poll_stats
- timeouts_subagent
- timeouts_duplicate
- timeouts_in_qdrop
- timeouts_threshold
- timeouts_pdu_stats
- logging_threshold_oid_processing
- logging_threshold_pdu_processing
- inform_retries
- inform_timeout
- inform_pending
- traps
- users
- views
- vrfs

## Attributes

- **communities** (`array`) - Communities (List - Object)

Elements:
- name (required)
- ipv4_acl
- ipv6_acl
- ro
- rw
- sdrowner
- systemowner
- view
  - **name** (`object`) **(required)** - Name (String, String)
  - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
  - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
  - **ro** (`boolean`) - Ro (Boolean)
  - **rw** (`boolean`) - Rw (Boolean)
  - **sdrowner** (`boolean`) - Sdrowner (Boolean)
  - **systemowner** (`boolean`) - Systemowner (Boolean)
  - **view** (`object`) - View (String, String)
- **contact** (`object`) - Contact (String, String)
- **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- version (required)
- v3_security_level
- read_view
- write_view
- ...
  - **name** (`object`) **(required)** - Name (String, String)
  - **version** (`object`) **(required)** - Version (String, String)
  - **v3_security_level** (`object`) - V3 Security Level (String, String)
  - **read_view** (`object`) - Read View (String, String)
  - **write_view** (`object`) - Write View (String, String)
  - **notify_view** (`object`) - Notify View (String, String)
  - **context** (`object`) - Context (String, String)
  - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
  - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
- **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- informs
- traps
  - **address** (`object`) **(required)** - Address (String, String)
  - **informs** (`array`) - Informs (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
-...
    - **community** (`object`) **(required)** - Community (String, String)
    - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
    - **version** (`object`) **(required)** - Version (String, String)
    - **udp_port** (`object`) - Udp Port (Integer, String)
    - **v3_security_level** (`object`) - V3 Security Level (String, String)
  - **traps** (`array`) - Traps (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
- v...
    - **community** (`object`) **(required)** - Community (String, String)
    - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
    - **version** (`object`) **(required)** - Version (String, String)
    - **udp_port** (`object`) - Udp Port (Integer, String)
    - **v3_security_level** (`object`) - V3 Security Level (String, String)
- **location** (`object`) - Location (String, String)
- **chassis_id** (`object`) - Chassis ID (String, String)
- **packetsize** (`object`) - Packetsize (Integer, String)
- **trap_timeout** (`object`) - Trap Timeout (Integer, String)
- **queue_length** (`object`) - Queue Length (Integer, String)
- **throttle_time** (`object`) - Throttle Time (Integer, String)
- **overload_control** (`object`) - Overload Control (Integer, String)
- **overload_throttle_rate** (`object`) - Overload Throttle Rate (Integer, String)
- **trap_source** (`object`) - Trap Source (String, String)
- **trap_source_ipv4** (`object`) - Trap Source Ipv4 (String, String)
- **trap_source_ipv6** (`object`) - Trap Source IPv6 (String, String)
- **trap_source_port** (`object`) - Trap Source Port (Integer, String)
- **trap_throttle_time** (`object`) - Trap Throttle Time (Integer, String)
- **trap_authentication_vrf_disable** (`boolean`) - Trap Authentication VRF Disable (Boolean)
- **trap_delay_timer** (`object`) - Trap Delay Timer (Integer, String)
- **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
- **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
- **drop_unknown_user** (`boolean`) - Drop Unknown User (Boolean)
- **drop_report_acl_ipv4** (`object`) - Drop Report ACL Ipv4 (String, String)
- **drop_report_acl_ipv6** (`object`) - Drop Report ACL IPv6 (String, String)
- **engine_ids** (`object`) - Engine Ids (Object)

Elements:
- local
- remote
  - **local** (`object`) - Local (String, String)
  - **remote** (`array`) - Remote (List - Object)

Elements:
- address (required)
- id (required)
- udp_port (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **id** (`object`) **(required)** - ID (String, String)
    - **udp_port** (`object`) **(required)** - Udp Port (Integer, String)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- notification_linkupdown_enable
- notification_linkupdown_disab...
  - **name** (`object`) **(required)** - Name (String, String)
  - **notification_linkupdown_enable** (`boolean`) - Notification Linkupdown Enable (Boolean)
  - **notification_linkupdown_disable** (`boolean`) - Notification Linkupdown Disable (Boolean)
  - **index_persistence** (`boolean`) - Index Persistence (Boolean)
- **mibs** (`object`) - Mibs (Object)

Elements:
- cbqosmib_cache
- cbqosmib_cache_refresh_time
- cbqosmib_cache_service_policy_count
- cbqosmib...
  - **cbqosmib_cache** (`boolean`) - Cbqosmib Cache (Boolean)
  - **cbqosmib_cache_refresh_time** (`object`) - Cbqosmib Cache Refresh Time (Integer, String)
  - **cbqosmib_cache_service_policy_count** (`object`) - Cbqosmib Cache Service Policy Count (Integer, String)
  - **cbqosmib_persist** (`boolean`) - Cbqosmib Persist (Boolean)
  - **cbqosmib_member_stats** (`boolean`) - Cbqosmib Member Stats (Boolean)
  - **ifindex_persist** (`boolean`) - Ifindex Persist (Boolean)
  - **trap_link_ietf** (`boolean`) - Trap Link Ietf (Boolean)
  - **ifmib_ifalias_long** (`boolean`) - Ifmib Ifalias Long (Boolean)
  - **ifmib_stats_cache** (`boolean`) - Ifmib Stats Cache (Boolean)
  - **ifmib_ipsubscriber** (`boolean`) - Ifmib Ipsubscriber (Boolean)
  - **ifmib_internal_cache_max_duration** (`object`) - Ifmib Internal Cache Max Duration (Integer, String)
  - **rfmib_entphyindex** (`boolean`) - Rfmib Entphyindex (Boolean)
  - **sensormib_cache** (`boolean`) - Sensormib Cache (Boolean)
  - **mplstemib_cache_timers_garbage_collect** (`object`) - Mplstemib Cache Timers Garbage Collect (Integer, String)
  - **mplstemib_cache_timers_refresh** (`object`) - Mplstemib Cache Timers Refresh (Integer, String)
  - **mplsp2mpmib_cache_timer** (`object`) - Mplsp2Mpmib Cache Timer (Integer, String)
  - **frrmib_cache_timer** (`object`) - Frrmib Cache Timer (Integer, String)
  - **cmplsteextmib_cache_timer** (`object`) - Cmplsteextmib Cache Timer (Integer, String)
  - **cmplsteextstdmib_cache_timer** (`object`) - Cmplsteextstdmib Cache Timer (Integer, String)
  - **mroutemib_send_all_vrf** (`boolean`) - Mroutemib Send All VRF (Boolean)
  - **notification_log_mib_default** (`boolean`) - Notification Log Mib Default (Boolean)
  - **notification_log_mib_global_age_out** (`object`) - Notification Log Mib Global Age Out (Integer, String)
  - **notification_log_mib_global_size** (`object`) - Notification Log Mib Global Size (Integer, String)
  - **notification_log_mib_disable** (`boolean`) - Notification Log Mib Disable (Boolean)
  - **notification_log_mib_size** (`object`) - Notification Log Mib Size (Integer, String)
  - **entityindex_persist** (`boolean`) - Entityindex Persist (Boolean)
- **oid_poll_stats** (`boolean`) - Oid Poll Stats (Boolean)
- **timeouts_subagent** (`object`) - Timeouts Subagent (Integer, String)
- **timeouts_duplicate** (`object`) - Timeouts Duplicate (Integer, String)
- **timeouts_in_qdrop** (`object`) - Timeouts In Qdrop (Integer, String)
- **timeouts_threshold** (`object`) - Timeouts Threshold (Integer, String)
- **timeouts_pdu_stats** (`object`) - Timeouts Pdu Stats (Integer, String)
- **logging_threshold_oid_processing** (`object`) - Logging Threshold Oid Processing (Integer, String)
- **logging_threshold_pdu_processing** (`object`) - Logging Threshold Pdu Processing (Integer, String)
- **inform_retries** (`object`) - Inform Retries (Integer, String)
- **inform_timeout** (`object`) - Inform Timeout (Integer, String)
- **inform_pending** (`object`) - Inform Pending (Integer, String)
- **traps** (`object`) - Traps (Object)

Elements:
- snmp_authentication
- snmp_coldstart
- snmp_warmstart
- snmp_linkup
- snmp_linkdown
- snmp_a...
  - **snmp_authentication** (`boolean`) - SNMP Authentication (Boolean)
  - **snmp_coldstart** (`boolean`) - SNMP Coldstart (Boolean)
  - **snmp_warmstart** (`boolean`) - SNMP Warmstart (Boolean)
  - **snmp_linkup** (`boolean`) - SNMP Linkup (Boolean)
  - **snmp_linkdown** (`boolean`) - SNMP Linkdown (Boolean)
  - **snmp_all** (`boolean`) - SNMP All (Boolean)
  - **l2vpn_all** (`boolean`) - L2Vpn All (Boolean)
  - **l2vpn_vc_up** (`boolean`) - L2Vpn Vc Up (Boolean)
  - **l2vpn_vc_down** (`boolean`) - L2Vpn Vc Down (Boolean)
  - **l2vpn_cisco** (`boolean`) - L2Vpn Cisco (Boolean)
  - **vpls_all** (`boolean`) - Vpls All (Boolean)
  - **vpls_status** (`boolean`) - Vpls Status (Boolean)
  - **vpls_full_raise** (`boolean`) - Vpls Full Raise (Boolean)
  - **vpls_full_clear** (`boolean`) - Vpls Full Clear (Boolean)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **config** (`boolean`) - Config (Boolean)
  - **cfm** (`boolean`) - Cfm (Boolean)
  - **ethernet_oam_events** (`boolean`) - Ethernet Oam Events (Boolean)
  - **rf** (`boolean`) - Rf (Boolean)
  - **sensor** (`boolean`) - Sensor (Boolean)
  - **mpls_l3vpn_all** (`boolean`) - Mpls L3Vpn All (Boolean)
  - **mpls_l3vpn_vrf_up** (`boolean`) - Mpls L3Vpn VRF Up (Boolean)
  - **mpls_l3vpn_vrf_down** (`boolean`) - Mpls L3Vpn VRF Down (Boolean)
  - **mpls_l3vpn_mid_threshold_exceeded** (`boolean`) - Mpls L3Vpn Mid Threshold Exceeded (Boolean)
  - **mpls_l3vpn_max_threshold_exceeded** (`boolean`) - Mpls L3Vpn Max Threshold Exceeded (Boolean)
  - **mpls_l3vpn_max_threshold_cleared** (`boolean`) - Mpls L3Vpn Max Threshold Cleared (Boolean)
  - **mpls_l3vpn_max_threshold_reissue_notif_time** (`object`) - Mpls L3Vpn Max Threshold Reissue Notif Time (Integer, String)
  - **mpls_traffic_eng_cisco** (`boolean`) - Mpls Traffic Eng Cisco (Boolean)
  - **mpls_traffic_eng_cisco_ext_bringup_fail** (`boolean`) - Mpls Traffic Eng Cisco EXT Bringup Fail (Boolean)
  - **mpls_traffic_eng_cisco_ext_insuff_bw** (`boolean`) - Mpls Traffic Eng Cisco EXT Insuff Bw (Boolean)
  - **mpls_traffic_eng_cisco_ext_preempt** (`boolean`) - Mpls Traffic Eng Cisco EXT Preempt (Boolean)
  - **mpls_traffic_eng_cisco_ext_reroute_pending** (`boolean`) - Mpls Traffic Eng Cisco EXT Reroute Pending (Boolean)
  - **mpls_traffic_eng_cisco_ext_reroute_pending_clear** (`boolean`) - Mpls Traffic Eng Cisco EXT Reroute Pending Clear (Boolean)
  - **mpls_traffic_eng_down** (`boolean`) - Mpls Traffic Eng Down (Boolean)
  - **mpls_traffic_eng_p2mp_down** (`boolean`) - Mpls Traffic Eng P2Mp Down (Boolean)
  - **mpls_traffic_eng_p2mp_up** (`boolean`) - Mpls Traffic Eng P2Mp Up (Boolean)
  - **mpls_traffic_eng_reoptimize** (`boolean`) - Mpls Traffic Eng Reoptimize (Boolean)
  - **mpls_traffic_eng_reroute** (`boolean`) - Mpls Traffic Eng Reroute (Boolean)
  - **mpls_traffic_eng_up** (`boolean`) - Mpls Traffic Eng Up (Boolean)
  - **ntp** (`boolean`) - NTP (Boolean)
  - **bgp_cbgp_two** (`object`) - BGP Cbgp Two (String, String)
  - **bgp_enable** (`object`) - BGP Enable (String, String)
  - **hsrp** (`boolean`) - Hsrp (Boolean)
  - **isis_database_overload** (`boolean`) - ISIS Database Overload (Boolean)
  - **isis_manual_address_drops** (`boolean`) - ISIS Manual Address Drops (Boolean)
  - **isis_corrupted_lsp_detected** (`boolean`) - ISIS Corrupted Lsp Detected (Boolean)
  - **isis_attempt_to_exceed_max_sequence** (`boolean`) - ISIS Attempt To Exceed Max Sequence (Boolean)
  - **isis_id_len_mismatch** (`boolean`) - ISIS ID Len Mismatch (Boolean)
  - **isis_max_area_addresses_mismatch** (`boolean`) - ISIS Max Area Addresses Mismatch (Boolean)
  - **isis_own_lsp_purge** (`boolean`) - ISIS Own Lsp Purge (Boolean)
  - **isis_sequence_number_skip** (`boolean`) - ISIS Sequence Number Skip (Boolean)
  - **isis_authentication_type_failure** (`boolean`) - ISIS Authentication Type Failure (Boolean)
  - **isis_authentication_failure** (`boolean`) - ISIS Authentication Failure (Boolean)
  - **isis_version_skew** (`boolean`) - ISIS Version Skew (Boolean)
  - **isis_area_mismatch** (`boolean`) - ISIS Area Mismatch (Boolean)
  - **isis_rejected_adjacency** (`boolean`) - ISIS Rejected Adjacency (Boolean)
  - **isis_lsp_too_large_to_propagate** (`boolean`) - ISIS Lsp Too Large To Propagate (Boolean)
  - **isis_orig_lsp_buff_size_mismatch** (`boolean`) - ISIS Orig Lsp Buff Size Mismatch (Boolean)
  - **isis_protocols_supported_mismatch** (`boolean`) - ISIS Protocols Supported Mismatch (Boolean)
  - **isis_adjacency_change** (`boolean`) - ISIS Adjacency Change (Boolean)
  - **isis_lsp_error_detected** (`boolean`) - ISIS Lsp Error Detected (Boolean)
  - **isis_all** (`boolean`) - ISIS All (Boolean)
  - **vrrp_events** (`boolean`) - Vrrp Events (Boolean)
  - **alarm** (`boolean`) - Alarm (Boolean)
  - **bridgemib** (`boolean`) - Bridgemib (Boolean)
  - **copy_complete** (`boolean`) - Copy Complete (Boolean)
  - **entity** (`boolean`) - Entity (Boolean)
  - **cisco_entity_ext** (`boolean`) - Cisco Entity EXT (Boolean)
  - **entity_redundancy_all** (`boolean`) - Entity Redundancy All (Boolean)
  - **entity_redundancy_switchover** (`boolean`) - Entity Redundancy Switchover (Boolean)
  - **entity_redundancy_status** (`boolean`) - Entity Redundancy Status (Boolean)
  - **entity_state_switchover** (`boolean`) - Entity State Switchover (Boolean)
  - **entity_state_operstatus** (`boolean`) - Entity State Operstatus (Boolean)
  - **flash_insertion** (`boolean`) - Flash Insertion (Boolean)
  - **flash_removal** (`boolean`) - Flash Removal (Boolean)
  - **fru_ctrl** (`boolean`) - Fru Ctrl (Boolean)
  - **ipsla** (`boolean`) - Ipsla (Boolean)
  - **mpls_ldp_down** (`boolean`) - Mpls Ldp Down (Boolean)
  - **mpls_ldp_up** (`boolean`) - Mpls Ldp Up (Boolean)
  - **mpls_ldp_threshold** (`boolean`) - Mpls Ldp Threshold (Boolean)
  - **pim_neighbor_change** (`boolean`) - Pim Neighbor Change (Boolean)
  - **pim_interface_state_change** (`boolean`) - Pim Interface State Change (Boolean)
  - **pim_invalid_message_received** (`boolean`) - Pim Invalid Message Received (Boolean)
  - **pim_rp_mapping_change** (`boolean`) - Pim Rp Mapping Change (Boolean)
  - **power** (`boolean`) - Power (Boolean)
  - **syslog** (`boolean`) - Syslog (Boolean)
  - **system** (`boolean`) - System (Boolean)
- **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- group (required)
- version (required)
- ipv4_acl
- ipv6_acl
- syste...
  - **name** (`object`) **(required)** - Name (String, String)
  - **group** (`object`) **(required)** - Group (String, String)
  - **version** (`object`) **(required)** - Version (String, String)
  - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
  - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
  - **systemowner** (`boolean`) - Systemowner (Boolean)
  - **v3_authentication** (`object`) - V3 Authentication (Object)

Elements:
- algorithm (required)
- encryption_type
- password (required)
    - **algorithm** (`object`) **(required)** - Algorithm (String, String)
    - **encryption_type** (`object`) - Encryption Type (String, String)
    - **password** (`object`) **(required)** - Password (String, String)
  - **v3_privacy** (`object`) - V3 Privacy (Object)

Elements:
- algorithm (required)
- encryption_type
- password (required)
    - **algorithm** (`object`) **(required)** - Algorithm (String, String)
    - **encryption_type** (`object`) - Encryption Type (String, String)
    - **password** (`object`) **(required)** - Password (String, String)
- **views** (`array`) - Views (List - Object)

Elements:
- name (required)
- mibs
  - **name** (`object`) **(required)** - Name (String, String)
  - **mibs** (`array`) - Mibs (List - Object)

Elements:
- id (required)
- scope (required)
    - **id** (`object`) **(required)** - ID (String, String)
    - **scope** (`object`) **(required)** - Scope (String, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- hosts
- contexts
  - **vrf** (`object`) **(required)** - VRF (String, String)
  - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- informs
- traps
    - **address** (`object`) **(required)** - Address (String, String)
    - **informs** (`array`) - Informs (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
-...
      - **community** (`object`) **(required)** - Community (String, String)
      - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
      - **version** (`object`) **(required)** - Version (String, String)
      - **udp_port** (`object`) - Udp Port (Integer, String, String)
      - **v3_security_level** (`object`) - V3 Security Level (String, String)
    - **traps** (`array`) - Traps (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
- v...
      - **community** (`object`) **(required)** - Community (String, String)
      - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
      - **version** (`object`) **(required)** - Version (String, String)
      - **udp_port** (`object`) - Udp Port (Integer, String, String)
      - **v3_security_level** (`object`) - V3 Security Level (String, String)
  - **contexts** (`array`) - Contexts (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)