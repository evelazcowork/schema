# IOSXE: Interface - vlans

_Generated: 2026-08-18 11:22_

Vlans (List - Object)

Elements:
- id (required)
- interface_groups
- interface_group_policy
- description
- shutdown
- ip_mtu
- autostate
- vrf_forwarding
- ipv4
- ipv6
- bfd
- load_interval
- mpls
- ospf
- ospfv3
- isis
- pim
- igmp
- mac_address
- vrrp_v2
- zone_member_security

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **interface_group_policy** (`object`) - Interface Group Policy (String, String)
- **description** (`string`) - Description (String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **ip_mtu** (`object`) - IP MTU (Integer, String)
- **autostate** (`boolean`) - Autostate (Boolean)
- **vrf_forwarding** (`string`) - VRF Forwarding (String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- local_proxy_arp
- arp_inspection_trust
- arp_inspection_...
  - **address** (`object`) - Address (String, String)
  - **address_mask** (`object`) - Address Mask (String, String)
  - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
  - **local_proxy_arp** (`boolean`) - Local Proxy ARP (Boolean)
  - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
  - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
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
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **unreachables** (`boolean`) - Unreachables (Boolean)
  - **nat_inside** (`boolean`) - Nat Inside (Boolean)
  - **nat_outside** (`boolean`) - Nat Outside (Boolean)
  - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
  - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
  - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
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
- **load_interval** (`object`) - Load Interval (Integer, String)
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
- **mac_address** (`object`) - MAC Address (String, String)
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