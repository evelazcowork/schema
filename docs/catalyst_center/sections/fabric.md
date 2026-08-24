# CATALYST_CENTER: fabric

Fabric (Object)

Elements:
- l3_virtual_networks
- extranet_policies
- transits
- fabric_sites
- border_devices

## Attributes

- **l3_virtual_networks** (`array`) - L3 Virtual Networks (List - Object)

Elements:
- name (required)
- anchor_site
  - **name** (`string`) **(required)** - Name (String)
  - **anchor_site** (`string`) - Anchor Site (String)
- **extranet_policies** (`array`) - Extranet Policies (List - Object)

Elements:
- name (required)
- provider_virtual_network (required)
- subscriber_virtua...
  - **name** (`string`) **(required)** - Name (String)
  - **provider_virtual_network** (`string`) **(required)** - Provider Virtual Network (String)
  - **subscriber_virtual_networks** (`array`) **(required)** - Subscriber Virtual Networks (List - String)
  - **fabric_sites** (`array`) - Fabric Sites (List - String)
- **transits** (`array`) - Transits (List - Object)

Elements:
- name (required)
- type (required)
- routing_protocol_name
- autonomous_system_numb...
  - **name** (`string`) **(required)** - Name (String)
  - **type** (`string`) **(required)** - Type (String)
- Default value: IP_BASED_TRANSIT
- Allowed values: IP_BASED_TRANSIT, SDA_LISP_PUB_SUB_TRANSIT, SDA_LISP_B...
    - Allowed: `IP_BASED_TRANSIT`, `SDA_LISP_PUB_SUB_TRANSIT`, `SDA_LISP_BGP_TRANSIT` | Default: `IP_BASED_TRANSIT`
  - **routing_protocol_name** (`string`) - Routing Protocol Name (String)
- Default value: BGP
- Allowed values: BGP
    - Allowed: `BGP` | Default: `BGP`
  - **autonomous_system_number** (`integer`) - Autonomous System Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
    - Range: 1 - 4294967295
  - **multicast_over_sda_transit** (`boolean`) - Multicast Over Sda Transit (Boolean)
- Default value: false
    - Default: `false`
  - **control_plane_devices** (`array`) - Control Plane Devices (List - String)
  - **create_per_site** (`boolean`) - Create Per Site (Boolean)
- **fabric_sites** (`array`) - Fabric Sites (List - Object)

Elements:
- name (required)
- authentication_template
- pub_sub_enabled
- reconfigure
- l3...
  - **name** (`string`) **(required)** - Name (String)
  - **authentication_template** (`object`) - Authentication Template (Object)

Elements:
- name (required)
- dot1x_to_mab_fallback_timeout
- wake_on_lan
- number_of_...
    - **name** (`string`) **(required)** - Name (String)
- Default value: No Authentication
      - Default: `No Authentication`
    - **dot1x_to_mab_fallback_timeout** (`integer`) - Dot1X To Mab Fallback Timeout (Integer)
- Minimum value: 3
- Maximum value: 120
      - Range: 3 - 120
    - **wake_on_lan** (`boolean`) - Wake On Lan (Boolean)
    - **number_of_hosts** (`string`) - Number Of Hosts (String)
- Allowed values: Unlimited, Single
      - Allowed: `Unlimited`, `Single`
    - **bpdu_guard** (`boolean`) - BPDU Guard (Boolean)
    - **authentication_order** (`string`) - Authentication Order (String)
- Allowed values: mac, dot1x
      - Allowed: `mac`, `dot1x`
    - **pre_auth_acl** (`object`) - Pre Auth ACL (Object)

Elements:
- enabled
- implicit_action
- description
- access_contracts
      - **enabled** (`boolean`) - Enabled (Boolean)
      - **implicit_action** (`string`) - Implicit Action (String)
- Allowed values: DENY, PERMIT
        - Allowed: `DENY`, `PERMIT`
      - **description** (`string`) - Description (String)
      - **access_contracts** (`array`) - Access Contracts (List - Object)

Elements:
- action (required)
- port (required)
- protocol (required)
        - **action** (`string`) **(required)** - Action (String)
