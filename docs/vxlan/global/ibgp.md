# VXLAN: Global - ibgp

_Generated: 2026-08-18 11:29_

Ibgp (Object)

Elements:
- bgp_asn (required)
- route_reflectors
- anycast_gateway_mac
- overlay_mode
- greenfield_cleanup
- layer2_vni_range
- layer3_vni_range
- layer2_vlan_range
- layer3_vlan_range
- enable_l3_vni_no_vlan
- multisite_site_id
- vpc
- ptp
- snmp_server_host_trap
- enable_nxapi_http
- nxapi_http_port
- enable_nxapi_https
- nxapi_https_port
- spanning_tree
- auth_proto
- dns_servers
- ntp_servers
- syslog_servers
- netflow
- bootstrap
- tcam_allocation
- spine_ibgp_peer_template_freeform
- leaf_ibgp_peer_template_freeform
- aaa_freeform
- banner_freeform
- leaf_pre_interface_freeform
- leaf_post_interface_freeform
- spine_pre_interface_freeform
- spine_post_interface_freeform
- tor_pre_interface_freeform
- tor_post_interface_freeform
- intra_fabric_link_freeform
- mpls_handoff
- heartbeat_interval
- enable_ngoam

## Attributes

- **bgp_asn** (`string`) **(required)** - BGP Asn (String)
  - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
- **route_reflectors** (`integer`) - Route Reflectors (Integer)
- Default value: 2
- Allowed values: 2, 4
  - Allowed: `2`, `4` | Default: `2`
- **anycast_gateway_mac** (`object`) - Anycast Gateway MAC (String, String, String, String)
- Default value: 20:20:00:00:00:aa
  - Default: `20:20:00:00:00:aa`
- **overlay_mode** (`string`) - Overlay Mode (String)
- Default value: cli
- Allowed values: cli, config-profile
  - Allowed: `cli`, `config-profile` | Default: `cli`
- **greenfield_cleanup** (`string`) - Greenfield Cleanup (String)
- Default value: Disable
- Allowed values: Enable, Disable
  - Allowed: `Enable`, `Disable` | Default: `Disable`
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
- **layer2_vlan_range** (`object`) - Layer2 Vlan Range (Object)

Elements:
- from (required)
- to
  - **from** (`integer`) **(required)** - From (Integer)
- Default value: 2300
- Minimum value: 2
- Maximum value: 4094
    - Default: `2300` | Range: 2 - 4094
  - **to** (`integer`) - To (Integer)
- Default value: 2999
- Minimum value: 2
- Maximum value: 4094
    - Default: `2999` | Range: 2 - 4094
- **layer3_vlan_range** (`object`) - Layer3 Vlan Range (Object)

Elements:
- from (required)
- to
  - **from** (`integer`) **(required)** - From (Integer)
- Default value: 2000
- Minimum value: 2
- Maximum value: 4094
    - Default: `2000` | Range: 2 - 4094
  - **to** (`integer`) - To (Integer)
- Default value: 2299
- Minimum value: 2
- Maximum value: 4094
    - Default: `2299` | Range: 2 - 4094
- **enable_l3_vni_no_vlan** (`boolean`) - Enable L3 Vni No Vlan (Boolean)
- Default value: false
  - Default: `false`
- **multisite_site_id** (`integer`) - Multisite Site ID (Integer)
- Minimum value: 1
- Maximum value: 281474976710655
  - Range: 1 - 281474976710655
- **vpc** (`object`) - vPC (Object)

Elements:
- peer_link_vlan
- peer_keep_alive
- auto_recovery_time
- delay_restore_time
- peer_link_port_ch...
  - **peer_link_vlan** (`integer`) - Peer Link Vlan (Integer)
- Default value: 3600
- Minimum value: 2
- Maximum value: 3967
    - Default: `3600` | Range: 2 - 3967
  - **peer_keep_alive** (`string`) - Peer Keep Alive (String)
- Default value: management
- Allowed values: loopback, management
    - Allowed: `loopback`, `management` | Default: `management`
  - **auto_recovery_time** (`integer`) - Auto Recovery Time (Integer)
- Default value: 360
- Minimum value: 240
- Maximum value: 3600
    - Default: `360` | Range: 240 - 3600
  - **delay_restore_time** (`integer`) - Delay Restore Time (Integer)
- Default value: 150
- Minimum value: 1
- Maximum value: 3600
    - Default: `150` | Range: 1 - 3600
  - **peer_link_port_channel_id** (`integer`) - Peer Link Port Channel ID (Integer)
- Default value: 500
- Minimum value: 1
- Maximum value: 4096
    - Default: `500` | Range: 1 - 4096
  - **ipv6_nd_sync** (`boolean`) - IPv6 ND Sync (Boolean)
- Default value: true
    - Default: `true`
  - **advertise_pip** (`boolean`) - Advertise Pip (Boolean)
- Default value: false
    - Default: `false`
  - **advertise_pip_border_only** (`boolean`) - Advertise Pip Border Only (Boolean)
- Default value: true
    - Default: `true`
  - **advertise_pip_border_gateway** (`boolean`) - Advertise Pip Border Gateway (Boolean)
  - **domain_id_range** (`string`) - Domain ID Range (String)
- Default value: 1-1000
    - Default: `1-1000`
  - **fabric_vpc_qos** (`boolean`) - Fabric vPC QoS (Boolean)
- Default value: false
    - Default: `false`
  - **fabric_vpc_qos_policy_name** (`string`) - Fabric vPC QoS Policy Name (String)
