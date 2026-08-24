# VXLAN: Overlay - networks

_Generated: 2026-08-18 11:29_

Networks (List - Object)

Elements:
- name (required)
- is_l2_only
- vrf_name
- net_id
- vlan_id
- vlan_name
- int_desc
- gw_ip_address
- gw_ipv6_address
- secondary_ip_addresses
- mtu_l3intf
- l3gw_on_border
- route_tag
- multicast_group_address
- arp_suppress
- route_target_both
- dhcp_loopback_id
- dhcp_servers
- netflow_enable
- vlan_netflow_monitor
- trm_enable
- xconnect
- network_attach_group
- switch_attach_overrides

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **is_l2_only** (`boolean`) - Is L2 Only (Boolean)
- Default value: false
  - Default: `false`
- **vrf_name** (`string`) - VRF Name (String)
- **net_id** (`integer`) - Net ID (Integer)
- Minimum value: 1
- Maximum value: 16777214
  - Range: 1 - 16777214
- **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 1
- Maximum value: 4094
  - Range: 1 - 4094
- **vlan_name** (`string`) - Vlan Name (String)
- **int_desc** (`string`) - Int Desc (String)
- **gw_ip_address** (`string`) - Gw IP Address (String)
- IPv4 or IPv6 address
- **gw_ipv6_address** (`string`) - Gw IPv6 Address (String)
- **secondary_ip_addresses** (`array`) - Secondary IP Addresses (List - Object)

Elements:
- ip_address (required)
- route_tag
  - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
  - **route_tag** (`integer`) - Route Tag (Integer)
- Maximum value: 4294967295
    - Range: .. - 4294967295
- **mtu_l3intf** (`integer`) - MTU L3Intf (Integer)
- Default value: 9216
  - Default: `9216`
- **l3gw_on_border** (`boolean`) - L3Gw On Border (Boolean)
- Default value: false
  - Default: `false`
- **route_tag** (`integer`) - Route Tag (Integer)
- Default value: 12345
- Maximum value: 4294967295
  - Default: `12345` | Range: .. - 4294967295
- **multicast_group_address** (`string`) - Multicast Group Address (String)
- Default value: 239.1.1.1
- IPv4 or IPv6 address
  - Default: `239.1.1.1`
- **arp_suppress** (`boolean`) - ARP Suppress (Boolean)
- Default value: false
  - Default: `false`
- **route_target_both** (`boolean`) - Route Target Both (Boolean)
- Default value: false
  - Default: `false`
- **dhcp_loopback_id** (`integer`) - DHCP Loopback ID (Integer)
- Maximum value: 1023
  - Range: .. - 1023
- **dhcp_servers** (`array`) - DHCP Servers (List - Object)

Elements:
- ip_address (required)
- vrf (required)
  - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
  - **vrf** (`string`) **(required)** - VRF (String)
- **netflow_enable** (`boolean`) - Netflow Enable (Boolean)
- Default value: false
  - Default: `false`
- **vlan_netflow_monitor** (`string`) - Vlan Netflow Monitor (String)
- **trm_enable** (`boolean`) - Trm Enable (Boolean)
- Default value: false
  - Default: `false`
- **xconnect** (`boolean`) - Xconnect (Boolean)
- Default value: false
  - Default: `false`
- **network_attach_group** (`string`) - Network Attach Group (String)
- **switch_attach_overrides** (`array`) - Switch Attach Overrides (List - Object)

Elements:
- hostname (required)
- vlan_id
- freeform_config
- svi_enabled
  - **hostname** (`string`) **(required)** - Hostname (String)
  - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 1
- Maximum value: 4094
    - Range: 1 - 4094
  - **freeform_config** (`string`) - Freeform Config (String)
  - **svi_enabled** (`boolean`) - SVI Enabled (Boolean)