- Allowed values: PERMIT, DENY
          - Allowed: `PERMIT`, `DENY`
        - **port** (`string`) **(required)** - Port (String)
- Allowed values: domain, bootpc, bootps
          - Allowed: `domain`, `bootpc`, `bootps`
        - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TCP, UDP, TCP_UDP
          - Allowed: `TCP`, `UDP`, `TCP_UDP`
  - **pub_sub_enabled** (`boolean`) - Pub Sub Enabled (Boolean)
- Default value: false
    - Default: `false`
  - **reconfigure** (`boolean`) - Reconfigure (Boolean)
  - **l3_virtual_networks** (`array`) - L3 Virtual Networks (List - String)
  - **l2_virtual_networks** (`array`) - L2 Virtual Networks (List - Object)

Elements:
- name (required)
- vlan_name
- vlan_id
- traffic_type
- fabric_enabled_w...
    - **name** (`string`) **(required)** - Name (String)
    - **vlan_name** (`string`) - Vlan Name (String)
    - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 2
- Maximum value: 4093
      - Range: 2 - 4093
    - **traffic_type** (`string`) - Traffic Type (String)
- Allowed values: DATA, VOICE
      - Allowed: `DATA`, `VOICE`
    - **fabric_enabled_wireless** (`boolean`) - Fabric Enabled Wireless (Boolean)
    - **associated_l3_virtual_network_name** (`string`) - Associated L3 Virtual Network Name (String)
  - **anycast_gateways** (`array`) - Anycast Gateways (List - Object)

Elements:
- ip_pool_name (required)
- pool_type
- auto_generate_vlan_name
- vlan_name
...
    - **ip_pool_name** (`string`) **(required)** - IP Pool Name (String)
    - **pool_type** (`object`) - Pool Type (String, Null)
    - **auto_generate_vlan_name** (`boolean`) - Auto Generate Vlan Name (Boolean)
- Default value: false
      - Default: `false`
    - **vlan_name** (`string`) - Vlan Name (String)
    - **vlan_id** (`integer`) - Vlan ID (Integer)
- Minimum value: 2
- Maximum value: 4093
      - Range: 2 - 4093
    - **security_group_name** (`string`) - Security Group Name (String)
    - **ip_directed_broadcast** (`boolean`) - IP Directed Broadcast (Boolean)
- Default value: false
      - Default: `false`
    - **intra_subnet_routing_enabled** (`boolean`) - Intra Subnet Routing Enabled (Boolean)
- Default value: false
      - Default: `false`
    - **multiple_ip_to_mac_addresses** (`boolean`) - Multiple IP To MAC Addresses (Boolean)
- Default value: false
      - Default: `false`
    - **supplicant_based_extended_node_onboarding** (`boolean`) - Supplicant Based Extended Node Onboarding (Boolean)
    - **group_based_policy_enforcement_enabled** (`boolean`) - Group Based Policy Enforcement Enabled (Boolean)
    - **layer2_flooding** (`boolean`) - Layer2 Flooding (Boolean)
- Default value: false
      - Default: `false`
    - **traffic_type** (`string`) - Traffic Type (String)
- Default value: DATA
- Allowed values: DATA, VOICE
      - Allowed: `DATA`, `VOICE` | Default: `DATA`
    - **critical_pool** (`boolean`) - Critical Pool (Boolean)
- Default value: false
      - Default: `false`
    - **wireless_pool** (`boolean`) - Wireless Pool (Boolean)
- Default value: false
      - Default: `false`
    - **tcp_mss_adjustment** (`integer`) - Tcp Mss Adjustment (Integer)
- Minimum value: 500
- Maximum value: 1440
      - Range: 500 - 1440
    - **l3_virtual_network** (`string`) - L3 Virtual Network (String)
  - **wireless_ssids** (`array`) - Wireless Ssids (List - Object)

Elements:
- name (required)
- vlan_name (required)
    - **name** (`string`) **(required)** - Name (String)
    - **vlan_name** (`string`) **(required)** - Vlan Name (String)
  - **fabric_zones** (`array`) - Fabric Zones (List - Object)

