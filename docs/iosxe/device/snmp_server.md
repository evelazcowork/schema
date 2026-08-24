# IOSXE: snmp_server

SNMP Server (Object)

Elements:
- groups
- users
- chassis_id
- contact
- ifindex_persist
- location
- packet_size
- queue_length
- enable_logging_getop
- enable_logging_setop
- enable_informs
- enable_traps
- hosts
- system_shutdown
- source_interface_informs_type
- source_interface_informs_id
- source_interface_traps_type
- source_interface_traps_id
- traps
- snmp_communities
- contexts
- views

## Attributes

- **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- v3_security_levels
  - **name** (`string`) **(required)** - Name (String)
  - **v3_security_levels** (`array`) - V3 Security Levels (List - Object)

Elements:
- security_level (required)
- context_node
- match_node
- read_node
- writ...
    - **security_level** (`string`) **(required)** - Security Level (String)
    - **context_node** (`string`) - Context Node (String)
    - **match_node** (`object`) - Match Node (String, String)
    - **read_node** (`string`) - Read Node (String)
    - **write_node** (`string`) - Write Node (String)
    - **notify_node** (`string`) - Notify Node (String)
    - **access_ipv6_acl** (`string`) - Access IPv6 ACL (String)
    - **access_standard_acl** (`object`) - Access Standard ACL (Integer, String)
    - **access_acl_name** (`string`) - Access ACL Name (String)
- **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- group (required)
- v3_authentication (required)
  - **name** (`string`) **(required)** - Name (String)
  - **group** (`string`) **(required)** - Group (String)
  - **v3_authentication** (`object`) **(required)** - V3 Authentication (Object)

Elements:
- algorithm (required)
- password (required)
- access
- privacy
    - **algorithm** (`object`) **(required)** - Algorithm (String, String)
    - **password** (`string`) **(required)** - Password (String)
    - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
      - **ipv6_acl** (`string`) - IPv6 ACL (String)
      - **standard_acl** (`object`) - Standard ACL (Integer, String)
      - **acl_name** (`string`) - ACL Name (String)
    - **privacy** (`object`) - Privacy (Object)

Elements:
- aes
- des
- des3
      - **aes** (`object`) - Aes (Object)

Elements:
- enable
- algorithm
- password
- access
        - **enable** (`boolean`) - Enable (Boolean)
        - **algorithm** (`object`) - Algorithm (String, String)
        - **password** (`string`) - Password (String)
        - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **ipv6_acl** (`string`) - IPv6 ACL (String)
          - **standard_acl** (`object`) - Standard ACL (Integer, String)
          - **acl_name** (`string`) - ACL Name (String)
      - **des** (`object`) - Des (Object)

Elements:
- enable
- password
- access
        - **enable** (`boolean`) - Enable (Boolean)
        - **password** (`string`) - Password (String)
        - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **ipv6_acl** (`string`) - IPv6 ACL (String)
          - **standard_acl** (`object`) - Standard ACL (Integer, String)
          - **acl_name** (`string`) - ACL Name (String)
      - **des3** (`object`) - Des3 (Object)

Elements:
- enable
- password
- access
        - **enable** (`boolean`) - Enable (Boolean)
        - **password** (`string`) - Password (String)
        - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **ipv6_acl** (`string`) - IPv6 ACL (String)
          - **standard_acl** (`object`) - Standard ACL (Integer, String)
          - **acl_name** (`string`) - ACL Name (String)
- **chassis_id** (`string`) - Chassis ID (String)
- **contact** (`string`) - Contact (String)
- **ifindex_persist** (`boolean`) - Ifindex Persist (Boolean)
- **location** (`string`) - Location (String)
- **packet_size** (`object`) - Packet Size (Integer, String)
- **queue_length** (`object`) - Queue Length (Integer, String)
- **enable_logging_getop** (`boolean`) - Enable Logging Getop (Boolean)
- **enable_logging_setop** (`boolean`) - Enable Logging Setop (Boolean)
- **enable_informs** (`boolean`) - Enable Informs (Boolean)
- **enable_traps** (`boolean`) - Enable Traps (Boolean)
- **hosts** (`array`) - Hosts (List - Object)

