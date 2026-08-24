# VXLAN: Multisite

_Generated: 2026-08-18 11:29_

Multisite (Object)

Elements:
- child_fabrics
- layer2_vni_range
- layer3_vni_range
- overlay
- anycast_gateway_mac
- vtep_loopback_id
- bgw_ip_tag
- overlay_dci
- ipv4_vtep_loopback_range
- isn

## Attributes

- **child_fabrics** (`array`) - Child Fabrics (List - Object)

Elements:
- name (required)
- bgw_anycast_vip_ipv4
- cluster
  - **name** (`string`) **(required)** - Name (String)
  - **bgw_anycast_vip_ipv4** (`string`) - Bgw Anycast Vip Ipv4 (String)
- IPv4 or IPv6 address
  - **cluster** (`string`) - Cluster (String)
- **layer2_vni_range** (`object`) - Layer2 Vni Range (Object)

Elements:
- from (required)
- to
  - **from** (`integer`) **(required)** - From (Integer)
- Default value: 30000
- Minimum value: 1
- Maximum value: 16777214
    - Default: `30000` | Range: 1 - 16777214
  - **to** (`integer`) - To (Integer)
- Default value: 49000
- Minimum value: 1
- Maximum value: 16777214
    - Default: `49000` | Range: 1 - 16777214
- **layer3_vni_range** (`object`) - Layer3 Vni Range (Object)

Elements:
- from (required)
- to
  - **from** (`integer`) **(required)** - From (Integer)
- Default value: 50000
- Minimum value: 1
- Maximum value: 16777214
    - Default: `50000` | Range: 1 - 16777214
  - **to** (`integer`) - To (Integer)
- Default value: 59000
- Minimum value: 1
- Maximum value: 16777214
    - Default: `59000` | Range: 1 - 16777214
- **overlay** (`object`) - Overlay (Object)

Elements:
- vrfs
- networks
- vrf_attach_groups
- network_attach_groups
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
- **anycast_gateway_mac** (`object`) - Anycast Gateway MAC (String, String, String, String)
- Default value: 20:20:00:00:00:aa
  - Default: `20:20:00:00:00:aa`
- **vtep_loopback_id** (`integer`) - Vtep Loopback ID (Integer)
- Default value: 100
- Maximum value: 1023
  - Default: `100` | Range: .. - 1023
- **bgw_ip_tag** (`integer`) - Bgw IP Tag (Integer)
- Default value: 54321
- Maximum value: 4294967295
  - Default: `54321` | Range: .. - 4294967295
- **overlay_dci** (`object`) - Overlay Dci (Object)

Elements:
- deployment_method
- ipv4_dci_subnet_range
- ipv4_dci_subnet_mask
- route_server
- unde...
  - **deployment_method** (`string`) - Deployment Method (String)
- Default value: Direct_To_BGWS
- Allowed values: Manual, Centralized_To_Route_Server, Direct...
    - Allowed: `Manual`, `Centralized_To_Route_Server`, `Direct_To_BGWS` | Default: `Direct_To_BGWS`
  - **ipv4_dci_subnet_range** (`string`) - Ipv4 Dci Subnet Range (String)
- Default value: 10.10.1.0/24
- IPv4 or IPv6 address
    - Default: `10.10.1.0/24`
  - **ipv4_dci_subnet_mask** (`integer`) - Ipv4 Dci Subnet Mask (Integer)
- Default value: 30
- Minimum value: 8
- Maximum value: 31
    - Default: `30` | Range: 8 - 31
  - **route_server** (`object`) - Route Server (Object)

Elements:
- peers
- redistribute_direct
- ip_tag
    - **peers** (`array`) - Peers (List - Object)

Elements:
- ip_address (required)
- bgp_asn (required)
      - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
      - **bgp_asn** (`string`) **(required)** - BGP Asn (String)
        - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
    - **redistribute_direct** (`boolean`) - Redistribute Direct (Boolean)
- Default value: false
      - Default: `false`
    - **ip_tag** (`integer`) - IP Tag (Integer)
- Default value: 54321
- Maximum value: 4294967295
      - Default: `54321` | Range: .. - 4294967295
  - **underlay_autoconfig** (`boolean`) - Underlay Autoconfig (Boolean)
- Default value: true
    - Default: `true`
  - **enable_bgp_send_community** (`boolean`) - Enable BGP Send Community (Boolean)
- Default value: false
    - Default: `false`
  - **enable_bgp_log_neighbor_change** (`boolean`) - Enable BGP Log Neighbor Change (Boolean)
- Default value: false
    - Default: `false`
  - **enable_bgp_bfd** (`boolean`) - Enable BGP BFD (Boolean)
- Default value: false
    - Default: `false`
  - **delay_restore** (`integer`) - Delay Restore (Integer)
- Default value: 300
- Minimum value: 30
- Maximum value: 1000
    - Default: `300` | Range: 30 - 1000
  - **enable_ebgp_password** (`boolean`) - Enable Ebgp Password (Boolean)
- Default value: false
    - Default: `false`
  - **ebgp_password** (`string`) - Ebgp Password (String)
  - **ebgp_password_encryption_type** (`integer`) - Ebgp Password Encryption Type (Integer)
- Allowed values: 3, 6, 7
    - Allowed: `3`, `6`, `7`
  - **enable_trm** (`boolean`) - Enable Trm (Boolean)
- Default value: false
    - Default: `false`
- **ipv4_vtep_loopback_range** (`string`) - Ipv4 Vtep Loopback Range (String)
- Default value: 10.10.0.0/24
- IPv4 or IPv6 address
  - Default: `10.10.0.0/24`
- **isn** (`object`) - Isn (Object)

