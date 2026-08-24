# IOSXE: Interface - tunnels

_Generated: 2026-08-18 11:22_

Tunnels (List - Object)

Elements:
- name (required)
- interface_groups
- interface_group_policy
- description
- shutdown
- vrf_forwarding
- ipv4
- ipv6
- bfd
- tunnel_destination_ipv4
- ospf
- ospfv3
- pim
- igmp
- arp_timeout
- bandwidth
- ip_mtu
- load_interval
- snmp_trap_link_status
- logging_event_link_status_enable
- tunnel_vrf
- tunnel_mode_ipsec_ipv4
- tunnel_mode_gre_multipoint
- tunnel_protection_ipsec_profile
- tunnel_source
- tunnel_key
- tunnel_bandwidth_transmit
- tunnel_bandwidth_receive
- ip_nhrp_authentication
- ip_nhrp_network_id
- ip_nhrp_nhs
- ip_nhrp_maps
- ip_nhrp_redirect
- ip_nhrp_shortcut
- mpls_nhrp
- service_policy_input
- service_policy_output
- zone_member_security

## Attributes

- **name** (`object`) **(required)** - Name (Integer, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **interface_group_policy** (`object`) - Interface Group Policy (String, String)
- **description** (`string`) - Description (String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **vrf_forwarding** (`string`) - VRF Forwarding (String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- dhcp_relay_source_interface_type
- dhcp_relay_source_int...
  - **address** (`object`) - Address (String, String)
  - **address_mask** (`object`) - Address Mask (String, String)
  - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
  - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
  - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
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
- **tunnel_destination_ipv4** (`object`) - Tunnel Destination Ipv4 (String, String)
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
- **arp_timeout** (`object`) - ARP Timeout (Integer, String)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **ip_mtu** (`object`) - IP MTU (Integer, String)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
- **logging_event_link_status_enable** (`boolean`) - Logging Event Link Status Enable (Boolean)
- **tunnel_vrf** (`string`) - Tunnel VRF (String)
- **tunnel_mode_ipsec_ipv4** (`boolean`) - Tunnel Mode Ipsec Ipv4 (Boolean)
- **tunnel_mode_gre_multipoint** (`boolean`) - Tunnel Mode Gre Multipoint (Boolean)
- **tunnel_protection_ipsec_profile** (`string`) - Tunnel Protection Ipsec Profile (String)
- **tunnel_source** (`string`) - Tunnel Source (String)
- **tunnel_key** (`object`) - Tunnel Key (Integer, String)
- **tunnel_bandwidth_transmit** (`object`) - Tunnel Bandwidth Transmit (Integer, String)
- **tunnel_bandwidth_receive** (`object`) - Tunnel Bandwidth Receive (Integer, String)
- **ip_nhrp_authentication** (`string`) - IP Nhrp Authentication (String)
- **ip_nhrp_network_id** (`object`) - IP Nhrp Network ID (Integer, String)
- **ip_nhrp_nhs** (`array`) - IP Nhrp Nhs (List - Object)

Elements:
- ipv4 (required)
  - **ipv4** (`object`) **(required)** - Ipv4 (String, String)
- **ip_nhrp_maps** (`array`) - IP Nhrp Maps (List - Object)

Elements:
- dest_ipv4 (required)
- nbma_ipv4 (required)
  - **dest_ipv4** (`object`) **(required)** - Dest Ipv4 (String, String)
  - **nbma_ipv4** (`object`) **(required)** - Nbma Ipv4 (String, String)
- **ip_nhrp_redirect** (`boolean`) - IP Nhrp Redirect (Boolean)
- **ip_nhrp_shortcut** (`boolean`) - IP Nhrp Shortcut (Boolean)
- **mpls_nhrp** (`boolean`) - Mpls Nhrp (Boolean)
- **service_policy_input** (`string`) - Service Policy Input (String)
- **service_policy_output** (`string`) - Service Policy Output (String)
- **zone_member_security** (`string`) - Zone Member Security (String)