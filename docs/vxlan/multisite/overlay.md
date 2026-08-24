# VXLAN: Multisite - Overlay

_Generated: 2026-08-18 11:29_

Overlay (Object)

Elements:
- vrfs
- networks
- vrf_attach_groups
- network_attach_groups

## Attributes

- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- vrf_id
- vlan_id
- vrf_vlan_name
- vrf_intf_desc
- vrf_description
-...
  - **name** (`string`) **(required)** - Name (String)
  - **vrf_id** (`integer`) - VRF ID (Integer)
- Minimum value: 1
- Maximum value: 16777214
    - Range: 1 - 16777214
  - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 1
- Maximum value: 4094
    - Range: 1 - 4094
  - **vrf_vlan_name** (`string`) - VRF Vlan Name (String)
  - **vrf_intf_desc** (`string`) - VRF Intf Desc (String)
- Default value: Configured by Ansible NetAsCode
    - Default: `Configured by Ansible NetAsCode`
  - **vrf_description** (`string`) - VRF Description (String)
- Default value: Configured by Ansible NetAsCode
    - Default: `Configured by Ansible NetAsCode`
  - **vrf_int_mtu** (`integer`) - VRF Int MTU (Integer)
- Default value: 9216
- Minimum value: 1500
- Maximum value: 9216
    - Default: `9216` | Range: 1500 - 9216
  - **loopback_route_tag** (`integer`) - Loopback Route Tag (Integer)
- Default value: 12345
- Maximum value: 4294967295
    - Default: `12345` | Range: .. - 4294967295
  - **max_bgp_paths** (`integer`) - Max BGP Paths (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 128
    - Default: `1` | Range: 1 - 128
  - **max_ibgp_paths** (`integer`) - Max Ibgp Paths (Integer)
- Default value: 2
- Minimum value: 1
- Maximum value: 128
    - Default: `2` | Range: 1 - 128
  - **ipv6_linklocal_enable** (`boolean`) - IPv6 Linklocal Enable (Boolean)
- Default value: true
    - Default: `true`
  - **disable_rt_auto** (`boolean`) - Disable Rt Auto (Boolean)
- Default value: false
    - Default: `false`
  - **export_evpn_rt** (`string`) - Export Evpn Rt (String)
  - **export_vpn_rt** (`string`) - Export VPN Rt (String)
  - **import_evpn_rt** (`string`) - Import Evpn Rt (String)
  - **import_vpn_rt** (`string`) - Import VPN Rt (String)
  - **redist_direct_routemap** (`string`) - Redist Direct Routemap (String)
- Default value: FABRIC-RMAP-REDIST-SUBNET
    - Default: `FABRIC-RMAP-REDIST-SUBNET`
  - **ipv6_redist_direct_routemap** (`string`) - IPv6 Redist Direct Routemap (String)
- Default value: FABRIC-RMAP-REDIST-SUBNET
    - Default: `FABRIC-RMAP-REDIST-SUBNET`
  - **child_fabrics** (`array`) - Child Fabrics (List - Object)

Elements:
- name (required)
- adv_host_routes
- adv_default_routes
- static_default_route...
    - **name** (`string`) **(required)** - Name (String)
    - **adv_host_routes** (`boolean`) - Adv Host Routes (Boolean)
    - **adv_default_routes** (`boolean`) - Adv Default Routes (Boolean)
    - **static_default_route** (`boolean`) - Static Default Route (Boolean)
    - **bgp_password** (`string`) - BGP Password (String)
    - **bgp_password_encryption_type** (`integer`) - BGP Password Encryption Type (Integer)
- Allowed values: 3, 6, 7
      - Allowed: `3`, `6`, `7`
    - **netflow_enable** (`boolean`) - Netflow Enable (Boolean)
    - **netflow_monitor** (`string`) - Netflow Monitor (String)
    - **trm_enable** (`boolean`) - Trm Enable (Boolean)
    - **trm_bgw_msite** (`boolean`) - Trm Bgw Msite (Boolean)
    - **enable_l3_vni_no_vlan** (`boolean`) - Enable L3 Vni No Vlan (Boolean)
    - **no_rp** (`boolean`) - No Rp (Boolean)
    - **rp_external** (`boolean`) - Rp External (Boolean)
    - **rp_address** (`string`) - Rp Address (String)
- IPv4 or IPv6 address
    - **rp_loopback_id** (`integer`) - Rp Loopback ID (Integer)
- Maximum value: 1023
      - Range: .. - 1023
    - **underlay_mcast_ip** (`string`) - Underlay Mcast IP (String)
- IPv4 or IPv6 address
    - **overlay_multicast_group** (`string`) - Overlay Multicast Group (String)
    - **import_mvpn_rt** (`string`) - Import Mvpn Rt (String)
    - **export_mvpn_rt** (`string`) - Export Mvpn Rt (String)
  - **vrf_attach_group** (`string`) - VRF Attach Group (String)
- **networks** (`array`) - Networks (List - Object)

Elements:
- name (required)
- is_l2_only
- vrf_name
- net_id
- vlan_id
- vlan_name
- int_desc
...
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
  - **route_tag** (`integer`) - Route Tag (Integer)
- Default value: 12345
- Maximum value: 4294967295
    - Default: `12345` | Range: .. - 4294967295
  - **arp_suppress** (`boolean`) - ARP Suppress (Boolean)
- Default value: false
    - Default: `false`
  - **route_target_both** (`boolean`) - Route Target Both (Boolean)
- Default value: false
    - Default: `false`
  - **child_fabrics** (`array`) - Child Fabrics (List - Object)

Elements:
- name (required)
- dhcp_loopback_id
- dhcp_servers
- multicast_group_address
-...
    - **name** (`string`) **(required)** - Name (String)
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
    - **multicast_group_address** (`string`) - Multicast Group Address (String)
- IPv4 or IPv6 address
    - **trm_enable** (`boolean`) - Trm Enable (Boolean)
    - **netflow_enable** (`boolean`) - Netflow Enable (Boolean)
    - **vlan_netflow_monitor** (`string`) - Vlan Netflow Monitor (String)
    - **l3gw_on_border** (`boolean`) - L3Gw On Border (Boolean)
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
- **vrf_attach_groups** (`array`) - VRF Attach Groups (List - Object)

Elements:
- name (required)
- switches
  - **name** (`string`) **(required)** - Name (String)
  - **switches** (`array`) - Switches (List - Object)

Elements:
- hostname (required)
- loopback_id
- loopback_ipv4
- loopback_ipv6
- freeform_confi...
    - **hostname** (`string`) **(required)** - Hostname (String)
    - **loopback_id** (`integer`) - Loopback ID (Integer)
- Maximum value: 1023
      - Range: .. - 1023
    - **loopback_ipv4** (`string`) - Loopback Ipv4 (String)
- IPv4 or IPv6 address
    - **loopback_ipv6** (`string`) - Loopback IPv6 (String)
- IPv4 or IPv6 address
    - **freeform_config** (`string`) - Freeform Config (String)
- **network_attach_groups** (`array`) - Network Attach Groups (List - Object)

Elements:
- name (required)
- switches
  - **name** (`string`) **(required)** - Name (String)
  - **switches** (`array`) - Switches (List - Object)

Elements:
- hostname (required)
- ports
    - **hostname** (`string`) **(required)** - Hostname (String)
    - **ports** (`array`) - Ports (List - String)