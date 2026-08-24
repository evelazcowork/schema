# IOSXE: Interface - port_channels

_Generated: 2026-08-18 11:22_

Port Channels (List - Object)

Elements:
- id (required)
- interface_groups
- interface_group_policy
- description
- shutdown
- mtu
- vrf_forwarding
- ipv4
- ipv6
- bfd
- spanning_tree
- arp_timeout
- load_interval
- snmp_trap_link_status
- logging_event_link_status
- mpls
- ospf
- ospfv3
- isis
- pim
- igmp
- switchport
- subinterfaces
- auto_qos
- negotiation_auto
- evpn_ethernet_segments
- evpn_ethernet_segments_legacy
- vrrp_v2
- zone_member_security

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **interface_group_policy** (`object`) - Interface Group Policy (String, String)
- **description** (`string`) - Description (String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **mtu** (`object`) - MTU (Integer, String)
- **vrf_forwarding** (`string`) - VRF Forwarding (String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- arp_inspection_trust
- arp_inspection_limit_rate
- dhcp_...
  - **address** (`object`) - Address (String, String)
  - **address_mask** (`object`) - Address Mask (String, String)
  - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
  - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
  - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
  - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
  - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
  - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
  - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
  - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
    - **address** (`object`) **(required)** - Address (String, String)
    - **global** (`boolean`) - Global (Boolean)
    - **vrf** (`string`) - VRF (String)
  - **access_group_in** (`string`) - Access Group In (String)
  - **access_group_out** (`string`) - Access Group Out (String)
  - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
    - **name** (`string`) **(required)** - Name (String)
    - **direction** (`object`) **(required)** - Direction (String, String)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **unreachables** (`boolean`) - Unreachables (Boolean)
  - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
  - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
  - **nat_inside** (`boolean`) - Nat Inside (Boolean)
  - **nat_outside** (`boolean`) - Nat Outside (Boolean)
  - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
  - **verify_unicast_source_allow_self_ping** (`boolean`) - Verify Unicast Source Allow Self Ping (Boolean)
  - **verify_unicast_source_allow_default** (`boolean`) - Verify Unicast Source Allow Default (Boolean)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
  - **enable** (`boolean`) - Enable (Boolean)
  - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
    - **prefix** (`object`) **(required)** - Prefix (String, String)
    - **eui_64** (`boolean`) - Eui 64 (Boolean)
  - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
  - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
  - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
  - **mtu** (`object`) - MTU (Integer, String)
  - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
  - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
    - **name** (`string`) **(required)** - Name (String)
    - **direction** (`object`) **(required)** - Direction (String, String)
  - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
    - **pim** (`boolean`) - Pim (Boolean)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **bsr_border** (`boolean`) - Bsr Border (Boolean)
    - **dr_priority** (`object`) - Dr Priority (Integer, String)
- **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
  - **template** (`string`) - Template (String)
  - **enable** (`boolean`) - Enable (Boolean)
  - **local_address** (`object`) - Local Address (String, String)
  - **interval** (`object`) - Interval (Integer, String)
  - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
  - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
  - **echo** (`boolean`) - Echo (Boolean)
- **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- portfast
- portfast_disable
- bpduguard
- bpduguard_disable
- guard
- link_type
- po...
  - **portfast** (`boolean`) - Portfast (Boolean)
  - **portfast_disable** (`boolean`) - Portfast Disable (Boolean)
  - **bpduguard** (`boolean`) - Bpduguard (Boolean)
  - **bpduguard_disable** (`boolean`) - Bpduguard Disable (Boolean)
  - **guard** (`object`) - Guard (String, String)
  - **link_type** (`object`) - Link Type (String, String)
  - **portfast_trunk** (`boolean`) - Portfast Trunk (Boolean)
  - **portfast_edge** (`boolean`) - Portfast Edge (Boolean)
- **arp_timeout** (`object`) - ARP Timeout (Integer, String)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
- **logging_event_link_status** (`boolean`) - Logging Event Link Status (Boolean)
- **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
  - **ip** (`boolean`) - IP (Boolean)
  - **mtu** (`object`) - MTU (Integer, String)
- **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
  - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
  - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
  - **authentication_null** (`boolean`) - Authentication Null (Boolean)
  - **cost** (`object`) - Cost (Integer, String)
  - **dead_interval** (`object`) - Dead Interval (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
    - **id** (`object`) **(required)** - ID (Integer, String)
    - **md5_auth_key** (`string`) - MD5 Auth Key (String)
    - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
  - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
  - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
  - **network_type** (`object`) - Network Type (String, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
    - **id** (`object`) - ID (Integer, String)
    - **areas** (`object`) - Areas (Array, String)
  - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
- **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
  - **bfd** (`boolean`) - BFD (Boolean)
  - **cost** (`object`) - Cost (Integer, String)
  - **dead_interval** (`object`) - Dead Interval (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
  - **network_type** (`object`) - Network Type (String, String)
  - **priority** (`object`) - Priority (Integer, String)
- **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
  - **area_tag** (`object`) - Area Tag (String, String)
  - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
    - **level** (`object`) **(required)** - Level (String, String)
    - **value** (`object`) **(required)** - Value (Integer, String)
  - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
- **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
  - **passive** (`boolean`) - Passive (Boolean)
  - **dense_mode** (`boolean`) - Dense Mode (Boolean)
  - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
  - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
  - **bfd** (`boolean`) - BFD (Boolean)
  - **border** (`boolean`) - Border (Boolean)
  - **bsr_border** (`boolean`) - Bsr Border (Boolean)
  - **dr_priority** (`object`) - Dr Priority (Integer, String)
- **igmp** (`object`) - IGMP (Object)

Elements:
- version
  - **version** (`object`) - Version (Integer, String)
- **switchport** (`object`) - Switchport (Object)

Elements:
- enable
- mode
- nonegotiate
- access_vlan
- voice_vlan
- trunk_allowed_vlans
- trunk_al...
  - **enable** (`boolean`) - Enable (Boolean)
  - **mode** (`object`) - Mode (String, String)
  - **nonegotiate** (`boolean`) - Nonegotiate (Boolean)
  - **access_vlan** (`object`) - Access Vlan (Integer, String)
  - **voice_vlan** (`object`) - Voice Vlan (Integer, String, String)
  - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

Elements:
- all
- none
- vlans
- add
- except
- remove
    - **all** (`boolean`) - All (Boolean)
    - **none** (`boolean`) - None (Boolean)
    - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
    - **add** (`object`) - Add (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
    - **except** (`object`) - Except (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
    - **remove** (`object`) - Remove (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
  - **trunk_allowed_vlans_legacy** (`object`) - Trunk Allowed Vlans Legacy (Object)

Elements:
- ids
- ranges
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
  - **trunk_native_vlan_tag** (`boolean`) - Trunk Native Vlan Tag (Boolean)
  - **trunk_native_vlan_id** (`object`) - Trunk Native Vlan ID (Integer, String)
  - **host** (`boolean`) - Host (Boolean)
- **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- description
- shutdown
- vrf_forwarding
- ip_mtu
- ipv4
- ipv...
  - **id** (`string`) **(required)** - ID (String)
  - **description** (`string`) - Description (String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **vrf_forwarding** (`string`) - VRF Forwarding (String)
  - **ip_mtu** (`object`) - IP MTU (Integer, String)
  - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- arp_inspection_trust
- arp_inspection_limit_rate
- dhcp_...
    - **address** (`object`) - Address (String, String)
    - **address_mask** (`object`) - Address Mask (String, String)
    - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
    - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
    - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
    - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
    - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
    - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
    - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
    - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
      - **address** (`object`) **(required)** - Address (String, String)
      - **global** (`boolean`) - Global (Boolean)
      - **vrf** (`string`) - VRF (String)
    - **access_group_in** (`string`) - Access Group In (String)
    - **access_group_out** (`string`) - Access Group Out (String)
    - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
      - **name** (`string`) **(required)** - Name (String)
      - **direction** (`object`) **(required)** - Direction (String, String)
    - **redirects** (`boolean`) - Redirects (Boolean)
    - **unreachables** (`boolean`) - Unreachables (Boolean)
    - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
    - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
    - **nat_inside** (`boolean`) - Nat Inside (Boolean)
    - **nat_outside** (`boolean`) - Nat Outside (Boolean)
    - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
    - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
    - **verify_unicast_source_allow_self_ping** (`boolean`) - Verify Unicast Source Allow Self Ping (Boolean)
    - **verify_unicast_source_allow_default** (`boolean`) - Verify Unicast Source Allow Default (Boolean)
  - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
    - **enable** (`boolean`) - Enable (Boolean)
    - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
      - **prefix** (`object`) **(required)** - Prefix (String, String)
      - **eui_64** (`boolean`) - Eui 64 (Boolean)
    - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
    - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
    - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
    - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
    - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
      - **name** (`string`) **(required)** - Name (String)
      - **direction** (`object`) **(required)** - Direction (String, String)
    - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
      - **pim** (`boolean`) - Pim (Boolean)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **bsr_border** (`boolean`) - Bsr Border (Boolean)
      - **dr_priority** (`object`) - Dr Priority (Integer, String)
  - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
    - **template** (`string`) - Template (String)
    - **enable** (`boolean`) - Enable (Boolean)
    - **local_address** (`object`) - Local Address (String, String)
    - **interval** (`object`) - Interval (Integer, String)
    - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
    - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
    - **echo** (`boolean`) - Echo (Boolean)
  - **encapsulation_dot1q_vlan_id** (`object`) - Encapsulation Dot1Q Vlan ID (Integer, String)
  - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
  - **auto_qos** (`object`) - Auto QoS (Object)

Elements:
- classify
- classify_police
- trust
- trust_cos
- trust_dscp
- video_cts
- video_ip_camera...
    - **classify** (`boolean`) - Classify (Boolean)
    - **classify_police** (`boolean`) - Classify Police (Boolean)
    - **trust** (`boolean`) - Trust (Boolean)
    - **trust_cos** (`boolean`) - Trust CoS (Boolean)
    - **trust_dscp** (`boolean`) - Trust DSCP (Boolean)
    - **video_cts** (`boolean`) - Video Cts (Boolean)
    - **video_ip_camera** (`boolean`) - Video IP Camera (Boolean)
    - **video_media_player** (`boolean`) - Video Media Player (Boolean)
    - **voip_cisco_phone** (`boolean`) - Voip Cisco Phone (Boolean)
    - **voip_cisco_softphone** (`boolean`) - Voip Cisco Softphone (Boolean)
    - **voip_trust** (`boolean`) - Voip Trust (Boolean)
    - **trust_device** (`object`) - Trust Device (String, String)
  - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
    - **ip** (`boolean`) - IP (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
  - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
    - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
    - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
    - **authentication_null** (`boolean`) - Authentication Null (Boolean)
    - **cost** (`object`) - Cost (Integer, String)
    - **dead_interval** (`object`) - Dead Interval (Integer, String)
    - **hello_interval** (`object`) - Hello Interval (Integer, String)
    - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **md5_auth_key** (`string`) - MD5 Auth Key (String)
      - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
    - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
    - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
    - **network_type** (`object`) - Network Type (String, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
      - **id** (`object`) - ID (Integer, String)
      - **areas** (`object`) - Areas (Array, String)
    - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
  - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
    - **bfd** (`boolean`) - BFD (Boolean)
    - **cost** (`object`) - Cost (Integer, String)
    - **dead_interval** (`object`) - Dead Interval (Integer, String)
    - **hello_interval** (`object`) - Hello Interval (Integer, String)
    - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
    - **network_type** (`object`) - Network Type (String, String)
    - **priority** (`object`) - Priority (Integer, String)
  - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
    - **area_tag** (`object`) - Area Tag (String, String)
    - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
      - **level** (`object`) **(required)** - Level (String, String)
      - **value** (`object`) **(required)** - Value (Integer, String)
    - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
  - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
    - **passive** (`boolean`) - Passive (Boolean)
    - **dense_mode** (`boolean`) - Dense Mode (Boolean)
    - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
    - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **border** (`boolean`) - Border (Boolean)
    - **bsr_border** (`boolean`) - Bsr Border (Boolean)
    - **dr_priority** (`object`) - Dr Priority (Integer, String)
  - **igmp** (`object`) - IGMP (Object)

Elements:
- version
    - **version** (`object`) - Version (Integer, String)
  - **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
    - **group_id** (`object`) **(required)** - Group ID (Integer, String)
    - **ip_primary_address** (`object`) - IP Primary Address (String, String)
    - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **preempt** (`boolean`) - Preempt (Boolean)
    - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
    - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
    - **authentication_text** (`string`) - Authentication Text (String)
    - **description** (`string`) - Description (String)
    - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
      - **object_id** (`object`) **(required)** - Object ID (Integer, String)
      - **decrement** (`object`) - Decrement (Integer, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **zone_member_security** (`string`) - Zone Member Security (String)
- **auto_qos** (`object`) - Auto QoS (Object)

Elements:
- classify
- classify_police
- trust
- trust_cos
- trust_dscp
- video_cts
- video_ip_camera...
  - **classify** (`boolean`) - Classify (Boolean)
  - **classify_police** (`boolean`) - Classify Police (Boolean)
  - **trust** (`boolean`) - Trust (Boolean)
  - **trust_cos** (`boolean`) - Trust CoS (Boolean)
  - **trust_dscp** (`boolean`) - Trust DSCP (Boolean)
  - **video_cts** (`boolean`) - Video Cts (Boolean)
  - **video_ip_camera** (`boolean`) - Video IP Camera (Boolean)
  - **video_media_player** (`boolean`) - Video Media Player (Boolean)
  - **voip_cisco_phone** (`boolean`) - Voip Cisco Phone (Boolean)
  - **voip_cisco_softphone** (`boolean`) - Voip Cisco Softphone (Boolean)
  - **voip_trust** (`boolean`) - Voip Trust (Boolean)
  - **trust_device** (`object`) - Trust Device (String, String)
- **negotiation_auto** (`boolean`) - Negotiation Auto (Boolean)
- **evpn_ethernet_segments** (`array`) - Evpn Ethernet Segments (List - Object)

Elements:
- es_value (required)
  - **es_value** (`object`) **(required)** - Es Value (Integer, String)
- **evpn_ethernet_segments_legacy** (`array`) - Evpn Ethernet Segments Legacy (List - Object)

Elements:
- es_value (required)
  - **es_value** (`object`) **(required)** - Es Value (Integer, String)
- **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
  - **group_id** (`object`) **(required)** - Group ID (Integer, String)
  - **ip_primary_address** (`object`) - IP Primary Address (String, String)
  - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **preempt** (`boolean`) - Preempt (Boolean)
  - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
  - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
  - **authentication_text** (`string`) - Authentication Text (String)
  - **description** (`string`) - Description (String)
  - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
    - **object_id** (`object`) **(required)** - Object ID (Integer, String)
    - **decrement** (`object`) - Decrement (Integer, String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
- **zone_member_security** (`string`) - Zone Member Security (String)