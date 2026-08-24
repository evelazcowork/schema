# NXOS: Interface - vlans

_Generated: 2026-08-18 11:22_

Vlans (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- autostate
- bandwidth
- carrier_delay
- delay
- description
- management
- load_interval_counter_1
- load_interval_counter_2
- load_interval_counter_3
- mac_address
- medium
- mtu
- snmp_trap_link_status
- vrf
- ip
- ipv6
- fabric_forwarding_mode
- ospf
- ospfv3
- pim
- isis
- hsrp
- bfd
- service_policy_type_qos_input
- service_policy_type_qos_input_statistics
- nd
- evpn_multisite_dci_tracking
- evpn_multisite_fabric_tracking

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String)
- **interface_groups** (`array`) - Interface Groups (List - String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **autostate** (`boolean`) - Autostate (Boolean)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **carrier_delay** (`object`) - Carrier Delay (Integer, String)
- **delay** (`object`) - Delay (Integer, String)
- **description** (`string`) - Description (String)
- **management** (`boolean`) - Management (Boolean)
- **load_interval_counter_1** (`object`) - Load Interval Counter 1 (Integer, String)
- **load_interval_counter_2** (`object`) - Load Interval Counter 2 (Integer, String)
- **load_interval_counter_3** (`object`) - Load Interval Counter 3 (Integer, String)
- **mac_address** (`object`) - MAC Address (String, String)
- **medium** (`object`) - Medium (String, String)
- **mtu** (`object`) - MTU (Integer, String)
- **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
- **vrf** (`string`) - VRF (String)
- **ip** (`object`) - IP (Object)

Elements:
- address
- tag
- secondary_addresses
- forward
- drop_glean
- unnumbered
- directed_broadcast
- ...
  - **address** (`object`) - Address (String, String)
  - **tag** (`object`) - Tag (Integer, String)
  - **secondary_addresses** (`array`) - Secondary Addresses (List - Object)

Elements:
- address (required)
- tag
    - **address** (`object`) **(required)** - Address (String, String)
    - **tag** (`object`) - Tag (Integer, String)
  - **forward** (`boolean`) - Forward (Boolean)
  - **drop_glean** (`boolean`) - Drop Glean (Boolean)
  - **unnumbered** (`string`) - Unnumbered (String)
  - **directed_broadcast** (`boolean`) - Directed Broadcast (Boolean)
  - **directed_broadcast_acl** (`string`) - Directed Broadcast ACL (String)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **unreachables** (`boolean`) - Unreachables (Boolean)
  - **port_unreachable** (`boolean`) - Port Unreachable (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
  - **access_group_in** (`string`) - Access Group In (String)
  - **access_group_out** (`string`) - Access Group Out (String)
  - **dhcp_relay_information_trusted** (`boolean`) - DHCP Relay Information Trusted (Boolean)
  - **dhcp_relay_smart_relay** (`boolean`) - DHCP Relay Smart Relay (Boolean)
  - **dhcp_relay_subnet_broadcast** (`boolean`) - DHCP Relay Subnet Broadcast (Boolean)
  - **dhcp_relay_information_option** (`boolean`) - DHCP Relay Information Option (Boolean)
  - **dhcp_relay_source_subnet** (`string`) - DHCP Relay Source Subnet (String)
  - **dhcp_relay_addresses** (`array`) - DHCP Relay Addresses (List - Object)

Elements:
- address (required)
- vrf
    - **address** (`object`) **(required)** - Address (String, String)
    - **vrf** (`string`) - VRF (String)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- address_autoconfig
- nd_default_route
- forward
- link_local_use_bia
- address_use_link_local...
  - **address_autoconfig** (`boolean`) - Address Autoconfig (Boolean)
  - **nd_default_route** (`boolean`) - ND Default Route (Boolean)
  - **forward** (`boolean`) - Forward (Boolean)
  - **link_local_use_bia** (`boolean`) - Link Local Use Bia (Boolean)
  - **address_use_link_local_only** (`boolean`) - Address Use Link Local Only (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
  - **address_link_local** (`object`) - Address Link Local (String, String)
  - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- type
- tag
- eui64
- route_preference
    - **address** (`object`) **(required)** - Address (String, String)
    - **type** (`object`) - Type (String, String)
    - **tag** (`object`) - Tag (Integer, String)
    - **eui64** (`boolean`) - Eui64 (Boolean)
    - **route_preference** (`object`) - Route Preference (Integer, String)
  - **dhcp_smart_relay** (`boolean`) - DHCP Smart Relay (Boolean)
  - **dhcp_relay_addresses** (`array`) - DHCP Relay Addresses (List - Object)

Elements:
- address (required)
- vrf
    - **address** (`object`) **(required)** - Address (String, String)
    - **vrf** (`string`) - VRF (String)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **unreachables** (`boolean`) - Unreachables (Boolean)
- **fabric_forwarding_mode** (`object`) - Fabric Forwarding Mode (String, String)
- **ospf** (`object`) - OSPF (Object)

Elements:
- process (required)
- advertise_secondaries
- advertise_subnet
- area
- bfd
- cost
- dead_inte...
  - **process** (`string`) **(required)** - Process (String)
  - **advertise_secondaries** (`boolean`) - Advertise Secondaries (Boolean)
  - **advertise_subnet** (`boolean`) - Advertise Subnet (Boolean)
  - **area** (`object`) - Area (String, Integer)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **cost** (`object`) - Cost (Integer, String)
  - **dead_interval** (`object`) - Dead Interval (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
  - **network** (`object`) - Network (String, String)
  - **prefix_attributes_n_flag_clear** (`object`) - Prefix Attributes N Flag Clear (String, String)
  - **passive_interface** (`boolean`) - Passive Interface (Boolean)
  - **priority** (`object`) - Priority (Integer, String)
  - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
  - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
  - **authentication_key** (`string`) - Authentication Key (String)
  - **message_digest_key_id** (`object`) - Message Digest Key ID (Integer, String)
  - **authentication_key_secure_mode** (`boolean`) - Authentication Key Secure Mode (Boolean)
  - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
  - **message_digest_key** (`string`) - Message Digest Key (String)
  - **message_digest_key_secure_mode** (`boolean`) - Message Digest Key Secure Mode (Boolean)
  - **authentication** (`object`) - Authentication (String, String)
- **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- process (required)
- advertise_secondaries
- area
- bfd
- cost
- dead_interval
- hello_inte...
  - **process** (`string`) **(required)** - Process (String)
  - **advertise_secondaries** (`boolean`) - Advertise Secondaries (Boolean)
  - **area** (`object`) - Area (String, Integer)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **cost** (`object`) - Cost (Integer, String)
  - **dead_interval** (`object`) - Dead Interval (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **network** (`object`) - Network (String, String)
  - **passive_interface** (`boolean`) - Passive Interface (Boolean)
  - **priority** (`object`) - Priority (Integer, String)
  - **instance_id** (`object`) - Instance ID (Integer, String)
  - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
  - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
  - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
- **pim** (`object`) - Pim (Object)

Elements:
- bfd_instance
- dr_priority
- passive
- sparse_mode
- border
- dr_delay
- jp_policy
- neighbor_...
  - **bfd_instance** (`boolean`) - BFD Instance (Boolean)
  - **dr_priority** (`object`) - Dr Priority (Integer, String)
  - **passive** (`boolean`) - Passive (Boolean)
  - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
  - **border** (`boolean`) - Border (Boolean)
  - **dr_delay** (`object`) - Dr Delay (Integer, String)
  - **jp_policy** (`string`) - Jp Policy (String)
  - **neighbor_policy** (`string`) - Neighbor Policy (String)
  - **neighbor_policy_prefix_list** (`string`) - Neighbor Policy Prefix List (String)
  - **strict_rfc_compliant** (`boolean`) - Strict Rfc Compliant (Boolean)
- **isis** (`object`) - ISIS (Object)

Elements:
- instance_name (required)
- circuit_type
- ipv4
- ipv6
- network_point_to_point
- passive_inte...
  - **instance_name** (`string`) **(required)** - Instance Name (String)
  - **circuit_type** (`object`) - Circuit Type (String, String)
  - **ipv4** (`boolean`) - Ipv4 (Boolean)
  - **ipv6** (`boolean`) - IPv6 (Boolean)
  - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
  - **passive_interface** (`object`) - Passive Interface (String, String)
  - **metric_level_1** (`object`) - Metric Level 1 (Integer, String)
  - **metric_level_2** (`object`) - Metric Level 2 (Integer, String)
  - **ipv6_metric_level_1** (`object`) - IPv6 Metric Level 1 (Integer, String)
  - **ipv6_metric_level_2** (`object`) - IPv6 Metric Level 2 (Integer, String)
  - **priority_level_1** (`object`) - Priority Level 1 (Integer, String)
  - **priority_level_2** (`object`) - Priority Level 2 (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **hello_interval_level_1** (`object`) - Hello Interval Level 1 (Integer, String)
  - **hello_interval_level_2** (`object`) - Hello Interval Level 2 (Integer, String)
  - **hello_multiplier** (`object`) - Hello Multiplier (Integer, String)
  - **hello_multiplier_level_1** (`object`) - Hello Multiplier Level 1 (Integer, String)
  - **hello_multiplier_level_2** (`object`) - Hello Multiplier Level 2 (Integer, String)
  - **hello_padding** (`object`) - Hello Padding (String, String)
  - **authentication_check** (`boolean`) - Authentication Check (Boolean)
  - **authentication_check_level_1** (`boolean`) - Authentication Check Level 1 (Boolean)
  - **authentication_check_level_2** (`boolean`) - Authentication Check Level 2 (Boolean)
  - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
  - **authentication_key_chain_level_1** (`string`) - Authentication Key Chain Level 1 (String)
  - **authentication_key_chain_level_2** (`string`) - Authentication Key Chain Level 2 (String)
  - **authentication_type** (`object`) - Authentication Type (String, String)
  - **authentication_type_level_1** (`object`) - Authentication Type Level 1 (String, String)
  - **authentication_type_level_2** (`object`) - Authentication Type Level 2 (String, String)
  - **mtu_check** (`boolean`) - MTU Check (Boolean)
  - **mtu_check_level_1** (`boolean`) - MTU Check Level 1 (Boolean)
  - **mtu_check_level_2** (`boolean`) - MTU Check Level 2 (Boolean)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **ipv6_bfd** (`boolean`) - IPv6 BFD (Boolean)
  - **csnp_interval_level_1** (`object`) - Csnp Interval Level 1 (Integer, String)
  - **csnp_interval_level_2** (`object`) - Csnp Interval Level 2 (Integer, String)
  - **lsp_interval** (`object`) - Lsp Interval (Integer, String)
  - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
  - **retransmit_throttle_interval** (`object`) - Retransmit Throttle Interval (Integer, String)
  - **mesh_group** (`object`) - Mesh Group (Integer, String)
  - **mesh_group_blocked** (`boolean`) - Mesh Group Blocked (Boolean)
  - **prefix_attributes_n_flag_clear** (`boolean`) - Prefix Attributes N Flag Clear (Boolean)
  - **suppressed** (`boolean`) - Suppressed (Boolean)
- **hsrp** (`object`) - Hsrp (Object)

Elements:
- version
- bfd
- use_bia
- use_bia_scope
- delay_minimum
- delay_reload
- mac_refresh
- groups
  - **version** (`object`) - Version (Integer, String)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **use_bia** (`boolean`) - Use Bia (Boolean)
  - **use_bia_scope** (`object`) - Use Bia Scope (String, String)
  - **delay_minimum** (`object`) - Delay Minimum (Integer, String)
  - **delay_reload** (`object`) - Delay Reload (Integer, String)
  - **mac_refresh** (`object`) - MAC Refresh (Integer, String)
  - **groups** (`array`) - Groups (List - Object)

Elements:
- id (required)
- address_family (required)
- authentication_md5_compatibility
- authe...
    - **id** (`object`) **(required)** - ID (Integer, String)
    - **address_family** (`object`) **(required)** - Address Family (String, String)
    - **authentication_md5_compatibility** (`boolean`) - Authentication MD5 Compatibility (Boolean)
    - **authentication_md5_key_chain** (`string`) - Authentication MD5 Key Chain (String)
    - **authentication_md5_key_string** (`string`) - Authentication MD5 Key String (String)
    - **authentication_md5_key_string_type** (`object`) - Authentication MD5 Key String Type (String, String)
    - **authentication_md5_timeout** (`object`) - Authentication MD5 Timeout (Integer, String)
    - **authentication_md5_type** (`object`) - Authentication MD5 Type (String, String)
    - **authentication_text** (`string`) - Authentication Text (String)
    - **authentication_type** (`object`) - Authentication Type (String, String)
    - **follow** (`string`) - Follow (String)
    - **forwarding_threshold_lower** (`object`) - Forwarding Threshold Lower (Integer, String)
    - **timers_hello** (`object`) - Timers Hello (Integer, String)
    - **timers_hold** (`object`) - Timers Hold (Integer, String)
    - **ip** (`object`) - IP (String, String)
    - **mac_address** (`object`) - MAC Address (String, String)
    - **name** (`string`) - Name (String)
    - **preempt** (`boolean`) - Preempt (Boolean)
    - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
    - **preempt_delay_reload** (`object`) - Preempt Delay Reload (Integer, String)
    - **preempt_delay_sync** (`object`) - Preempt Delay Sync (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
- **bfd** (`object`) - BFD (Object)

Elements:
- interval
- min_rx
- multiplier
- echo
- echo_rx_interval
- optimize_subinterface
- per_link
- ...
  - **interval** (`object`) - Interval (Integer, String)
  - **min_rx** (`object`) - Min RX (Integer, String)
  - **multiplier** (`object`) - Multiplier (Integer, String)
  - **echo** (`boolean`) - Echo (Boolean)
  - **echo_rx_interval** (`object`) - Echo RX Interval (Integer, String)
  - **optimize_subinterface** (`boolean`) - Optimize Subinterface (Boolean)
  - **per_link** (`boolean`) - Per Link (Boolean)
  - **source_ip** (`object`) - Source IP (String, String)
  - **vpc_watch** (`boolean`) - vPC Watch (Boolean)
  - **track_member_link** (`boolean`) - Track Member Link (Boolean)
  - **authentication_type** (`object`) - Authentication Type (String, String)
  - **authentication_key_id** (`object`) - Authentication Key ID (Integer, String)
  - **authentication_key** (`string`) - Authentication Key (String)
  - **authentication_interop** (`boolean`) - Authentication Interop (Boolean)
- **service_policy_type_qos_input** (`string`) - Service Policy Type QoS Input (String)
- **service_policy_type_qos_input_statistics** (`boolean`) - Service Policy Type QoS Input Statistics (Boolean)
- **nd** (`object`) - ND (Object)

Elements:
- ra_bootfile_url
- suppress_ra
- suppress_ra_mtu
- managed_config_flag
- other_config_flag
- red...
  - **ra_bootfile_url** (`string`) - RA Bootfile Url (String)
  - **suppress_ra** (`boolean`) - Suppress RA (Boolean)
  - **suppress_ra_mtu** (`boolean`) - Suppress RA MTU (Boolean)
  - **managed_config_flag** (`boolean`) - Managed Config Flag (Boolean)
  - **other_config_flag** (`boolean`) - Other Config Flag (Boolean)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **dad_attempts** (`object`) - Dad Attempts (Integer, String)
  - **dadns_interval** (`object`) - Dadns Interval (Integer, String)
  - **delete_adj_on_mac_delete** (`boolean`) - Delete Adj On MAC Delete (Boolean)
  - **ra_dns_search_list_suppress** (`boolean`) - RA DNS Search List Suppress (Boolean)
  - **ra_dns_server_suppress** (`boolean`) - RA DNS Server Suppress (Boolean)
  - **hop_limit** (`object`) - Hop Limit (Integer, String)
  - **mac_extract** (`object`) - MAC Extract (String, String)
  - **mtu** (`object`) - MTU (Integer, String)
  - **ns_interval** (`object`) - Ns Interval (Integer, String)
  - **ra_interval** (`object`) - RA Interval (Integer, String)
  - **ra_interval_minimum** (`object`) - RA Interval Minimum (Integer, String)
  - **ra_lifetime** (`object`) - RA Lifetime (Integer, String)
  - **reachable_time** (`object`) - Reachable Time (Integer, String)
  - **retrans_timer** (`object`) - Retrans Timer (Integer, String)
  - **ra_route_suppress** (`boolean`) - RA Route Suppress (Boolean)
  - **router_preference** (`object`) - Router Preference (String, String)
- **evpn_multisite_dci_tracking** (`boolean`) - Evpn Multisite Dci Tracking (Boolean)
- **evpn_multisite_fabric_tracking** (`boolean`) - Evpn Multisite Fabric Tracking (Boolean)