Elements:
- name (required)
- authentication_template
- l3_virtual_networks
- anycast_gate...
    - **name** (`string`) **(required)** - Name (String)
    - **authentication_template** (`object`) - Authentication Template (Object)

Elements:
- name (required)
- dot1x_to_mab_fallback_timeout
- wake_on_lan
- number_of_...
      - **name** (`string`) **(required)** - Name (String)
      - **dot1x_to_mab_fallback_timeout** (`integer`) - Dot1X To Mab Fallback Timeout (Integer)
- Minimum value: 3
- Maximum value: 120
        - Range: 3 - 120
      - **wake_on_lan** (`boolean`) - Wake On Lan (Boolean)
      - **number_of_hosts** (`string`) - Number Of Hosts (String)
- Allowed values: Unlimited, Single
        - Allowed: `Unlimited`, `Single`
      - **bpdu_guard** (`boolean`) - BPDU Guard (Boolean)
      - **authentication_order** (`string`) - Authentication Order (String)
- Allowed values: mac, dot1x
        - Allowed: `mac`, `dot1x`
      - **pre_auth_acl** (`object`) - Pre Auth ACL (Object)

Elements:
- enabled
- implicit_action
- description
- access_contracts
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **implicit_action** (`string`) - Implicit Action (String)
- Allowed values: DENY, PERMIT
          - Allowed: `DENY`, `PERMIT`
        - **description** (`string`) - Description (String)
        - **access_contracts** (`array`) - Access Contracts (List - Object)

Elements:
- action (required)
- port (required)
- protocol (required)
          - **action** (`string`) **(required)** - Action (String)
- Allowed values: PERMIT, DENY
            - Allowed: `PERMIT`, `DENY`
          - **port** (`string`) **(required)** - Port (String)
- Allowed values: domain, bootpc, bootps
            - Allowed: `domain`, `bootpc`, `bootps`
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TCP, UDP, TCP_UDP
            - Allowed: `TCP`, `UDP`, `TCP_UDP`
    - **l3_virtual_networks** (`array`) - L3 Virtual Networks (List - String)
    - **anycast_gateways** (`array`) - Anycast Gateways (List - String)
    - **l2_virtual_networks** (`array`) - L2 Virtual Networks (List - String)
  - **multicast** (`object`) - Multicast (Object)

Elements:
- replication_mode
- wireless_multicast_enabled
- virtual_networks
    - **replication_mode** (`string`) - Replication Mode (String)
- Allowed values: NATIVE_MULTICAST, HEADEND_REPLICATION
      - Allowed: `NATIVE_MULTICAST`, `HEADEND_REPLICATION`
    - **wireless_multicast_enabled** (`boolean`) - Wireless Multicast Enabled (Boolean)
    - **virtual_networks** (`array`) - Virtual Networks (List - Object)

Elements:
- name (required)
- ip_pool_name (required)
- ipv4_ssm_ranges
- multicast_rp...
      - **name** (`string`) **(required)** - Name (String)
      - **ip_pool_name** (`string`) **(required)** - IP Pool Name (String)
      - **ipv4_ssm_ranges** (`array`) - Ipv4 Ssm Ranges (List - String)
      - **multicast_rps** (`array`) - Multicast Rps (List - Object)

Elements:
- name (required)
- rp_location (required)
- ipv4_address
- ipv6_address
- is_d...
        - **name** (`string`) **(required)** - Name (String)
        - **rp_location** (`string`) **(required)** - Rp Location (String)
- Allowed values: FABRIC, EXTERNAL
          - Allowed: `FABRIC`, `EXTERNAL`
        - **ipv4_address** (`string`) - Ipv4 Address (String)
- IPv4 or IPv6 address
        - **ipv6_address** (`string`) - IPv6 Address (String)
- IPv4 or IPv6 address
        - **is_default_v4_rp** (`boolean`) - Is Default V4 Rp (Boolean)
        - **is_default_v6_rp** (`boolean`) - Is Default V6 Rp (Boolean)
        - **fabric_rps** (`array`) - Fabric Rps (List - String)
        - **ipv4_asm_ranges** (`array`) - Ipv4 Asm Ranges (List - String)
        - **ipv6_asm_ranges** (`array`) - IPv6 Asm Ranges (List - String)