- Default value: spine_qos_for_fabric_vpc_peering
    - Default: `spine_qos_for_fabric_vpc_peering`
- **ptp** (`object`) - PTP (Object)

Elements:
- enable
- domain_id
- lb_id
- vlan_id
  - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
    - Default: `false`
  - **domain_id** (`integer`) - Domain ID (Integer)
- Maximum value: 127
    - Range: .. - 127
  - **lb_id** (`integer`) - Lb ID (Integer)
- Maximum value: 1023
    - Range: .. - 1023
  - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 2
- Maximum value: 3967
    - Range: 2 - 3967
- **snmp_server_host_trap** (`boolean`) - SNMP Server Host Trap (Boolean)
- Default value: true
  - Default: `true`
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
- **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- root_bridge_protocol (required)
- vlan_range
- mst_instance_range
- bridge_priority
  - **root_bridge_protocol** (`string`) **(required)** - Root Bridge Protocol (String)
- Default value: unmanaged
- Allowed values: rpvst+, mst, unmanaged
    - Allowed: `rpvst+`, `mst`, `unmanaged` | Default: `unmanaged`
  - **vlan_range** (`array`) - Vlan Range (List - Object)

Elements:
- from (required)
- to
    - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 3967
      - Range: 1 - 3967
    - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 3967
      - Range: 1 - 3967
  - **mst_instance_range** (`array`) - MST Instance Range (List - Object)

Elements:
- from (required)
- to
    - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 4094
      - Range: .. - 4094
    - **to** (`integer`) - To (Integer)
- Maximum value: 4094
      - Range: .. - 4094
  - **bridge_priority** (`integer`) - Bridge Priority (Integer)
- Allowed values: 0, 4096, 8192, 12288, 16384, 20480, 24576, 28672, 32768, 36864, 40960, 45056...
    - Allowed: `0`, `4096`, `8192`, `12288`, `16384`, `20480`, `24576`, `28672`, `32768`, `36864`, `40960`, `45056`, `49152`, `53248`, `57344`, `... +1 more`
- **auth_proto** (`string`) - Auth Proto (String)
- Default value: MD5
- Allowed values: MD5, SHA, MD5_DES, MD5_AES, SHA_DES, SHA_AES
  - Allowed: `MD5`, `SHA`, `MD5_DES`, `MD5_AES`, `SHA_DES`, `SHA_AES` | Default: `MD5`
- **dns_servers** (`array`) - DNS Servers (List - Object)

Elements:
- ip_address (required)
- vrf (required)
  - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
  - **vrf** (`string`) **(required)** - VRF (String)
- **ntp_servers** (`array`) - NTP Servers (List - Object)

Elements:
- ip_address (required)
- vrf (required)
  - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
  - **vrf** (`string`) **(required)** - VRF (String)
- **syslog_servers** (`array`) - Syslog Servers (List - Object)

Elements:
- ip_address (required)
- vrf (required)
- severity (required)
  - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
  - **vrf** (`string`) **(required)** - VRF (String)
  - **severity** (`integer`) **(required)** - Severity (Integer)
- Maximum value: 7
    - Range: .. - 7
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
- Default value: false
    - Default: `false`
  - **bootstrap_freeform** (`string`) - Bootstrap Freeform (String)
- **tcam_allocation** (`boolean`) - Tcam Allocation (Boolean)
- Default value: true
  - Default: `true`
- **spine_ibgp_peer_template_freeform** (`string`) - Spine Ibgp Peer Template Freeform (String)
- **leaf_ibgp_peer_template_freeform** (`string`) - Leaf Ibgp Peer Template Freeform (String)
- **aaa_freeform** (`string`) - AAA Freeform (String)
- **banner_freeform** (`string`) - Banner Freeform (String)
- **leaf_pre_interface_freeform** (`string`) - Leaf Pre Interface Freeform (String)
- **leaf_post_interface_freeform** (`string`) - Leaf Post Interface Freeform (String)
- **spine_pre_interface_freeform** (`string`) - Spine Pre Interface Freeform (String)
- **spine_post_interface_freeform** (`string`) - Spine Post Interface Freeform (String)
- **tor_pre_interface_freeform** (`string`) - Tor Pre Interface Freeform (String)
- **tor_post_interface_freeform** (`string`) - Tor Post Interface Freeform (String)
- **intra_fabric_link_freeform** (`string`) - Intra Fabric Link Freeform (String)
- **mpls_handoff** (`object`) - Mpls Handoff (Object)

Elements:
- enable
- loopback_id
- loopback_ip_range
- isis_net_area_number
  - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
    - Default: `false`
  - **loopback_id** (`integer`) - Loopback ID (Integer)
- Default value: 101
- Maximum value: 1023
    - Default: `101` | Range: .. - 1023
  - **loopback_ip_range** (`string`) - Loopback IP Range (String)
- Default value: 10.101.0.0/25
- IPv4 or IPv6 address
    - Default: `10.101.0.0/25`
  - **isis_net_area_number** (`string`) - ISIS Net Area Number (String)
- Default value: 0001
    - Default: `0001` | Pattern: `^[0-9a-fA-F]{4}$`
- **heartbeat_interval** (`integer`) - Heartbeat Interval (Integer)
- Default value: 190
- Minimum value: 150
- Maximum value: 5000
  - Default: `190` | Range: 150 - 5000
- **enable_ngoam** (`boolean`) - Enable Ngoam (Boolean)
- Default value: true
  - Default: `true`