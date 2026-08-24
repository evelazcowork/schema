# NXOS: Interface - management

_Generated: 2026-08-18 11:22_

Management (List - Object)

Elements:
- id (required)
- shutdown
- description
- vrf
- duplex
- mtu
- speed
- negotiate_auto
- snmp_trap_link_status
- ip
- ipv6
- cdp
- lldp_receive
- lldp_transmit
- lldp_tlv_set_management_address
- lldp_tlv_set_management_address_ipv6
- lldp_tlv_set_vlan
- lldp_dcbx_version

## Attributes

- **id** (`string`) **(required)** - ID (String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **description** (`string`) - Description (String)
- **vrf** (`string`) - VRF (String)
- **duplex** (`object`) - Duplex (String, String)
- **mtu** (`object`) - MTU (Integer, String)
- **speed** (`object`) - Speed (String, String)
- **negotiate_auto** (`object`) - Negotiate Auto (String, String)
- **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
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
- **cdp** (`boolean`) - CDP (Boolean)
- **lldp_receive** (`boolean`) - LLDP Receive (Boolean)
- **lldp_transmit** (`boolean`) - LLDP Transmit (Boolean)
- **lldp_tlv_set_management_address** (`object`) - LLDP Tlv Set Management Address (String, String)
- **lldp_tlv_set_management_address_ipv6** (`object`) - LLDP Tlv Set Management Address IPv6 (String, String)
- **lldp_tlv_set_vlan** (`object`) - LLDP Tlv Set Vlan (Integer, String)
- **lldp_dcbx_version** (`object`) - LLDP Dcbx Version (String, String)