Elements:
- ip (required)
- vrf
- community
- user
- version
- encryption
- security_level
  - **ip** (`object`) **(required)** - IP (String, String)
  - **vrf** (`string`) - VRF (String)
  - **community** (`string`) - Community (String)
  - **user** (`string`) - User (String)
  - **version** (`object`) - Version (String, String)
  - **encryption** (`object`) - Encryption (String, String)
  - **security_level** (`object`) - Security Level (String, String)
- **system_shutdown** (`boolean`) - System Shutdown (Boolean)
- **source_interface_informs_type** (`object`) - Source Interface Informs Type (String, String)
- **source_interface_informs_id** (`string`) - Source Interface Informs ID (String)
- **source_interface_traps_type** (`object`) - Source Interface Traps Type (String, String)
- **source_interface_traps_id** (`string`) - Source Interface Traps ID (String)
- **traps** (`object`) - Traps (Object)

Elements:
- snmp_authentication
- snmp_coldstart
- snmp_linkdown
- snmp_linkup
- snmp_warmstart
- flowmo...
  - **snmp_authentication** (`boolean`) - SNMP Authentication (Boolean)
  - **snmp_coldstart** (`boolean`) - SNMP Coldstart (Boolean)
  - **snmp_linkdown** (`boolean`) - SNMP Linkdown (Boolean)
  - **snmp_linkup** (`boolean`) - SNMP Linkup (Boolean)
  - **snmp_warmstart** (`boolean`) - SNMP Warmstart (Boolean)
  - **flowmon** (`boolean`) - Flowmon (Boolean)
  - **entity_perf_throughput_notif** (`boolean`) - Entity Perf Throughput Notif (Boolean)
  - **call_home_message_send_fail** (`boolean`) - Call Home Message Send Fail (Boolean)
  - **call_home_server_fail** (`boolean`) - Call Home Server Fail (Boolean)
  - **tty** (`boolean`) - Tty (Boolean)
  - **ospfv3_config_state_change** (`boolean`) - Ospfv3 Config State Change (Boolean)
  - **ospfv3_config_errors** (`boolean`) - Ospfv3 Config Errors (Boolean)
  - **ospf_config_retransmit** (`boolean`) - OSPF Config Retransmit (Boolean)
  - **ospf_config_lsa** (`boolean`) - OSPF Config LSA (Boolean)
  - **ospf_nssa_trans_change** (`boolean`) - OSPF Nssa Trans Change (Boolean)
  - **ospf_shamlink_interface** (`boolean`) - OSPF Shamlink Interface (Boolean)
  - **ospf_shamlink_neighbor** (`boolean`) - OSPF Shamlink Neighbor (Boolean)
  - **ospf_errors_enable** (`boolean`) - OSPF Errors Enable (Boolean)
  - **ospf_retransmit_enable** (`boolean`) - OSPF Retransmit Enable (Boolean)
  - **ospf_lsa_enable** (`boolean`) - OSPF LSA Enable (Boolean)
  - **eigrp** (`boolean`) - Eigrp (Boolean)
  - **auth_framework_sec_violation** (`boolean`) - Auth Framework Sec Violation (Boolean)
  - **rep** (`boolean`) - Rep (Boolean)
  - **vtp** (`boolean`) - Vtp (Boolean)
  - **vlancreate** (`boolean`) - Vlancreate (Boolean)
  - **vlandelete** (`boolean`) - Vlandelete (Boolean)
  - **port_security** (`boolean`) - Port Security (Boolean)
  - **license** (`boolean`) - License (Boolean)
  - **smart_license** (`boolean`) - Smart License (Boolean)
  - **cpu_threshold** (`boolean`) - Cpu Threshold (Boolean)
  - **memory_bufferpeak** (`boolean`) - Memory Bufferpeak (Boolean)
  - **stackwise** (`boolean`) - Stackwise (Boolean)
  - **udld_link_fail_rpt** (`boolean`) - Udld Link Fail Rpt (Boolean)
  - **udld_status_change** (`boolean`) - Udld Status Change (Boolean)
  - **fru_ctrl** (`boolean`) - Fru Ctrl (Boolean)
  - **flash_insertion** (`boolean`) - Flash Insertion (Boolean)
  - **flash_removal** (`boolean`) - Flash Removal (Boolean)
  - **flash_lowspace** (`boolean`) - Flash Lowspace (Boolean)
  - **energywise** (`boolean`) - Energywise (Boolean)
  - **power_ethernet_group** (`boolean`) - Power Ethernet Group (Boolean)
  - **power_ethernet_police** (`boolean`) - Power Ethernet Police (Boolean)
  - **entity** (`boolean`) - Entity (Boolean)
  - **pw_vc** (`boolean`) - Pw Vc (Boolean)
  - **envmon** (`boolean`) - Envmon (Boolean)
  - **cef_resource_failure** (`boolean`) - Cef Resource Failure (Boolean)
  - **cef_peer_state_change** (`boolean`) - Cef Peer State Change (Boolean)
  - **cef_peer_fib_state_change** (`boolean`) - Cef Peer Fib State Change (Boolean)
  - **cef_inconsistency** (`boolean`) - Cef Inconsistency (Boolean)
  - **isis** (`boolean`) - ISIS (Boolean)
  - **ipsla** (`boolean`) - Ipsla (Boolean)
  - **bgp** (`boolean`) - BGP (Boolean)
  - **cbgp2** (`boolean`) - Cbgp2 (Boolean)
  - **entity_diag_boot_up_fail** (`boolean`) - Entity Diag Boot Up Fail (Boolean)
  - **entity_diag_hm_test_recover** (`boolean`) - Entity Diag Hm Test Recover (Boolean)
  - **entity_diag_hm_thresh_reached** (`boolean`) - Entity Diag Hm Thresh Reached (Boolean)
  - **entity_diag_scheduled_test_fail** (`boolean`) - Entity Diag Scheduled Test Fail (Boolean)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **ike_policy_add** (`boolean`) - Ike Policy Add (Boolean)
  - **ike_policy_delete** (`boolean`) - Ike Policy Delete (Boolean)
  - **ike_tunnel_start** (`boolean`) - Ike Tunnel Start (Boolean)
  - **ike_tunnel_stop** (`boolean`) - Ike Tunnel Stop (Boolean)
  - **ipsec_cryptomap_add** (`boolean`) - Ipsec Cryptomap Add (Boolean)
  - **ipsec_cryptomap_attach** (`boolean`) - Ipsec Cryptomap Attach (Boolean)
  - **ipsec_cryptomap_delete** (`boolean`) - Ipsec Cryptomap Delete (Boolean)
  - **ipsec_cryptomap_detach** (`boolean`) - Ipsec Cryptomap Detach (Boolean)
  - **ipsec_tunnel_start** (`boolean`) - Ipsec Tunnel Start (Boolean)
  - **ipsec_tunnel_stop** (`boolean`) - Ipsec Tunnel Stop (Boolean)
  - **ipsec_too_many_sas** (`boolean`) - Ipsec Too Many Sas (Boolean)
  - **config_copy** (`boolean`) - Config Copy (Boolean)
  - **config** (`boolean`) - Config (Boolean)
  - **config_ctid** (`boolean`) - Config Ctid (Boolean)
  - **dhcp** (`boolean`) - DHCP (Boolean)
  - **event_manager** (`boolean`) - Event Manager (Boolean)
  - **hsrp** (`boolean`) - Hsrp (Boolean)
  - **ip_multicast** (`boolean`) - IP Multicast (Boolean)
  - **msdp** (`boolean`) - Msdp (Boolean)
  - **ospf_config_state_change** (`boolean`) - OSPF Config State Change (Boolean)
  - **ospf_config_errors** (`boolean`) - OSPF Config Errors (Boolean)
  - **pim_invalid_pim_message** (`boolean`) - Pim Invalid Pim Message (Boolean)
  - **pim_neighbor_change** (`boolean`) - Pim Neighbor Change (Boolean)
  - **pim_rp_mapping_change** (`boolean`) - Pim Rp Mapping Change (Boolean)
  - **bridge_newroot** (`boolean`) - Bridge Newroot (Boolean)
  - **bridge_topologychange** (`boolean`) - Bridge Topologychange (Boolean)
  - **stpx_inconsistency** (`boolean`) - Stpx Inconsistency (Boolean)
  - **stpx_root_inconsistency** (`boolean`) - Stpx Root Inconsistency (Boolean)
  - **stpx_loop_inconsistency** (`boolean`) - Stpx Loop Inconsistency (Boolean)
  - **syslog** (`boolean`) - Syslog (Boolean)
  - **bgp_cbgp2** (`boolean`) - BGP Cbgp2 (Boolean)
  - **nhrp_nhs** (`boolean`) - Nhrp Nhs (Boolean)
  - **nhrp_nhc** (`boolean`) - Nhrp Nhc (Boolean)
  - **nhrp_nhp** (`boolean`) - Nhrp Nhp (Boolean)
  - **nhrp_quota_exceeded** (`boolean`) - Nhrp Quota Exceeded (Boolean)
  - **mpls_traffic_eng** (`boolean`) - Mpls Traffic Eng (Boolean)
  - **mpls_vpn** (`boolean`) - Mpls VPN (Boolean)
  - **mpls_rfc_ldp** (`boolean`) - Mpls Rfc Ldp (Boolean)
  - **mpls_ldp** (`boolean`) - Mpls Ldp (Boolean)
  - **fast_reroute_protected** (`boolean`) - Fast Reroute Protected (Boolean)
  - **local_auth** (`boolean`) - Local Auth (Boolean)
  - **vlan_membership** (`boolean`) - Vlan Membership (Boolean)
  - **errdisable** (`boolean`) - Errdisable (Boolean)
  - **rf** (`boolean`) - Rf (Boolean)
  - **transceiver_all** (`boolean`) - Transceiver All (Boolean)
  - **bulkstat_collection** (`boolean`) - Bulkstat Collection (Boolean)
  - **bulkstat_transfer** (`boolean`) - Bulkstat Transfer (Boolean)
  - **mac_notification_change** (`boolean`) - MAC Notification Change (Boolean)
  - **mac_notification_move** (`boolean`) - MAC Notification Move (Boolean)
  - **mac_notification_threshold** (`boolean`) - MAC Notification Threshold (Boolean)
  - **vrfmib_vrf_up** (`boolean`) - VRFmib VRF Up (Boolean)
  - **vrfmib_vrf_down** (`boolean`) - VRFmib VRF Down (Boolean)
  - **vrfmib_vnet_trunk_up** (`boolean`) - Vrfmib Vnet Trunk Up (Boolean)
  - **vrfmib_vnet_trunk_down** (`boolean`) - Vrfmib Vnet Trunk Down (Boolean)
  - **aaa_server** (`boolean`) - AAA Server (Boolean)
  - **adslline** (`boolean`) - Adslline (Boolean)
  - **alarm_type** (`string`) - Alarm Type (String)
  - **casa** (`boolean`) - Casa (Boolean)
  - **cnpd** (`boolean`) - Cnpd (Boolean)
  - **dial** (`boolean`) - Dial (Boolean)
  - **dlsw** (`boolean`) - Dlsw (Boolean)
  - **ds1** (`boolean`) - Ds1 (Boolean)
  - **dsp_card_status** (`boolean`) - Dsp Card Status (Boolean)
  - **dsp_oper_state** (`boolean`) - Dsp Oper State (Boolean)
  - **ether_oam** (`boolean`) - Ether Oam (Boolean)
  - **ethernet_cfm_alarm** (`boolean`) - Ethernet Cfm Alarm (Boolean)
  - **ethernet_cfm_cc_config** (`boolean`) - Ethernet Cfm Cc Config (Boolean)
  - **ethernet_cfm_cc_cross_connect** (`boolean`) - Ethernet Cfm Cc Cross Connect (Boolean)
  - **ethernet_cfm_cc_loop** (`boolean`) - Ethernet Cfm Cc Loop (Boolean)
  - **ethernet_cfm_cc_mep_down** (`boolean`) - Ethernet Cfm Cc Mep Down (Boolean)
  - **ethernet_cfm_cc_mep_up** (`boolean`) - Ethernet Cfm Cc Mep Up (Boolean)
  - **ethernet_cfm_crosscheck_mep_missing** (`boolean`) - Ethernet Cfm Crosscheck Mep Missing (Boolean)
  - **ethernet_cfm_crosscheck_mep_unknown** (`boolean`) - Ethernet Cfm Crosscheck Mep Unknown (Boolean)
  - **ethernet_cfm_crosscheck_service_up** (`boolean`) - Ethernet Cfm Crosscheck Service Up (Boolean)
  - **ethernet_evc_create** (`boolean`) - Ethernet Evc Create (Boolean)
  - **ethernet_evc_delete** (`boolean`) - Ethernet Evc Delete (Boolean)
  - **ethernet_evc_status** (`boolean`) - Ethernet Evc Status (Boolean)
  - **firewall_serverstatus** (`boolean`) - Firewall Serverstatus (Boolean)
  - **frame_relay_config_bundle_mismatch** (`boolean`) - Frame Relay Config Bundle Mismatch (Boolean)
  - **frame_relay_config_only** (`boolean`) - Frame Relay Config Only (Boolean)
  - **frame_relay_config_subif_configs** (`boolean`) - Frame Relay Config Subif Configs (Boolean)
  - **frame_relay_multilink_bundle_mismatch** (`boolean`) - Frame Relay Multilink Bundle Mismatch (Boolean)
  - **frame_relay_subif_count** (`object`) - Frame Relay Subif Count (Integer, String)
  - **frame_relay_subif_interval** (`object`) - Frame Relay Subif Interval (Integer, String)
  - **ip_local_pool** (`boolean`) - IP Local Pool (Boolean)
  - **isdn_call_information** (`boolean`) - Isdn Call Information (Boolean)
  - **isdn_chan_not_avail** (`boolean`) - Isdn Chan Not Avail (Boolean)
  - **isdn_ietf** (`boolean`) - Isdn Ietf (Boolean)
  - **isdn_layer2** (`boolean`) - Isdn Layer2 (Boolean)
  - **l2tun_pseudowire_status** (`boolean`) - L2Tun Pseudowire Status (Boolean)
  - **l2tun_session** (`boolean`) - L2Tun Session (Boolean)
  - **l2tun_tunnel** (`boolean`) - L2Tun Tunnel (Boolean)
  - **lisp** (`boolean`) - Lisp (Boolean)
  - **mpls** (`boolean`) - Mpls (Boolean)
  - **mpls_rfc** (`boolean`) - Mpls Rfc (Boolean)
  - **mvpn** (`boolean`) - Mvpn (Boolean)
  - **pfr** (`boolean`) - Pfr (Boolean)
  - **pimstdmib_interface_election** (`boolean`) - Pimstdmib Interface Election (Boolean)
  - **pimstdmib_invalid_join_prune** (`boolean`) - Pimstdmib Invalid Join Prune (Boolean)
  - **pimstdmib_invalid_register** (`boolean`) - Pimstdmib Invalid Register (Boolean)
  - **pimstdmib_neighbor_loss** (`boolean`) - Pimstdmib Neighbor Loss (Boolean)
  - **pimstdmib_rp_mapping_change** (`boolean`) - Pimstdmib Rp Mapping Change (Boolean)
  - **pki** (`boolean`) - PKI (Boolean)
  - **pppoe** (`boolean`) - Pppoe (Boolean)
  - **resource_policy** (`boolean`) - Resource Policy (Boolean)
  - **rsvp** (`boolean`) - Rsvp (Boolean)
  - **sonet** (`boolean`) - Sonet (Boolean)
  - **srp** (`boolean`) - Srp (Boolean)
  - **vdsl2line** (`boolean`) - Vdsl2Line (Boolean)
  - **voice** (`boolean`) - Voice (Boolean)
  - **vrrp** (`boolean`) - Vrrp (Boolean)
  - **entity_qfp_mem_res_thresh** (`boolean`) - Entity Qfp Mem Res Thresh (Boolean)
  - **entity_qfp_throughput_notif** (`boolean`) - Entity Qfp Throughput Notif (Boolean)
  - **entity_sensor** (`boolean`) - Entity Sensor (Boolean)
  - **entity_state** (`boolean`) - Entity State (Boolean)
- **snmp_communities** (`array`) - SNMP Communities (List - Object)

Elements:
- name (required)
- view
- permission
- ipv6_acl
- ipv4_acl
  - **name** (`string`) **(required)** - Name (String)
  - **view** (`string`) - View (String)
  - **permission** (`object`) - Permission (String, String)
  - **ipv6_acl** (`string`) - IPv6 ACL (String)
  - **ipv4_acl** (`string`) - Ipv4 ACL (String)
- **contexts** (`object`) - Contexts (Array, String)
- **views** (`array`) - Views (List - Object)

Elements:
- name (required)
- mib (required)
- scope
  - **name** (`string`) **(required)** - Name (String)
  - **mib** (`string`) **(required)** - Mib (String)
  - **scope** (`object`) - Scope (String, String)