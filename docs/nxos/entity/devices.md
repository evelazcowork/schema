# NXOS: devices

Devices (List - Object)

Elements:
- name (required)
- url (required)
- managed
- device_groups
- variables
- configuration
- templates
- cli_templates

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **url** (`string`) **(required)** - Url (String)
- **managed** (`boolean`) - Managed (Boolean)
- Default value: true
  - Default: `true`
- **device_groups** (`array`) - Device Groups (List - String)
- **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
- **configuration** (`object`) - Configuration (Object)

Elements:
- aaa
- analytics
- arp
- banner
- bfd
- cdp
- community_lists
- dhcp
- dns
- security...
  - **aaa** (`object`) - AAA (Object)

Elements:
- tacacs
- users
- authentication
- authorization
- accounting
    - **tacacs** (`object`) - Tacacs (Object)

Elements:
- deadtime
- key
- key_encryption
- retries
- source_interface_type
- source_interface_id
- t...
      - **deadtime** (`object`) - Deadtime (Integer, String)
      - **key** (`string`) - Key (String)
      - **key_encryption** (`object`) - Key Encryption (String, String)
      - **retries** (`object`) - Retries (Integer, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **timeout** (`object`) - Timeout (Integer, String)
      - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- test_authentication_protocol
- key
- key_encryption
- test_idle_t...
        - **host** (`string`) **(required)** - Host (String)
        - **test_authentication_protocol** (`object`) - Test Authentication Protocol (String, String)
        - **key** (`string`) - Key (String)
        - **key_encryption** (`object`) - Key Encryption (String, String)
        - **test_idle_time** (`object`) - Test Idle Time (Integer, String)
        - **test_password** (`string`) - Test Password (String)
        - **test_password_type** (`object`) - Test Password Type (String, String)
        - **test_username** (`string`) - Test Username (String)
        - **port** (`object`) - Port (Integer, String)
        - **retries** (`object`) - Retries (Integer, String)
        - **single_connection** (`boolean`) - Single Connection (Boolean)
        - **timeout** (`object`) - Timeout (Integer, String)
      - **server_groups** (`array`) - Server Groups (List - Object)

Elements:
- name (required)
- deadtime
- source_interface_type
- source_interface_id
- vr...
        - **name** (`string`) **(required)** - Name (String)
        - **deadtime** (`object`) - Deadtime (Integer, String)
        - **source_interface_type** (`object`) - Source Interface Type (String, String)
        - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
        - **vrf** (`string`) - VRF (String)
        - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- order
          - **host** (`string`) **(required)** - Host (String)
          - **order** (`object`) - Order (Integer, String)
    - **users** (`object`) - Users (Object)

Elements:
- password_strength_check
- service_password_recovery
- max_logins
- userpassphrase
- accounts
      - **password_strength_check** (`boolean`) - Password Strength Check (Boolean)
      - **service_password_recovery** (`boolean`) - Service Password Recovery (Boolean)
      - **max_logins** (`object`) - Max Logins (Integer, String)
      - **userpassphrase** (`object`) - Userpassphrase (Object)

Elements:
- min_length
- max_length
- default_lifetime
- default_gracetime
- default_warntime
-...
        - **min_length** (`object`) - Min Length (Integer, String)
        - **max_length** (`object`) - Max Length (Integer, String)
        - **default_lifetime** (`object`) - Default Lifetime (Integer, String)
        - **default_gracetime** (`object`) - Default Gracetime (Integer, String)
        - **default_warntime** (`object`) - Default Warntime (Integer, String)
        - **sequence_alphabet_length** (`object`) - Sequence Alphabet Length (Integer, String)
        - **sequence_keyboard_length** (`object`) - Sequence Keyboard Length (Integer, String)
        - **min_unique** (`object`) - Min Unique (Integer, String)
      - **accounts** (`array`) - Accounts (List - Object)

Elements:
- username (required)
- expiration
- expires
- password
- password_encryption_type
-...
        - **username** (`string`) **(required)** - Username (String)
        - **expiration** (`string`) - Expiration (String)
        - **expires** (`boolean`) - Expires (Boolean)
        - **password** (`string`) - Password (String)
        - **password_encryption_type** (`object`) - Password Encryption Type (String, String)
        - **shelltype** (`object`) - Shelltype (String, String)
        - **roles** (`array`) - Roles (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
    - **authentication** (`object`) - Authentication (Object)

Elements:
- default_role
- radius_directed_request
- tacacs_directed_request
- login_default_gr...
      - **default_role** (`object`) - Default Role (String, String)
      - **radius_directed_request** (`boolean`) - Radius Directed Request (Boolean)
      - **tacacs_directed_request** (`boolean`) - Tacacs Directed Request (Boolean)
      - **login_default_groups** (`object`) - Login Default Groups (Array, String)
      - **login_default_fallback** (`boolean`) - Login Default Fallback (Boolean)
      - **login_default_local** (`boolean`) - Login Default Local (Boolean)
      - **login_default_none** (`boolean`) - Login Default None (Boolean)
      - **login_default_error_enable** (`boolean`) - Login Default Error Enable (Boolean)
      - **login_default_invalid_username_log** (`boolean`) - Login Default Invalid Username Log (Boolean)
      - **login_console_groups** (`object`) - Login Console Groups (Array, String)
      - **login_console_fallback** (`boolean`) - Login Console Fallback (Boolean)
      - **login_console_local** (`boolean`) - Login Console Local (Boolean)
      - **login_console_none** (`boolean`) - Login Console None (Boolean)
      - **login_console_error_enable** (`boolean`) - Login Console Error Enable (Boolean)
      - **login_console_invalid_username_log** (`boolean`) - Login Console Invalid Username Log (Boolean)
    - **authorization** (`array`) - Authorization (List - Object)

Elements:
- command_type (required)
- groups
- none
- local
      - **command_type** (`object`) **(required)** - Command Type (String, String)
      - **groups** (`object`) - Groups (Array, String)
      - **none** (`boolean`) - None (Boolean)
      - **local** (`boolean`) - Local (Boolean)
    - **accounting** (`object`) - Accounting (Object)

Elements:
- groups
- none
- local
      - **groups** (`object`) - Groups (Array, String)
      - **none** (`boolean`) - None (Boolean)
      - **local** (`boolean`) - Local (Boolean)
  - **analytics** (`object`) - Analytics (Object)

Elements:
- shutdown
- flow_timeout
- flow_profiles
- flow_events
- flow_filters
- flow_records
- fl...
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **flow_timeout** (`object`) - Flow Timeout (Integer, String)
    - **flow_profiles** (`array`) - Flow Profiles (List - Object)

Elements:
- name (required)
- burst_interval_shift
- collect_interval
- ip_packet_id_shif...
      - **name** (`string`) **(required)** - Name (String)
      - **burst_interval_shift** (`object`) - Burst Interval Shift (Integer, String)
      - **collect_interval** (`object`) - Collect Interval (Integer, String)
      - **ip_packet_id_shift** (`object`) - IP Packet ID Shift (Integer, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **seq_num_guess_threshold_high** (`object`) - Seq Num Guess Threshold High (Integer, String)
      - **seq_num_guess_threshold_low** (`object`) - Seq Num Guess Threshold Low (Integer, String)
      - **source_port** (`object`) - Source Port (Integer, String)
    - **flow_events** (`array`) - Flow Events (List - Object)

Elements:
- name (required)
- capture_acl_drops
- capture_blackhole
- capture_buffer_drops
...
      - **name** (`string`) **(required)** - Name (String)
      - **capture_acl_drops** (`boolean`) - Capture ACL Drops (Boolean)
      - **capture_blackhole** (`boolean`) - Capture Blackhole (Boolean)
      - **capture_buffer_drops** (`boolean`) - Capture Buffer Drops (Boolean)
      - **capture_fwd_drops** (`boolean`) - Capture Fwd Drops (Boolean)
      - **capture_ip_df** (`boolean`) - Capture IP Df (Boolean)
      - **capture_receive_window_zero** (`boolean`) - Capture Receive Window Zero (Boolean)
      - **capture_tos** (`object`) - Capture Tos (Integer, String)
      - **capture_ttl** (`object`) - Capture TTL (Integer, String)
      - **event_export_max** (`object`) - Event Export Max (Integer, String)
      - **group_drop_events** (`boolean`) - Group Drop Events (Boolean)
      - **group_latency_events** (`boolean`) - Group Latency Events (Boolean)
      - **group_packet_events** (`boolean`) - Group Packet Events (Boolean)
      - **latency_threshold** (`object`) - Latency Threshold (Integer, String)
      - **latency_threshold_unit** (`object`) - Latency Threshold Unit (String, String)
    - **flow_filters** (`array`) - Flow Filters (List - Object)

Elements:
- name (required)
- ipv4_acl
- ipv6_acl
- ce_acl
      - **name** (`string`) **(required)** - Name (String)
      - **ipv4_acl** (`string`) - Ipv4 ACL (String)
      - **ipv6_acl** (`string`) - IPv6 ACL (String)
      - **ce_acl** (`string`) - Ce ACL (String)
    - **flow_records** (`array`) - Flow Records (List - Object)

Elements:
- name (required)
- collect
- match
      - **name** (`string`) **(required)** - Name (String)
      - **collect** (`array`) - Collect (List - String)
      - **match** (`array`) - Match (List - String)
    - **flow_exporters** (`array`) - Flow Exporters (List - Object)

Elements:
- name (required)
- description
- destination
- transport_udp
- dscp
- events_...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **destination** (`object`) - Destination (String, String)
      - **transport_udp** (`object`) - Transport Udp (Integer, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **events_transport_udp** (`object`) - Events Transport Udp (Integer, String)
      - **inband_interface** (`boolean`) - Inband Interface (Boolean)
      - **source_address** (`object`) - Source Address (String, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **v9** (`boolean`) - V9 (Boolean)
      - **version** (`object`) - Version (String, String)
      - **vrf** (`string`) - VRF (String)
    - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- record
- exporter_bucket_ids
      - **name** (`string`) **(required)** - Name (String)
      - **record** (`string`) - Record (String)
      - **exporter_bucket_ids** (`array`) - Exporter Bucket Ids (List - Object)

Elements:
- id (required)
- hash_high
- hash_low
- exporters
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **hash_high** (`object`) - Hash High (Integer, String)
        - **hash_low** (`object`) - Hash Low (Integer, String)
        - **exporters** (`array`) - Exporters (List - String)
    - **flow_system_config** (`object`) - Flow System Config (Object)

Elements:
- direction
- exporter_id
- switch_latency
- traffic_analytics
- monitor
- profil...
      - **direction** (`object`) - Direction (String, String)
      - **exporter_id** (`object`) - Exporter ID (Integer, String)
      - **switch_latency** (`boolean`) - Switch Latency (Boolean)
      - **traffic_analytics** (`boolean`) - Traffic Analytics (Boolean)
      - **monitor** (`string`) - Monitor (String)
      - **profile** (`string`) - Profile (String)
      - **event** (`string`) - Event (String)
      - **filter** (`string`) - Filter (String)
    - **flow_traffic_analytics** (`object`) - Flow Traffic Analytics (Object)

Elements:
- name
- db_size
- filter_export_interval
- mode_interface
- udp_port
      - **name** (`string`) - Name (String)
      - **db_size** (`object`) - Db Size (Integer, String)
      - **filter_export_interval** (`object`) - Filter Export Interval (Integer, String)
      - **mode_interface** (`boolean`) - Mode Interface (Boolean)
      - **udp_port** (`object`) - Udp Port (Integer, String)
  - **arp** (`object`) - ARP (Object)

Elements:
- timeout
- cache_limit
- cache_syslog_rate
- cache_intf_limit
- adjacency_route_distance
- cos
...
    - **timeout** (`object`) - Timeout (Integer, String)
    - **cache_limit** (`object`) - Cache Limit (Integer, String)
    - **cache_syslog_rate** (`object`) - Cache Syslog Rate (Integer, String)
    - **cache_intf_limit** (`object`) - Cache Intf Limit (Integer, String)
    - **adjacency_route_distance** (`object`) - Adjacency Route Distance (Integer, String)
    - **cos** (`object`) - CoS (Integer, String)
    - **off_list_timeout** (`object`) - Off List Timeout (Integer, String)
    - **evpn_timeout** (`object`) - Evpn Timeout (Integer, String)
    - **suppression_timeout** (`object`) - Suppression Timeout (Integer, String)
    - **allow_static_arp_outside_subnet** (`boolean`) - Allow Static ARP Outside Subnet (Boolean)
    - **unnum_svi_sw_replication** (`boolean`) - Unnum SVI Sw Replication (Boolean)
    - **rarp_fabric_forwarding** (`boolean`) - Rarp Fabric Forwarding (Boolean)
    - **rarp_fabric_forwarding_rate_limit** (`object`) - Rarp Fabric Forwarding Rate Limit (Integer, String)
    - **outside_subnet** (`boolean`) - Outside Subnet (Boolean)
    - **inspection** (`object`) - Inspection (Object)

Elements:
- log_buffer_entries
- validate_dst_mac
- validate_ip
- validate_src_mac
      - **log_buffer_entries** (`object`) - Log Buffer Entries (Integer, String)
      - **validate_dst_mac** (`boolean`) - Validate Dst MAC (Boolean)
      - **validate_ip** (`boolean`) - Validate IP (Boolean)
      - **validate_src_mac** (`boolean`) - Validate Src MAC (Boolean)
  - **banner** (`object`) - Banner (Object)

Elements:
- motd
- exec
    - **motd** (`string`) - Motd (String)
    - **exec** (`string`) - Exec (String)
  - **bfd** (`object`) - BFD (Object)

Elements:
- echo_interface_type
- echo_interface_id
- hardware_offload
- slow_timer
- startup_timer
    - **echo_interface_type** (`object`) - Echo Interface Type (String, String)
    - **echo_interface_id** (`object`) - Echo Interface ID (String, Integer)
    - **hardware_offload** (`boolean`) - Hardware Offload (Boolean)
    - **slow_timer** (`object`) - Slow Timer (Integer, String)
    - **startup_timer** (`object`) - Startup Timer (Integer, String)
  - **cdp** (`object`) - CDP (Object)

Elements:
- timer
- holdtime
- advertise
- format_device_id
- pnp_startup_vlan
    - **timer** (`object`) - Timer (Integer, String)
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **advertise** (`object`) - Advertise (String, String)
    - **format_device_id** (`object`) - Format Device ID (String, String)
    - **pnp_startup_vlan** (`object`) - Pnp Startup Vlan (Integer, String)
  - **community_lists** (`array`) - Community Lists (List - Object)

Elements:
- name (required)
- mode
- entries
    - **name** (`object`) **(required)** - Name (String, String)
    - **mode** (`object`) - Mode (String, String)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- seq (required)
- action
- regex
- communities
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **regex** (`string`) - Regex (String)
      - **communities** (`array`) - Communities (List - String)
  - **dhcp** (`object`) - DHCP (Object)

Elements:
- ip_dhcp_relay
- ip_dhcp_smart_relay_global
- ip_dhcp_packet_strict_validation
- ipv6_dhcp_rel...
    - **ip_dhcp_relay** (`object`) - IP DHCP Relay (Object)

Elements:
- enabled
- information_option
- information_option_trust
- information_option_vpn
- i...
      - **enabled** (`boolean`) - Enabled (Boolean)
      - **information_option** (`boolean`) - Information Option (Boolean)
      - **information_option_trust** (`boolean`) - Information Option Trust (Boolean)
      - **information_option_vpn** (`boolean`) - Information Option VPN (Boolean)
      - **information_trust_all** (`boolean`) - Information Trust All (Boolean)
      - **information_option_server_id_override** (`boolean`) - Information Option Server ID Override (Boolean)
      - **sub_option_circuit_id_customized** (`boolean`) - Sub Option Circuit ID Customized (Boolean)
      - **sub_option_circuit_id_format_string** (`string`) - Sub Option Circuit ID Format String (String)
      - **sub_option_type_cisco** (`boolean`) - Sub Option Type Cisco (Boolean)
      - **sub_option_format_non_tlv** (`boolean`) - Sub Option Format Non Tlv (Boolean)
      - **v4_over_v6** (`boolean`) - V4 Over V6 (Boolean)
    - **ip_dhcp_smart_relay_global** (`boolean`) - IP DHCP Smart Relay Global (Boolean)
    - **ip_dhcp_packet_strict_validation** (`boolean`) - IP DHCP Packet Strict Validation (Boolean)
    - **ipv6_dhcp_relay** (`object`) - IPv6 DHCP Relay (Object)

Elements:
- enabled
- information_option_vpn
- option_type_cisco
- option79
- iapd_route_add
-...
      - **enabled** (`boolean`) - Enabled (Boolean)
      - **information_option_vpn** (`boolean`) - Information Option VPN (Boolean)
      - **option_type_cisco** (`boolean`) - Option Type Cisco (Boolean)
      - **option79** (`boolean`) - Option79 (Boolean)
      - **iapd_route_add** (`boolean`) - Iapd Route Add (Boolean)
      - **smart_relay_global** (`boolean`) - Smart Relay Global (Boolean)
    - **ip_dhcp_snooping** (`object`) - IP DHCP Snooping (Object)

Elements:
- enabled
- information_option
- verify_mac_address
- sub_option_format_non_tlv
- s...
      - **enabled** (`boolean`) - Enabled (Boolean)
      - **information_option** (`boolean`) - Information Option (Boolean)
      - **verify_mac_address** (`boolean`) - Verify MAC Address (Boolean)
      - **sub_option_format_non_tlv** (`boolean`) - Sub Option Format Non Tlv (Boolean)
      - **sub_option_circuit_id_format_string** (`string`) - Sub Option Circuit ID Format String (String)
  - **dns** (`object`) - DNS (Object)

Elements:
- domain_lookup
- domain_name
    - **domain_lookup** (`boolean`) - Domain Lookup (Boolean)
    - **domain_name** (`string`) - Domain Name (String)
  - **security_group** (`object`) - Security Group (Object)

Elements:
- mac_segmentation
- security_groups
- class_maps
- policy_maps
    - **mac_segmentation** (`object`) - MAC Segmentation (String, String)
    - **security_groups** (`array`) - Security Groups (List - Object)

Elements:
- id (required)
- name
- match_connected_endpoints_ipv4
- match_connected_end...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **name** (`string`) - Name (String)
      - **match_connected_endpoints_ipv4** (`array`) - Match Connected Endpoints Ipv4 (List - Object)

Elements:
- vrf (required)
- address (required)
        - **vrf** (`string`) **(required)** - VRF (String)
        - **address** (`object`) **(required)** - Address (String, String)
      - **match_connected_endpoints_ipv6** (`array`) - Match Connected Endpoints IPv6 (List - Object)

Elements:
- vrf (required)
- address (required)
        - **vrf** (`string`) **(required)** - VRF (String)
        - **address** (`object`) **(required)** - Address (String, String)
      - **match_vlans** (`object`) - Match Vlans (Object)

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
    - **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- description
- filter_entries
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **filter_entries** (`array`) - Filter Entries (List - Object)

Elements:
- name (required)
- dscp
- fragments
- icmpv4_type
- icmpv6_type
        - **name** (`string`) **(required)** - Name (String)
        - **dscp** (`object`) - DSCP (Integer, String)
        - **fragments** (`boolean`) - Fragments (Boolean)
        - **icmpv4_type** (`object`) - Icmpv4 Type (Integer, String)
        - **icmpv6_type** (`object`) - Icmpv6 Type (Integer, String)
    - **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- description
- classes
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **classes** (`array`) - Classes (List - Object)

Elements:
- class (required)
- action
- count
- log
- redirect
        - **class** (`string`) **(required)** - Class (String)
        - **action** (`object`) - Action (String, String)
        - **count** (`boolean`) - Count (Boolean)
        - **log** (`boolean`) - Log (Boolean)
        - **redirect** (`string`) - Redirect (String)
  - **evpn** (`object`) - Evpn (Object)

Elements:
- multisite_border_gateway
- vnis
    - **multisite_border_gateway** (`object`) - Multisite Border Gateway (Object)

Elements:
- site_id (required)
- dci_advertise_pip
- delay_restore_time
- df_election...
      - **site_id** (`object`) **(required)** - Site ID (Integer, String)
      - **dci_advertise_pip** (`boolean`) - Dci Advertise Pip (Boolean)
      - **delay_restore_time** (`object`) - Delay Restore Time (Integer, String)
      - **df_election_time** (`object`) - Df Election Time (Number, String)
      - **fabric_advertise_pip** (`boolean`) - Fabric Advertise Pip (Boolean)
      - **split_horizon_per_site** (`boolean`) - Split Horizon Per Site (Boolean)
    - **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni (required)
- rd
- route_target_both_auto
- route_target_imports
- route_target_exp...
      - **vni** (`object`) **(required)** - Vni (Integer, String)
      - **rd** (`string`) - Rd (String)
      - **route_target_both_auto** (`boolean`) - Route Target Both Auto (Boolean)
      - **route_target_imports** (`object`) - Route Target Imports (Array, String)
      - **route_target_exports** (`object`) - Route Target Exports (Array, String)
      - **table_map** (`string`) - Table Map (String)
      - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
  - **fabric_forwarding** (`object`) - Fabric Forwarding (Object)

Elements:
- anycast_gateway_mac
- distance
- limit_vlan_mac
- selective_host_probe
    - **anycast_gateway_mac** (`object`) - Anycast Gateway MAC (String, String)
    - **distance** (`object`) - Distance (Integer, String)
    - **limit_vlan_mac** (`object`) - Limit Vlan MAC (Integer, String)
    - **selective_host_probe** (`boolean`) - Selective Host Probe (Boolean)
  - **feature** (`object`) - Feature (Object)

Elements:
- analytics
- bash_shell
- bfd
- bgp
- dhcp
- evpn
- fabric_forwarding
- grpc
- hsrp
- inter...
    - **analytics** (`boolean`) - Analytics (Boolean)
    - **bash_shell** (`boolean`) - Bash Shell (Boolean)
    - **bfd** (`boolean`) - BFD (Boolean)
    - **bgp** (`boolean`) - BGP (Boolean)
    - **dhcp** (`boolean`) - DHCP (Boolean)
    - **evpn** (`boolean`) - Evpn (Boolean)
    - **fabric_forwarding** (`boolean`) - Fabric Forwarding (Boolean)
    - **grpc** (`boolean`) - Grpc (Boolean)
    - **hsrp** (`boolean`) - Hsrp (Boolean)
    - **interface_vlan** (`boolean`) - Interface Vlan (Boolean)
    - **isis** (`boolean`) - ISIS (Boolean)
    - **lacp** (`boolean`) - Lacp (Boolean)
    - **lldp** (`boolean`) - LLDP (Boolean)
    - **macsec** (`boolean`) - Macsec (Boolean)
    - **netflow** (`boolean`) - Netflow (Boolean)
    - **ngmvpn** (`boolean`) - Ngmvpn (Boolean)
    - **ngoam** (`boolean`) - Ngoam (Boolean)
    - **nv_overlay** (`boolean`) - Nv Overlay (Boolean)
    - **nxapi** (`boolean`) - Nxapi (Boolean)
    - **ospf** (`boolean`) - OSPF (Boolean)
    - **ospfv3** (`boolean`) - Ospfv3 (Boolean)
    - **pim** (`boolean`) - Pim (Boolean)
    - **ptp** (`boolean`) - PTP (Boolean)
    - **private_vlan** (`boolean`) - Private Vlan (Boolean)
    - **scp_server** (`boolean`) - Scp Server (Boolean)
    - **sflow** (`boolean`) - Sflow (Boolean)
    - **security_group** (`boolean`) - Security Group (Boolean)
    - **service_acceleration** (`boolean`) - Service Acceleration (Boolean)
    - **sftp_server** (`boolean`) - Sftp Server (Boolean)
    - **ssh** (`boolean`) - SSH (Boolean)
    - **tacacs** (`boolean`) - Tacacs (Boolean)
    - **telemetry** (`boolean`) - Telemetry (Boolean)
    - **telnet** (`boolean`) - Telnet (Boolean)
    - **udld** (`boolean`) - Udld (Boolean)
    - **vn_segment_vlan_based** (`boolean`) - Vn Segment Vlan Based (Boolean)
    - **vpc** (`boolean`) - vPC (Boolean)
  - **feature_set** (`object`) - Feature Set (Object)

Elements:
- fex
- mpls
- virtualization
    - **fex** (`boolean`) - FEX (Boolean)
    - **mpls** (`boolean`) - Mpls (Boolean)
    - **virtualization** (`boolean`) - Virtualization (Boolean)
  - **ip_access_lists** (`array`) - IP Access Lists (List - Object)

Elements:
- name (required)
- fragments
- ignore_routable
- statistics_per_entry
- entr...
    - **name** (`string`) **(required)** - Name (String)
    - **fragments** (`object`) - Fragments (String, String)
    - **ignore_routable** (`boolean`) - Ignore Routable (Boolean)
    - **statistics_per_entry** (`boolean`) - Statistics Per Entry (Boolean)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence_number (required)
- remark
- action
- protocol
- source
- destination
- ds...
      - **sequence_number** (`object`) **(required)** - Sequence Number (Integer, String)
      - **remark** (`string`) - Remark (String)
      - **action** (`object`) - Action (String, String)
      - **protocol** (`object`) - Protocol (String, String, Integer, String)
      - **source** (`object`) - Source (Object)

Elements:
- prefix
- prefix_length
- prefix_mask
- addrgroup
- port_operator
- port_1
- port_2
- portgr...
        - **prefix** (`object`) - Prefix (String, String, String)
        - **prefix_length** (`object`) - Prefix Length (Integer, String)
        - **prefix_mask** (`object`) - Prefix Mask (String, String)
        - **addrgroup** (`string`) - Addrgroup (String)
        - **port_operator** (`object`) - Port Operator (String, String)
        - **port_1** (`object`) - Port 1 (String, Integer, String)
        - **port_2** (`object`) - Port 2 (String, Integer, String)
        - **portgroup** (`string`) - Portgroup (String)
      - **destination** (`object`) - Destination (Object)

Elements:
- prefix
- prefix_length
- prefix_mask
- addrgroup
- port_operator
- port_1
- port_2
- p...
        - **prefix** (`object`) - Prefix (String, String, String)
        - **prefix_length** (`object`) - Prefix Length (Integer, String)
        - **prefix_mask** (`object`) - Prefix Mask (String, String)
        - **addrgroup** (`string`) - Addrgroup (String)
        - **port_operator** (`object`) - Port Operator (String, String)
        - **port_1** (`object`) - Port 1 (String, Integer, String)
        - **port_2** (`object`) - Port 2 (String, Integer, String)
        - **portgroup** (`string`) - Portgroup (String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **fragment** (`boolean`) - Fragment (Boolean)
      - **log** (`boolean`) - Log (Boolean)
      - **established** (`boolean`) - Established (Boolean)
      - **ack** (`boolean`) - Ack (Boolean)
      - **fin** (`boolean`) - Fin (Boolean)
      - **psh** (`boolean`) - Psh (Boolean)
      - **rst** (`boolean`) - Rst (Boolean)
      - **syn** (`boolean`) - Syn (Boolean)
      - **urg** (`boolean`) - Urg (Boolean)
      - **icmp_type** (`object`) - Icmp Type (Integer, String)
      - **icmp_code** (`object`) - Icmp Code (Integer, String)
      - **icmp_message** (`object`) - Icmp Message (String, String)
      - **http_method** (`object`) - Http Method (String, String)
      - **time_range** (`string`) - Time Range (String)
      - **redirect** (`string`) - Redirect (String)
      - **packet_length_operator** (`object`) - Packet Length Operator (String, String)
      - **packet_length_1** (`object`) - Packet Length 1 (Integer, String)
      - **packet_length_2** (`object`) - Packet Length 2 (Integer, String)
      - **precedence** (`object`) - Precedence (String, Integer, String)
      - **vlan** (`object`) - Vlan (Integer, String)
      - **vni** (`object`) - Vni (Integer, String)
      - **rev** (`boolean`) - Rev (Boolean)
      - **tcp_flags_mask** (`object`) - Tcp Flags Mask (Integer, String)
      - **tcp_option_length** (`object`) - Tcp Option Length (Integer, String)
      - **igmp_type** (`object`) - IGMP Type (Integer, String)
      - **capture_session** (`object`) - Capture Session (Integer, String)
      - **dscp_mask** (`object`) - DSCP Mask (Integer, String)
      - **load_share** (`boolean`) - Load Share (Boolean)
      - **priority_all** (`boolean`) - Priority All (Boolean)
      - **protocol_mask** (`string`) - Protocol Mask (String)
      - **redirect_all_interface_type** (`object`) - Redirect All Interface Type (String, String)
      - **redirect_all_interface_id** (`object`) - Redirect All Interface ID (String, Integer)
      - **telemetry_path** (`boolean`) - Telemetry Path (Boolean)
      - **telemetry_queue** (`boolean`) - Telemetry Queue (Boolean)
      - **tos** (`object`) - Tos (Integer, String)
      - **ttl** (`object`) - TTL (Integer, String)
  - **ipv6_access_lists** (`array`) - IPv6 Access Lists (List - Object)

Elements:
- name (required)
- extension_header
- fragments
- ignore_routable
- statis...
    - **name** (`string`) **(required)** - Name (String)
    - **extension_header** (`object`) - Extension Header (String, String)
    - **fragments** (`object`) - Fragments (String, String)
    - **ignore_routable** (`boolean`) - Ignore Routable (Boolean)
    - **statistics_per_entry** (`boolean`) - Statistics Per Entry (Boolean)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence_number (required)
- remark
- action
- protocol
- source
- destination
- ds...
      - **sequence_number** (`object`) **(required)** - Sequence Number (Integer, String)
      - **remark** (`string`) - Remark (String)
      - **action** (`object`) - Action (String, String)
      - **protocol** (`object`) - Protocol (String, String, Integer, String)
      - **source** (`object`) - Source (Object)

Elements:
- prefix
- prefix_length
- prefix_mask
- addrgroup
- port_operator
- port_1
- port_2
- portgr...
        - **prefix** (`object`) - Prefix (String, String, String)
        - **prefix_length** (`object`) - Prefix Length (Integer, String)
        - **prefix_mask** (`object`) - Prefix Mask (String, String)
        - **addrgroup** (`string`) - Addrgroup (String)
        - **port_operator** (`object`) - Port Operator (String, String)
        - **port_1** (`object`) - Port 1 (String, Integer, String)
        - **port_2** (`object`) - Port 2 (String, Integer, String)
        - **portgroup** (`string`) - Portgroup (String)
      - **destination** (`object`) - Destination (Object)

Elements:
- prefix
- prefix_length
- prefix_mask
- addrgroup
- port_operator
- port_1
- port_2
- p...
        - **prefix** (`object`) - Prefix (String, String, String)
        - **prefix_length** (`object`) - Prefix Length (Integer, String)
        - **prefix_mask** (`object`) - Prefix Mask (String, String)
        - **addrgroup** (`string`) - Addrgroup (String)
        - **port_operator** (`object`) - Port Operator (String, String)
        - **port_1** (`object`) - Port 1 (String, Integer, String)
        - **port_2** (`object`) - Port 2 (String, Integer, String)
        - **portgroup** (`string`) - Portgroup (String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **flow_label** (`object`) - Flow Label (Integer, String)
      - **fragment** (`boolean`) - Fragment (Boolean)
      - **log** (`boolean`) - Log (Boolean)
      - **established** (`boolean`) - Established (Boolean)
      - **ack** (`boolean`) - Ack (Boolean)
      - **fin** (`boolean`) - Fin (Boolean)
      - **psh** (`boolean`) - Psh (Boolean)
      - **rst** (`boolean`) - Rst (Boolean)
      - **syn** (`boolean`) - Syn (Boolean)
      - **urg** (`boolean`) - Urg (Boolean)
      - **icmp_type** (`object`) - Icmp Type (Integer, String)
      - **icmp_code** (`object`) - Icmp Code (Integer, String)
      - **icmp_message** (`object`) - Icmp Message (String, String)
      - **http_method** (`object`) - Http Method (String, String)
      - **time_range** (`string`) - Time Range (String)
      - **redirect** (`string`) - Redirect (String)
      - **packet_length_operator** (`object`) - Packet Length Operator (String, String)
      - **packet_length_1** (`object`) - Packet Length 1 (Integer, String)
      - **packet_length_2** (`object`) - Packet Length 2 (Integer, String)
      - **vlan** (`object`) - Vlan (Integer, String)
      - **vni** (`object`) - Vni (Integer, String)
      - **rev** (`boolean`) - Rev (Boolean)
      - **tcp_flags_mask** (`object`) - Tcp Flags Mask (Integer, String)
      - **tcp_option_length** (`object`) - Tcp Option Length (Integer, String)
      - **capture_session** (`object`) - Capture Session (Integer, String)
      - **dscp_mask** (`object`) - DSCP Mask (Integer, String)
      - **load_share** (`boolean`) - Load Share (Boolean)
      - **priority_all** (`boolean`) - Priority All (Boolean)
      - **protocol_mask** (`string`) - Protocol Mask (String)
      - **redirect_all_interface_type** (`object`) - Redirect All Interface Type (String, String)
      - **redirect_all_interface_id** (`object`) - Redirect All Interface ID (String, Integer)
      - **telemetry_path** (`boolean`) - Telemetry Path (Boolean)
      - **telemetry_queue** (`boolean`) - Telemetry Queue (Boolean)
  - **ip_prefix_lists** (`array`) - IP Prefix Lists (List - Object)

Elements:
- name (required)
- description
- entries
    - **name** (`object`) **(required)** - Name (String, String)
    - **description** (`string`) - Description (String)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- seq (required)
- action
- prefix
- mask
- ge
- le
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **prefix** (`object`) - Prefix (String, String)
      - **mask** (`object`) - Mask (String, String)
      - **ge** (`object`) - Ge (Integer, String)
      - **le** (`object`) - Le (Integer, String)
  - **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
- description
- entries
    - **name** (`object`) **(required)** - Name (String, String)
    - **description** (`string`) - Description (String)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- seq (required)
- action
- prefix
- mask
- ge
- le
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **prefix** (`object`) - Prefix (String, String)
      - **mask** (`object`) - Mask (Integer, String)
      - **ge** (`object`) - Ge (Integer, String)
      - **le** (`object`) - Le (Integer, String)
  - **key_chains** (`array`) - Key Chains (List - Object)

Elements:
- name (required)
- keys
    - **name** (`string`) **(required)** - Name (String)
    - **keys** (`array`) - Keys (List - Object)

Elements:
- id (required)
- cryptographic_algorithm
- encryption_type
- key_string
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **cryptographic_algorithm** (`object`) - Cryptographic Algorithm (String, String)
      - **encryption_type** (`object`) - Encryption Type (String, String)
      - **key_string** (`string`) - Key String (String)
  - **lldp** (`object`) - LLDP (Object)

Elements:
- holdtime
- reinit
- timer
- tlv_select
- portid_subtype
- chassis_id
- port_channel
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **reinit** (`object`) - Reinit (Integer, String)
    - **timer** (`object`) - Timer (Integer, String)
    - **tlv_select** (`string`) - Tlv Select (String)
    - **portid_subtype** (`object`) - Portid Subtype (String, String)
    - **chassis_id** (`boolean`) - Chassis ID (Boolean)
    - **port_channel** (`boolean`) - Port Channel (Boolean)
  - **logging** (`object`) - Logging (Object)

Elements:
- level
- facilities
- logfile_name
- logfile_severity
- logfile_size
- logfile_persistent_t...
    - **level** (`object`) - Level (String, String)
    - **facilities** (`array`) - Facilities (List - Object)

Elements:
- name (required)
- level
      - **name** (`object`) **(required)** - Name (String, String)
      - **level** (`object`) - Level (String, String)
    - **logfile_name** (`string`) - Logfile Name (String)
    - **logfile_severity** (`object`) - Logfile Severity (String, String)
    - **logfile_size** (`object`) - Logfile Size (Integer, String)
    - **logfile_persistent_threshold** (`object`) - Logfile Persistent Threshold (Integer, String)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **timestamp** (`object`) - Timestamp (String, String)
    - **monitor** (`boolean`) - Monitor (Boolean)
    - **monitor_severity** (`object`) - Monitor Severity (String, String)
    - **console** (`boolean`) - Console (Boolean)
    - **console_severity** (`object`) - Console Severity (String, String)
    - **origin_id_type** (`object`) - Origin ID Type (String, String)
    - **origin_id_value** (`string`) - Origin ID Value (String)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- severity
- port
- use_vrf
- facility
- transport
- trustpoint_cli...
      - **host** (`string`) **(required)** - Host (String)
      - **severity** (`object`) - Severity (String, String)
      - **port** (`object`) - Port (Integer, String)
      - **use_vrf** (`string`) - Use VRF (String)
      - **facility** (`object`) - Facility (String, String)
      - **transport** (`object`) - Transport (String, String)
      - **trustpoint_client_identity** (`string`) - Trustpoint Client Identity (String)
  - **nd** (`object`) - ND (Object)

Elements:
- drop_nd_fragments
- queue_packets
- allow_static_neighbor_outside_subnet
- switch_packets
- agi...
    - **drop_nd_fragments** (`boolean`) - Drop ND Fragments (Boolean)
    - **queue_packets** (`boolean`) - Queue Packets (Boolean)
    - **allow_static_neighbor_outside_subnet** (`boolean`) - Allow Static Neighbor Outside Subnet (Boolean)
    - **switch_packets** (`object`) - Switch Packets (String, String)
    - **aging_interval** (`object`) - Aging Interval (Integer, String)
    - **cache_limit** (`object`) - Cache Limit (Integer, String)
    - **cache_syslog_rate** (`object`) - Cache Syslog Rate (Integer, String)
    - **adjacency_route_distance** (`object`) - Adjacency Route Distance (Integer, String)
    - **off_list_timeout** (`object`) - Off List Timeout (Integer, String)
    - **solicit_na** (`object`) - Solicit Na (String, String)
    - **solicit_neighbor_advertisement** (`boolean`) - Solicit Neighbor Advertisement (Boolean)
    - **solicit_na_interval** (`object`) - Solicit Na Interval (Integer, String)
  - **netflow** (`object`) - Netflow (Object)

Elements:
- exporters
- records
- monitors
- hardware_profiles
- class_maps
    - **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
- description
- destination
- dscp
- source_interface_type
- sour...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **destination** (`object`) - Destination (String, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **transport_udp** (`object`) - Transport Udp (Integer, String)
      - **version** (`object`) - Version (String, String)
      - **vrf** (`string`) - VRF (String)
    - **records** (`array`) - Records (List - Object)

Elements:
- name (required)
- description
- collect_counter_bytes
- collect_counter_packets
- c...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **collect_counter_bytes** (`boolean`) - Collect Counter Bytes (Boolean)
      - **collect_counter_packets** (`boolean`) - Collect Counter Packets (Boolean)
      - **collect_timestamp_sys_uptime_first** (`boolean`) - Collect Timestamp Sys Uptime First (Boolean)
      - **collect_timestamp_sys_uptime_last** (`boolean`) - Collect Timestamp Sys Uptime Last (Boolean)
      - **match_datalink_ethertype** (`boolean`) - Match Datalink Ethertype (Boolean)
      - **match_datalink_mac_destination_address** (`boolean`) - Match Datalink MAC Destination Address (Boolean)
      - **match_datalink_mac_source_address** (`boolean`) - Match Datalink MAC Source Address (Boolean)
      - **match_datalink_vlan** (`boolean`) - Match Datalink Vlan (Boolean)
      - **match_ip_protocol** (`boolean`) - Match IP Protocol (Boolean)
      - **match_ip_tos** (`boolean`) - Match IP Tos (Boolean)
      - **match_ipv4_source_address** (`boolean`) - Match Ipv4 Source Address (Boolean)
      - **match_ipv4_destination_address** (`boolean`) - Match Ipv4 Destination Address (Boolean)
      - **match_ipv6_source_address** (`boolean`) - Match IPv6 Source Address (Boolean)
      - **match_ipv6_destination_address** (`boolean`) - Match IPv6 Destination Address (Boolean)
      - **match_transport_source_port** (`boolean`) - Match Transport Source Port (Boolean)
      - **match_transport_destination_port** (`boolean`) - Match Transport Destination Port (Boolean)
    - **monitors** (`array`) - Monitors (List - Object)

Elements:
- name (required)
- description
- record
- exporter_1
- exporter_2
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **record** (`string`) - Record (String)
      - **exporter_1** (`string`) - Exporter 1 (String)
      - **exporter_2** (`string`) - Exporter 2 (String)
    - **hardware_profiles** (`array`) - Hardware Profiles (List - Object)

Elements:
- name (required)
- burst_interval_shift
- export_interval
- ip_packet_id_s...
      - **name** (`string`) **(required)** - Name (String)
      - **burst_interval_shift** (`object`) - Burst Interval Shift (Integer, String)
      - **export_interval** (`object`) - Export Interval (Integer, String)
      - **ip_packet_id_shift** (`object`) - IP Packet ID Shift (Integer, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **source_port** (`object`) - Source Port (Integer, String)
    - **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- match_acls
      - **name** (`string`) **(required)** - Name (String)
      - **match_acls** (`array`) - Match ACLs (List - String)
  - **ntp** (`object`) - NTP (Object)

Elements:
- authenticate
- logging
- logging_level
- master
- master_stratum
- passive
- allow_control
- a...
    - **authenticate** (`boolean`) - Authenticate (Boolean)
    - **logging** (`boolean`) - Logging (Boolean)
    - **logging_level** (`object`) - Logging Level (String, String)
    - **master** (`boolean`) - Master (Boolean)
    - **master_stratum** (`object`) - Master Stratum (Integer, String)
    - **passive** (`boolean`) - Passive (Boolean)
    - **allow_control** (`boolean`) - Allow Control (Boolean)
    - **allow_private** (`boolean`) - Allow Private (Boolean)
    - **allow_control_rate_limit** (`object`) - Allow Control Rate Limit (Integer, String)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **access_group_match_all** (`boolean`) - Access Group Match All (Boolean)
    - **access_group_peer** (`string`) - Access Group Peer (String)
    - **access_group_query_only** (`string`) - Access Group Query Only (String)
    - **access_group_serve** (`string`) - Access Group Serve (String)
    - **access_group_serve_only** (`string`) - Access Group Serve Only (String)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- ip (required)
- use_vrf
- key
- prefer
- minpoll
- maxpoll
      - **ip** (`object`) **(required)** - IP (String, String)
      - **use_vrf** (`string`) - Use VRF (String)
      - **key** (`object`) - Key (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **minpoll** (`object`) - Minpoll (Integer, String)
      - **maxpoll** (`object`) - Maxpoll (Integer, String)
    - **peers** (`array`) - Peers (List - Object)

Elements:
- ip (required)
- use_vrf
- key
- prefer
- minpoll
- maxpoll
      - **ip** (`object`) **(required)** - IP (String, String)
      - **use_vrf** (`string`) - Use VRF (String)
      - **key** (`object`) - Key (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **minpoll** (`object`) - Minpoll (Integer, String)
      - **maxpoll** (`object`) - Maxpoll (Integer, String)
  - **ptp** (`object`) - PTP (Object)

Elements:
- domain
- priority1
- priority2
- device_type
- source
- source_ipv6
- vrf
- vrf_ipv6
- offload...
    - **domain** (`object`) - Domain (Integer, String)
    - **priority1** (`object`) - Priority1 (Integer, String)
    - **priority2** (`object`) - Priority2 (Integer, String)
    - **device_type** (`object`) - Device Type (String, String)
    - **source** (`object`) - Source (String, String)
    - **source_ipv6** (`object`) - Source IPv6 (String, String)
    - **vrf** (`string`) - VRF (String)
    - **vrf_ipv6** (`string`) - VRF IPv6 (String)
    - **offload** (`boolean`) - Offload (Boolean)
    - **clock_operation_one_step** (`boolean`) - Clock Operation One Step (Boolean)
    - **clock_identity** (`string`) - Clock Identity (String)
    - **clock_periodic_update** (`boolean`) - Clock Periodic Update (Boolean)
    - **clock_periodic_update_interval** (`object`) - Clock Periodic Update Interval (Integer, String)
    - **clock_sync_auto** (`boolean`) - Clock Sync Auto (Boolean)
    - **using_system_clock** (`boolean`) - Using System Clock (Boolean)
    - **management** (`boolean`) - Management (Boolean)
    - **forward_version1** (`boolean`) - Forward Version1 (Boolean)
    - **scale_on_1g** (`boolean`) - Scale On 1G (Boolean)
    - **convergence_time** (`object`) - Convergence Time (Integer, String)
    - **correction_range** (`object`) - Correction Range (Integer, String)
    - **correction_range_logging** (`boolean`) - Correction Range Logging (Boolean)
    - **mean_path_delay** (`object`) - Mean Path Delay (Integer, String)
    - **delay_tolerance_mean_path** (`boolean`) - Delay Tolerance Mean Path (Boolean)
    - **delay_tolerance_mean_path_value** (`object`) - Delay Tolerance Mean Path Value (Integer, String)
    - **delay_tolerance_reverse_path** (`boolean`) - Delay Tolerance Reverse Path (Boolean)
    - **delay_tolerance_reverse_path_value** (`object`) - Delay Tolerance Reverse Path Value (Integer, String)
    - **pdelay_req_interval** (`object`) - Pdelay Req Interval (Integer, String)
    - **grandmaster_capable** (`boolean`) - Grandmaster Capable (Boolean)
    - **grandmaster_capable_convergence_time** (`object`) - Grandmaster Capable Convergence Time (Integer, String)
    - **multi_domain** (`boolean`) - Multi Domain (Boolean)
    - **multi_domain_transition_attributes_priority1** (`object`) - Multi Domain Transition Attributes Priority1 (Integer, String)
    - **multi_domain_transition_attributes_priority2** (`object`) - Multi Domain Transition Attributes Priority2 (Integer, String)
    - **enhanced_client_scale** (`boolean`) - Enhanced Client Scale (Boolean)
    - **acl_redirect** (`boolean`) - ACL Redirect (Boolean)
    - **ipv6_multicast_scope_tx** (`object`) - IPv6 Multicast Scope TX (Integer, String)
    - **ipv6_multicast_scope_rx** (`object`) - IPv6 Multicast Scope RX (Integer, String)
    - **notification_gm_change** (`boolean`) - Notification Gm Change (Boolean)
    - **notification_parent_change** (`boolean`) - Notification Parent Change (Boolean)
    - **notification_high_correction** (`boolean`) - Notification High Correction (Boolean)
    - **notification_high_correction_interval** (`object`) - Notification High Correction Interval (Integer, String)
    - **notification_high_correction_periodic_notification** (`boolean`) - Notification High Correction Periodic Notification (Boolean)
    - **notification_port_state_change** (`boolean`) - Notification Port State Change (Boolean)
    - **notification_port_state_change_category** (`object`) - Notification Port State Change Category (String, String)
    - **notification_port_state_change_interval** (`object`) - Notification Port State Change Interval (Integer, String)
    - **notification_port_state_change_periodic_notification** (`boolean`) - Notification Port State Change Periodic Notification (Boolean)
    - **domains** (`array`) - Domains (List - Object)

Elements:
- domain (required)
- clock_accuracy_threshold
- clock_class_threshold
- priority
      - **domain** (`object`) **(required)** - Domain (Integer, String)
      - **clock_accuracy_threshold** (`object`) - Clock Accuracy Threshold (Integer, String)
      - **clock_class_threshold** (`object`) - Clock Class Threshold (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
  - **qos** (`object`) - QoS (Object)

Elements:
- class_maps
- policy_maps
- queuing_policy_maps
- system_service_policy_queuing_output
- system...
    - **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- match_type
- match_dscp_values
      - **name** (`string`) **(required)** - Name (String)
      - **match_type** (`object`) - Match Type (String, String)
      - **match_dscp_values** (`object`) - Match DSCP Values (Array, String)
    - **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
      - **name** (`string`) **(required)** - Name (String)
      - **match_type** (`object`) - Match Type (String, String)
      - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- set_qos_group
- police
        - **name** (`string`) **(required)** - Name (String)
        - **set_qos_group** (`object`) - Set QoS Group (Integer, String)
        - **police** (`object`) - Police (Object)

Elements:
- cir_rate (required)
- cir_unit
- bc_rate
- bc_unit
- pir_rate
- pir_unit
- be_rate
- be_uni...
          - **cir_rate** (`object`) **(required)** - Cir Rate (Integer, String)
          - **cir_unit** (`object`) - Cir Unit (String, String)
          - **bc_rate** (`object`) - Bc Rate (Integer, String)
          - **bc_unit** (`object`) - Bc Unit (String, String)
          - **pir_rate** (`object`) - Pir Rate (Integer, String)
          - **pir_unit** (`object`) - Pir Unit (String, String)
          - **be_rate** (`object`) - Be Rate (Integer, String)
          - **be_unit** (`object`) - Be Unit (String, String)
          - **conform_action** (`object`) - Conform Action (String, String)
          - **conform_set_cos** (`object`) - Conform Set CoS (Integer, String)
          - **conform_set_dscp** (`object`) - Conform Set DSCP (Integer, String)
          - **conform_set_precedence** (`object`) - Conform Set Precedence (String, String)
          - **conform_set_qos_group** (`object`) - Conform Set QoS Group (Integer, String)
          - **exceed_action** (`object`) - Exceed Action (String, String)
          - **exceed_set_cos** (`object`) - Exceed Set CoS (Integer, String)
          - **exceed_set_dscp** (`object`) - Exceed Set DSCP (Integer, String)
          - **exceed_set_precedence** (`object`) - Exceed Set Precedence (String, String)
          - **exceed_set_qos_group** (`object`) - Exceed Set QoS Group (Integer, String)
          - **violate_action** (`object`) - Violate Action (String, String)
          - **violate_set_cos** (`object`) - Violate Set CoS (Integer, String)
          - **violate_set_dscp** (`object`) - Violate Set DSCP (Integer, String)
          - **violate_set_precedence** (`object`) - Violate Set Precedence (String, String)
          - **violate_set_qos_group** (`object`) - Violate Set QoS Group (Integer, String)
    - **queuing_policy_maps** (`array`) - Queuing Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
      - **name** (`string`) **(required)** - Name (String)
      - **match_type** (`object`) - Match Type (String, String)
      - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- priority_level
- bandwidth_remaining_percent
        - **name** (`string`) **(required)** - Name (String)
        - **priority_level** (`object`) - Priority Level (Integer, String)
        - **bandwidth_remaining_percent** (`object`) - Bandwidth Remaining Percent (Integer, String)
    - **system_service_policy_queuing_output** (`string`) - System Service Policy Queuing Output (String)
    - **system_service_policy_queuing_output_statistics** (`boolean`) - System Service Policy Queuing Output Statistics (Boolean)
    - **network_class_maps** (`array`) - Network Class Maps (List - Object)

Elements:
- name (required)
- match_type
- match_cos_values
      - **name** (`string`) **(required)** - Name (String)
      - **match_type** (`object`) - Match Type (String, String)
      - **match_cos_values** (`object`) - Match CoS Values (Array, String)
    - **network_policy_maps** (`array`) - Network Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
      - **name** (`string`) **(required)** - Name (String)
      - **match_type** (`object`) - Match Type (String, String)
      - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- mtu
- no_drop
- pause_pfc_cos
- pause_receive
- pause_buffer_size...
        - **name** (`string`) **(required)** - Name (String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **no_drop** (`boolean`) - No Drop (Boolean)
        - **pause_pfc_cos** (`object`) - Pause Pfc CoS (Array, String)
        - **pause_receive** (`boolean`) - Pause Receive (Boolean)
        - **pause_buffer_size** (`object`) - Pause Buffer Size (Integer, String)
        - **pause_headroom** (`object`) - Pause Headroom (Integer, String)
        - **pause_dynamic** (`object`) - Pause Dynamic (Integer, String)
        - **pause_threshold** (`object`) - Pause Threshold (Integer, String)
        - **pause_resume_threshold** (`object`) - Pause Resume Threshold (Integer, String)
        - **pause_resume_offset** (`object`) - Pause Resume Offset (Integer, String)
    - **system_service_policy_network** (`string`) - System Service Policy Network (String)
    - **system_service_policy_network_statistics** (`boolean`) - System Service Policy Network Statistics (Boolean)
  - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- name (required)
- pbr_statistics
- entries
    - **name** (`object`) **(required)** - Name (String, String)
    - **pbr_statistics** (`boolean`) - Pbr Statistics (Boolean)
    - **entries** (`array`) - Entries (List - Object)

Elements:
- order (required)
- action
- description
- drop_on_fail_v4
- drop_on_fail_v6
- force...
      - **order** (`object`) **(required)** - Order (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **description** (`string`) - Description (String)
      - **drop_on_fail_v4** (`boolean`) - Drop On Fail V4 (Boolean)
      - **drop_on_fail_v6** (`boolean`) - Drop On Fail V6 (Boolean)
      - **force_order_v4** (`boolean`) - Force Order V4 (Boolean)
      - **force_order_v6** (`boolean`) - Force Order V6 (Boolean)
      - **load_share_v4** (`boolean`) - Load Share V4 (Boolean)
      - **load_share_v6** (`boolean`) - Load Share V6 (Boolean)
      - **set_default_next_hop_v4** (`boolean`) - Set Default Next Hop V4 (Boolean)
      - **set_default_next_hop_v6** (`boolean`) - Set Default Next Hop V6 (Boolean)
      - **set_vrf_v4** (`boolean`) - Set VRF V4 (Boolean)
      - **set_vrf_v6** (`boolean`) - Set VRF V6 (Boolean)
      - **verify_availability_v4** (`boolean`) - Verify Availability V4 (Boolean)
      - **verify_availability_v6** (`boolean`) - Verify Availability V6 (Boolean)
      - **match_ip_address_prefix_list** (`string`) - Match IP Address Prefix List (String)
      - **match_ipv6_address_prefix_list** (`string`) - Match IPv6 Address Prefix List (String)
      - **match_ip_address_access_list** (`string`) - Match IP Address Access List (String)
      - **match_ip_next_hop_prefix_list** (`string`) - Match IP Next Hop Prefix List (String)
      - **match_community** (`string`) - Match Community (String)
      - **match_community_exact_match** (`boolean`) - Match Community Exact Match (Boolean)
      - **match_tags** (`object`) - Match Tags (Array, String)
      - **set_community** (`string`) - Set Community (String)
      - **set_community_additive** (`boolean`) - Set Community Additive (Boolean)
      - **set_community_none** (`boolean`) - Set Community None (Boolean)
      - **set_local_preference** (`object`) - Set Local Preference (Integer, String)
      - **set_metric** (`string`) - Set Metric (String)
      - **set_metric_delay** (`object`) - Set Metric Delay (Integer, String)
      - **set_metric_load** (`object`) - Set Metric Load (Integer, String)
      - **set_metric_mtu** (`object`) - Set Metric MTU (Integer, String)
      - **set_metric_reliability** (`object`) - Set Metric Reliability (Integer, String)
      - **set_metric_type** (`object`) - Set Metric Type (String, String)
      - **set_path_selection_advertise** (`object`) - Set Path Selection Advertise (String, String)
      - **set_evpn_gateway_ip** (`object`) - Set Evpn Gateway IP (String, String)
      - **set_evpn_gateway_ip_type** (`object`) - Set Evpn Gateway IP Type (String, String)
      - **set_ip_next_hop_peer_address** (`boolean`) - Set IP Next Hop Peer Address (Boolean)
      - **set_ip_next_hop_unchanged** (`boolean`) - Set IP Next Hop Unchanged (Boolean)
      - **set_ip_next_hop_redist_unchanged** (`boolean`) - Set IP Next Hop Redist Unchanged (Boolean)
      - **set_ipv6_next_hop_peer_address** (`boolean`) - Set IPv6 Next Hop Peer Address (Boolean)
      - **set_ipv6_next_hop_unchanged** (`boolean`) - Set IPv6 Next Hop Unchanged (Boolean)
      - **set_ipv6_next_hop_redist_unchanged** (`boolean`) - Set IPv6 Next Hop Redist Unchanged (Boolean)
  - **routing** (`object`) - Routing (Object)

Elements:
- ospf_processes
- ospfv3_processes
- isis_instances
- pim
- bgp
- ip_routes
- ipv6_routes
    - **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- name (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_refer...
      - **name** (`string`) **(required)** - Name (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
      - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **capability_vrf_lite** (`object`) - Capability VRF Lite (String, String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
      - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
      - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
      - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
      - **distance** (`object`) - Distance (Integer, String)
      - **down_bit_ignore** (`boolean`) - Down Bit Ignore (Boolean)
      - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **name_lookup** (`boolean`) - Name Lookup (Boolean)
      - **name_lookup_use_vrf** (`string`) - Name Lookup Use VRF (String)
      - **rfc1583compatibility** (`boolean`) - Rfc1583Compatibility (Boolean)
      - **router_id** (`object`) - Router ID (String, String)
      - **max_metric_router_lsa** (`object`) - Max Metric Router LSA (Object)

Elements:
- on_startup_wait_for_bgp
- external_lsa
- external_lsa_max_metric
- include_s...
        - **on_startup_wait_for_bgp** (`string`) - On Startup Wait For BGP (String)
        - **external_lsa** (`boolean`) - External LSA (Boolean)
        - **external_lsa_max_metric** (`object`) - External LSA Max Metric (Integer, String)
        - **include_stub** (`boolean`) - Include Stub (Boolean)
        - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
        - **summary_lsa_max_metric** (`object`) - Summary LSA Max Metric (Integer, String)
        - **on_startup** (`boolean`) - On Startup (Boolean)
        - **on_startup_timeout** (`object`) - On Startup Timeout (Integer, String)
      - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- authentication
- default_cost
- nssa_no_redistribution
- no_summary
-...
        - **id** (`object`) **(required)** - ID (String, Integer)
        - **authentication** (`object`) - Authentication (String, String)
        - **default_cost** (`object`) - Default Cost (Integer, String)
        - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
        - **no_summary** (`boolean`) - No Summary (Boolean)
        - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
        - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
        - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
        - **type** (`object`) - Type (String, String)
      - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- asn
- route_map
        - **protocol** (`object`) **(required)** - Protocol (String, String)
        - **protocol_instance** (`string`) - Protocol Instance (String)
        - **asn** (`object`) - Asn (String, Integer)
        - **route_map** (`string`) - Route Map (String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_reference_bandwi...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
        - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **capability_vrf_lite** (`object`) - Capability VRF Lite (String, String)
        - **default_metric** (`object`) - Default Metric (Integer, String)
        - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
        - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
        - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
        - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
        - **distance** (`object`) - Distance (Integer, String)
        - **down_bit_ignore** (`boolean`) - Down Bit Ignore (Boolean)
        - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
        - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
        - **name_lookup** (`boolean`) - Name Lookup (Boolean)
        - **name_lookup_use_vrf** (`string`) - Name Lookup Use VRF (String)
        - **rfc1583compatibility** (`boolean`) - Rfc1583Compatibility (Boolean)
        - **router_id** (`object`) - Router ID (String, String)
        - **max_metric_router_lsa** (`object`) - Max Metric Router LSA (Object)

Elements:
- on_startup_wait_for_bgp
- external_lsa
- external_lsa_max_metric
- include_s...
          - **on_startup_wait_for_bgp** (`string`) - On Startup Wait For BGP (String)
          - **external_lsa** (`boolean`) - External LSA (Boolean)
          - **external_lsa_max_metric** (`object`) - External LSA Max Metric (Integer, String)
          - **include_stub** (`boolean`) - Include Stub (Boolean)
          - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
          - **summary_lsa_max_metric** (`object`) - Summary LSA Max Metric (Integer, String)
          - **on_startup** (`boolean`) - On Startup (Boolean)
          - **on_startup_timeout** (`object`) - On Startup Timeout (Integer, String)
        - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- authentication
- default_cost
- nssa_no_redistribution
- no_summary
-...
          - **id** (`object`) **(required)** - ID (String, Integer)
          - **authentication** (`object`) - Authentication (String, String)
          - **default_cost** (`object`) - Default Cost (Integer, String)
          - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
          - **no_summary** (`boolean`) - No Summary (Boolean)
          - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
          - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
          - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
          - **type** (`object`) - Type (String, String)
        - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- asn
- route_map
          - **protocol** (`object`) **(required)** - Protocol (String, String)
          - **protocol_instance** (`string`) - Protocol Instance (String)
          - **asn** (`object`) - Asn (String, Integer)
          - **route_map** (`string`) - Route Map (String)
    - **ospfv3_processes** (`array`) - Ospfv3 Processes (List - Object)

Elements:
- name (required)
- flush_routes
- isolate
- shutdown
- auto_cost_reference_...
      - **name** (`string`) **(required)** - Name (String)
      - **flush_routes** (`boolean`) - Flush Routes (Boolean)
      - **isolate** (`boolean`) - Isolate (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
      - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
      - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
      - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
      - **name_lookup** (`boolean`) - Name Lookup (Boolean)
      - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
      - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- type
- redistribute
- nssa_translate_type7
- summary
- nssa_translate...
        - **id** (`object`) **(required)** - ID (String, Integer)
        - **type** (`object`) - Type (String, String)
        - **redistribute** (`boolean`) - Redistribute (Boolean)
        - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
        - **summary** (`boolean`) - Summary (Boolean)
        - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
      - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- distance
- default_metric
- default_route_nssa...
        - **address_family** (`object`) **(required)** - Address Family (String, String)
        - **distance** (`object`) - Distance (Integer, String)
        - **default_metric** (`object`) - Default Metric (Integer, String)
        - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
        - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- auto_cost_reference_bandwidth
- auto_cost_reference_bandwi...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
        - **auto_cost_reference_bandwidth_unit** (`object`) - Auto Cost Reference Bandwidth Unit (String, String)
        - **router_id** (`object`) - Router ID (String, String)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
        - **discard_route_external** (`boolean`) - Discard Route External (Boolean)
        - **discard_route_internal** (`boolean`) - Discard Route Internal (Boolean)
        - **name_lookup** (`boolean`) - Name Lookup (Boolean)
        - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
        - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- type
- redistribute
- nssa_translate_type7
- summary
- nssa_translate...
          - **id** (`object`) **(required)** - ID (String, Integer)
          - **type** (`object`) - Type (String, String)
          - **redistribute** (`boolean`) - Redistribute (Boolean)
          - **nssa_translate_type7** (`object`) - Nssa Translate Type7 (String, String)
          - **summary** (`boolean`) - Summary (Boolean)
          - **nssa_translate_type7_suppress_fa** (`boolean`) - Nssa Translate Type7 Suppress Fa (Boolean)
        - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- distance
- default_metric
- default_route_nssa...
          - **address_family** (`object`) **(required)** - Address Family (String, String)
          - **distance** (`object`) - Distance (Integer, String)
          - **default_metric** (`object`) - Default Metric (Integer, String)
          - **default_route_nssa_abr_pbit_clear** (`boolean`) - Default Route Nssa Abr Pbit Clear (Boolean)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
    - **isis_instances** (`array`) - ISIS Instances (List - Object)

Elements:
- name (required)
- flush_routes
- isolate
- shutdown
- authentication_check_l...
      - **name** (`string`) **(required)** - Name (String)
      - **flush_routes** (`boolean`) - Flush Routes (Boolean)
      - **isolate** (`boolean`) - Isolate (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **authentication_check_level_1** (`boolean`) - Authentication Check Level 1 (Boolean)
      - **authentication_check_level_2** (`boolean`) - Authentication Check Level 2 (Boolean)
      - **authentication_key_chain_level_1** (`string`) - Authentication Key Chain Level 1 (String)
      - **authentication_key_chain_level_2** (`string`) - Authentication Key Chain Level 2 (String)
      - **authentication_type_level_1** (`object`) - Authentication Type Level 1 (String, String)
      - **authentication_type_level_2** (`object`) - Authentication Type Level 2 (String, String)
      - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
      - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
      - **is_type** (`object`) - Is Type (String, String)
      - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
      - **metric_style** (`object`) - Metric Style (String, String)
      - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
      - **net** (`string`) - Net (String)
      - **passive_interface_default** (`object`) - Passive Interface Default (String, String)
      - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
      - **queue_limit** (`object`) - Queue Limit (Integer, String)
      - **set_overload_bit** (`object`) - Set Overload Bit (String, String)
      - **set_overload_bit_on_startup** (`object`) - Set Overload Bit On Startup (Integer, String)
      - **set_overload_bit_wait_for_bgp** (`object`) - Set Overload Bit Wait For BGP (Integer, String)
      - **set_overload_bit_suppress** (`object`) - Set Overload Bit Suppress (String, String)
      - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- segment_routing_mpls
- bfd
- advertise_passive...
        - **address_family** (`object`) **(required)** - Address Family (String, String)
        - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **advertise_passive_only_level_1** (`boolean`) - Advertise Passive Only Level 1 (Boolean)
        - **advertise_passive_only_level_2** (`boolean`) - Advertise Passive Only Level 2 (Boolean)
        - **adjacency_check** (`boolean`) - Adjacency Check (Boolean)
        - **default_information_originate** (`object`) - Default Information Originate (String, String)
        - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
        - **distance** (`object`) - Distance (Integer, String)
        - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
        - **multi_topology** (`object`) - Multi Topology (String, String)
        - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
        - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
        - **router_id_ip_address** (`object`) - Router ID IP Address (String, String)
        - **table_map** (`string`) - Table Map (String)
        - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- shutdown
- authentication_check_level_1
- authentication_check_level_...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **authentication_check_level_1** (`boolean`) - Authentication Check Level 1 (Boolean)
        - **authentication_check_level_2** (`boolean`) - Authentication Check Level 2 (Boolean)
        - **authentication_key_chain_level_1** (`string`) - Authentication Key Chain Level 1 (String)
        - **authentication_key_chain_level_2** (`string`) - Authentication Key Chain Level 2 (String)
        - **authentication_type_level_1** (`object`) - Authentication Type Level 1 (String, String)
        - **authentication_type_level_2** (`object`) - Authentication Type Level 2 (String, String)
        - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
        - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
        - **is_type** (`object`) - Is Type (String, String)
        - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
        - **metric_style** (`object`) - Metric Style (String, String)
        - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
        - **net** (`string`) - Net (String)
        - **passive_interface_default** (`object`) - Passive Interface Default (String, String)
        - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
        - **queue_limit** (`object`) - Queue Limit (Integer, String)
        - **set_overload_bit** (`object`) - Set Overload Bit (String, String)
        - **set_overload_bit_on_startup** (`object`) - Set Overload Bit On Startup (Integer, String)
        - **set_overload_bit_wait_for_bgp** (`object`) - Set Overload Bit Wait For BGP (Integer, String)
        - **set_overload_bit_suppress** (`object`) - Set Overload Bit Suppress (String, String)
        - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- segment_routing_mpls
- bfd
- advertise_passive...
          - **address_family** (`object`) **(required)** - Address Family (String, String)
          - **segment_routing_mpls** (`boolean`) - Segment Routing Mpls (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **advertise_passive_only_level_1** (`boolean`) - Advertise Passive Only Level 1 (Boolean)
          - **advertise_passive_only_level_2** (`boolean`) - Advertise Passive Only Level 2 (Boolean)
          - **adjacency_check** (`boolean`) - Adjacency Check (Boolean)
          - **default_information_originate** (`object`) - Default Information Originate (String, String)
          - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
          - **distance** (`object`) - Distance (Integer, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **multi_topology** (`object`) - Multi Topology (String, String)
          - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
          - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
          - **router_id_ip_address** (`object`) - Router ID IP Address (String, String)
          - **table_map** (`string`) - Table Map (String)
          - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
    - **pim** (`object`) - Pim (Object)

Elements:
- evpn_border_leaf
- extranet
- bfd
- auto_enable
- flush_routes
- log_neighbor_changes
- mtu
- ...
      - **evpn_border_leaf** (`boolean`) - Evpn Border Leaf (Boolean)
      - **extranet** (`boolean`) - Extranet (Boolean)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **auto_enable** (`boolean`) - Auto Enable (Boolean)
      - **flush_routes** (`boolean`) - Flush Routes (Boolean)
      - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
      - **mtu** (`object`) - MTU (Integer, String)
      - **register_rate_limit** (`object`) - Register Rate Limit (Integer, String)
      - **strict_rfc_compliant** (`boolean`) - Strict Rfc Compliant (Boolean)
      - **spt_switch_graceful** (`boolean`) - Spt Switch Graceful (Boolean)
      - **ssm** (`object`) - Ssm (Object)

Elements:
- range_1
- range_2
- range_3
- range_4
- prefix_list
- none
- route_map
        - **range_1** (`string`) - Range 1 (String)
        - **range_2** (`string`) - Range 2 (String)
        - **range_3** (`string`) - Range 3 (String)
        - **range_4** (`string`) - Range 4 (String)
        - **prefix_list** (`string`) - Prefix List (String)
        - **none** (`boolean`) - None (Boolean)
        - **route_map** (`string`) - Route Map (String)
      - **rps** (`array`) - Rps (List - Object)

Elements:
- address (required)
- group_list
- bidir
- override
        - **address** (`object`) **(required)** - Address (String, String)
        - **group_list** (`object`) - Group List (String, String)
        - **bidir** (`boolean`) - Bidir (Boolean)
        - **override** (`boolean`) - Override (Boolean)
      - **anycast_rps** (`array`) - Anycast Rps (List - Object)

Elements:
- address (required)
- set_address (required)
        - **address** (`object`) **(required)** - Address (String, String)
        - **set_address** (`object`) **(required)** - Set Address (String, String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- bfd
- auto_enable
- flush_routes
- log_neighbor_changes
- mtu
- regis...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **auto_enable** (`boolean`) - Auto Enable (Boolean)
        - **flush_routes** (`boolean`) - Flush Routes (Boolean)
        - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **register_rate_limit** (`object`) - Register Rate Limit (Integer, String)
        - **strict_rfc_compliant** (`boolean`) - Strict Rfc Compliant (Boolean)
        - **spt_switch_graceful** (`boolean`) - Spt Switch Graceful (Boolean)
        - **ssm** (`object`) - Ssm (Object)

Elements:
- range_1
- range_2
- range_3
- range_4
- prefix_list
- none
- route_map
          - **range_1** (`string`) - Range 1 (String)
          - **range_2** (`string`) - Range 2 (String)
          - **range_3** (`string`) - Range 3 (String)
          - **range_4** (`string`) - Range 4 (String)
          - **prefix_list** (`string`) - Prefix List (String)
          - **none** (`boolean`) - None (Boolean)
          - **route_map** (`string`) - Route Map (String)
        - **rps** (`array`) - Rps (List - Object)

Elements:
- address (required)
- group_list
- bidir
- override
          - **address** (`object`) **(required)** - Address (String, String)
          - **group_list** (`object`) - Group List (String, String)
          - **bidir** (`boolean`) - Bidir (Boolean)
          - **override** (`boolean`) - Override (Boolean)
        - **anycast_rps** (`array`) - Anycast Rps (List - Object)

Elements:
- address (required)
- set_address (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **set_address** (`object`) **(required)** - Set Address (String, String)
    - **bgp** (`object`) - BGP (Object)

Elements:
- asn
- shutdown
- disable_policy_batching
- disable_policy_batching_nexthop
- disable_policy_ba...
      - **asn** (`object`) - Asn (String, Integer)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **disable_policy_batching** (`boolean`) - Disable Policy Batching (Boolean)
      - **disable_policy_batching_nexthop** (`boolean`) - Disable Policy Batching Nexthop (Boolean)
      - **disable_policy_batching_ipv4_prefix_list** (`string`) - Disable Policy Batching Ipv4 Prefix List (String)
      - **disable_policy_batching_ipv6_prefix_list** (`string`) - Disable Policy Batching IPv6 Prefix List (String)
      - **fabric_soo** (`string`) - Fabric Soo (String)
      - **flush_routes** (`boolean`) - Flush Routes (Boolean)
      - **isolate** (`object`) - Isolate (String, String)
      - **isolate_route_map** (`string`) - Isolate Route Map (String)
      - **med_dampening_interval** (`object`) - Med Dampening Interval (Integer, String)
      - **nexthop_suppress_default_resolution** (`boolean`) - Nexthop Suppress Default Resolution (Boolean)
      - **rd_dual** (`boolean`) - Rd Dual (Boolean)
      - **rd_dual_id** (`object`) - Rd Dual ID (Integer, String)
      - **peer_templates** (`array`) - Peer Templates (List - Object)

Elements:
- name (required)
- remote_as
- description
- peer_type
- update_source_interf...
        - **name** (`string`) **(required)** - Name (String)
        - **remote_as** (`object`) - Remote AS (String, Integer)
        - **description** (`string`) - Description (String)
        - **peer_type** (`object`) - Peer Type (String, String)
        - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
        - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **affinity_group** (`object`) - Affinity Group (Integer, String)
        - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
        - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
        - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
        - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
        - **connection_mode** (`object`) - Connection Mode (String, String)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
        - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
        - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
        - **hold_time** (`object`) - Hold Time (Integer, String)
        - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
        - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
        - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
        - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
        - **password_type** (`object`) - Password Type (String, String)
        - **password** (`string`) - Password (String)
        - **remove_private_as** (`object`) - Remove Private AS (String, String)
        - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
        - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
        - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
          - **address_family** (`object`) **(required)** - Address Family (String, String)
          - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
          - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
          - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
          - **allowas_in** (`boolean`) - Allowas In (Boolean)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
          - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
          - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
          - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
          - **aigp** (`boolean`) - Aigp (Boolean)
          - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
          - **as_override** (`boolean`) - AS Override (Boolean)
          - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
          - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
          - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
          - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
          - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
          - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
          - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
          - **soo** (`string`) - Soo (String)
          - **unsuppress_map** (`string`) - Unsuppress Map (String)
          - **weight** (`object`) - Weight (Integer, String)
          - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
            - **number** (`object`) - Number (Integer, String)
            - **action** (`object`) - Action (String, String)
            - **restart_time** (`object`) - Restart Time (Integer, String)
            - **threshold** (`object`) - Threshold (Integer, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **allocate_index** (`object`) - Allocate Index (Integer, String)
      - **bestpath_limit_always** (`boolean`) - Bestpath Limit Always (Boolean)
      - **bestpath_limit** (`object`) - Bestpath Limit (Integer, String)
      - **bandwidth_reference** (`object`) - Bandwidth Reference (Integer, String)
      - **bandwidth_reference_unit** (`object`) - Bandwidth Reference Unit (String, String)
      - **cluster_id** (`object`) - Cluster ID (String, Integer, String)
      - **hold_time** (`object`) - Hold Time (Integer, String)
      - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
      - **local_as** (`object`) - Local AS (String, Integer)
      - **maxas_limit** (`object`) - Maxas Limit (Integer, String)
      - **mode** (`object`) - Mode (String, String)
      - **prefix_peer_timeout** (`object`) - Prefix Peer Timeout (Integer, String)
      - **prefix_peer_wait** (`object`) - Prefix Peer Wait (Integer, String)
      - **reconnect_interval** (`object`) - Reconnect Interval (Integer, String)
      - **router_id_auto** (`boolean`) - Router ID Auto (Boolean)
      - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
      - **enforce_first_as** (`boolean`) - Enforce First AS (Boolean)
      - **neighbor_down_fib_accelerate** (`boolean`) - Neighbor Down Fib Accelerate (Boolean)
      - **suppress_fib_pending** (`boolean`) - Suppress Fib Pending (Boolean)
      - **graceful_restart** (`object`) - Graceful Restart (String, String)
      - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
      - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip
- interface_type
- interface_id
- remote_as
- description
- inherit_peer
- pee...
        - **ip** (`object`) - IP (String, String)
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
        - **remote_as** (`object`) - Remote AS (String, Integer)
        - **description** (`string`) - Description (String)
        - **inherit_peer** (`string`) - Inherit Peer (String)
        - **peer_type** (`object`) - Peer Type (String, String)
        - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
        - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
        - **hold_time** (`object`) - Hold Time (Integer, String)
        - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
        - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
        - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
        - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
        - **password_type** (`object`) - Password Type (String, String)
        - **password** (`string`) - Password (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **affinity_group** (`object`) - Affinity Group (Integer, String)
        - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
        - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
        - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
        - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
        - **transport_connection_mode** (`object`) - Transport Connection Mode (String, String)
        - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
        - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
        - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
        - **remove_private_as** (`object`) - Remove Private AS (String, String)
        - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
        - **local_as** (`object`) - Local AS (String, Integer)
        - **local_as_propagation** (`object`) - Local AS Propagation (String, String)
        - **dscp** (`object`) - DSCP (Integer, String)
        - **dynamic_route_map** (`string`) - Dynamic Route Map (String)
        - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
        - **egress_engineering_peer_set** (`string`) - Egress Engineering Peer Set (String)
        - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
        - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
          - **address_family** (`object`) **(required)** - Address Family (String, String)
          - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
          - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
          - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
          - **allowas_in** (`boolean`) - Allowas In (Boolean)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
          - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
          - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
          - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
          - **aigp** (`boolean`) - Aigp (Boolean)
          - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
          - **as_override** (`boolean`) - AS Override (Boolean)
          - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
          - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
          - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
          - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
          - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
          - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
          - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
          - **soo** (`string`) - Soo (String)
          - **unsuppress_map** (`string`) - Unsuppress Map (String)
          - **weight** (`object`) - Weight (Integer, String)
          - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
            - **number** (`object`) - Number (Integer, String)
            - **action** (`object`) - Action (String, String)
            - **restart_time** (`object`) - Restart Time (Integer, String)
            - **threshold** (`object`) - Threshold (Integer, String)
          - **route_map_in** (`string`) - Route Map In (String)
          - **route_map_out** (`string`) - Route Map Out (String)
          - **prefix_list_in** (`string`) - Prefix List In (String)
          - **prefix_list_out** (`string`) - Prefix List Out (String)
      - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- advertise_l2vpn_evpn
- advertise_only_active_r...
        - **address_family** (`object`) **(required)** - Address Family (String, String)
        - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
        - **advertise_only_active_routes** (`boolean`) - Advertise Only Active Routes (Boolean)
        - **advertise_pip** (`boolean`) - Advertise Pip (Boolean)
        - **advertise_system_mac** (`boolean`) - Advertise System MAC (Boolean)
        - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
        - **allocate_label_option_b** (`boolean`) - Allocate Label Option B (Boolean)
        - **allocate_label_route_map** (`string`) - Allocate Label Route Map (String)
        - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
        - **bestpath_origin_as_use_validity** (`boolean`) - Bestpath Origin AS Use Validity (Boolean)
        - **client_to_client_reflection** (`boolean`) - Client To Client Reflection (Boolean)
        - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
        - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
        - **default_information_originate_always_rd** (`string`) - Default Information Originate Always Rd (String)
        - **default_information_originate_always_route_target** (`string`) - Default Information Originate Always Route Target (String)
        - **default_metric** (`object`) - Default Metric (Integer, String)
        - **export_gateway_ip** (`boolean`) - Export Gateway IP (Boolean)
        - **dampen_igp_metric** (`object`) - Dampen Igp Metric (Integer, String)
        - **label_allocation_mode** (`boolean`) - Label Allocation Mode (Boolean)
        - **load_balance_egress_filter_policy_route_map** (`string`) - Load Balance Egress Filter Policy Route Map (String)
        - **load_balance_egress_multipath_auto_policy_route_map** (`string`) - Load Balance Egress Multipath Auto Policy Route Map (String)
        - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
        - **maximum_paths_eibgp** (`object`) - Maximum Paths Eibgp (Integer, String)
        - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
        - **maximum_paths_local** (`object`) - Maximum Paths Local (Integer, String)
        - **maximum_paths_mixed** (`object`) - Maximum Paths Mixed (Integer, String)
        - **maximum_paths_unequal_cost** (`boolean`) - Maximum Paths Unequal Cost (Boolean)
        - **nexthop_route_map** (`string`) - Nexthop Route Map (String)
        - **nexthop_load_balance_egress_multisite** (`boolean`) - Nexthop Load Balance Egress Multisite (Boolean)
        - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
        - **originate_map** (`string`) - Originate Map (String)
        - **origin_as_validate** (`boolean`) - Origin AS Validate (Boolean)
        - **origin_as_validate_signal_ibgp** (`boolean`) - Origin AS Validate Signal Ibgp (Boolean)
        - **prefix_priority** (`object`) - Prefix Priority (String, String)
        - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
        - **retain_route_target_route_map** (`string`) - Retain Route Target Route Map (String)
        - **table_map** (`string`) - Table Map (String)
        - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
        - **timers_bestpath_defer** (`object`) - Timers Bestpath Defer (Integer, String)
        - **timers_bestpath_defer_maximum** (`object`) - Timers Bestpath Defer Maximum (Integer, String)
        - **allow_vni_in_ethertag** (`boolean`) - Allow Vni In Ethertag (Boolean)
        - **wait_igp_convergence** (`boolean`) - Wait Igp Convergence (Boolean)
        - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
        - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
        - **additional_paths_install_backup** (`boolean`) - Additional Paths Install Backup (Boolean)
        - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
        - **networks** (`array`) - Networks (List - Object)

Elements:
- prefix (required)
- evpn
- route_map
          - **prefix** (`string`) **(required)** - Prefix (String)
          - **evpn** (`boolean`) - Evpn (Boolean)
          - **route_map** (`string`) - Route Map (String)
        - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- route_map
- asn
          - **protocol** (`object`) **(required)** - Protocol (String, String)
          - **protocol_instance** (`string`) - Protocol Instance (String)
          - **route_map** (`string`) - Route Map (String)
          - **asn** (`object`) - Asn (String, Integer)
        - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- prefix (required)
- as_set
- summary_only
- advertise_map
- attribute_m...
          - **prefix** (`string`) **(required)** - Prefix (String)
          - **as_set** (`boolean`) - AS Set (Boolean)
          - **summary_only** (`boolean`) - Summary Only (Boolean)
          - **advertise_map** (`string`) - Advertise Map (String)
          - **attribute_map** (`string`) - Attribute Map (String)
          - **suppress_map** (`string`) - Suppress Map (String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- router_id
- allocate_index
- bestpath_limit_always
- bestpath_limit
-...
        - **vrf** (`string`) **(required)** - VRF (String)
        - **router_id** (`object`) - Router ID (String, String)
        - **allocate_index** (`object`) - Allocate Index (Integer, String)
        - **bestpath_limit_always** (`boolean`) - Bestpath Limit Always (Boolean)
        - **bestpath_limit** (`object`) - Bestpath Limit (Integer, String)
        - **reference_bandwidth** (`object`) - Reference Bandwidth (Integer, String)
        - **reference_bandwidth_unit** (`object`) - Reference Bandwidth Unit (String, String)
        - **cluster_id** (`object`) - Cluster ID (String, Integer, String)
        - **hold_time** (`object`) - Hold Time (Integer, String)
        - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
        - **local_as** (`object`) - Local AS (String, Integer)
        - **maxas_limit** (`object`) - Maxas Limit (Integer, String)
        - **mode** (`object`) - Mode (String, String)
        - **prefix_peer_timeout** (`object`) - Prefix Peer Timeout (Integer, String)
        - **prefix_peer_wait** (`object`) - Prefix Peer Wait (Integer, String)
        - **reconnect_interval** (`object`) - Reconnect Interval (Integer, String)
        - **router_id_auto** (`boolean`) - Router ID Auto (Boolean)
        - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
        - **enforce_first_as** (`boolean`) - Enforce First AS (Boolean)
        - **neighbor_down_fib_accelerate** (`boolean`) - Neighbor Down Fib Accelerate (Boolean)
        - **suppress_fib_pending** (`boolean`) - Suppress Fib Pending (Boolean)
        - **graceful_restart** (`object`) - Graceful Restart (String, String)
        - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
        - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip
- interface_type
- interface_id
- remote_as
- description
- inherit_peer
- pee...
          - **ip** (`object`) - IP (String, String)
          - **interface_type** (`object`) - Interface Type (String, String)
          - **interface_id** (`object`) - Interface ID (String, Integer)
          - **remote_as** (`object`) - Remote AS (String, Integer)
          - **description** (`string`) - Description (String)
          - **inherit_peer** (`string`) - Inherit Peer (String)
          - **peer_type** (`object`) - Peer Type (String, String)
          - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
          - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
          - **hold_time** (`object`) - Hold Time (Integer, String)
          - **keepalive_interval** (`object`) - Keepalive Interval (Integer, String)
          - **ebgp_multihop_ttl** (`object`) - Ebgp Multihop TTL (Integer, String)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
          - **dont_capability_negotiate** (`boolean`) - Dont Capability Negotiate (Boolean)
          - **dynamic_capability** (`boolean`) - Dynamic Capability (Boolean)
          - **password_type** (`object`) - Password Type (String, String)
          - **password** (`string`) - Password (String)
          - **shutdown** (`boolean`) - Shutdown (Boolean)
          - **affinity_group** (`object`) - Affinity Group (Integer, String)
          - **bfd_multihop** (`boolean`) - BFD Multihop (Boolean)
          - **bmp_activate_server_1** (`boolean`) - Bmp Activate Server 1 (Boolean)
          - **bmp_activate_server_2** (`boolean`) - Bmp Activate Server 2 (Boolean)
          - **capability_suppress_4_byte_as** (`boolean`) - Capability Suppress 4 Byte AS (Boolean)
          - **transport_connection_mode** (`object`) - Transport Connection Mode (String, String)
          - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
          - **low_memory_exempt** (`boolean`) - Low Memory Exempt (Boolean)
          - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
          - **remove_private_as** (`object`) - Remove Private AS (String, String)
          - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
          - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
          - **local_as** (`object`) - Local AS (String, Integer)
          - **local_as_propagation** (`object`) - Local AS Propagation (String, String)
          - **dscp** (`object`) - DSCP (Integer, String)
          - **dynamic_route_map** (`string`) - Dynamic Route Map (String)
          - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
          - **egress_engineering_peer_set** (`string`) - Egress Engineering Peer Set (String)
          - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
          - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- send_community_standard
- send_community_exten...
            - **address_family** (`object`) **(required)** - Address Family (String, String)
            - **send_community_standard** (`boolean`) - Send Community Standard (Boolean)
            - **send_community_extended** (`boolean`) - Send Community Extended (Boolean)
            - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
            - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
            - **next_hop_self_all** (`boolean`) - Next Hop Self All (Boolean)
            - **disable_peer_as_check** (`boolean`) - Disable Peer AS Check (Boolean)
            - **allowas_in** (`boolean`) - Allowas In (Boolean)
            - **default_originate** (`boolean`) - Default Originate (Boolean)
            - **suppress_inactive** (`boolean`) - Suppress Inactive (Boolean)
            - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
            - **advertise_gateway_ip** (`boolean`) - Advertise Gateway IP (Boolean)
            - **advertise_local_labeled_route** (`boolean`) - Advertise Local Labeled Route (Boolean)
            - **aigp** (`boolean`) - Aigp (Boolean)
            - **allowas_in_count** (`object`) - Allowas In Count (Integer, String)
            - **as_override** (`boolean`) - AS Override (Boolean)
            - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
            - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
            - **encapsulation_mpls** (`boolean`) - Encapsulation Mpls (Boolean)
            - **link_bandwidth_cumulative** (`boolean`) - Link Bandwidth Cumulative (Boolean)
            - **next_hop_third_party** (`boolean`) - Next Hop Third Party (Boolean)
            - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
            - **soft_reconfiguration_inbound** (`object`) - Soft Reconfiguration Inbound (String, String)
            - **soo** (`string`) - Soo (String)
            - **unsuppress_map** (`string`) - Unsuppress Map (String)
            - **weight** (`object`) - Weight (Integer, String)
            - **maximum_prefix** (`object`) - Maximum Prefix (Object)

Elements:
- number
- action
- restart_time
- threshold
            - **route_map_in** (`string`) - Route Map In (String)
            - **route_map_out** (`string`) - Route Map Out (String)
            - **prefix_list_in** (`string`) - Prefix List In (String)
            - **prefix_list_out** (`string`) - Prefix List Out (String)
        - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- advertise_l2vpn_evpn
- advertise_only_active_r...
          - **address_family** (`object`) **(required)** - Address Family (String, String)
          - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
          - **advertise_only_active_routes** (`boolean`) - Advertise Only Active Routes (Boolean)
          - **advertise_pip** (`boolean`) - Advertise Pip (Boolean)
          - **advertise_system_mac** (`boolean`) - Advertise System MAC (Boolean)
          - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
          - **allocate_label_option_b** (`boolean`) - Allocate Label Option B (Boolean)
          - **allocate_label_route_map** (`string`) - Allocate Label Route Map (String)
          - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
          - **bestpath_origin_as_use_validity** (`boolean`) - Bestpath Origin AS Use Validity (Boolean)
          - **client_to_client_reflection** (`boolean`) - Client To Client Reflection (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
          - **default_information_originate_always_rd** (`string`) - Default Information Originate Always Rd (String)
          - **default_information_originate_always_route_target** (`string`) - Default Information Originate Always Route Target (String)
          - **default_metric** (`object`) - Default Metric (Integer, String)
          - **export_gateway_ip** (`boolean`) - Export Gateway IP (Boolean)
          - **dampen_igp_metric** (`object`) - Dampen Igp Metric (Integer, String)
          - **label_allocation_mode** (`boolean`) - Label Allocation Mode (Boolean)
          - **load_balance_egress_filter_policy_route_map** (`string`) - Load Balance Egress Filter Policy Route Map (String)
          - **load_balance_egress_multipath_auto_policy_route_map** (`string`) - Load Balance Egress Multipath Auto Policy Route Map (String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **maximum_paths_eibgp** (`object`) - Maximum Paths Eibgp (Integer, String)
          - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
          - **maximum_paths_local** (`object`) - Maximum Paths Local (Integer, String)
          - **maximum_paths_mixed** (`object`) - Maximum Paths Mixed (Integer, String)
          - **maximum_paths_unequal_cost** (`boolean`) - Maximum Paths Unequal Cost (Boolean)
          - **nexthop_route_map** (`string`) - Nexthop Route Map (String)
          - **nexthop_load_balance_egress_multisite** (`boolean`) - Nexthop Load Balance Egress Multisite (Boolean)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **originate_map** (`string`) - Originate Map (String)
          - **origin_as_validate** (`boolean`) - Origin AS Validate (Boolean)
          - **origin_as_validate_signal_ibgp** (`boolean`) - Origin AS Validate Signal Ibgp (Boolean)
          - **prefix_priority** (`object`) - Prefix Priority (String, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_map** (`string`) - Retain Route Target Route Map (String)
          - **table_map** (`string`) - Table Map (String)
          - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)
          - **timers_bestpath_defer** (`object`) - Timers Bestpath Defer (Integer, String)
          - **timers_bestpath_defer_maximum** (`object`) - Timers Bestpath Defer Maximum (Integer, String)
          - **allow_vni_in_ethertag** (`boolean`) - Allow Vni In Ethertag (Boolean)
          - **wait_igp_convergence** (`boolean`) - Wait Igp Convergence (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_install_backup** (`boolean`) - Additional Paths Install Backup (Boolean)
          - **additional_paths_selection_route_map** (`string`) - Additional Paths Selection Route Map (String)
          - **networks** (`array`) - Networks (List - Object)

Elements:
- prefix (required)
- evpn
- route_map
            - **prefix** (`string`) **(required)** - Prefix (String)
            - **evpn** (`boolean`) - Evpn (Boolean)
            - **route_map** (`string`) - Route Map (String)
          - **redistributions** (`array`) - Redistributions (List - Object)

Elements:
- protocol (required)
- protocol_instance
- route_map
- asn
            - **protocol** (`object`) **(required)** - Protocol (String, String)
            - **protocol_instance** (`string`) - Protocol Instance (String)
            - **route_map** (`string`) - Route Map (String)
            - **asn** (`object`) - Asn (String, Integer)
          - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- prefix (required)
- as_set
- summary_only
- advertise_map
- attribute_m...
            - **prefix** (`string`) **(required)** - Prefix (String)
            - **as_set** (`boolean`) - AS Set (Boolean)
            - **summary_only** (`boolean`) - Summary Only (Boolean)
            - **advertise_map** (`string`) - Advertise Map (String)
            - **attribute_map** (`string`) - Attribute Map (String)
            - **suppress_map** (`string`) - Suppress Map (String)
    - **ip_routes** (`array`) - IP Routes (List - Object)

Elements:
- vrf
- prefix (required)
- preference
- tag
- bfd
- next_hops
      - **vrf** (`string`) - VRF (String)
      - **prefix** (`string`) **(required)** - Prefix (String)
      - **preference** (`object`) - Preference (Integer, String)
      - **tag** (`object`) - Tag (Integer, String)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface_type
- interface_id
- address
- vrf
- track
- preference
- tag
- name
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
        - **address** (`object`) - Address (String, String)
        - **vrf** (`string`) - VRF (String)
        - **track** (`object`) - Track (Integer, String)
        - **preference** (`object`) - Preference (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **name** (`string`) - Name (String)
    - **ipv6_routes** (`array`) - IPv6 Routes (List - Object)

Elements:
- vrf
- prefix (required)
- preference
- tag
- next_hops
      - **vrf** (`string`) - VRF (String)
      - **prefix** (`string`) **(required)** - Prefix (String)
      - **preference** (`object`) - Preference (Integer, String)
      - **tag** (`object`) - Tag (Integer, String)
      - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface_type
- interface_id
- address
- vrf
- track
- preference
- tag
- name
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
        - **address** (`object`) - Address (String, String)
        - **vrf** (`string`) - VRF (String)
        - **track** (`object`) - Track (Integer, String)
        - **preference** (`object`) - Preference (Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **name** (`string`) - Name (String)
  - **sflow** (`object`) - Sflow (Object)

Elements:
- agent_ip
- collector_port
- collectors
- counter_poll_interval
- extended_bgp
- extended_swi...
    - **agent_ip** (`string`) - Agent IP (String)
    - **collector_port** (`object`) - Collector Port (Integer, String)
    - **collectors** (`array`) - Collectors (List - Object)

Elements:
- address (required)
- vrf
- source_address
      - **address** (`string`) **(required)** - Address (String)
      - **vrf** (`string`) - VRF (String)
      - **source_address** (`string`) - Source Address (String)
    - **counter_poll_interval** (`object`) - Counter Poll Interval (Integer, String)
    - **extended_bgp** (`boolean`) - Extended BGP (Boolean)
    - **extended_switch** (`boolean`) - Extended Switch (Boolean)
    - **max_datagram_size** (`object`) - Max Datagram Size (Integer, String)
    - **max_sampled_size** (`object`) - Max Sampled Size (Integer, String)
    - **sampling_rate** (`object`) - Sampling Rate (Integer, String)
  - **snmp** (`object`) - SNMP (Object)

Elements:
- contact
- location
- engine_id
- global_enforce_priv
- logging_level
- packetsize
- tcp_sessi...
    - **contact** (`string`) - Contact (String)
    - **location** (`string`) - Location (String)
    - **engine_id** (`string`) - Engine ID (String)
    - **global_enforce_priv** (`boolean`) - Global Enforce Priv (Boolean)
    - **logging_level** (`object`) - Logging Level (String, String)
    - **packetsize** (`object`) - Packetsize (Integer, String)
    - **tcp_session_auth** (`boolean`) - Tcp Session Auth (Boolean)
    - **disable_snmp_aaa_sync** (`boolean`) - Disable SNMP AAA Sync (Boolean)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **enable_traps** (`boolean`) - Enable Traps (Boolean)
    - **traps** (`object`) - Traps (Object)

Elements:
- aaa_server_state_change
- bfd_session_down
- bfd_session_up
- bridge_newroot
- bridge_topolo...
      - **aaa_server_state_change** (`boolean`) - AAA Server State Change (Boolean)
      - **bfd_session_down** (`boolean`) - BFD Session Down (Boolean)
      - **bfd_session_up** (`boolean`) - BFD Session Up (Boolean)
      - **bridge_newroot** (`boolean`) - Bridge Newroot (Boolean)
      - **bridge_topology_change** (`boolean`) - Bridge Topology Change (Boolean)
      - **callhome_event_notify** (`boolean`) - Callhome Event Notify (Boolean)
      - **callhome_smtp_send_fail** (`boolean`) - Callhome Smtp Send Fail (Boolean)
      - **cfs_state_change_notif** (`boolean`) - Cfs State Change Notif (Boolean)
      - **cfs_merge_failure** (`boolean`) - Cfs Merge Failure (Boolean)
      - **config_ccm_cli_running_config_changed** (`boolean`) - Config Ccm CLI Running Config Changed (Boolean)
      - **entity_mib_change** (`boolean`) - Entity Mib Change (Boolean)
      - **entity_cefc_mib_enable_status_notification** (`boolean`) - Entity Cefc Mib Enable Status Notification (Boolean)
      - **entity_fan_status_change** (`boolean`) - Entity Fan Status Change (Boolean)
      - **entity_module_inserted** (`boolean`) - Entity Module Inserted (Boolean)
      - **entity_module_removed** (`boolean`) - Entity Module Removed (Boolean)
      - **entity_module_status_change** (`boolean`) - Entity Module Status Change (Boolean)
      - **entity_power_out_change** (`boolean`) - Entity Power Out Change (Boolean)
      - **entity_power_status_change** (`boolean`) - Entity Power Status Change (Boolean)
      - **entity_sensor** (`boolean`) - Entity Sensor (Boolean)
      - **entity_unrecognised_module** (`boolean`) - Entity Unrecognised Module (Boolean)
      - **fcdomain_domain_id_not_assigned** (`boolean`) - Fcdomain Domain ID Not Assigned (Boolean)
      - **fcdomain_fabric_change** (`boolean`) - Fcdomain Fabric Change (Boolean)
      - **fcdomain_new_principal_switch** (`boolean`) - Fcdomain New Principal Switch (Boolean)
      - **feature_control_feature_op_status_change** (`boolean`) - Feature Control Feature Op Status Change (Boolean)
      - **feature_control_cisco_feat_op_status_change** (`boolean`) - Feature Control Cisco Feat Op Status Change (Boolean)
      - **generic_cold_start** (`boolean`) - Generic Cold Start (Boolean)
      - **generic_warm_start** (`boolean`) - Generic Warm Start (Boolean)
      - **hsrp_state_change** (`boolean`) - Hsrp State Change (Boolean)
      - **license_notify_license_expiry** (`boolean`) - License Notify License Expiry (Boolean)
      - **license_notify_license_expiry_warning** (`boolean`) - License Notify License Expiry Warning (Boolean)
      - **license_notify_licensefile_missing** (`boolean`) - License Notify Licensefile Missing (Boolean)
      - **license_notify_no_license_for_feature** (`boolean`) - License Notify No License For Feature (Boolean)
      - **link_cie_link_down** (`boolean`) - Link Cie Link Down (Boolean)
      - **link_cie_link_up** (`boolean`) - Link Cie Link Up (Boolean)
      - **link_cisco_xcvr_mon_status_chg** (`boolean`) - Link Cisco Xcvr Mon Status Chg (Boolean)
      - **link_cmn_mac_move_notification** (`boolean`) - Link Cmn MAC Move Notification (Boolean)
      - **link_delayed_link_state_change** (`boolean`) - Link Delayed Link State Change (Boolean)
      - **link_extended_link_down** (`boolean`) - Link Extended Link Down (Boolean)
      - **link_extended_link_up** (`boolean`) - Link Extended Link Up (Boolean)
      - **link_link_down** (`boolean`) - Link Link Down (Boolean)
      - **link_link_up** (`boolean`) - Link Link Up (Boolean)
      - **link_cerr_disable_interface_event_rev1** (`boolean`) - Link Cerr Disable Interface Event Rev1 (Boolean)
      - **lldp_rem_tables_change** (`boolean`) - LLDP Rem Tables Change (Boolean)
      - **mmode_cse_maint_mode_change_notify** (`boolean`) - Mmode Cse Maint Mode Change Notify (Boolean)
      - **mmode_cse_normal_mode_change_notify** (`boolean`) - Mmode Cse Normal Mode Change Notify (Boolean)
      - **mpls_ldp** (`boolean`) - Mpls Ldp (Boolean)
      - **mpls_ldp_session_down** (`boolean`) - Mpls Ldp Session Down (Boolean)
      - **mpls_ldp_session_up** (`boolean`) - Mpls Ldp Session Up (Boolean)
      - **mpls_vpn** (`boolean`) - Mpls VPN (Boolean)
      - **mpls_vpn_vrf_max_thresh_cleared** (`boolean`) - Mpls VPN VRF Max Thresh Cleared (Boolean)
      - **mpls_vpn_vrf_max_thresh_exceeded** (`boolean`) - Mpls VPN VRF Max Thresh Exceeded (Boolean)
      - **mpls_vpn_vrf_mid_thresh_exceeded** (`boolean`) - Mpls VPN VRF Mid Thresh Exceeded (Boolean)
      - **mpls_vpn_vrf_down** (`boolean`) - Mpls VPN VRF Down (Boolean)
      - **mpls_vpn_vrf_up** (`boolean`) - Mpls VPN VRF Up (Boolean)
      - **msdp_backward_transition** (`boolean`) - Msdp Backward Transition (Boolean)
      - **pim_neighbor_loss** (`boolean`) - Pim Neighbor Loss (Boolean)
      - **port_security_access_secure_mac_violation** (`boolean`) - Port Security Access Secure MAC Violation (Boolean)
      - **port_security_trunk_secure_mac_violation** (`boolean`) - Port Security Trunk Secure MAC Violation (Boolean)
      - **rf_redundancy_framework** (`boolean`) - Rf Redundancy Framework (Boolean)
      - **rmon_rising_alarm** (`boolean`) - Rmon Rising Alarm (Boolean)
      - **rmon_falling_alarm** (`boolean`) - Rmon Falling Alarm (Boolean)
      - **rmon_hc_rising_alarm** (`boolean`) - Rmon Hc Rising Alarm (Boolean)
      - **rmon_hc_falling_alarm** (`boolean`) - Rmon Hc Falling Alarm (Boolean)
      - **snmp_authentication** (`boolean`) - SNMP Authentication (Boolean)
      - **storm_control_cpsc_event_rev1** (`boolean`) - Storm Control Cpsc Event Rev1 (Boolean)
      - **stpx_inconsistency** (`boolean`) - Stpx Inconsistency (Boolean)
      - **stpx_loop_inconsistency** (`boolean`) - Stpx Loop Inconsistency (Boolean)
      - **stpx_root_inconsistency** (`boolean`) - Stpx Root Inconsistency (Boolean)
      - **syslog_message_generated** (`boolean`) - Syslog Message Generated (Boolean)
      - **sysmgr_cse_fail_sw_core_notify_extended** (`boolean`) - Sysmgr Cse Fail Sw Core Notify Extended (Boolean)
      - **system_clock_change_notification** (`boolean`) - System Clock Change Notification (Boolean)
      - **upgrade_job_status_notify** (`boolean`) - Upgrade Job Status Notify (Boolean)
      - **upgrade_op_notify_on_completion** (`boolean`) - Upgrade Op Notify On Completion (Boolean)
      - **vtp_notifs** (`boolean`) - Vtp Notifs (Boolean)
      - **vtp_vlan_create** (`boolean`) - Vtp Vlan Create (Boolean)
      - **vtp_vlan_delete** (`boolean`) - Vtp Vlan Delete (Boolean)
    - **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- groups
- auth_type
- auth_password
- priv_type
- priv_password
- en...
      - **name** (`string`) **(required)** - Name (String)
      - **groups** (`object`) - Groups (Array, String)
      - **auth_type** (`object`) - Auth Type (String, String)
      - **auth_password** (`string`) - Auth Password (String)
      - **priv_type** (`object`) - Priv Type (String, String)
      - **priv_password** (`string`) - Priv Password (String)
      - **enforce_priv** (`boolean`) - Enforce Priv (Boolean)
      - **localized_key** (`boolean`) - Localized Key (Boolean)
      - **localized_v2_key** (`boolean`) - Localized V2 Key (Boolean)
      - **engine_id** (`string`) - Engine ID (String)
      - **use_ipv4acl** (`string`) - Use Ipv4Acl (String)
      - **use_ipv6acl** (`string`) - Use Ipv6Acl (String)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- host (required)
- udp_port
- version
- notification_type
- community
- security_level...
      - **host** (`string`) **(required)** - Host (String)
      - **udp_port** (`object`) - Udp Port (Integer, String)
      - **version** (`object`) - Version (String, String)
      - **notification_type** (`object`) - Notification Type (String, String)
      - **community** (`string`) - Community (String)
      - **security_level** (`object`) - Security Level (String, String)
      - **vrf** (`object`) - VRF (String, String)
    - **rmon_events** (`array`) - Rmon Events (List - Object)

Elements:
- number (required)
- description
- log
- owner
- trap
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **description** (`string`) - Description (String)
      - **log** (`boolean`) - Log (Boolean)
      - **owner** (`string`) - Owner (String)
      - **trap** (`string`) - Trap (String)
  - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- id (required)
- type
- shutdown
- description
- destination_interface_type...
    - **id** (`object`) **(required)** - ID (Integer, String)
    - **type** (`object`) - Type (String, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **description** (`string`) - Description (String)
    - **destination_interface_type** (`object`) - Destination Interface Type (String, String)
    - **destination_interface_id** (`object`) - Destination Interface ID (String, Integer)
    - **filter_access_group** (`string`) - Filter Access Group (String)
    - **mtu** (`object`) - MTU (Integer, String)
    - **erspan_id** (`object`) - Erspan ID (Integer, String)
    - **destination_ip** (`object`) - Destination IP (String, String)
    - **destination_ipv6** (`object`) - Destination IPv6 (String, String)
    - **source_ip** (`object`) - Source IP (String, String)
    - **source_ipv6** (`object`) - Source IPv6 (String, String)
    - **ip_dscp** (`object`) - IP DSCP (Integer, String)
    - **ip_ttl** (`object`) - IP TTL (Integer, String)
    - **vrf** (`string`) - VRF (String)
    - **header_type** (`object`) - Header Type (String, String)
    - **source_forward_drops** (`object`) - Source Forward Drops (String, String)
    - **marker_packet** (`boolean`) - Marker Packet (Boolean)
    - **marker_packet_interval** (`object`) - Marker Packet Interval (Integer, String)
    - **source_interfaces** (`array`) - Source Interfaces (List - Object)

Elements:
- interface_type (required)
- interface_id (required)
- direction
      - **interface_type** (`object`) **(required)** - Interface Type (String, String)
      - **interface_id** (`object`) **(required)** - Interface ID (String, Integer)
      - **direction** (`object`) - Direction (String, String)
    - **source_vlans** (`array`) - Source Vlans (List - Object)

Elements:
- vlans (required)
- direction
      - **vlans** (`object`) **(required)** - Vlans (Object)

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
      - **direction** (`object`) - Direction (String, String)
    - **filter_vlans** (`object`) - Filter Vlans (Object)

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
  - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- bridge_assurance
- fcoe
- l2gateway_stp_domain_id
- lc_issu
- loopguard
- mode
- pat...
    - **bridge_assurance** (`boolean`) - Bridge Assurance (Boolean)
    - **fcoe** (`boolean`) - Fcoe (Boolean)
    - **l2gateway_stp_domain_id** (`object`) - L2Gateway Stp Domain ID (Integer, String)
    - **lc_issu** (`object`) - Lc Issu (String, String)
    - **loopguard** (`boolean`) - Loopguard (Boolean)
    - **mode** (`object`) - Mode (String, String)
    - **pathcost_method** (`object`) - Pathcost Method (String, String)
    - **port_type_edge_default** (`boolean`) - Port Type Edge Default (Boolean)
    - **port_type_edge_bpdufilter_default** (`boolean`) - Port Type Edge Bpdufilter Default (Boolean)
    - **port_type_edge_bpduguard_default** (`boolean`) - Port Type Edge Bpduguard Default (Boolean)
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- vlans (required)
- forward_time
- hello_time
- max_age
- priority
- root
- diameter
      - **vlans** (`object`) **(required)** - Vlans (Object)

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
      - **forward_time** (`object`) - Forward Time (Integer, String)
      - **hello_time** (`object`) - Hello Time (Integer, String)
      - **max_age** (`object`) - Max Age (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **root** (`object`) - Root (String, String)
      - **diameter** (`object`) - Diameter (Integer, String)
  - **system** (`object`) - System (Object)

Elements:
- hostname
- mtu
- nxapi
- nv_overlay_vxlan_udp_port
- nv_overlay_vxlan_udp_source_port_mode
...
    - **hostname** (`string`) - Hostname (String)
    - **mtu** (`object`) - MTU (Integer, String)
    - **nxapi** (`object`) - Nxapi (Object)

Elements:
- http_port
- https_port
- vrf
- idle_timeout
- certificate_enable
- certificate_httpscrt
- ce...
      - **http_port** (`object`) - Http Port (Integer, String)
      - **https_port** (`object`) - Https Port (Integer, String)
      - **vrf** (`string`) - VRF (String)
      - **idle_timeout** (`object`) - Idle Timeout (Integer, String)
      - **certificate_enable** (`boolean`) - Certificate Enable (Boolean)
      - **certificate_httpscrt** (`string`) - Certificate Httpscrt (String)
      - **certificate_httpskey** (`string`) - Certificate Httpskey (String)
      - **certificate_httpskey_passphrase** (`string`) - Certificate Httpskey Passphrase (String)
      - **certificate_trustpoint** (`string`) - Certificate Trustpoint (String)
      - **ssl_protocols** (`string`) - Ssl Protocols (String)
      - **ssl_ciphers_weak** (`boolean`) - Ssl Ciphers Weak (Boolean)
      - **client_cert_auth** (`object`) - Client Cert Auth (String, String)
      - **sudi** (`boolean`) - Sudi (Boolean)
    - **nv_overlay_vxlan_udp_port** (`object`) - Nv Overlay Vxlan Udp Port (Integer, String)
    - **nv_overlay_vxlan_udp_source_port_mode** (`object`) - Nv Overlay Vxlan Udp Source Port Mode (String, String)
    - **nve_ipmc_index_size** (`object`) - Nve Ipmc Index Size (Integer, String)
    - **nve_overlay_vlans** (`object`) - Nve Overlay Vlans (Object)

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
    - **nve_infra_vlans** (`array`) - Nve Infra Vlans (List - Object)

Elements:
- vlans (required)
- force
      - **vlans** (`object`) **(required)** - Vlans (Object)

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
      - **force** (`boolean`) - Force (Boolean)
    - **interface_vlan_autostate** (`boolean`) - Interface Vlan Autostate (Boolean)
    - **hsrp_bfd** (`boolean`) - Hsrp BFD (Boolean)
    - **hsrp_timers_extended_hold** (`object`) - Hsrp Timers Extended Hold (Integer, String)
    - **hypershield** (`object`) - Hypershield (Object)

Elements:
- source_interface_type
- source_interface_id
- https_proxy
- https_proxy_port
- firewal...
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **https_proxy** (`string`) - Https Proxy (String)
      - **https_proxy_port** (`object`) - Https Proxy Port (Integer, String)
      - **firewall_in_service** (`boolean`) - Firewall In Service (Boolean)
      - **firewall_vrfs** (`array`) - Firewall VRFs (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
    - **ip_routing** (`boolean`) - IP Routing (Boolean)
    - **ip_access_list_match_local_traffic** (`boolean`) - IP Access List Match Local Traffic (Boolean)
    - **logging_level_ip** (`object`) - Logging Level IP (String, String)
    - **ip_redirect_syslog** (`boolean`) - IP Redirect Syslog (Boolean)
    - **ip_redirect_syslog_interval** (`object`) - IP Redirect Syslog Interval (Integer, String)
    - **ip_source_route** (`boolean`) - IP Source Route (Boolean)
    - **hardware_access_list_tcam_region** (`object`) - Hardware Access List Tcam Region (Object)

Elements:
- arp_acl_size
- copp_size
- e_hw_telemetry_size
- e_ifacl_all_per_...
      - **arp_acl_size** (`object`) - ARP ACL Size (Integer, String)
      - **copp_size** (`object`) - Copp Size (Integer, String)
      - **e_hw_telemetry_size** (`object`) - E Hw Telemetry Size (Integer, String)
      - **e_ifacl_all_per_port_stats** (`boolean`) - E Ifacl All Per Port Stats (Boolean)
      - **e_ifacl_all_size** (`object`) - E Ifacl All Size (Integer, String)
      - **e_ipv6_racl_per_port_stats** (`boolean`) - E IPv6 Racl Per Port Stats (Boolean)
      - **e_racl_per_port_stats** (`boolean`) - E Racl Per Port Stats (Boolean)
      - **egr_copp_size** (`object`) - Egr Copp Size (Integer, String)
      - **egr_flow_size** (`object`) - Egr Flow Size (Integer, String)
      - **egr_ifacl_size** (`object`) - Egr Ifacl Size (Integer, String)
      - **egr_l2_qos_size** (`object`) - Egr L2 QoS Size (Integer, String)
      - **egr_l3_vlan_qos_size** (`object`) - Egr L3 Vlan QoS Size (Integer, String)
      - **egr_racl_size** (`object`) - Egr Racl Size (Integer, String)
      - **egr_sup_size** (`object`) - Egr Sup Size (Integer, String)
      - **e_ipv6_qos_size** (`object`) - E IPv6 QoS Size (Integer, String)
      - **e_ipv6_racl_size** (`object`) - E IPv6 Racl Size (Integer, String)
      - **e_mac_qos_size** (`object`) - E MAC QoS Size (Integer, String)
      - **e_qos_lite_size** (`object`) - E QoS Lite Size (Integer, String)
      - **e_qos_size** (`object`) - E QoS Size (Integer, String)
      - **e_racl_size** (`object`) - E Racl Size (Integer, String)
      - **egress_vacl_size** (`object`) - Egress Vacl Size (Integer, String)
      - **fcoe_egress_size** (`object`) - Fcoe Egress Size (Integer, String)
      - **fcoe_ingress_size** (`object`) - Fcoe Ingress Size (Integer, String)
      - **fhs_size** (`object`) - Fhs Size (Integer, String)
      - **hw_telemetry_size** (`object`) - Hw Telemetry Size (Integer, String)
      - **ifacl_all_per_port_stats** (`boolean`) - Ifacl All Per Port Stats (Boolean)
      - **ifacl_all_profile** (`object`) - Ifacl All Profile (Integer, String)
      - **ifacl_all_size** (`object`) - Ifacl All Size (Integer, String)
      - **ifacl_lite_size** (`object`) - Ifacl Lite Size (Integer, String)
      - **ifacl_per_port_stats** (`boolean`) - Ifacl Per Port Stats (Boolean)
      - **ifacl_size** (`object`) - Ifacl Size (Integer, String)
      - **ifacl_udf_size** (`object`) - Ifacl Udf Size (Integer, String)
      - **ing_dacl_size** (`object`) - Ing dACL Size (Integer, String)
      - **ing_flow_redirect_size** (`object`) - Ing Flow Redirect Size (Integer, String)
      - **ing_flow_size** (`object`) - Ing Flow Size (Integer, String)
      - **ing_ifacl_size** (`object`) - Ing Ifacl Size (Integer, String)
      - **ing_ifacl_wide_size** (`object`) - Ing Ifacl Wide Size (Integer, String)
      - **ing_ipv6_ifacl_lite_size** (`object`) - Ing IPv6 Ifacl Lite Size (Integer, String)
      - **ing_l2_l3_qos_size** (`object`) - Ing L2 L3 QoS Size (Integer, String)
      - **ing_l2_qos_size** (`object`) - Ing L2 QoS Size (Integer, String)
      - **ing_l2_span_filter_size** (`object`) - Ing L2 Span Filter Size (Integer, String)
      - **ing_l3_span_filter_size** (`object`) - Ing L3 Span Filter Size (Integer, String)
      - **ing_pacl_sb_size** (`object`) - Ing Pacl Sb Size (Integer, String)
      - **ing_racl_size** (`object`) - Ing Racl Size (Integer, String)
      - **ing_rbacl_size** (`object`) - Ing Rbacl Size (Integer, String)
      - **ing_redirect_size** (`object`) - Ing Redirect Size (Integer, String)
      - **ing_storm_control_size** (`object`) - Ing Storm Control Size (Integer, String)
      - **ing_sup_size** (`object`) - Ing Sup Size (Integer, String)
      - **ing_vacl_nh_size** (`object`) - Ing Vacl Nh Size (Integer, String)
      - **ing_vlan_qos_size** (`object`) - Ing Vlan QoS Size (Integer, String)
      - **ipsg_size** (`object`) - Ipsg Size (Integer, String)
      - **ipv6_ifacl_per_port_stats** (`boolean`) - IPv6 Ifacl Per Port Stats (Boolean)
      - **ipv6_ifacl_size** (`object`) - IPv6 Ifacl Size (Integer, String)
      - **ipv6_l3_qos_size** (`object`) - IPv6 L3 QoS Size (Integer, String)
      - **ipv6_pbr_size** (`object`) - IPv6 Pbr Size (Integer, String)
      - **ipv6_qos_size** (`object`) - IPv6 QoS Size (Integer, String)
      - **ipv6_racl_per_port_stats** (`boolean`) - IPv6 Racl Per Port Stats (Boolean)
      - **ipv6_racl_size** (`object`) - IPv6 Racl Size (Integer, String)
      - **ipv6_span_l2_size** (`object`) - IPv6 Span L2 Size (Integer, String)
      - **ipv6_span_size** (`object`) - IPv6 Span Size (Integer, String)
      - **ipv6_sup_size** (`object`) - IPv6 Sup Size (Integer, String)
      - **ipv6_vacl_size** (`object`) - IPv6 Vacl Size (Integer, String)
      - **ipv6_vqos_size** (`object`) - IPv6 Vqos Size (Integer, String)
      - **l3qos_intra_lite_size** (`object`) - L3Qos Intra Lite Size (Integer, String)
      - **mac_ifacl_per_port_stats** (`boolean`) - MAC Ifacl Per Port Stats (Boolean)
      - **mac_ifacl_size** (`object`) - MAC Ifacl Size (Integer, String)
      - **mac_l3_qos_size** (`object`) - MAC L3 QoS Size (Integer, String)
      - **mac_qos_size** (`object`) - MAC QoS Size (Integer, String)
      - **mac_vacl_size** (`object`) - MAC Vacl Size (Integer, String)
      - **mac_vqos_size** (`object`) - MAC Vqos Size (Integer, String)
      - **mcast_bidir_size** (`object`) - Mcast Bidir Size (Integer, String)
      - **mcast_nat_size** (`object`) - Mcast Nat Size (Integer, String)
      - **mcast_nbm_size** (`object`) - Mcast Nbm Size (Integer, String)
      - **mpls_double_wide** (`boolean`) - Mpls Double Wide (Boolean)
      - **mpls_size** (`object`) - Mpls Size (Integer, String)
      - **mvpn_size** (`object`) - Mvpn Size (Integer, String)
      - **arp_ether_size** (`object`) - ARP Ether Size (Integer, String)
      - **nat_size** (`object`) - Nat Size (Integer, String)
      - **openflow_double_wide** (`boolean`) - Openflow Double Wide (Boolean)
      - **openflow_lite_size** (`object`) - Openflow Lite Size (Integer, String)
      - **openflow_size** (`object`) - Openflow Size (Integer, String)
      - **pbr_size** (`object`) - Pbr Size (Integer, String)
      - **qos_intra_lite_size** (`object`) - QoS Intra Lite Size (Integer, String)
      - **qos_size** (`object`) - QoS Size (Integer, String)
      - **racl_all_per_port_stats** (`boolean`) - Racl All Per Port Stats (Boolean)
      - **racl_all_profile** (`object`) - Racl All Profile (Integer, String)
      - **racl_all_size** (`object`) - Racl All Size (Integer, String)
      - **racl_lite_size** (`object`) - Racl Lite Size (Integer, String)
      - **racl_per_port_stats** (`boolean`) - Racl Per Port Stats (Boolean)
      - **racl_size** (`object`) - Racl Size (Integer, String)
      - **racl_udf_size** (`object`) - Racl Udf Size (Integer, String)
      - **redirect_size** (`object`) - Redirect Size (Integer, String)
      - **span_size** (`object`) - Span Size (Integer, String)
      - **sup_size** (`object`) - Sup Size (Integer, String)
      - **svi_size** (`object`) - SVI Size (Integer, String)
      - **tcp_nat_size** (`object`) - Tcp Nat Size (Integer, String)
      - **vacl_lite_size** (`object`) - Vacl Lite Size (Integer, String)
      - **vacl_size** (`object`) - Vacl Size (Integer, String)
      - **vpc_convergence_size** (`object`) - vPC Convergence Size (Integer, String)
      - **vqos_intra_lite_size** (`object`) - Vqos Intra Lite Size (Integer, String)
      - **vqos_size** (`object`) - Vqos Size (Integer, String)
      - **vxlan_p2p_size** (`object`) - Vxlan P2P Size (Integer, String)
    - **hardware_ecmp_hash_offset_concatenation** (`boolean`) - Hardware Ecmp Hash Offset Concatenation (Boolean)
    - **hardware_ecmp_hash_offset_value** (`object`) - Hardware Ecmp Hash Offset Value (Integer, String)
    - **hardware_ecmp_hash_polynomial** (`object`) - Hardware Ecmp Hash Polynomial (String, String)
    - **ipv6_routing** (`boolean`) - IPv6 Routing (Boolean)
    - **ipv6_access_list_match_local_traffic** (`boolean`) - IPv6 Access List Match Local Traffic (Boolean)
    - **ipv6_adjacency_stale_timer** (`object`) - IPv6 Adjacency Stale Timer (Integer, String)
    - **ipv6_adjacency_stale_timer_icmp** (`boolean`) - IPv6 Adjacency Stale Timer Icmp (Boolean)
    - **ipv6_redirect_syslog** (`boolean`) - IPv6 Redirect Syslog (Boolean)
    - **ipv6_redirect_syslog_interval** (`object`) - IPv6 Redirect Syslog Interval (Integer, String)
    - **boot** (`object`) - Boot (Object)

Elements:
- auto_copy
- dhcp
- exclude_configuration
- mode
- order
- poap
- image_verify
- nxos_sup_1
- ...
      - **auto_copy** (`boolean`) - Auto Copy (Boolean)
      - **dhcp** (`object`) - DHCP (Integer, String)
      - **exclude_configuration** (`boolean`) - Exclude Configuration (Boolean)
      - **mode** (`object`) - Mode (String, String)
      - **order** (`object`) - Order (String, String)
      - **poap** (`boolean`) - Poap (Boolean)
      - **image_verify** (`boolean`) - Image Verify (Boolean)
      - **nxos_sup_1** (`string`) - Nxos Sup 1 (String)
      - **nxos_sup_2** (`string`) - Nxos Sup 2 (String)
      - **aci** (`string`) - Aci (String)
    - **interface_breakout_modules** (`array`) - Interface Breakout Modules (List - Object)

Elements:
- id (required)
- ports
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **ports** (`array`) - Ports (List - Object)

Elements:
- id (required)
- map
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **map** (`object`) - Map (String, String)
    - **cfs_distribute** (`boolean`) - Cfs Distribute (Boolean)
    - **cfs_eth_distribute** (`boolean`) - Cfs Eth Distribute (Boolean)
    - **cfs_ipv4_distribute** (`boolean`) - Cfs Ipv4 Distribute (Boolean)
    - **cfs_ipv4_mcast_address** (`object`) - Cfs Ipv4 Mcast Address (String, String)
    - **cfs_ipv6_distribute** (`boolean`) - Cfs IPv6 Distribute (Boolean)
    - **cfs_ipv6_mcast_address** (`object`) - Cfs IPv6 Mcast Address (String, String)
    - **cli_aliases** (`array`) - CLI Aliases (List - Object)

Elements:
- name (required)
- command (required)
      - **name** (`string`) **(required)** - Name (String)
      - **command** (`string`) **(required)** - Command (String)
    - **copp_profile** (`object`) - Copp Profile (String, String)
    - **copp_rate_limit** (`boolean`) - Copp Rate Limit (Boolean)
    - **ethernet** (`object`) - Ethernet (Object)

Elements:
- default_switchport_shutdown
- service_unsupported_transceiver
- default_switchport
- logg...
      - **default_switchport_shutdown** (`boolean`) - Default Switchport Shutdown (Boolean)
      - **service_unsupported_transceiver** (`boolean`) - Service Unsupported Transceiver (Boolean)
      - **default_switchport** (`object`) - Default Switchport (String, String)
      - **logging_event_port** (`object`) - Logging Event Port (String, String)
      - **default_interface_shutdown** (`object`) - Default Interface Shutdown (String, String)
      - **link_failure_laser_on** (`boolean`) - Link Failure Laser On (Boolean)
      - **storm_control_multicast** (`boolean`) - Storm Control Multicast (Boolean)
      - **dot1q_tag_native** (`boolean`) - Dot1Q Tag Native (Boolean)
      - **admin_link_down_syslog_level** (`object`) - Admin Link Down Syslog Level (Integer, String)
      - **admin_link_up_syslog_level** (`object`) - Admin Link Up Syslog Level (Integer, String)
      - **interface_syslog_info** (`object`) - Interface Syslog Info (String, String)
    - **erspan_origin_ip_address** (`object`) - Erspan Origin IP Address (String, String)
    - **erspan_origin_ipv6_address** (`object`) - Erspan Origin IPv6 Address (String, String)
    - **clock** (`object`) - Clock (Object)

Elements:
- format
- format_show_timezone_debug
- format_show_timezone_syslog
- protocol
- timezone_name...
      - **format** (`object`) - Format (String, String)
      - **format_show_timezone_debug** (`boolean`) - Format Show Timezone Debug (Boolean)
      - **format_show_timezone_syslog** (`boolean`) - Format Show Timezone Syslog (Boolean)
      - **protocol** (`object`) - Protocol (String, String)
      - **timezone_name** (`string`) - Timezone Name (String)
      - **timezone_hours** (`object`) - Timezone Hours (Integer, String)
      - **timezone_minutes** (`object`) - Timezone Minutes (Integer, String)
      - **summer_time** (`object`) - Summer Time (Object)

Elements:
- name (required)
- offset_minutes
- start_week
- start_day
- start_month
- start_time
-...
        - **name** (`string`) **(required)** - Name (String)
        - **offset_minutes** (`object`) - Offset Minutes (Integer, String)
        - **start_week** (`object`) - Start Week (Integer, String)
        - **start_day** (`object`) - Start Day (String, String)
        - **start_month** (`object`) - Start Month (String, String)
        - **start_time** (`string`) - Start Time (String)
        - **end_week** (`object`) - End Week (Integer, String)
        - **end_day** (`object`) - End Day (String, String)
        - **end_month** (`object`) - End Month (String, String)
        - **end_time** (`string`) - End Time (String)
    - **icam_monitor_interval** (`object`) - Icam Monitor Interval (Integer, String)
    - **icam_monitor_history** (`object`) - Icam Monitor History (Integer, String)
    - **icam_monitor_scale** (`boolean`) - Icam Monitor Scale (Boolean)
    - **icam_monitor_scale_threshold_critical** (`object`) - Icam Monitor Scale Threshold Critical (Integer, String)
    - **icam_monitor_scale_threshold_info** (`object`) - Icam Monitor Scale Threshold Info (Integer, String)
    - **icam_monitor_scale_threshold_warning** (`object`) - Icam Monitor Scale Threshold Warning (Integer, String)
    - **hardware** (`object`) - Hardware (Object)

Elements:
- acl_redirect_share_disable
- counter_feature_bfd
- counter_bfd_feature_scale
- counter_fe...
      - **acl_redirect_share_disable** (`boolean`) - ACL Redirect Share Disable (Boolean)
      - **counter_feature_bfd** (`object`) - Counter Feature BFD (Integer, String)
      - **counter_bfd_feature_scale** (`object`) - Counter BFD Feature Scale (Integer, String)
      - **counter_feature_ecn** (`object`) - Counter Feature Ecn (Integer, String)
      - **counter_ecn_feature_scale** (`object`) - Counter Ecn Feature Scale (Integer, String)
      - **counter_feature_egr_acl** (`object`) - Counter Feature Egr ACL (Integer, String)
      - **counter_egr_acl_feature_scale** (`object`) - Counter Egr ACL Feature Scale (Integer, String)
      - **counter_feature_ingr_acl** (`object`) - Counter Feature Ingr ACL (Integer, String)
      - **counter_ingr_acl_feature_scale** (`object`) - Counter Ingr ACL Feature Scale (Integer, String)
      - **counter_feature_l2vni** (`object`) - Counter Feature L2Vni (Integer, String)
      - **counter_l2vni_feature_scale** (`object`) - Counter L2Vni Feature Scale (Integer, String)
      - **counter_feature_l3vni** (`object`) - Counter Feature L3Vni (Integer, String)
      - **counter_l3vni_feature_scale** (`object`) - Counter L3Vni Feature Scale (Integer, String)
      - **counter_feature_si** (`object`) - Counter Feature Si (Integer, String)
      - **counter_si_feature_scale** (`object`) - Counter Si Feature Scale (Integer, String)
      - **counter_feature_svi** (`object`) - Counter Feature SVI (Integer, String)
      - **counter_svi_feature_scale** (`object`) - Counter SVI Feature Scale (Integer, String)
      - **counter_feature_tunnel** (`object`) - Counter Feature Tunnel (Integer, String)
      - **counter_tunnel_feature_scale** (`object`) - Counter Tunnel Feature Scale (Integer, String)
      - **counter_feature_vlan** (`object`) - Counter Feature Vlan (Integer, String)
      - **counter_vlan_feature_scale** (`object`) - Counter Vlan Feature Scale (Integer, String)
      - **counter_feature_voq** (`object`) - Counter Feature Voq (Integer, String)
      - **counter_voq_feature_scale** (`object`) - Counter Voq Feature Scale (Integer, String)
      - **dme_load_interval** (`object`) - Dme Load Interval (Integer, String)
      - **egr_l2_qos_ifacl_label_size** (`boolean`) - Egr L2 QoS Ifacl Label Size (Boolean)
      - **gpe_5_timer_enable** (`boolean`) - Gpe 5 Timer Enable (Boolean)
      - **ing_ifacl_label_size** (`boolean`) - Ing Ifacl Label Size (Boolean)
      - **vrf_nat_label_width** (`object`) - VRF Nat Label Width (Integer, String)
      - **mpls_qos_pipe_mode** (`boolean`) - Mpls QoS Pipe Mode (Boolean)
      - **multicast_nlb_port_channel** (`boolean`) - Multicast Nlb Port Channel (Boolean)
      - **multicast_priority** (`object`) - Multicast Priority (Integer, String)
      - **multicast_stats_disable** (`boolean`) - Multicast Stats Disable (Boolean)
      - **pbr_ecmp_paths** (`object`) - Pbr Ecmp Paths (Integer, String)
      - **pbr_next_hop_fast_convergence** (`boolean`) - Pbr Next Hop Fast Convergence (Boolean)
      - **pbr_match_default_route** (`boolean`) - Pbr Match Default Route (Boolean)
      - **access_list_tcam_per_entry_stats_template** (`object`) - Access List Tcam Per Entry Stats Template (String, String)
      - **storm_control_priority** (`object`) - Storm Control Priority (String, String)
      - **sub_interface_flex_stats** (`object`) - Sub Interface Flex Stats (String, String)
      - **access_list_update_atomic** (`boolean`) - Access List Update Atomic (Boolean)
      - **access_list_update_atomic_strict** (`boolean`) - Access List Update Atomic Strict (Boolean)
      - **access_list_update_default_result** (`boolean`) - Access List Update Default Result (Boolean)
      - **vrf_aware_nat_enable** (`boolean`) - VRF Aware Nat Enable (Boolean)
    - **hardware_profile** (`object`) - Hardware Profile (Object)

Elements:
- access_list_match_inner_header
- acl_tap_aggregation
- disable_parse_error
- flow...
      - **access_list_match_inner_header** (`boolean`) - Access List Match Inner Header (Boolean)
      - **acl_tap_aggregation** (`boolean`) - ACL Tap Aggregation (Boolean)
      - **disable_parse_error** (`boolean`) - Disable Parse Error (Boolean)
      - **flow_redirect_forward_pdu** (`boolean`) - Flow Redirect Forward Pdu (Boolean)
      - **front_portmode** (`object`) - Front Portmode (String, String)
      - **forwarding_mode** (`string`) - Forwarding Mode (String)
      - **global_tx_span** (`boolean`) - Global TX Span (Boolean)
      - **high_multicast_priority** (`boolean`) - High Multicast Priority (Boolean)
      - **hardware_lou_resource_threshold** (`object`) - Hardware Lou Resource Threshold (Integer, String)
      - **ingress_bd_ifacl_label_optimization** (`boolean`) - Ingress Bd Ifacl Label Optimization (Boolean)
      - **ingress_racl_size** (`boolean`) - Ingress Racl Size (Boolean)
      - **ingress_replication_round_robin** (`boolean`) - Ingress Replication Round Robin (Boolean)
      - **ip_statistics** (`boolean`) - IP Statistics (Boolean)
      - **ipv6_alpm_carve_value** (`object`) - IPv6 Alpm Carve Value (Integer, String)
      - **ipv6_lpm_max_entries** (`object`) - IPv6 Lpm Max Entries (Integer, String)
      - **lpm_max_limit** (`object`) - Lpm Max Limit (Integer, String)
      - **multicast_dcs_check** (`boolean`) - Multicast Dcs Check (Boolean)
      - **multicast_flex_stats** (`boolean`) - Multicast Flex Stats (Boolean)
      - **multicast_lpm_max_entries** (`object`) - Multicast Lpm Max Entries (Integer, String)
      - **multicast_max_limit** (`object`) - Multicast Max Limit (Integer, String)
      - **multicast_nlb** (`boolean`) - Multicast Nlb (Boolean)
      - **multicast_racl_bridge** (`boolean`) - Multicast Racl Bridge (Boolean)
      - **multicast_rpf_check_optimization** (`boolean`) - Multicast Rpf Check Optimization (Boolean)
      - **multicast_service_reflect_port** (`object`) - Multicast Service Reflect Port (Integer, String)
      - **multicast_syslog_threshold** (`object`) - Multicast Syslog Threshold (Integer, String)
      - **mld_snooping** (`boolean`) - Mld Snooping (Boolean)
      - **mpls_adjacency_stats_mode** (`object`) - Mpls Adjacency Stats Mode (String, String)
      - **mpls_ecmp** (`boolean`) - Mpls Ecmp (Boolean)
      - **mrouting_disable_l2_update** (`boolean`) - Mrouting Disable L2 Update (Boolean)
      - **mrouting_disable_second_route_update** (`boolean`) - Mrouting Disable Second Route Update (Boolean)
      - **mrouting_performance_mode** (`boolean`) - Mrouting Performance Mode (Boolean)
      - **pbr_skip_self_ip** (`boolean`) - Pbr Skip Self IP (Boolean)
      - **pic_core** (`boolean`) - Pic Core (Boolean)
      - **portmode_tuple** (`boolean`) - Portmode Tuple (Boolean)
      - **pstat** (`boolean`) - Pstat (Boolean)
      - **qos_min_buffer** (`object`) - QoS Min Buffer (String, String)
      - **service_template_name** (`string`) - Service Template Name (String)
      - **svi_and_si_flex_stats_enable** (`boolean`) - SVI And Si Flex Stats Enable (Boolean)
      - **svi_flex_stats** (`boolean`) - SVI Flex Stats (Boolean)
      - **tcam_syslog_threshold** (`object`) - Tcam Syslog Threshold (Integer, String)
      - **unicast_max_limit** (`object`) - Unicast Max Limit (Integer, String)
      - **unicast_syslog_threshold** (`object`) - Unicast Syslog Threshold (Integer, String)
      - **unicast_trace** (`boolean`) - Unicast Trace (Boolean)
      - **unknown_unicast_flood** (`boolean`) - Unknown Unicast Flood (Boolean)
      - **urpf** (`boolean`) - Urpf (Boolean)
      - **wrr_unicast_bandwidth** (`object`) - Wrr Unicast Bandwidth (Integer, String)
    - **port_channel** (`object`) - Port Channel (Object)

Elements:
- fast_convergence
- load_balance
- load_balance2_resilient
- load_balance_mpls_label_i...
      - **fast_convergence** (`boolean`) - Fast Convergence (Boolean)
      - **load_balance** (`object`) - Load Balance (String, String)
      - **load_balance2_resilient** (`boolean`) - Load Balance2 Resilient (Boolean)
      - **load_balance_mpls_label_ip** (`boolean`) - Load Balance Mpls Label IP (Boolean)
      - **load_balance_mpls_label_only** (`boolean`) - Load Balance Mpls Label Only (Boolean)
      - **scale_fanout** (`boolean`) - Scale Fanout (Boolean)
    - **switch_mode** (`object`) - Switch Mode (String, String)
    - **fabric_mode** (`object`) - Fabric Mode (String, String)
    - **routing** (`object`) - Routing (String, String)
    - **ssh** (`object`) - SSH (Object)

Elements:
- ciphers_all
- ciphers_weak
- kexalgos_all
- keytypes_all
- login_attempts
- login_gracetime
- ...
      - **ciphers_all** (`boolean`) - Ciphers All (Boolean)
      - **ciphers_weak** (`boolean`) - Ciphers Weak (Boolean)
      - **kexalgos_all** (`boolean`) - Kexalgos All (Boolean)
      - **keytypes_all** (`boolean`) - Keytypes All (Boolean)
      - **login_attempts** (`object`) - Login Attempts (Integer, String)
      - **login_gracetime** (`object`) - Login Gracetime (Integer, String)
      - **macs_all** (`boolean`) - Macs All (Boolean)
      - **port** (`object`) - Port (Integer, String)
      - **keys** (`array`) - Keys (List - Object)

Elements:
- type (required)
- key_length
        - **type** (`object`) **(required)** - Type (String, String)
        - **key_length** (`object`) - Key Length (Integer, String)
    - **smart_licensing_transport** (`object`) - Smart Licensing Transport (String, String)
    - **smart_licensing_url_cslu** (`string`) - Smart Licensing Url Cslu (String)
    - **line_console_exec_timeout** (`object`) - Line Console Exec Timeout (Integer, String)
    - **line_vty_access_class_in** (`string`) - Line Vty Access Class In (String)
    - **line_vty_access_class_out** (`string`) - Line Vty Access Class Out (String)
    - **line_vty_exec_timeout** (`object`) - Line Vty Exec Timeout (Integer, String)
    - **line_vty_session_limit** (`object`) - Line Vty Session Limit (Integer, String)
    - **vdcs** (`array`) - Vdcs (List - Object)

Elements:
- id (required)
- resource_limits
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **resource_limits** (`object`) - Resource Limits (Object)

Elements:
- port_channel_maximum
- port_channel_minimum
- vlan_maximum
- vlan_minimum
- vrf_ma...
        - **port_channel_maximum** (`object`) - Port Channel Maximum (Integer, String)
        - **port_channel_minimum** (`object`) - Port Channel Minimum (Integer, String)
        - **vlan_maximum** (`object`) - Vlan Maximum (Integer, String)
        - **vlan_minimum** (`object`) - Vlan Minimum (Integer, String)
        - **vrf_maximum** (`object`) - VRF Maximum (Integer, String)
        - **vrf_minimum** (`object`) - VRF Minimum (Integer, String)
    - **ttag_marker_interval** (`object`) - Ttag Marker Interval (Integer, String)
  - **telemetry** (`object`) - Telemetry (Object)

Elements:
- batch_dme_events
- merge_subscriptions
- destination_profile_use_vrf
- destination_group...
    - **batch_dme_events** (`boolean`) - Batch Dme Events (Boolean)
    - **merge_subscriptions** (`boolean`) - Merge Subscriptions (Boolean)
    - **destination_profile_use_vrf** (`string`) - Destination Profile Use VRF (String)
    - **destination_groups** (`array`) - Destination Groups (List - Object)

Elements:
- id (required)
- destinations
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **destinations** (`array`) - Destinations (List - Object)

Elements:
- ip_address (required)
- port (required)
- protocol
- encoding
- node_id
        - **ip_address** (`object`) **(required)** - IP Address (String, String)
        - **port** (`object`) **(required)** - Port (Integer, String)
        - **protocol** (`object`) - Protocol (String, String)
        - **encoding** (`object`) - Encoding (String, String)
        - **node_id** (`string`) - Node ID (String)
    - **sensor_groups** (`array`) - Sensor Groups (List - Object)

Elements:
- id (required)
- data_source
- sensor_paths
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **data_source** (`object`) - Data Source (String, String)
      - **sensor_paths** (`array`) - Sensor Paths (List - Object)

Elements:
- path (required)
- alias
- depth
- filter_condition
- query_condition
        - **path** (`string`) **(required)** - Path (String)
        - **alias** (`string`) - Alias (String)
        - **depth** (`object`) - Depth (Integer, String)
        - **filter_condition** (`string`) - Filter Condition (String)
        - **query_condition** (`string`) - Query Condition (String)
    - **subscriptions** (`array`) - Subscriptions (List - Object)

Elements:
- id (required)
- sensor_groups
- destination_groups
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **sensor_groups** (`array`) - Sensor Groups (List - Object)

Elements:
- id (required)
- sample_interval
        - **id** (`object`) **(required)** - ID (Integer, String, String)
        - **sample_interval** (`object`) - Sample Interval (Integer, String)
      - **destination_groups** (`object`) - Destination Groups (Array, String)
  - **udld** (`object`) - Udld (Object)

Elements:
- aggressive
- message_time
    - **aggressive** (`boolean`) - Aggressive (Boolean)
    - **message_time** (`object`) - Message Time (Integer, String)
  - **vlan** (`object`) - Vlan (Object)

Elements:
- vlans
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- vn_segment
- name
- state_active
- bridge_mode
- untagged
- policy_en...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **vn_segment** (`object`) - Vn Segment (Integer, String)
      - **name** (`string`) - Name (String)
      - **state_active** (`boolean`) - State Active (Boolean)
      - **bridge_mode** (`object`) - Bridge Mode (String, String)
      - **untagged** (`boolean`) - Untagged (Boolean)
      - **policy_enforce_vlan** (`boolean`) - Policy Enforce Vlan (Boolean)
      - **cross_connect** (`boolean`) - Cross Connect (Boolean)
      - **long_name** (`boolean`) - Long Name (Boolean)
      - **mac_packet_classify** (`boolean`) - MAC Packet Classify (Boolean)
      - **mode** (`object`) - Mode (String, String)
      - **vrf** (`string`) - VRF (String)
  - **vpc** (`object`) - vPC (Object)

Elements:
- domain_id (required)
- auto_recovery
- auto_recovery_reload_delay
- delay_restore
- delay_rest...
    - **domain_id** (`object`) **(required)** - Domain ID (Integer, String)
    - **auto_recovery** (`boolean`) - Auto Recovery (Boolean)
    - **auto_recovery_reload_delay** (`object`) - Auto Recovery Reload Delay (Integer, String)
    - **delay_restore** (`object`) - Delay Restore (Integer, String)
    - **delay_restore_orphan_port** (`object`) - Delay Restore Orphan Port (Integer, String)
    - **delay_restore_interface_vlan** (`object`) - Delay Restore Interface Vlan (Integer, String)
    - **delay_peer_link** (`object`) - Delay Peer Link (Integer, String)
    - **dscp** (`object`) - DSCP (Integer, String)
    - **dual_active_exclude_interface_vlans** (`object`) - Dual Active Exclude Interface Vlans (Object)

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
    - **fast_convergence** (`boolean`) - Fast Convergence (Boolean)
    - **graceful_consistency_check** (`boolean`) - Graceful Consistency Check (Boolean)
    - **layer3_peer_router** (`boolean`) - Layer3 Peer Router (Boolean)
    - **layer3_peer_router_syslog** (`boolean`) - Layer3 Peer Router Syslog (Boolean)
    - **layer3_peer_router_syslog_interval** (`object`) - Layer3 Peer Router Syslog Interval (Integer, String)
    - **mac_address_bpdu_source_version_2** (`boolean`) - MAC Address BPDU Source Version 2 (Boolean)
    - **peer_gateway** (`boolean`) - Peer Gateway (Boolean)
    - **peer_gateway_exclude_vlans** (`object`) - Peer Gateway Exclude Vlans (Object)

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
    - **virtual_peer_link_destination** (`object`) - Virtual Peer Link Destination (String, String)
    - **peer_switch** (`boolean`) - Peer Switch (Boolean)
    - **role_priority** (`object`) - Role Priority (Integer, String)
    - **system_mac** (`string`) - System MAC (String)
    - **system_priority** (`object`) - System Priority (Integer, String)
    - **track** (`object`) - Track (Integer, String)
    - **virtual_peer_link_source** (`object`) - Virtual Peer Link Source (String, String)
    - **keepalive** (`object`) - Keepalive (Object)

Elements:
- destination_ip (required)
- source_ip (required)
- hold_timeout
- interval
- timeout
- u...
      - **destination_ip** (`object`) **(required)** - Destination IP (String, String)
      - **source_ip** (`object`) **(required)** - Source IP (String, String)
      - **hold_timeout** (`object`) - Hold Timeout (Integer, String)
      - **interval** (`object`) - Interval (Integer, String)
      - **timeout** (`object`) - Timeout (Integer, String)
      - **udp_port** (`object`) - Udp Port (Integer, String)
      - **vrf** (`string`) - VRF (String)
      - **precedence** (`object`) - Precedence (Integer, String, String)
      - **tos** (`object`) - Tos (Integer, String, String)
      - **tos_byte** (`object`) - Tos Byte (Integer, String)
    - **ip_arp_synchronize** (`boolean`) - IP ARP Synchronize (Boolean)
    - **ipv6_nd_synchronize** (`boolean`) - IPv6 ND Synchronize (Boolean)
    - **peer_link_port_channel** (`object`) - Peer Link Port Channel (Integer, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- description
- vni
- l3vni
- route_distinguisher
- oui
- vpn_id
- aut...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **vni** (`object`) - Vni (Integer, String)
    - **l3vni** (`boolean`) - L3Vni (Boolean)
    - **route_distinguisher** (`string`) - Route Distinguisher (String)
    - **oui** (`string`) - Oui (String)
    - **vpn_id** (`string`) - VPN ID (String)
    - **auto_discard** (`boolean`) - Auto Discard (Boolean)
    - **icmp_errors_source_interface_type** (`object`) - Icmp Errors Source Interface Type (String, String)
    - **icmp_errors_source_interface_id** (`object`) - Icmp Errors Source Interface ID (String, Integer)
    - **address_families** (`array`) - Address Families (List - Object)

Elements:
- address_family (required)
- route_target_both_auto
- route_target_both_aut...
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **route_target_both_auto** (`boolean`) - Route Target Both Auto (Boolean)
      - **route_target_both_auto_evpn** (`boolean`) - Route Target Both Auto Evpn (Boolean)
      - **route_target_imports** (`object`) - Route Target Imports (Array, String)
      - **route_target_exports** (`object`) - Route Target Exports (Array, String)
      - **route_target_imports_evpn** (`object`) - Route Target Imports Evpn (Array, String)
      - **route_target_exports_evpn** (`object`) - Route Target Exports Evpn (Array, String)
      - **import_map** (`string`) - Import Map (String)
      - **export_map** (`string`) - Export Map (String)
    - **security_enforce_tag** (`object`) - Security Enforce Tag (Integer, String)
    - **security_enforce_default** (`object`) - Security Enforce Default (String, String)
  - **interfaces** (`object`) - Interfaces (Object)

Elements:
- loopbacks
- vlans
- nve
- ethernets
- port_channels
- management
    - **loopbacks** (`array`) - Loopbacks (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- description
- logging_event_port_li...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interface_groups** (`array`) - Interface Groups (List - String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **description** (`string`) - Description (String)
      - **logging_event_port_link_status** (`boolean`) - Logging Event Port Link Status (Boolean)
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
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- autostate
- bandwidth
- carrier_delay
-...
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
    - **nve** (`object`) - Nve (Object)

Elements:
- shutdown
- advertise_virtual_rmac
- anycast_source_interface_type
- anycast_source_interface_i...
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **advertise_virtual_rmac** (`boolean`) - Advertise Virtual Rmac (Boolean)
      - **anycast_source_interface_type** (`object`) - Anycast Source Interface Type (String, String)
      - **anycast_source_interface_id** (`object`) - Anycast Source Interface ID (String, Integer)
      - **description** (`string`) - Description (String)
      - **fabric_ready_time** (`object`) - Fabric Ready Time (Integer, String)
      - **source_interface_hold_down_time** (`object`) - Source Interface Hold Down Time (Integer, String)
      - **host_reachability_protocol** (`object`) - Host Reachability Protocol (String, String)
      - **global_ingress_replication_protocol_bgp** (`boolean`) - Global Ingress Replication Protocol BGP (Boolean)
      - **global_mcast_group_l2** (`object`) - Global Mcast Group L2 (String, String)
      - **global_mcast_group_l3** (`object`) - Global Mcast Group L3 (String, String)
      - **multicast_routing_source_interface_type** (`object`) - Multicast Routing Source Interface Type (String, String)
      - **multicast_routing_source_interface_id** (`object`) - Multicast Routing Source Interface ID (String, Integer)
      - **multisite_border_gateway_interface_type** (`object`) - Multisite Border Gateway Interface Type (String, String)
      - **multisite_border_gateway_interface_id** (`object`) - Multisite Border Gateway Interface ID (String, Integer)
      - **multisite_virtual_rmac** (`string`) - Multisite Virtual Rmac (String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **global_suppress_arp** (`boolean`) - Global Suppress ARP (Boolean)
      - **suppress_mac_route** (`boolean`) - Suppress MAC Route (Boolean)
      - **suppress_nd** (`boolean`) - Suppress ND (Boolean)
      - **virtual_rmac** (`string`) - Virtual Rmac (String)
      - **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni (required)
- associate_vrf
- mcast_group
- multisite_ingress_replication
- multisi...
        - **vni** (`object`) **(required)** - Vni (Integer, String)
        - **associate_vrf** (`boolean`) - Associate VRF (Boolean)
        - **mcast_group** (`object`) - Mcast Group (String, String)
        - **multisite_ingress_replication** (`object`) - Multisite Ingress Replication (String, String)
        - **multisite_mcast_group** (`object`) - Multisite Mcast Group (String, String)
        - **spine_anycast_gateway** (`boolean`) - Spine Anycast Gateway (Boolean)
        - **suppress_arp** (`boolean`) - Suppress ARP (Boolean)
        - **ingress_replication_protocol** (`object`) - Ingress Replication Protocol (String, String)
    - **ethernets** (`array`) - Ethernets (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- shutdown_lan
- negotiate_auto
- ban...
      - **id** (`string`) **(required)** - ID (String)
      - **interface_groups** (`array`) - Interface Groups (List - String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **shutdown_lan** (`boolean`) - Shutdown Lan (Boolean)
      - **negotiate_auto** (`object`) - Negotiate Auto (String, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **beacon** (`boolean`) - Beacon (Boolean)
      - **buffer_boost** (`boolean`) - Buffer Boost (Boolean)
      - **delay** (`object`) - Delay (Integer, String)
      - **description** (`string`) - Description (String)
      - **dfe_adaptive_tuning** (`boolean`) - Dfe Adaptive Tuning (Boolean)
      - **dfe_tuning_delay** (`object`) - Dfe Tuning Delay (Integer, String)
      - **dot1q_ethertype** (`object`) - Dot1Q Ethertype (Integer, String)
      - **duplex** (`object`) - Duplex (String, String)
      - **fec** (`object`) - FEC (String, String)
      - **flowcontrol_receive** (`boolean`) - Flowcontrol Receive (Boolean)
      - **flowcontrol_send** (`boolean`) - Flowcontrol Send (Boolean)
      - **itu_channel** (`object`) - Itu Channel (Integer, String)
      - **link_active_jitter_management** (`boolean`) - Link Active Jitter Management (Boolean)
      - **link_debounce_time** (`object`) - Link Debounce Time (Integer, String)
      - **link_debounce_link_up** (`object`) - Link Debounce Link Up (Integer, String)
      - **link_flap_error_disable** (`boolean`) - Link Flap Error Disable (Boolean)
      - **link_flap_error_disable_count** (`object`) - Link Flap Error Disable Count (Integer, String)
      - **link_flap_error_disable_interval** (`object`) - Link Flap Error Disable Interval (Integer, String)
      - **logging_event_port_link_status** (`boolean`) - Logging Event Port Link Status (Boolean)
      - **link_loopback** (`boolean`) - Link Loopback (Boolean)
      - **link_mac_up_timer** (`object`) - Link MAC Up Timer (Integer, String)
      - **link_max_bring_up_timer** (`object`) - Link Max Bring Up Timer (Integer, String)
      - **link_transmit_reset** (`boolean`) - Link Transmit Reset (Boolean)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **mdix** (`object`) - Mdix (String, String)
      - **media_type** (`object`) - Media Type (String, String)
      - **medium** (`object`) - Medium (String, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **packet_timestamp_egress_source_id** (`object`) - Packet Timestamp Egress Source ID (Integer, String)
      - **packet_timestamp_ingress_source_id** (`object`) - Packet Timestamp Ingress Source ID (Integer, String)
      - **packet_timestamp** (`object`) - Packet Timestamp (String, String)
      - **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
      - **speed** (`object`) - Speed (String, String)
      - **speed_group** (`object`) - Speed Group (String, String)
      - **squelch** (`boolean`) - Squelch (Boolean)
      - **logging_event_port_trunk_status** (`boolean`) - Logging Event Port Trunk Status (Boolean)
      - **uni_directional_ethernet** (`object`) - Uni Directional Ethernet (String, String)
      - **vrf** (`string`) - VRF (String)
      - **switchport** (`object`) - Switchport (Object)

Elements:
- enabled
- mode
- access_vlan
- autostate_exclude_vlans
- block
- isolated
- mac_learnin...
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **mode** (`object`) - Mode (String, String)
        - **access_vlan** (`object`) - Access Vlan (Integer, String)
        - **autostate_exclude_vlans** (`object`) - Autostate Exclude Vlans (Object)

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
        - **block** (`object`) - Block (Array, String)
        - **isolated** (`boolean`) - Isolated (Boolean)
        - **mac_learning** (`boolean`) - MAC Learning (Boolean)
        - **trunk_native_vlan** (`object`) - Trunk Native Vlan (Integer, String)
        - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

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
        - **monitor** (`boolean`) - Monitor (Boolean)
        - **priority_extend_cos** (`object`) - Priority Extend CoS (Integer, String)
        - **priority_extend_trust** (`boolean`) - Priority Extend Trust (Boolean)
        - **voice_vlan** (`object`) - Voice Vlan (Integer, String)
        - **voice_vlan_type** (`object`) - Voice Vlan Type (String, String)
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
      - **channel_group** (`object`) - Channel Group (Integer, String)
      - **channel_group_mode** (`object`) - Channel Group Mode (String, String)
      - **channel_group_force** (`boolean`) - Channel Group Force (Boolean)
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
      - **ptp** (`object`) - PTP (Object)

Elements:
- admin_state
- announce_interval
- announce_interval_profile
- announce_timeout
- announce_time...
        - **admin_state** (`boolean`) - Admin State (Boolean)
        - **announce_interval** (`object`) - Announce Interval (Integer, String)
        - **announce_interval_profile** (`object`) - Announce Interval Profile (String, String)
        - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
        - **announce_timeout_profile** (`object`) - Announce Timeout Profile (String, String)
        - **sync_interval** (`object`) - Sync Interval (Integer, String)
        - **sync_interval_profile** (`object`) - Sync Interval Profile (String, String)
        - **delay_request_minimum_interval** (`object`) - Delay Request Minimum Interval (Integer, String)
        - **delay_request_minimum_interval_profile** (`object`) - Delay Request Minimum Interval Profile (String, String)
        - **transmission** (`object`) - Transmission (String, String)
        - **transport** (`object`) - Transport (String, String)
        - **role** (`object`) - Role (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **vlan** (`object`) - Vlan (Integer, String)
        - **domain** (`object`) - Domain (Integer, String)
        - **profile_override** (`boolean`) - Profile Override (Boolean)
        - **destination_mac** (`object`) - Destination MAC (String, String)
        - **receive_no_match** (`object`) - Receive No Match (String, String)
        - **transmission_unicast_negotiation_schema** (`string`) - Transmission Unicast Negotiation Schema (String)
        - **neighbor_propagation_delay_threshold** (`object`) - Neighbor Propagation Delay Threshold (Integer, String)
        - **asymmetric_delay_value** (`object`) - Asymmetric Delay Value (Integer, String)
        - **asymmetric_delay_direction** (`object`) - Asymmetric Delay Direction (String, String)
        - **ucast_source** (`object`) - Ucast Source (String, String)
        - **ucast_source_ipv6** (`object`) - Ucast Source IPv6 (String, String)
        - **ucast_source_vrf** (`string`) - Ucast Source VRF (String)
        - **ucast_source_vrf_ipv6** (`string`) - Ucast Source VRF IPv6 (String)
        - **ipv6_multicast_scope_tx** (`object`) - IPv6 Multicast Scope TX (Integer, String)
        - **ipv6_multicast_scope_rx** (`object`) - IPv6 Multicast Scope RX (Integer, String)
        - **ucast_peers** (`array`) - Ucast Peers (List - Object)

Elements:
- ip (required)
- transmission_unicast_negotiation_schema
          - **ip** (`object`) **(required)** - IP (String, String)
          - **transmission_unicast_negotiation_schema** (`string`) - Transmission Unicast Negotiation Schema (String)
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
      - **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- bandwidth
- delay
- description...
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **interface_groups** (`array`) - Interface Groups (List - String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **delay** (`object`) - Delay (Integer, String)
        - **description** (`string`) - Description (String)
        - **encapsulation** (`string`) - Encapsulation (String)
        - **logging_event_port_link_status** (`boolean`) - Logging Event Port Link Status (Boolean)
        - **medium** (`object`) - Medium (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **mac_address** (`object`) - MAC Address (String, String)
        - **mac_address_ipv6_extract** (`boolean`) - MAC Address IPv6 Extract (Boolean)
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
      - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- bpdufilter
- bpduguard
- cost
- guard
- link_type
- port_type
- port_priority
- mst_...
        - **bpdufilter** (`boolean`) - Bpdufilter (Boolean)
        - **bpduguard** (`boolean`) - Bpduguard (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **guard** (`object`) - Guard (String, String)
        - **link_type** (`object`) - Link Type (String, String)
        - **port_type** (`object`) - Port Type (String, String)
        - **port_priority** (`object`) - Port Priority (Integer, String)
        - **mst_pre_standard** (`boolean`) - MST Pre Standard (Boolean)
        - **mst_simulate_pvst** (`boolean`) - MST Simulate Pvst (Boolean)
      - **storm_control** (`object`) - Storm Control (Object)

Elements:
- action
- broadcast_level
- broadcast_pps
- multicast_level
- multicast_pps
- unicast...
        - **action** (`object`) - Action (Array, String)
        - **broadcast_level** (`object`) - Broadcast Level (Array, String)
        - **broadcast_pps** (`object`) - Broadcast PPS (Integer, String)
        - **multicast_level** (`object`) - Multicast Level (Array, String)
        - **multicast_pps** (`object`) - Multicast PPS (Integer, String)
        - **unicast_level** (`object`) - Unicast Level (Array, String)
        - **unicast_pps** (`object`) - Unicast PPS (Integer, String)
      - **cdp** (`boolean`) - CDP (Boolean)
      - **lldp_receive** (`boolean`) - LLDP Receive (Boolean)
      - **lldp_transmit** (`boolean`) - LLDP Transmit (Boolean)
      - **lldp_tlv_set_management_address** (`object`) - LLDP Tlv Set Management Address (String, String)
      - **lldp_tlv_set_management_address_ipv6** (`object`) - LLDP Tlv Set Management Address IPv6 (String, String)
      - **lldp_tlv_set_vlan** (`object`) - LLDP Tlv Set Vlan (Integer, String)
      - **lldp_dcbx_version** (`object`) - LLDP Dcbx Version (String, String)
      - **udld** (`boolean`) - Udld (Boolean)
      - **udld_aggressive** (`boolean`) - Udld Aggressive (Boolean)
      - **evpn_multisite_dci_tracking** (`boolean`) - Evpn Multisite Dci Tracking (Boolean)
      - **evpn_multisite_fabric_tracking** (`boolean`) - Evpn Multisite Fabric Tracking (Boolean)
      - **ttag** (`boolean`) - Ttag (Boolean)
      - **ttag_inner** (`boolean`) - Ttag Inner (Boolean)
      - **ttag_marker** (`boolean`) - Ttag Marker (Boolean)
      - **ttag_strip** (`boolean`) - Ttag Strip (Boolean)
      - **port_type_fabric** (`boolean`) - Port Type Fabric (Boolean)
      - **priority_flow_control_mode** (`object`) - Priority Flow Control Mode (String, String)
      - **priority_flow_control_send_tlv** (`boolean`) - Priority Flow Control Send Tlv (Boolean)
      - **priority_flow_control_watch_dog_interval** (`boolean`) - Priority Flow Control Watch Dog Interval (Boolean)
      - **priority_flow_control_watch_dog_disable_action** (`boolean`) - Priority Flow Control Watch Dog Disable Action (Boolean)
      - **priority_flow_control_watch_dog_interface_multiplier** (`object`) - Priority Flow Control Watch Dog Interface Multiplier (Integer, String)
    - **port_channels** (`array`) - Port Channels (List - Object)

Elements:
- id (required)
- interface_groups
- lacp_min_links
- lacp_max_bundle
- lacp_su...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interface_groups** (`array`) - Interface Groups (List - String)
      - **lacp_min_links** (`object`) - Lacp Min Links (Integer, String)
      - **lacp_max_bundle** (`object`) - Lacp Max Bundle (Integer, String)
      - **lacp_suspend_individual** (`boolean`) - Lacp Suspend Individual (Boolean)
      - **lacp_graceful_convergence** (`boolean`) - Lacp Graceful Convergence (Boolean)
      - **port_channel_hash_distribution** (`object`) - Port Channel Hash Distribution (String, String)
      - **lacp_mode_delay** (`boolean`) - Lacp Mode Delay (Boolean)
      - **lacp_vpc_convergence** (`boolean`) - Lacp vPC Convergence (Boolean)
      - **port_channel_load_defer** (`boolean`) - Port Channel Load Defer (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **shutdown_lan** (`boolean`) - Shutdown Lan (Boolean)
      - **negotiate_auto** (`object`) - Negotiate Auto (String, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **buffer_boost** (`boolean`) - Buffer Boost (Boolean)
      - **delay** (`object`) - Delay (Integer, String)
      - **description** (`string`) - Description (String)
      - **dot1q_ethertype** (`object`) - Dot1Q Ethertype (Integer, String)
      - **duplex** (`object`) - Duplex (String, String)
      - **flowcontrol_receive** (`boolean`) - Flowcontrol Receive (Boolean)
      - **flowcontrol_send** (`boolean`) - Flowcontrol Send (Boolean)
      - **itu_channel** (`object`) - Itu Channel (Integer, String)
      - **link_debounce_time** (`object`) - Link Debounce Time (Integer, String)
      - **logging_event_port_link_status** (`boolean`) - Logging Event Port Link Status (Boolean)
      - **mdix** (`object`) - Mdix (String, String)
      - **medium** (`object`) - Medium (String, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
      - **speed** (`object`) - Speed (String, String)
      - **squelch** (`boolean`) - Squelch (Boolean)
      - **logging_event_port_trunk_status** (`boolean`) - Logging Event Port Trunk Status (Boolean)
      - **vrf** (`string`) - VRF (String)
      - **switchport** (`object`) - Switchport (Object)

Elements:
- enabled
- mode
- access_vlan
- autostate_exclude_vlans
- block
- isolated
- mac_learnin...
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **mode** (`object`) - Mode (String, String)
        - **access_vlan** (`object`) - Access Vlan (Integer, String)
        - **autostate_exclude_vlans** (`object`) - Autostate Exclude Vlans (Object)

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
        - **block** (`object`) - Block (Array, String)
        - **isolated** (`boolean`) - Isolated (Boolean)
        - **mac_learning** (`boolean`) - MAC Learning (Boolean)
        - **trunk_native_vlan** (`object`) - Trunk Native Vlan (Integer, String)
        - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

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
        - **monitor** (`boolean`) - Monitor (Boolean)
        - **priority_extend_cos** (`object`) - Priority Extend CoS (Integer, String)
        - **priority_extend_trust** (`boolean`) - Priority Extend Trust (Boolean)
        - **voice_vlan** (`object`) - Voice Vlan (Integer, String)
        - **voice_vlan_type** (`object`) - Voice Vlan Type (String, String)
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
      - **ptp** (`object`) - PTP (Object)

Elements:
- admin_state
- announce_interval
- announce_interval_profile
- announce_timeout
- announce_time...
        - **admin_state** (`boolean`) - Admin State (Boolean)
        - **announce_interval** (`object`) - Announce Interval (Integer, String)
        - **announce_interval_profile** (`object`) - Announce Interval Profile (String, String)
        - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
        - **announce_timeout_profile** (`object`) - Announce Timeout Profile (String, String)
        - **sync_interval** (`object`) - Sync Interval (Integer, String)
        - **sync_interval_profile** (`object`) - Sync Interval Profile (String, String)
        - **delay_request_minimum_interval** (`object`) - Delay Request Minimum Interval (Integer, String)
        - **delay_request_minimum_interval_profile** (`object`) - Delay Request Minimum Interval Profile (String, String)
        - **transmission** (`object`) - Transmission (String, String)
        - **transport** (`object`) - Transport (String, String)
        - **role** (`object`) - Role (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **vlan** (`object`) - Vlan (Integer, String)
        - **domain** (`object`) - Domain (Integer, String)
        - **profile_override** (`boolean`) - Profile Override (Boolean)
        - **destination_mac** (`object`) - Destination MAC (String, String)
        - **receive_no_match** (`object`) - Receive No Match (String, String)
        - **transmission_unicast_negotiation_schema** (`string`) - Transmission Unicast Negotiation Schema (String)
        - **neighbor_propagation_delay_threshold** (`object`) - Neighbor Propagation Delay Threshold (Integer, String)
        - **asymmetric_delay_value** (`object`) - Asymmetric Delay Value (Integer, String)
        - **asymmetric_delay_direction** (`object`) - Asymmetric Delay Direction (String, String)
        - **ucast_source** (`object`) - Ucast Source (String, String)
        - **ucast_source_ipv6** (`object`) - Ucast Source IPv6 (String, String)
        - **ucast_source_vrf** (`string`) - Ucast Source VRF (String)
        - **ucast_source_vrf_ipv6** (`string`) - Ucast Source VRF IPv6 (String)
        - **ipv6_multicast_scope_tx** (`object`) - IPv6 Multicast Scope TX (Integer, String)
        - **ipv6_multicast_scope_rx** (`object`) - IPv6 Multicast Scope RX (Integer, String)
        - **ucast_peers** (`array`) - Ucast Peers (List - Object)

Elements:
- ip (required)
- transmission_unicast_negotiation_schema
          - **ip** (`object`) **(required)** - IP (String, String)
          - **transmission_unicast_negotiation_schema** (`string`) - Transmission Unicast Negotiation Schema (String)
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
      - **vpc_id** (`object`) - vPC ID (Integer, String)
      - **service_policy_type_qos_input** (`string`) - Service Policy Type QoS Input (String)
      - **service_policy_type_qos_input_statistics** (`boolean`) - Service Policy Type QoS Input Statistics (Boolean)
      - **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- interface_groups
- shutdown
- bandwidth
- delay
- description...
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **interface_groups** (`array`) - Interface Groups (List - String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **delay** (`object`) - Delay (Integer, String)
        - **description** (`string`) - Description (String)
        - **encapsulation** (`string`) - Encapsulation (String)
        - **logging_event_port_link_status** (`boolean`) - Logging Event Port Link Status (Boolean)
        - **medium** (`object`) - Medium (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **mac_address** (`object`) - MAC Address (String, String)
        - **mac_address_ipv6_extract** (`boolean`) - MAC Address IPv6 Extract (Boolean)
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
      - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- bpdufilter
- bpduguard
- cost
- guard
- link_type
- port_type
- port_priority
- mst_...
        - **bpdufilter** (`boolean`) - Bpdufilter (Boolean)
        - **bpduguard** (`boolean`) - Bpduguard (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **guard** (`object`) - Guard (String, String)
        - **link_type** (`object`) - Link Type (String, String)
        - **port_type** (`object`) - Port Type (String, String)
        - **port_priority** (`object`) - Port Priority (Integer, String)
        - **mst_pre_standard** (`boolean`) - MST Pre Standard (Boolean)
        - **mst_simulate_pvst** (`boolean`) - MST Simulate Pvst (Boolean)
      - **storm_control** (`object`) - Storm Control (Object)

Elements:
- action
- broadcast_level
- broadcast_pps
- multicast_level
- multicast_pps
- unicast...
        - **action** (`object`) - Action (Array, String)
        - **broadcast_level** (`object`) - Broadcast Level (Array, String)
        - **broadcast_pps** (`object`) - Broadcast PPS (Integer, String)
        - **multicast_level** (`object`) - Multicast Level (Array, String)
        - **multicast_pps** (`object`) - Multicast PPS (Integer, String)
        - **unicast_level** (`object`) - Unicast Level (Array, String)
        - **unicast_pps** (`object`) - Unicast PPS (Integer, String)
      - **cdp** (`boolean`) - CDP (Boolean)
      - **lldp_receive** (`boolean`) - LLDP Receive (Boolean)
      - **lldp_transmit** (`boolean`) - LLDP Transmit (Boolean)
      - **lldp_tlv_set_management_address** (`object`) - LLDP Tlv Set Management Address (String, String)
      - **lldp_tlv_set_management_address_ipv6** (`object`) - LLDP Tlv Set Management Address IPv6 (String, String)
      - **lldp_tlv_set_vlan** (`object`) - LLDP Tlv Set Vlan (Integer, String)
      - **lldp_dcbx_version** (`object`) - LLDP Dcbx Version (String, String)
      - **evpn_multisite_dci_tracking** (`boolean`) - Evpn Multisite Dci Tracking (Boolean)
      - **evpn_multisite_fabric_tracking** (`boolean`) - Evpn Multisite Fabric Tracking (Boolean)
      - **ttag** (`boolean`) - Ttag (Boolean)
      - **ttag_inner** (`boolean`) - Ttag Inner (Boolean)
      - **ttag_marker** (`boolean`) - Ttag Marker (Boolean)
      - **ttag_strip** (`boolean`) - Ttag Strip (Boolean)
      - **port_type_fabric** (`boolean`) - Port Type Fabric (Boolean)
      - **priority_flow_control_mode** (`object`) - Priority Flow Control Mode (String, String)
      - **priority_flow_control_send_tlv** (`boolean`) - Priority Flow Control Send Tlv (Boolean)
      - **priority_flow_control_watch_dog_interval** (`boolean`) - Priority Flow Control Watch Dog Interval (Boolean)
      - **priority_flow_control_watch_dog_disable_action** (`boolean`) - Priority Flow Control Watch Dog Disable Action (Boolean)
      - **priority_flow_control_watch_dog_interface_multiplier** (`object`) - Priority Flow Control Watch Dog Interface Multiplier (Integer, String)
    - **management** (`array`) - Management (List - Object)

Elements:
- id (required)
- shutdown
- description
- vrf
- duplex
- mtu
- speed
- negotiate_...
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
- **templates** (`array`) - Templates (List - String)
- **cli_templates** (`array`) - CLI Templates (List - Object)

Elements:
- name (required)
- order
- content (required)
  - **name** (`string`) **(required)** - Name (String)
  - **order** (`integer`) - Order (Integer)
- Maximum value: 9
    - Range: .. - 9
  - **content** (`string`) **(required)** - Content (String)