- **border_devices** (`array`) - Border Devices (List - Object)

Elements:
- name (required)
- border_types (required)
- sda_transit
- affinity_id_prime
...
  - **name** (`string`) **(required)** - Name (String)
  - **border_types** (`array`) **(required)** - Border Types (List - String)
  - **sda_transit** (`string`) - Sda Transit (String)
  - **affinity_id_prime** (`integer`) - Affinity ID Prime (Integer)
- Maximum value: 2147483647
    - Range: .. - 2147483647
  - **affinity_id_decider** (`integer`) - Affinity ID Decider (Integer)
- Maximum value: 2147483647
    - Range: .. - 2147483647
  - **connected_to_internet** (`boolean`) - Connected To Internet (Boolean)
  - **multicast_over_transit** (`boolean`) - Multicast Over Transit (Boolean)
  - **import_external_routes** (`boolean`) - Import External Routes (Boolean)
  - **default_exit** (`boolean`) - Default Exit (Boolean)
  - **border_priority** (`integer`) - Border Priority (Integer)
- Minimum value: 1
- Maximum value: 10
    - Range: 1 - 10
  - **prepend_autonomous_system_count** (`integer`) - Prepend Autonomous System Count (Integer)
- Minimum value: 1
- Maximum value: 10
    - Range: 1 - 10
  - **local_autonomous_system_number** (`integer`) - Local Autonomous System Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
    - Range: 1 - 4294967295
  - **external_handoff_pool** (`string`) - External Handoff Pool (String)
  - **l2_handoffs** (`object`) - L2 Handoffs (Object)

Elements:
- l2_without_anycast_gateway
- l2_with_anycast_gateway
    - **l2_without_anycast_gateway** (`object`) - L2 Without Anycast Gateway (Object)

Elements:
- vlans
- interfaces
      - **vlans** (`array`) - Vlans (List - Object)

Elements:
- name (required)
- external_vlan
        - **name** (`string`) **(required)** - Name (String)
        - **external_vlan** (`integer`) - External Vlan (Integer)
- Minimum value: 2
- Maximum value: 4094
          - Range: 2 - 4094
      - **interfaces** (`array`) - Interfaces (List - String)
    - **l2_with_anycast_gateway** (`array`) - L2 With Anycast Gateway (List - Object)

Elements:
- l3_virtual_network (required)
- ip_pool_name (required)
- external_...
      - **l3_virtual_network** (`string`) **(required)** - L3 Virtual Network (String)
      - **ip_pool_name** (`string`) **(required)** - IP Pool Name (String)
      - **external_vlan** (`integer`) - External Vlan (Integer)
- Minimum value: 2
- Maximum value: 4094
        - Range: 2 - 4094
      - **interfaces** (`array`) - Interfaces (List - String)
  - **l3_handoffs** (`array`) - L3 Handoffs (List - Object)

Elements:
- name (required)
- interfaces (required)
    - **name** (`string`) **(required)** - Name (String)
    - **interfaces** (`array`) **(required)** - Interfaces (List - Object)

Elements:
- name (required)
- virtual_networks (required)
      - **name** (`string`) **(required)** - Name (String)
      - **virtual_networks** (`array`) **(required)** - Virtual Networks (List - Object)

Elements:
- name (required)
- local_ip_address
- peer_ip_address
- peer_ipv6_address
-...
        - **name** (`string`) **(required)** - Name (String)
        - **local_ip_address** (`string`) - Local IP Address (String)
- IPv4 or IPv6 address
        - **peer_ip_address** (`string`) - Peer IP Address (String)
- IPv4 or IPv6 address
        - **peer_ipv6_address** (`string`) - Peer IPv6 Address (String)
- IPv4 or IPv6 address
        - **local_ipv6_address** (`string`) - Local IPv6 Address (String)
- IPv4 or IPv6 address
        - **tcp_mss_adjustment** (`integer`) - Tcp Mss Adjustment (Integer)
- Minimum value: 500
- Maximum value: 1440
          - Range: 500 - 1440
        - **vlan** (`integer`) **(required)** - Vlan (Integer)
- Minimum value: 2
- Maximum value: 4093
          - Range: 2 - 4093