Elements:
- bgp_asn (required)
- auth_proto
- sub_int_range
- enable_nxapi_http
- nxapi_http_port
- enable...
  - **bgp_asn** (`string`) **(required)** - BGP Asn (String)
    - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
  - **auth_proto** (`string`) - Auth Proto (String)
- Default value: MD5
- Allowed values: MD5, SHA, MD5_DES, MD5_AES, SHA_DES, SHA_AES
    - Allowed: `MD5`, `SHA`, `MD5_DES`, `MD5_AES`, `SHA_DES`, `SHA_AES` | Default: `MD5`
  - **sub_int_range** (`string`) - Sub Int Range (String)
- Default value: 2-511
    - Default: `2-511`
  - **enable_nxapi_http** (`boolean`) - Enable Nxapi Http (Boolean)
- Default value: false
    - Default: `false`
  - **nxapi_http_port** (`integer`) - Nxapi Http Port (Integer)
- Default value: 80
    - Default: `80`
  - **enable_nxapi_https** (`boolean`) - Enable Nxapi Https (Boolean)
- Default value: true
    - Default: `true`
  - **nxapi_https_port** (`integer`) - Nxapi Https Port (Integer)
- Default value: 443
    - Default: `443`
  - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- domain_id
- lb_id
    - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
      - Default: `false`
    - **domain_id** (`integer`) - Domain ID (Integer)
- Maximum value: 127
      - Range: .. - 127
    - **lb_id** (`integer`) - Lb ID (Integer)
- Maximum value: 1023
      - Range: .. - 1023
  - **netflow** (`object`) - Netflow (Object)

Elements:
- enable
- exporter
- record
- monitor
    - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
      - Default: `false`
    - **exporter** (`array`) - Exporter (List - Object)

Elements:
- name (required)
- ip_address (required)
- vrf
- source_interface (required)
- udp_...
      - **name** (`string`) **(required)** - Name (String)
      - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
      - **vrf** (`string`) - VRF (String)
      - **source_interface** (`string`) **(required)** - Source Interface (String)
        - Pattern: `(?i)^(?:mgmt0|(?:e|eth(?:ernet)?)\d(?:/\d+){1,2}(?:\.\d{1,4})?)$`
      - **udp_port** (`integer`) **(required)** - Udp Port (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
    - **record** (`array`) - Record (List - Object)

Elements:
- name (required)
- template (required)
- layer2
      - **name** (`string`) **(required)** - Name (String)
      - **template** (`string`) **(required)** - Template (String)
- Allowed values: netflow_ipv4_record, netflow_l2_record
        - Allowed: `netflow_ipv4_record`, `netflow_l2_record`
      - **layer2** (`boolean`) - Layer2 (Boolean)
    - **monitor** (`array`) - Monitor (List - Object)

Elements:
- name (required)
- record (required)
- exporter1 (required)
- exporter2
      - **name** (`string`) **(required)** - Name (String)
      - **record** (`string`) **(required)** - Record (String)
      - **exporter1** (`string`) **(required)** - Exporter1 (String)
      - **exporter2** (`string`) - Exporter2 (String)
  - **bootstrap** (`object`) - Bootstrap (Object)

Elements:
- enable_bootstrap
- enable_local_dhcp_server
- dhcp_version
- dhcp_v4
- dhcp_v6
- enable_...
    - **enable_bootstrap** (`boolean`) - Enable Bootstrap (Boolean)
- Default value: false
      - Default: `false`
    - **enable_local_dhcp_server** (`boolean`) - Enable Local DHCP Server (Boolean)
- Default value: false
      - Default: `false`
    - **dhcp_version** (`string`) - DHCP Version (String)
- Allowed values: DHCPv4, DHCPv6
      - Allowed: `DHCPv4`, `DHCPv6`
    - **dhcp_v4** (`object`) - DHCP V4 (Object)

Elements:
- scope_start_address (required)
- scope_end_address (required)
- switch_mgmt_default_gw (re...
      - **scope_start_address** (`string`) **(required)** - Scope Start Address (String)
- IPv4 or IPv6 address
      - **scope_end_address** (`string`) **(required)** - Scope End Address (String)
- IPv4 or IPv6 address
      - **switch_mgmt_default_gw** (`string`) **(required)** - Switch MGMT Default Gw (String)
- IPv4 or IPv6 address
      - **mgmt_prefix** (`integer`) **(required)** - MGMT Prefix (Integer)
- Minimum value: 8
- Maximum value: 30
        - Range: 8 - 30
      - **multi_subnet_scope** (`string`) - Multi Subnet Scope (String)
      - **domain_name** (`string`) - Domain Name (String)
    - **dhcp_v6** (`object`) - DHCP V6 (Object)

Elements:
- scope_start_address (required)
- scope_end_address (required)
- switch_mgmt_default_gw (re...
      - **scope_start_address** (`string`) **(required)** - Scope Start Address (String)
- IPv4 or IPv6 address
      - **scope_end_address** (`string`) **(required)** - Scope End Address (String)
- IPv4 or IPv6 address
      - **switch_mgmt_default_gw** (`string`) **(required)** - Switch MGMT Default Gw (String)
- IPv4 or IPv6 address
      - **mgmt_prefix** (`integer`) **(required)** - MGMT Prefix (Integer)
- Minimum value: 64
- Maximum value: 126
        - Range: 64 - 126
      - **multi_subnet_scope** (`string`) - Multi Subnet Scope (String)
      - **domain_name** (`string`) - Domain Name (String)
    - **enable_cdp_mgmt** (`boolean`) - Enable CDP MGMT (Boolean)
    - **bootstrap_freeform** (`string`) - Bootstrap Freeform (String)