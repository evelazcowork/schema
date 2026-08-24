# IOSXR: devices

Devices (List - Object)

Elements:
- name (required)
- host (required)
- managed
- version
- platform
- device_groups
- variables
- configuration
- templates

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **host** (`string`) **(required)** - Host (String)
- **managed** (`boolean`) - Managed (Boolean)
- Default value: true
  - Default: `true`
- **version** (`string`) - Version (String)
- **platform** (`string`) - Platform (String)
- Allowed values: NCS, C8000, XRV9K, XRd
  - Allowed: `NCS`, `C8000`, `XRV9K`, `XRd`
- **device_groups** (`array`) - Device Groups (List - String)
- **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
- **configuration** (`object`) - Configuration (Object)

Elements:
- access_lists
- as_path_sets
- as_format
- banners
- bfd
- bmp_server
- cdp
- class_m...
  - **access_lists** (`object`) - Access Lists (Object)

Elements:
- options
- ipv4
- ipv6
    - **options** (`object`) - Options (Object)

Elements:
- ipv4_icmp_off
- ipv4_log_update_disable
- ipv4_log_update_rate
- ipv4_log_update_threshold...
      - **ipv4_icmp_off** (`boolean`) - Ipv4 Icmp Off (Boolean)
      - **ipv4_log_update_disable** (`boolean`) - Ipv4 Log Update Disable (Boolean)
      - **ipv4_log_update_rate** (`object`) - Ipv4 Log Update Rate (Integer, String)
      - **ipv4_log_update_threshold** (`object`) - Ipv4 Log Update Threshold (Integer, String)
      - **ipv6_icmp_off** (`boolean`) - IPv6 Icmp Off (Boolean)
      - **ipv6_log_update_disable** (`boolean`) - IPv6 Log Update Disable (Boolean)
      - **ipv6_log_update_rate** (`object`) - IPv6 Log Update Rate (Integer, String)
      - **ipv6_log_update_threshold** (`object`) - IPv6 Log Update Threshold (Integer, String)
    - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- name (required)
- entries
      - **name** (`object`) **(required)** - Name (String, String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- remark
- action
- protocol
- source
- destination
- icmp_mess...
        - **sequence** (`object`) **(required)** - Sequence (Integer, String)
        - **remark** (`object`) - Remark (String, String)
        - **action** (`object`) - Action (String, String)
        - **protocol** (`object`) - Protocol (Integer, String, String)
        - **source** (`object`) - Source (Object)

Elements:
- address
- wildcard_mask
- prefix_length
- any
- host
- net_group
- port_group
- port_type
-...
          - **address** (`object`) - Address (String, String)
          - **wildcard_mask** (`object`) - Wildcard Mask (String, String)
          - **prefix_length** (`object`) - Prefix Length (Integer, String)
          - **any** (`boolean`) - Any (Boolean)
          - **host** (`object`) - Host (String, String)
          - **net_group** (`object`) - Net Group (String, String)
          - **port_group** (`object`) - Port Group (String, String)
          - **port_type** (`object`) - Port Type (String, String)
          - **port** (`object`) - Port (Integer, String, String)
          - **port_range_from** (`object`) - Port Range From (Integer, String, String)
          - **port_range_to** (`object`) - Port Range To (Integer, String, String)
        - **destination** (`object`) - Destination (Object)

Elements:
- address
- wildcard_mask
- prefix_length
- any
- host
- net_group
- port_group
- port_t...
          - **address** (`object`) - Address (String, String)
          - **wildcard_mask** (`object`) - Wildcard Mask (String, String)
          - **prefix_length** (`object`) - Prefix Length (Integer, String)
          - **any** (`boolean`) - Any (Boolean)
          - **host** (`object`) - Host (String, String)
          - **net_group** (`object`) - Net Group (String, String)
          - **port_group** (`object`) - Port Group (String, String)
          - **port_type** (`object`) - Port Type (String, String)
          - **port** (`object`) - Port (Integer, String, String)
          - **port_range_from** (`object`) - Port Range From (Integer, String, String)
          - **port_range_to** (`object`) - Port Range To (Integer, String, String)
        - **icmp_message_type** (`object`) - Icmp Message Type (Integer, String)
        - **icmp_message_code** (`object`) - Icmp Message Code (Integer, String)
        - **icmp_message_name** (`object`) - Icmp Message Name (String, String)
        - **tcp_flags** (`array`) - Tcp Flags (List - String)
        - **igmp_type** (`object`) - IGMP Type (Integer, String, String)
        - **dscp** (`object`) - DSCP (Integer, String, String)
        - **dscp_type** (`object`) - DSCP Type (String, String)
        - **dscp_range_from** (`object`) - DSCP Range From (Integer, String, String)
        - **dscp_range_to** (`object`) - DSCP Range To (Integer, String, String)
        - **precedence** (`object`) - Precedence (Integer, String, String)
        - **fragment_type** (`object`) - Fragment Type (String, String)
        - **fragments** (`boolean`) - Fragments (Boolean)
        - **ttl** (`object`) - TTL (Integer, String)
        - **ttl_type** (`object`) - TTL Type (String, String)
        - **ttl_range_from** (`object`) - TTL Range From (Integer, String)
        - **ttl_range_to** (`object`) - TTL Range To (Integer, String)
        - **packet_length** (`object`) - Packet Length (Integer, String)
        - **packet_length_type** (`object`) - Packet Length Type (String, String)
        - **packet_length_range_from** (`object`) - Packet Length Range From (Integer, String)
        - **packet_length_range_to** (`object`) - Packet Length Range To (Integer, String)
        - **fragment_offset** (`object`) - Fragment Offset (Integer, String)
        - **fragment_offset_type** (`object`) - Fragment Offset Type (String, String)
        - **fragment_offset_range_from** (`object`) - Fragment Offset Range From (Integer, String)
        - **fragment_offset_range_to** (`object`) - Fragment Offset Range To (Integer, String)
        - **nexthop1_ipv4** (`object`) - Nexthop1 Ipv4 (String, String)
        - **nexthop1_track** (`object`) - Nexthop1 Track (Integer, String, String)
        - **nexthop1_vrf** (`object`) - Nexthop1 VRF (Integer, String, String)
        - **nexthop2_ipv4** (`object`) - Nexthop2 Ipv4 (String, String)
        - **nexthop2_track** (`object`) - Nexthop2 Track (Integer, String, String)
        - **nexthop2_vrf** (`object`) - Nexthop2 VRF (Integer, String, String)
        - **nexthop3_ipv4** (`object`) - Nexthop3 Ipv4 (String, String)
        - **nexthop3_track** (`object`) - Nexthop3 Track (Integer, String, String)
        - **nexthop3_vrf** (`object`) - Nexthop3 VRF (Integer, String, String)
        - **nexthop_default** (`boolean`) - Nexthop Default (Boolean)
        - **log** (`boolean`) - Log (Boolean)
        - **log_input** (`boolean`) - Log Input (Boolean)
        - **counter** (`object`) - Counter (String, String)
        - **capture** (`boolean`) - Capture (Boolean)
        - **icmp_off** (`boolean`) - Icmp Off (Boolean)
    - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- name (required)
- entries
      - **name** (`object`) **(required)** - Name (String, String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- remark
- action
- protocol
- source
- destination
- icmp_mess...
        - **sequence** (`object`) **(required)** - Sequence (Integer, String)
        - **remark** (`object`) - Remark (String, String)
        - **action** (`object`) - Action (String, String)
        - **protocol** (`object`) - Protocol (Integer, String, String)
        - **source** (`object`) - Source (Object)

Elements:
- address
- prefix_length
- any
- host
- net_group
- port_group
- port_type
- port
- port_ran...
          - **address** (`object`) - Address (String, String)
          - **prefix_length** (`object`) - Prefix Length (Integer, String)
          - **any** (`boolean`) - Any (Boolean)
          - **host** (`object`) - Host (String, String)
          - **net_group** (`object`) - Net Group (String, String)
          - **port_group** (`object`) - Port Group (String, String)
          - **port_type** (`object`) - Port Type (String, String)
          - **port** (`object`) - Port (Integer, String, String)
          - **port_range_from** (`object`) - Port Range From (Integer, String, String)
          - **port_range_to** (`object`) - Port Range To (Integer, String, String)
        - **destination** (`object`) - Destination (Object)

Elements:
- address
- prefix_length
- any
- host
- net_group
- port_group
- port_type
- port
- por...
          - **address** (`object`) - Address (String, String)
          - **prefix_length** (`object`) - Prefix Length (Integer, String)
          - **any** (`boolean`) - Any (Boolean)
          - **host** (`object`) - Host (String, String)
          - **net_group** (`object`) - Net Group (String, String)
          - **port_group** (`object`) - Port Group (String, String)
          - **port_type** (`object`) - Port Type (String, String)
          - **port** (`object`) - Port (Integer, String, String)
          - **port_range_from** (`object`) - Port Range From (Integer, String, String)
          - **port_range_to** (`object`) - Port Range To (Integer, String, String)
        - **icmp_message_type** (`object`) - Icmp Message Type (Integer, String)
        - **icmp_message_code** (`object`) - Icmp Message Code (Integer, String)
        - **icmp_message_name** (`object`) - Icmp Message Name (String, String)
        - **tcp_flags** (`array`) - Tcp Flags (List - String)
        - **headers** (`array`) - Headers (List - String)
        - **dscp** (`object`) - DSCP (Integer, String, String)
        - **precedence** (`object`) - Precedence (Integer, String, String)
        - **fragment_type** (`object`) - Fragment Type (String, String)
        - **ttl** (`object`) - TTL (Integer, String)
        - **ttl_type** (`object`) - TTL Type (String, String)
        - **ttl_range_from** (`object`) - TTL Range From (Integer, String)
        - **ttl_range_to** (`object`) - TTL Range To (Integer, String)
        - **packet_length** (`object`) - Packet Length (Integer, String)
        - **packet_length_type** (`object`) - Packet Length Type (String, String)
        - **packet_length_range_from** (`object`) - Packet Length Range From (Integer, String)
        - **packet_length_range_to** (`object`) - Packet Length Range To (Integer, String)
        - **nexthop1_ipv6** (`object`) - Nexthop1 IPv6 (String, String)
        - **nexthop1_track** (`object`) - Nexthop1 Track (Integer, String, String)
        - **nexthop1_vrf** (`object`) - Nexthop1 VRF (Integer, String, String)
        - **nexthop2_ipv6** (`object`) - Nexthop2 IPv6 (String, String)
        - **nexthop2_track** (`object`) - Nexthop2 Track (Integer, String, String)
        - **nexthop2_vrf** (`object`) - Nexthop2 VRF (Integer, String, String)
        - **nexthop3_ipv6** (`object`) - Nexthop3 IPv6 (String, String)
        - **nexthop3_track** (`object`) - Nexthop3 Track (Integer, String, String)
        - **nexthop3_vrf** (`object`) - Nexthop3 VRF (Integer, String, String)
        - **log** (`boolean`) - Log (Boolean)
        - **log_input** (`boolean`) - Log Input (Boolean)
        - **counter** (`object`) - Counter (String, String)
        - **capture** (`boolean`) - Capture (Boolean)
        - **icmp_off** (`boolean`) - Icmp Off (Boolean)
  - **as_path_sets** (`array`) - AS Path Sets (List - Object)

Elements:
- set_name (required)
- rpl (required)
    - **set_name** (`object`) **(required)** - Set Name (String, String)
    - **rpl** (`object`) **(required)** - Rpl (String, String)
  - **as_format** (`object`) - AS Format (String, String)
  - **banners** (`array`) - Banners (List - Object)

Elements:
- type (required)
- banner (required)
    - **type** (`object`) **(required)** - Type (String, String)
    - **banner** (`object`) **(required)** - Banner (String, String)
  - **bfd** (`object`) - BFD (Object)

Elements:
- echo_disable
- echo_latency_detect
- echo_latency_detect_percentage
- echo_latency_detect_coun...
    - **echo_disable** (`boolean`) - Echo Disable (Boolean)
    - **echo_latency_detect** (`boolean`) - Echo Latency Detect (Boolean)
    - **echo_latency_detect_percentage** (`object`) - Echo Latency Detect Percentage (Integer, String)
    - **echo_latency_detect_count** (`object`) - Echo Latency Detect Count (Integer, String)
    - **echo_startup_validate_force** (`boolean`) - Echo Startup Validate Force (Boolean)
    - **echo_ipv4_source** (`object`) - Echo Ipv4 Source (String, String)
    - **echo_ipv4_bundle_per_member_minimum_interval** (`object`) - Echo Ipv4 Bundle Per Member Minimum Interval (Integer, String)
    - **trap_singlehop_pre_mapped** (`boolean`) - Trap Singlehop Pre Mapped (Boolean)
    - **multipath_locations** (`array`) - Multipath Locations (List - Object)

Elements:
- location (required)
      - **location** (`object`) **(required)** - Location (String, String)
    - **multipath_destinations** (`array`) - Multipath Destinations (List - Object)

Elements:
- address (required)
- location (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **location** (`object`) **(required)** - Location (String, String)
    - **multihop_ttl_drop_threshold** (`object`) - Multihop TTL Drop Threshold (Integer, String)
    - **dampening_initial_wait** (`object`) - Dampening Initial Wait (Integer, String)
    - **dampening_secondary_wait** (`object`) - Dampening Secondary Wait (Integer, String)
    - **dampening_maximum_wait** (`object`) - Dampening Maximum Wait (Integer, String)
    - **dampening_threshold** (`object`) - Dampening Threshold (Integer, String)
    - **dampening_extensions_down_monitoring** (`boolean`) - Dampening Extensions Down Monitoring (Boolean)
    - **dampening_disable** (`boolean`) - Dampening Disable (Boolean)
    - **dampening_bundle_member_l3_only_mode** (`boolean`) - Dampening Bundle Member L3 Only Mode (Boolean)
    - **dampening_bundle_member_initial_wait** (`object`) - Dampening Bundle Member Initial Wait (Integer, String)
    - **dampening_bundle_member_secondary_wait** (`object`) - Dampening Bundle Member Secondary Wait (Integer, String)
    - **dampening_bundle_member_maximum_wait** (`object`) - Dampening Bundle Member Maximum Wait (Integer, String)
    - **bundle_coexistence_bob_blb** (`object`) - Bundle Coexistence Bob Blb (String, String)
    - **ipv6_checksum_disable** (`boolean`) - IPv6 Checksum Disable (Boolean)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- echo_disable
- echo_ipv4_source
- ipv6_checksum_disable
- disa...
      - **name** (`object`) **(required)** - Name (String, String)
      - **echo_disable** (`boolean`) - Echo Disable (Boolean)
      - **echo_ipv4_source** (`object`) - Echo Ipv4 Source (String, String)
      - **ipv6_checksum_disable** (`boolean`) - IPv6 Checksum Disable (Boolean)
      - **disable** (`boolean`) - Disable (Boolean)
      - **local_address** (`object`) - Local Address (String, String)
      - **tx_interval** (`object`) - TX Interval (Integer, String)
      - **rx_interval** (`object`) - RX Interval (Integer, String)
      - **multiplier** (`object`) - Multiplier (Integer, String)
  - **bmp_server** (`object`) - Bmp Server (Object)

Elements:
- all
- servers
    - **all** (`object`) - All (Object)

Elements:
- route_monitorings
- route_mirroring_inbound_pre_policy
- max_buffer_size
      - **route_monitorings** (`array`) - Route Monitorings (List - Object)

Elements:
- type (required)
- advertisement_interval
- scan_time
        - **type** (`object`) **(required)** - Type (String, String)
        - **advertisement_interval** (`object`) - Advertisement Interval (Integer, String)
        - **scan_time** (`object`) - Scan Time (Integer, String)
      - **route_mirroring_inbound_pre_policy** (`boolean`) - Route Mirroring Inbound Pre Policy (Boolean)
      - **max_buffer_size** (`object`) - Max Buffer Size (Integer, String)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- id (required)
- shutdown
- host
- port
- initial_delay
- flapping_delay
- initial_r...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **host** (`object`) - Host (String, String)
      - **port** (`object`) - Port (Integer, String)
      - **initial_delay** (`object`) - Initial Delay (Integer, String)
      - **flapping_delay** (`object`) - Flapping Delay (Integer, String)
      - **initial_refresh_delay** (`object`) - Initial Refresh Delay (Integer, String)
      - **initial_refresh_spread** (`object`) - Initial Refresh Spread (Integer, String)
      - **initial_refresh_skip** (`boolean`) - Initial Refresh Skip (Boolean)
      - **stats_reporting_period** (`object`) - Stats Reporting Period (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **dscp** (`object`) - DSCP (String, Integer, String)
      - **precedence** (`object`) - Precedence (String, Integer, String)
      - **update_source** (`object`) - Update Source (String, String)
      - **vrf** (`object`) - VRF (String, String)
      - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
      - **tcp_keep_alive** (`object`) - Tcp Keep Alive (Integer, String)
  - **cdp** (`object`) - CDP (Object)

Elements:
- advertise_v1
- enable
- holdtime
- log_adjacency_changes
- timer
    - **advertise_v1** (`boolean`) - Advertise V1 (Boolean)
    - **enable** (`boolean`) - Enable (Boolean)
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
    - **timer** (`object`) - Timer (Integer, String)
  - **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- type (required)
- match (required)
- description
- match_acces...
    - **name** (`object`) **(required)** - Name (String, String)
    - **type** (`object`) **(required)** - Type (String, String)
    - **match** (`object`) **(required)** - Match (String, String)
    - **description** (`object`) - Description (String, String)
    - **match_access_group_ipv4** (`object`) - Match Access Group Ipv4 (Array, String)
    - **match_access_group_ipv6** (`object`) - Match Access Group IPv6 (Array, String)
    - **match_cos** (`object`) - Match CoS (Array, String)
    - **match_cos_inner** (`object`) - Match CoS Inner (Array, String)
    - **match_destination_address_ipv4** (`array`) - Match Destination Address Ipv4 (List - Object)

Elements:
- address (required)
- length (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (String, Integer, String)
    - **match_destination_address_ipv6** (`array`) - Match Destination Address IPv6 (List - Object)

Elements:
- address (required)
- length (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (Integer, String)
    - **match_destination_mac** (`object`) - Match Destination MAC (String, String)
    - **match_destination_port** (`object`) - Match Destination Port (Array, String)
    - **match_discard_class** (`object`) - Match Discard Class (Array, String)
    - **match_dscp** (`object`) - Match DSCP (Array, String)
    - **match_dscp_ipv4** (`object`) - Match DSCP Ipv4 (Array, String)
    - **match_dscp_ipv6** (`object`) - Match DSCP IPv6 (Array, String)
    - **match_ethertype** (`object`) - Match Ethertype (Array, String)
    - **match_flow_tag** (`object`) - Match Flow Tag (Array, String)
    - **match_fragment_type_dont_fragment** (`boolean`) - Match Fragment Type Dont Fragment (Boolean)
    - **match_fragment_type_first_fragment** (`boolean`) - Match Fragment Type First Fragment (Boolean)
    - **match_fragment_type_is_fragment** (`boolean`) - Match Fragment Type Is Fragment (Boolean)
    - **match_fragment_type_last_fragment** (`boolean`) - Match Fragment Type Last Fragment (Boolean)
    - **match_ipv4_icmp_code** (`object`) - Match Ipv4 Icmp Code (Array, String)
    - **match_ipv4_icmp_type** (`object`) - Match Ipv4 Icmp Type (Array, String)
    - **match_ipv6_icmp_code** (`object`) - Match IPv6 Icmp Code (Array, String)
    - **match_ipv6_icmp_type** (`object`) - Match IPv6 Icmp Type (Array, String)
    - **match_mpls_experimental_topmost** (`object`) - Match Mpls Experimental Topmost (Array, String)
    - **match_packet_length** (`object`) - Match Packet Length (Array, String)
    - **match_precedence** (`object`) - Match Precedence (Array, String)
    - **match_precedence_ipv4** (`object`) - Match Precedence Ipv4 (Array, String)
    - **match_precedence_ipv6** (`object`) - Match Precedence IPv6 (Array, String)
    - **match_protocol** (`object`) - Match Protocol (Array, String)
    - **match_qos_group** (`object`) - Match QoS Group (Array, String)
    - **match_source_address_ipv4** (`array`) - Match Source Address Ipv4 (List - Object)

Elements:
- address (required)
- length (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (String, Integer, String)
    - **match_source_address_ipv6** (`array`) - Match Source Address IPv6 (List - Object)

Elements:
- address (required)
- length (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (Integer, String)
    - **match_source_mac** (`object`) - Match Source MAC (String, String)
    - **match_source_port** (`object`) - Match Source Port (Array, String)
    - **match_tcp_flag** (`object`) - Match Tcp Flag (Integer, String)
    - **match_tcp_flag_any** (`boolean`) - Match Tcp Flag Any (Boolean)
    - **match_traffic_class** (`object`) - Match Traffic Class (Array, String)
    - **match_vlan** (`object`) - Match Vlan (Array, String)
    - **match_vlan_inner** (`object`) - Match Vlan Inner (Array, String)
  - **control_plane** (`object`) - Control Plane (Object)

Elements:
- management_plane
    - **management_plane** (`object`) - Management Plane (Object)

Elements:
- inband
- out_of_band
      - **inband** (`object`) - Inband (Object)

Elements:
- interfaces
- interfaces_all
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
          - **name** (`object`) **(required)** - Name (String, String)
          - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
        - **interfaces_all** (`object`) - Interfaces All (Object)

Elements:
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
          - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **out_of_band** (`object`) - Out Of Band (Object)

Elements:
- inband_behavior
- interfaces
- interfaces_all
- vrf
        - **inband_behavior** (`boolean`) - Inband Behavior (Boolean)
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
          - **name** (`object`) **(required)** - Name (String, String)
          - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
        - **interfaces_all** (`object`) - Interfaces All (Object)

Elements:
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
          - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
          - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
            - **address** (`object`) **(required)** - Address (String, String, String)
            - **length** (`object`) **(required)** - Length (Integer, String, String)
        - **vrf** (`object`) - VRF (String, String)
  - **domain** (`object`) - Domain (Object)

Elements:
- default_flows_disable
- ipv4_hosts
- ipv6_hosts
- lists
- lookup_disable
- source_interface...
    - **default_flows_disable** (`boolean`) - Default Flows Disable (Boolean)
    - **ipv4_hosts** (`array`) - Ipv4 Hosts (List - Object)

Elements:
- name (required)
- addresses
      - **name** (`object`) **(required)** - Name (String, String)
      - **addresses** (`array`) - Addresses (List - String)
    - **ipv6_hosts** (`array`) - IPv6 Hosts (List - Object)

Elements:
- name (required)
- addresses
      - **name** (`object`) **(required)** - Name (String, String)
      - **addresses** (`array`) - Addresses (List - String)
    - **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
    - **lookup_disable** (`boolean`) - Lookup Disable (Boolean)
    - **source_interface** (`object`) - Source Interface (String, String)
    - **multicast** (`object`) - Multicast (String, String)
    - **name** (`object`) - Name (String, String)
    - **name_servers** (`array`) - Name Servers (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- ipv4_hosts
- ipv6_hosts
- lists
- lookup_disable
- source_interface
-...
      - **vrf** (`object`) **(required)** - VRF (String, String)
      - **ipv4_hosts** (`array`) - Ipv4 Hosts (List - Object)

Elements:
- name (required)
- addresses
        - **name** (`object`) **(required)** - Name (String, String)
        - **addresses** (`array`) - Addresses (List - String)
      - **ipv6_hosts** (`array`) - IPv6 Hosts (List - Object)

Elements:
- name (required)
- addresses
        - **name** (`object`) **(required)** - Name (String, String)
        - **addresses** (`array`) - Addresses (List - String)
      - **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **lookup_disable** (`boolean`) - Lookup Disable (Boolean)
      - **source_interface** (`object`) - Source Interface (String, String)
      - **multicast** (`object`) - Multicast (String, String)
      - **name** (`object`) - Name (String, String)
      - **name_servers** (`array`) - Name Servers (List - Object)

Elements:
- address (required)
        - **address** (`object`) **(required)** - Address (String, String)
  - **error_disable** (`object`) - Error Disable (Object)

Elements:
- recovery_cause
    - **recovery_cause** (`object`) - Recovery Cause (Object)

Elements:
- link_oam_session_down_interval
- link_oam_discovery_timeout_interval
- link_oam_cap...
      - **link_oam_session_down_interval** (`object`) - Link Oam Session Down Interval (Integer, String)
      - **link_oam_discovery_timeout_interval** (`object`) - Link Oam Discovery Timeout Interval (Integer, String)
      - **link_oam_capabilities_conflict_interval** (`object`) - Link Oam Capabilities Conflict Interval (Integer, String)
      - **link_oam_miswired_interval** (`object`) - Link Oam Miswired Interval (Integer, String)
      - **link_oam_link_fault_interval** (`object`) - Link Oam Link Fault Interval (Integer, String)
      - **link_oam_dying_gasp_interval** (`object`) - Link Oam Dying Gasp Interval (Integer, String)
      - **link_oam_critical_event_interval** (`object`) - Link Oam Critical Event Interval (Integer, String)
      - **link_oam_threshold_breached_interval** (`object`) - Link Oam Threshold Breached Interval (Integer, String)
      - **stp_bpdu_guard_interval** (`object`) - Stp BPDU Guard Interval (Integer, String)
      - **stp_legacy_bpdu_interval** (`object`) - Stp Legacy BPDU Interval (Integer, String)
      - **cluster_udld_interval** (`object`) - Cluster Udld Interval (Integer, String)
      - **cluster_minlinks_interval** (`object`) - Cluster Minlinks Interval (Integer, String)
      - **udld_unidirectional_interval** (`object`) - Udld Unidirectional Interval (Integer, String)
      - **udld_neighbor_mismatch_interval** (`object`) - Udld Neighbor Mismatch Interval (Integer, String)
      - **udld_timeout_interval** (`object`) - Udld Timeout Interval (Integer, String)
      - **udld_loopback_interval** (`object`) - Udld Loopback Interval (Integer, String)
      - **pvrst_pvid_mismatch_interval** (`object`) - Pvrst Pvid Mismatch Interval (Integer, String)
      - **l2vpn_bport_mac_move_interval** (`object`) - L2Vpn Bport MAC Move Interval (Integer, String)
      - **ot_track_state_change_interval** (`object`) - Ot Track State Change Interval (Integer, String)
      - **link_oam_dampening_interval** (`object`) - Link Oam Dampening Interval (Integer, String)
  - **evpn** (`object`) - Evpn (Object)

Elements:
- bgp
- cost_out
- duplicate_detection
- ethernet_segment
- evis
- groups
- mtu_match
- interfa...
    - **bgp** (`object`) - BGP (Object)

Elements:
- rd
      - **rd** (`object`) - Rd (String, String)
    - **cost_out** (`boolean`) - Cost Out (Boolean)
    - **duplicate_detection** (`object`) - Duplicate Detection (Object)

Elements:
- ipv4
- ipv6
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- disable
- freeze_time
- move_count
- move_interval
- reset_freeze_count_interval
- retry_coun...
        - **disable** (`boolean`) - Disable (Boolean)
        - **freeze_time** (`object`) - Freeze Time (Integer, String)
        - **move_count** (`object`) - Move Count (Integer, String)
        - **move_interval** (`object`) - Move Interval (Integer, String)
        - **reset_freeze_count_interval** (`object`) - Reset Freeze Count Interval (Integer, String)
        - **retry_count** (`object`) - Retry Count (Integer, String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- disable
- freeze_time
- move_count
- move_interval
- reset_freeze_count_interval
- retry_coun...
        - **disable** (`boolean`) - Disable (Boolean)
        - **freeze_time** (`object`) - Freeze Time (Integer, String)
        - **move_count** (`object`) - Move Count (Integer, String)
        - **move_interval** (`object`) - Move Interval (Integer, String)
        - **reset_freeze_count_interval** (`object`) - Reset Freeze Count Interval (Integer, String)
        - **retry_count** (`object`) - Retry Count (Integer, String, String)
    - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- type_one_auto_generation_disable
      - **type_one_auto_generation_disable** (`boolean`) - Type One Auto Generation Disable (Boolean)
    - **evis** (`array`) - Evis (List - Object)

Elements:
- id (required)
- advertise_mac
- bgp
- control_word_disable
- description
- etree
- loa...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **advertise_mac** (`boolean`) - Advertise MAC (Boolean)
      - **bgp** (`object`) - BGP (Object)

Elements:
- export_route_policy
- route_target_exports
- import_route_policy
- route_target_imports
- rd
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **route_target_exports** (`array`) - Route Target Exports (List - String)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **route_target_imports** (`array`) - Route Target Imports (List - String)
        - **rd** (`object`) - Rd (String, String)
      - **control_word_disable** (`boolean`) - Control Word Disable (Boolean)
      - **description** (`object`) - Description (String, String)
      - **etree** (`boolean`) - Etree (Boolean)
      - **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- enabled
- flow_label_static
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **flow_label_static** (`boolean`) - Flow Label Static (Boolean)
      - **unknown_unicast_suppression** (`boolean`) - Unknown Unicast Suppression (Boolean)
    - **groups** (`array`) - Groups (List - Object)

Elements:
- id (required)
- core_interfaces
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **core_interfaces** (`array`) - Core Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
    - **mtu_match** (`object`) - MTU Match (String, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- access_signal_bundle_down
- core_isolation_group
- ethernet_se...
      - **name** (`object`) **(required)** - Name (String, String)
      - **access_signal_bundle_down** (`boolean`) - Access Signal Bundle Down (Boolean)
      - **core_isolation_group** (`object`) - Core Isolation Group (Integer, String)
      - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- convergence
- esi_zero
- force_single_homed
- load_balancing_mode
...
        - **route_target** (`object`) - Route Target (String, String)
        - **convergence** (`object`) - Convergence (Object)

Elements:
- mac_mobility
- nexthop_tracking
- reroute
          - **mac_mobility** (`boolean`) - MAC Mobility (Boolean)
          - **nexthop_tracking** (`boolean`) - Nexthop Tracking (Boolean)
          - **reroute** (`boolean`) - Reroute (Boolean)
        - **esi_zero** (`object`) - Esi Zero (String, String)
        - **force_single_homed** (`boolean`) - Force Single Homed (Boolean)
        - **load_balancing_mode** (`object`) - Load Balancing Mode (String, String)
        - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
        - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
          - **primary** (`object`) - Primary (String, String)
          - **secondary** (`object`) - Secondary (String, String)
        - **service_carving_multicast** (`object`) - Service Carving Multicast (Object)

Elements:
- hrw_g
- hrw_s_g
          - **hrw_g** (`boolean`) - Hrw G (Boolean)
          - **hrw_s_g** (`boolean`) - Hrw S G (Boolean)
        - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
          - **access_driven** (`boolean`) - Access Driven (Boolean)
          - **weight** (`object`) - Weight (Integer, String)
      - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
        - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
        - **carving** (`object`) - Carving (Integer, String)
        - **peering** (`object`) - Peering (Integer, String)
        - **recovery** (`object`) - Recovery (Integer, String)
    - **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- flow_label_static
      - **flow_label_static** (`boolean`) - Flow Label Static (Boolean)
    - **logging_df_election** (`boolean`) - Logging Df Election (Boolean)
    - **source_interface** (`object`) - Source Interface (String, String)
    - **srv6** (`object`) - Srv6 (Object)

Elements:
- enabled
- locators
- usid_allocation_wide_local_id_block
      - **enabled** (`boolean`) - Enabled (Boolean)
      - **locators** (`array`) - Locators (List - Object)

Elements:
- name (required)
- usid_allocation_wide_local_id_block
        - **name** (`object`) **(required)** - Name (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
      - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
    - **staggered_bringup_timer** (`object`) - Staggered Bringup Timer (Integer, String)
    - **startup_cost_in** (`object`) - Startup Cost In (Integer, String)
    - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- backup_replacement_delay
- carving
- mac_postpone
- peering
- recovery
      - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
      - **backup_replacement_delay** (`object`) - Backup Replacement Delay (Integer, String)
      - **carving** (`object`) - Carving (Integer, String)
      - **mac_postpone** (`object`) - MAC Postpone (Integer, String)
      - **peering** (`object`) - Peering (Integer, String)
      - **recovery** (`object`) - Recovery (Integer, String)
    - **transmit_mtu** (`object`) - Transmit MTU (String, String)
    - **virtual** (`object`) - Virtual (Object)

Elements:
- access_evi
- neighbors
- vfis
      - **access_evi** (`object`) - Access Evi (Object)

Elements:
- ethernet_segment
        - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
          - **route_target** (`object`) - Route Target (String, String)
          - **esi_zero** (`object`) - Esi Zero (String, String)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- pw_id (required)
- ethernet_segment
- timers
        - **address** (`object`) **(required)** - Address (String, String)
        - **pw_id** (`object`) **(required)** - Pw ID (Integer, String)
        - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
- service_carving_hrw
- service_carving_manual
- service_...
          - **route_target** (`object`) - Route Target (String, String)
          - **esi_zero** (`object`) - Esi Zero (String, String)
          - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
          - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
            - **primary** (`object`) - Primary (String, String)
            - **secondary** (`object`) - Secondary (String, String)
          - **service_carving_multicast** (`object`) - Service Carving Multicast (Object)

Elements:
- hrw_g
- hrw_s_g
            - **hrw_g** (`boolean`) - Hrw G (Boolean)
            - **hrw_s_g** (`boolean`) - Hrw S G (Boolean)
          - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
            - **access_driven** (`boolean`) - Access Driven (Boolean)
            - **weight** (`object`) - Weight (Integer, String)
        - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
          - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
          - **carving** (`object`) - Carving (Integer, String)
          - **peering** (`object`) - Peering (Integer, String)
          - **recovery** (`object`) - Recovery (Integer, String)
      - **vfis** (`array`) - Vfis (List - Object)

Elements:
- name (required)
- ethernet_segment
- timers
        - **name** (`object`) **(required)** - Name (String, String)
        - **ethernet_segment** (`object`) - Ethernet Segment (Object)

Elements:
- route_target
- esi_zero
- service_carving_hrw
- service_carving_manual
- service_...
          - **route_target** (`object`) - Route Target (String, String)
          - **esi_zero** (`object`) - Esi Zero (String, String)
          - **service_carving_hrw** (`boolean`) - Service Carving Hrw (Boolean)
          - **service_carving_manual** (`object`) - Service Carving Manual (Object)

Elements:
- primary
- secondary
            - **primary** (`object`) - Primary (String, String)
            - **secondary** (`object`) - Secondary (String, String)
          - **service_carving_preference** (`object`) - Service Carving Preference (Object)

Elements:
- access_driven
- weight
            - **access_driven** (`boolean`) - Access Driven (Boolean)
            - **weight** (`object`) - Weight (Integer, String)
        - **timers** (`object`) - Timers (Object)

Elements:
- ac_debounce
- carving
- peering
- recovery
          - **ac_debounce** (`object`) - Ac Debounce (Integer, String)
          - **carving** (`object`) - Carving (Integer, String)
          - **peering** (`object`) - Peering (Integer, String)
          - **recovery** (`object`) - Recovery (Integer, String)
  - **flow** (`object`) - Flow (Object)

Elements:
- exporters
- monitors
- samplers
    - **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
- destination_address
- destination_vrf
- dfbit_set
- dscp
- pack...
      - **name** (`object`) **(required)** - Name (String, String)
      - **destination_address** (`object`) - Destination Address (String, String, String)
      - **destination_vrf** (`object`) - Destination VRF (String, String)
      - **dfbit_set** (`boolean`) - Dfbit Set (Boolean)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **packet_length** (`object`) - Packet Length (Integer, String)
      - **router_id** (`object`) - Router ID (String, String, String)
      - **source_address** (`object`) - Source Address (String, String, String)
      - **source_interface** (`object`) - Source Interface (String, String)
      - **transport** (`object`) - Transport (Object)

Elements:
- udp_destination
        - **udp_destination** (`object`) - Udp Destination (Integer, String)
      - **version** (`object`) - Version (Object)

Elements:
- format
- options
- template
        - **format** (`object`) - Format (String, String)
        - **options** (`object`) - Options (Object)

Elements:
- class_table_timeout
- interface_table_timeout
- sampler_table_timeout
- vrf_table_timeout
          - **class_table_timeout** (`object`) - Class Table Timeout (Integer, String)
          - **interface_table_timeout** (`object`) - Interface Table Timeout (Integer, String)
          - **sampler_table_timeout** (`object`) - Sampler Table Timeout (Integer, String)
          - **vrf_table_timeout** (`object`) - VRF Table Timeout (Integer, String)
        - **template** (`object`) - Template (Object)

Elements:
- data_timeout
- options_timeout
- timeout
          - **data_timeout** (`object`) - Data Timeout (Integer, String)
          - **options_timeout** (`object`) - Options Timeout (Integer, String)
          - **timeout** (`object`) - Timeout (Integer, String)
    - **monitors** (`array`) - Monitors (List - Object)

Elements:
- name (required)
- cache
- exporters
- options
- record
      - **name** (`object`) **(required)** - Name (String, String)
      - **cache** (`object`) - Cache (Object)

Elements:
- entries
- hw_timeout_inactive
- timeout_active
- timeout_inactive
- timeout_rate_limit
- tim...
        - **entries** (`object`) - Entries (Integer, String)
        - **hw_timeout_inactive** (`object`) - Hw Timeout Inactive (Integer, String)
        - **timeout_active** (`object`) - Timeout Active (Integer, String)
        - **timeout_inactive** (`object`) - Timeout Inactive (Integer, String)
        - **timeout_rate_limit** (`object`) - Timeout Rate Limit (Integer, String)
        - **timeout_update** (`object`) - Timeout Update (Integer, String)
        - **type** (`object`) - Type (String, String)
      - **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **options** (`object`) - Options (Object)

Elements:
- bgpattr
- filtered
- outbundlemember
- outphysint
- sflow
- sflow_extended_gateway
- sflow...
        - **bgpattr** (`boolean`) - Bgpattr (Boolean)
        - **filtered** (`boolean`) - Filtered (Boolean)
        - **outbundlemember** (`boolean`) - Outbundlemember (Boolean)
        - **outphysint** (`boolean`) - Outphysint (Boolean)
        - **sflow** (`boolean`) - Sflow (Boolean)
        - **sflow_extended_gateway** (`boolean`) - Sflow Extended Gateway (Boolean)
        - **sflow_extended_ipv4_tunnel_egress** (`boolean`) - Sflow Extended Ipv4 Tunnel Egress (Boolean)
        - **sflow_extended_ipv6_tunnel_egress** (`boolean`) - Sflow Extended IPv6 Tunnel Egress (Boolean)
        - **sflow_extended_router** (`boolean`) - Sflow Extended Router (Boolean)
        - **sflow_if_counters_polling_interval** (`object`) - Sflow If Counters Polling Interval (Integer, String)
        - **sflow_input_ifindex** (`object`) - Sflow Input Ifindex (String, String)
        - **sflow_output_ifindex** (`object`) - Sflow Output Ifindex (String, String)
        - **sflow_sample_header_size** (`object`) - Sflow Sample Header Size (Integer, String)
      - **record** (`object`) - Record (Object)

Elements:
- datalink_record
- default_mdi
- default_rtp
- ipv4
- ipv4_as
- ipv4_as_tos
- ipv4_bgp_nexth...
        - **datalink_record** (`boolean`) - Datalink Record (Boolean)
        - **default_mdi** (`boolean`) - Default Mdi (Boolean)
        - **default_rtp** (`boolean`) - Default Rtp (Boolean)
        - **ipv4** (`boolean`) - Ipv4 (Boolean)
        - **ipv4_as** (`boolean`) - Ipv4 AS (Boolean)
        - **ipv4_as_tos** (`boolean`) - Ipv4 AS Tos (Boolean)
        - **ipv4_bgp_nexthop_tos** (`boolean`) - Ipv4 BGP Nexthop Tos (Boolean)
        - **ipv4_destination** (`boolean`) - Ipv4 Destination (Boolean)
        - **ipv4_destination_prefix** (`boolean`) - Ipv4 Destination Prefix (Boolean)
        - **ipv4_destination_prefix_tos** (`boolean`) - Ipv4 Destination Prefix Tos (Boolean)
        - **ipv4_destination_tos** (`boolean`) - Ipv4 Destination Tos (Boolean)
        - **ipv4_extended** (`boolean`) - Ipv4 Extended (Boolean)
        - **ipv4_gtp** (`boolean`) - Ipv4 Gtp (Boolean)
        - **ipv4_l2_l3** (`boolean`) - Ipv4 L2 L3 (Boolean)
        - **ipv4_peer_as** (`boolean`) - Ipv4 Peer AS (Boolean)
        - **ipv4_prefix** (`boolean`) - Ipv4 Prefix (Boolean)
        - **ipv4_prefix_port** (`boolean`) - Ipv4 Prefix Port (Boolean)
        - **ipv4_prefix_tos** (`boolean`) - Ipv4 Prefix Tos (Boolean)
        - **ipv4_protocol_port** (`boolean`) - Ipv4 Protocol Port (Boolean)
        - **ipv4_protocol_port_tos** (`boolean`) - Ipv4 Protocol Port Tos (Boolean)
        - **ipv4_source_prefix** (`boolean`) - Ipv4 Source Prefix (Boolean)
        - **ipv4_source_prefix_tos** (`boolean`) - Ipv4 Source Prefix Tos (Boolean)
        - **ipv6** (`boolean`) - IPv6 (Boolean)
        - **ipv6_destination** (`boolean`) - IPv6 Destination (Boolean)
        - **ipv6_extended** (`boolean`) - IPv6 Extended (Boolean)
        - **ipv6_gtp** (`boolean`) - IPv6 Gtp (Boolean)
        - **ipv6_l2_l3** (`boolean`) - IPv6 L2 L3 (Boolean)
        - **ipv6_peer_as** (`boolean`) - IPv6 Peer AS (Boolean)
        - **ipv6_srv6** (`boolean`) - IPv6 Srv6 (Boolean)
        - **map_t** (`boolean`) - Map T (Boolean)
        - **mpls** (`boolean`) - Mpls (Boolean)
        - **mpls_ipv4_fields** (`boolean`) - Mpls Ipv4 Fields (Boolean)
        - **mpls_ipv4_ipv6_fields** (`boolean`) - Mpls Ipv4 IPv6 Fields (Boolean)
        - **mpls_ipv6_fields** (`boolean`) - Mpls IPv6 Fields (Boolean)
        - **mpls_labels** (`object`) - Mpls Labels (Integer, String)
        - **sflow** (`boolean`) - Sflow (Boolean)
    - **samplers** (`array`) - Samplers (List - Object)

Elements:
- name (required)
- out_of
- random
      - **name** (`object`) **(required)** - Name (String, String)
      - **out_of** (`object`) - Out Of (Integer, String)
      - **random** (`object`) - Random (Integer, String)
  - **fpd** (`object`) - Fpd (Object)

Elements:
- auto_reload_disable
- auto_reload_enable
- auto_upgrade_disable
- auto_upgrade_enable
    - **auto_reload_disable** (`boolean`) - Auto Reload Disable (Boolean)
    - **auto_reload_enable** (`boolean`) - Auto Reload Enable (Boolean)
    - **auto_upgrade_disable** (`boolean`) - Auto Upgrade Disable (Boolean)
    - **auto_upgrade_enable** (`boolean`) - Auto Upgrade Enable (Boolean)
  - **ftp** (`object`) - Ftp (Object)

Elements:
- client
    - **client** (`object`) - Client (Object)

Elements:
- vrfs
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- anonymous_password
- passive
- password
- password_type
- source_int...
        - **name** (`object`) **(required)** - Name (String, String)
        - **anonymous_password** (`object`) - Anonymous Password (String, String)
        - **passive** (`boolean`) - Passive (Boolean)
        - **password** (`object`) - Password (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **source_interface** (`object`) - Source Interface (String, String)
        - **username** (`object`) - Username (String, String)
  - **gnmi** (`object`) - Gnmi (Object)
- Map (key-value pairs)
  - **hostname** (`object`) - Hostname (String, String)
  - **interfaces** (`object`) - Interfaces (Object)

Elements:
- ethernets
- bundle_ethernets
- bvis
- loopbacks
- tunnel_ips
- tunnel_tes
    - **ethernets** (`array`) - Ethernets (List - Object)

Elements:
- type (required)
- id (required)
- managed
- interface_groups
- arp_cache_limit
- ...
      - **type** (`object`) **(required)** - Type (String, String)
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **managed** (`boolean`) - Managed (Boolean)
- Default value: true
        - Default: `true`
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
      - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
      - **arp_learning** (`object`) - ARP Learning (String, String)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **bundle_id** (`object`) - Bundle ID (Integer, String)
      - **bundle_mode** (`object`) - Bundle Mode (String, String)
      - **bundle_port_priority** (`object`) - Bundle Port Priority (Integer, String)
      - **carrier_delay_down** (`object`) - Carrier Delay Down (Integer, String)
      - **carrier_delay_up** (`object`) - Carrier Delay Up (Integer, String)
      - **cdp** (`boolean`) - CDP (Boolean)
      - **dampening** (`boolean`) - Dampening (Boolean)
      - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
      - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
      - **dampening_restart_penalty** (`object`) - Dampening Restart Penalty (Integer, String)
      - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
      - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **duplex** (`object`) - Duplex (String, String)
      - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
      - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
      - **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
        - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
        - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
        - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
          - **hold_off** (`object`) - Hold Off (Integer, String)
          - **log_changes** (`boolean`) - Log Changes (Boolean)
          - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
          - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
        - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
          - **cos** (`object`) - CoS (Integer, String)
          - **domain** (`object`) **(required)** - Domain (String, String)
          - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
            - **aggregate** (`boolean`) - Aggregate (Boolean)
            - **priority_cos_range_from** (`object`) - Priority CoS Range From (Integer, String)
            - **priority_cos_range_to** (`object`) - Priority CoS Range To (Integer, String)
            - **priority_cos_values** (`object`) - Priority CoS Values (Array, String)
          - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
          - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
          - **service** (`object`) **(required)** - Service (String, String)
          - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
            - **mac_address** (`object`) - MAC Address (String, String)
            - **mep_id** (`object`) - Mep ID (Integer, String)
            - **profile** (`object`) **(required)** - Profile (String, String)
      - **fec** (`object`) - FEC (String, String)
      - **flow_control** (`object`) - Flow Control (String, String)
      - **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
        - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
          - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
          - **sampler_map** (`object`) - Sampler Map (String, String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
          - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
          - **sampler_map** (`object`) - Sampler Map (String, String)
          - **direction** (`object`) **(required)** - Direction (String, String)
      - **frequency_synchronization** (`object`) - Frequency Synchronization (Object)

Elements:
- enabled
- priority
- quality_receive
- quality_transmit
- selection_inpu...
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
        - **quality_receive** (`object`) - Quality Receive (Object)

Elements:
- mode
- level
- highest_level
- lowest_level
- option
- generation
          - **mode** (`object`) - Mode (String, String)
          - **level** (`object`) - Level (String, String)
          - **highest_level** (`object`) - Highest Level (String, String)
          - **lowest_level** (`object`) - Lowest Level (String, String)
          - **option** (`object`) - Option (Integer, String)
          - **generation** (`object`) - Generation (Integer, String)
        - **quality_transmit** (`object`) - Quality Transmit (Object)

Elements:
- mode
- level
- highest_level
- lowest_level
- option
- generation
          - **mode** (`object`) - Mode (String, String)
          - **level** (`object`) - Level (String, String)
          - **highest_level** (`object`) - Highest Level (String, String)
          - **lowest_level** (`object`) - Lowest Level (String, String)
          - **option** (`object`) - Option (Integer, String)
          - **generation** (`object`) - Generation (Integer, String)
        - **selection_input** (`boolean`) - Selection Input (Boolean)
        - **ssm_disable** (`boolean`) - Ssm Disable (Boolean)
        - **time_of_day_priority** (`object`) - Time Of Day Priority (Integer, String)
        - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **address** (`object`) - Address (String, String)
        - **mask** (`object`) - Mask (String, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) **(required)** - VRF (String, String)
        - **mask_reply** (`boolean`) - Mask Reply (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **route_tag** (`object`) - Route Tag (Integer, String)
        - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **autoconfig** (`boolean`) - Autoconfig (Boolean)
        - **dhcp** (`boolean`) - DHCP (Boolean)
        - **enable** (`boolean`) - Enable (Boolean)
        - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **link_local_address** (`object`) - Link Local Address (String, String)
        - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
        - **link_local_zone** (`object`) - Link Local Zone (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
        - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
        - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
        - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
        - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
        - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
        - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
        - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
        - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
        - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
        - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
        - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
        - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
        - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
- encapsulation_dot1q_second_dot1q
- encapsulation_dot1q_vlan
        - **enable** (`boolean`) - Enable (Boolean)
        - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
        - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
      - **lacp_period** (`object`) - Lacp Period (Integer, String, String)
      - **lldp** (`boolean`) - LLDP (Boolean)
      - **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
      - **lldp_tagged** (`boolean`) - LLDP Tagged (Boolean)
      - **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **macsec_eap_policy** (`object`) - Macsec EAP Policy (String, String)
      - **macsec_fallback_psk_keychain** (`object`) - Macsec Fallback Psk Keychain (String, String)
      - **macsec_policy** (`object`) - Macsec Policy (String, String)
      - **macsec_psk_keychain** (`object`) - Macsec Psk Keychain (String, String)
      - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
        - **name** (`object`) **(required)** - Name (String, String)
        - **direction** (`object`) - Direction (String, String)
        - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
        - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
        - **mirror_first** (`object`) - Mirror First (Integer, String)
        - **mirror_interval** (`object`) - Mirror Interval (String, String)
        - **port_level** (`boolean`) - Port Level (Boolean)
        - **type** (`object`) - Type (String, String)
      - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **multipoint** (`boolean`) - Multipoint (Boolean)
      - **negotiation_auto** (`boolean`) - Negotiation Auto (Boolean)
      - **negotiation_auto_allow_overrides** (`boolean`) - Negotiation Auto Allow Overrides (Boolean)
      - **point_to_point** (`boolean`) - Point To Point (Boolean)
      - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
      - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
        - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
        - **announce_interval** (`object`) - Announce Interval (Integer, String)
        - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
        - **clock_operation** (`object`) - Clock Operation (String, String)
        - **cos** (`object`) - CoS (Integer, String)
        - **cos_event** (`object`) - CoS Event (Integer, String)
        - **cos_general** (`object`) - CoS General (Integer, String)
        - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
        - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
        - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
        - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
        - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
        - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
        - **dscp** (`object`) - DSCP (Integer, String)
        - **dscp_event** (`object`) - DSCP Event (Integer, String)
        - **dscp_general** (`object`) - DSCP General (Integer, String)
        - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
          - **domain** (`object`) - Domain (Integer, String)
          - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **profile** (`object`) - Profile (String, String)
        - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
        - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
        - **local_priority** (`object`) - Local Priority (Integer, String)
        - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
          - **address** (`object`) **(required)** - Address (String, String)
          - **clock_class** (`object`) - Clock Class (Integer, String)
          - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
          - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
          - **multicast** (`object`) - Multicast (String, String)
          - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
          - **priority** (`object`) - Priority (Integer, String)
        - **multicast** (`object`) - Multicast (String, String)
        - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
        - **port_state** (`object`) - Port State (String, String)
        - **profile** (`object`) - Profile (String, String)
        - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
        - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
        - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
        - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
        - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
        - **sync_interval** (`object`) - Sync Interval (Integer, String)
        - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
        - **transport** (`object`) - Transport (String, String)
        - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
      - **rewrite_ingress_tag_pop_one** (`boolean`) - Rewrite Ingress Tag Pop One (Boolean)
      - **rewrite_ingress_tag_pop_two** (`boolean`) - Rewrite Ingress Tag Pop Two (Boolean)
      - **speed** (`object`) - Speed (String, String)
      - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: true
        - Default: `true`
      - **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- interface_groups
- arp_cache_limit
- arp_gratuitous_ignore
- ...
        - **id** (`object`) **(required)** - ID (String, String)
        - **interface_groups** (`object`) - Interface Groups (Array, String)
        - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
        - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
        - **arp_learning** (`object`) - ARP Learning (String, String)
        - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **cdp** (`boolean`) - CDP (Boolean)
        - **dampening** (`boolean`) - Dampening (Boolean)
        - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
        - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
        - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
        - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
        - **description** (`object`) - Description (String, String)
        - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
        - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
        - **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
          - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
          - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
          - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
            - **hold_off** (`object`) - Hold Off (Integer, String)
            - **log_changes** (`boolean`) - Log Changes (Boolean)
            - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
            - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
          - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
            - **cos** (`object`) - CoS (Integer, String)
            - **domain** (`object`) **(required)** - Domain (String, String)
            - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
            - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
            - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
            - **service** (`object`) **(required)** - Service (String, String)
            - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
        - **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
          - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
            - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
            - **sampler_map** (`object`) - Sampler Map (String, String)
            - **direction** (`object`) **(required)** - Direction (String, String)
          - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
            - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
            - **sampler_map** (`object`) - Sampler Map (String, String)
            - **direction** (`object`) **(required)** - Direction (String, String)
        - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
          - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **hardware_count** (`boolean`) - Hardware Count (Boolean)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **hardware_count** (`boolean`) - Hardware Count (Boolean)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **address** (`object`) - Address (String, String)
          - **mask** (`object`) - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
          - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **vrf** (`object`) **(required)** - VRF (String, String)
          - **mask_reply** (`boolean`) - Mask Reply (Boolean)
          - **mtu** (`object`) - MTU (Integer, String)
          - **point_to_point** (`boolean`) - Point To Point (Boolean)
          - **redirects** (`boolean`) - Redirects (Boolean)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
            - **address** (`object`) **(required)** - Address (String, String)
            - **mask** (`object`) **(required)** - Mask (String, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
          - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
          - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
          - **unnumbered** (`object`) - Unnumbered (String, String)
          - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
          - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
          - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
          - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
          - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
            - **zone** (`object`) - Zone (String, String)
          - **autoconfig** (`boolean`) - Autoconfig (Boolean)
          - **dhcp** (`boolean`) - DHCP (Boolean)
          - **enable** (`boolean`) - Enable (Boolean)
          - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
            - **zone** (`object`) - Zone (String, String)
          - **link_local_address** (`object`) - Link Local Address (String, String)
          - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
          - **link_local_zone** (`object`) - Link Local Zone (String, String)
          - **mtu** (`object`) - MTU (Integer, String)
          - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
          - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
          - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
          - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
          - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
          - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
          - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
          - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
          - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
          - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
          - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
          - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
          - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
          - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
          - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
          - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
          - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
          - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
          - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
          - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
- encapsulation_dot1q_second_dot1q
- encapsulation_dot1q_vlan
          - **enable** (`boolean`) - Enable (Boolean)
          - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
          - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
        - **lldp** (`boolean`) - LLDP (Boolean)
        - **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
        - **lldp_tagged** (`boolean`) - LLDP Tagged (Boolean)
        - **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
        - **load_interval** (`object`) - Load Interval (Integer, String)
        - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
        - **macsec_eap_policy** (`object`) - Macsec EAP Policy (String, String)
        - **macsec_fallback_psk_keychain** (`object`) - Macsec Fallback Psk Keychain (String, String)
        - **macsec_policy** (`object`) - Macsec Policy (String, String)
        - **macsec_psk_keychain** (`object`) - Macsec Psk Keychain (String, String)
        - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
          - **name** (`object`) **(required)** - Name (String, String)
          - **direction** (`object`) - Direction (String, String)
          - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
          - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
          - **mirror_first** (`object`) - Mirror First (Integer, String)
          - **mirror_interval** (`object`) - Mirror Interval (String, String)
          - **port_level** (`boolean`) - Port Level (Boolean)
          - **type** (`object`) - Type (String, String)
        - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **multipoint** (`boolean`) - Multipoint (Boolean)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
          - **enable** (`boolean`) - Enable (Boolean)
          - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
          - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
          - **announce_interval** (`object`) - Announce Interval (Integer, String)
          - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
          - **clock_operation** (`object`) - Clock Operation (String, String)
          - **cos** (`object`) - CoS (Integer, String)
          - **cos_event** (`object`) - CoS Event (Integer, String)
          - **cos_general** (`object`) - CoS General (Integer, String)
          - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
          - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
          - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
          - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
          - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
          - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
          - **dscp** (`object`) - DSCP (Integer, String)
          - **dscp_event** (`object`) - DSCP Event (Integer, String)
          - **dscp_general** (`object`) - DSCP General (Integer, String)
          - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
            - **domain** (`object`) - Domain (Integer, String)
            - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
            - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
            - **profile** (`object`) - Profile (String, String)
          - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
          - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
          - **local_priority** (`object`) - Local Priority (Integer, String)
          - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
            - **address** (`object`) **(required)** - Address (String, String)
            - **clock_class** (`object`) - Clock Class (Integer, String)
            - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
            - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
            - **multicast** (`object`) - Multicast (String, String)
            - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
            - **priority** (`object`) - Priority (Integer, String)
          - **multicast** (`object`) - Multicast (String, String)
          - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
          - **port_state** (`object`) - Port State (String, String)
          - **profile** (`object`) - Profile (String, String)
          - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
          - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
          - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
          - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
          - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
          - **sync_interval** (`object`) - Sync Interval (Integer, String)
          - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
          - **transport** (`object`) - Transport (String, String)
          - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
        - **rewrite_ingress_tag_pop_one** (`boolean`) - Rewrite Ingress Tag Pop One (Boolean)
        - **rewrite_ingress_tag_pop_two** (`boolean`) - Rewrite Ingress Tag Pop Two (Boolean)
        - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
          - **name** (`object`) - Name (String, String)
        - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
          - **name** (`object`) - Name (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
          - Default: `false`
        - **vrf** (`object`) - VRF (String, String)
      - **vrf** (`object`) - VRF (String, String)
    - **bundle_ethernets** (`array`) - Bundle Ethernets (List - Object)

Elements:
- id (required)
- interface_groups
- arp_cache_limit
- arp_gratuitous_ignore...
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
      - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
      - **arp_learning** (`object`) - ARP Learning (String, String)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **bfd** (`object`) - BFD (Object)

Elements:
- address_family_ipv4
- address_family_ipv6
- mode
        - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- destination
- echo_minimum_interval
- fast_detect
- minimum_interval
- multipl...
          - **destination** (`object`) - Destination (String, String)
          - **echo_minimum_interval** (`object`) - Echo Minimum Interval (Integer, String)
          - **fast_detect** (`boolean`) - Fast Detect (Boolean)
          - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
          - **multiplier** (`object`) - Multiplier (Integer, String)
          - **timers_nbr_unconfig** (`object`) - Timers Nbr Unconfig (Integer, String)
          - **timers_start** (`object`) - Timers Start (Integer, String)
        - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- destination
- fast_detect
- minimum_interval
- multiplier
- timers_nbr_unconfi...
          - **destination** (`object`) - Destination (String, String)
          - **fast_detect** (`boolean`) - Fast Detect (Boolean)
          - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
          - **multiplier** (`object`) - Multiplier (Integer, String)
          - **timers_nbr_unconfig** (`object`) - Timers Nbr Unconfig (Integer, String)
          - **timers_start** (`object`) - Timers Start (Integer, String)
        - **mode** (`object`) - Mode (String, String)
      - **bundle_lacp_delay** (`object`) - Bundle Lacp Delay (Integer, String)
      - **bundle_lacp_fallback_timeout** (`object`) - Bundle Lacp Fallback Timeout (Integer, String)
      - **bundle_load_balancing_hash** (`object`) - Bundle Load Balancing Hash (String, String)
      - **bundle_maximum_active_links** (`object`) - Bundle Maximum Active Links (Integer, String)
      - **bundle_minimum_active_links** (`object`) - Bundle Minimum Active Links (Integer, String)
      - **bundle_shutdown** (`boolean`) - Bundle Shutdown (Boolean)
      - **dampening** (`boolean`) - Dampening (Boolean)
      - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
      - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
      - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
      - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
        - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
        - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
        - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
          - **hold_off** (`object`) - Hold Off (Integer, String)
          - **log_changes** (`boolean`) - Log Changes (Boolean)
          - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
          - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
        - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
          - **cos** (`object`) - CoS (Integer, String)
          - **domain** (`object`) **(required)** - Domain (String, String)
          - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
            - **aggregate** (`boolean`) - Aggregate (Boolean)
            - **priority_cos_range_from** (`object`) - Priority CoS Range From (Integer, String)
            - **priority_cos_range_to** (`object`) - Priority CoS Range To (Integer, String)
            - **priority_cos_values** (`object`) - Priority CoS Values (Array, String)
          - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
          - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
          - **service** (`object`) **(required)** - Service (String, String)
          - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
            - **mac_address** (`object`) - MAC Address (String, String)
            - **mep_id** (`object`) - Mep ID (Integer, String)
            - **profile** (`object`) **(required)** - Profile (String, String)
      - **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
        - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
          - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
          - **sampler_map** (`object`) - Sampler Map (String, String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
          - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
          - **sampler_map** (`object`) - Sampler Map (String, String)
          - **direction** (`object`) **(required)** - Direction (String, String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **address** (`object`) - Address (String, String)
        - **mask** (`object`) - Mask (String, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) **(required)** - VRF (String, String)
        - **mask_reply** (`boolean`) - Mask Reply (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **route_tag** (`object`) - Route Tag (Integer, String)
        - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **autoconfig** (`boolean`) - Autoconfig (Boolean)
        - **dhcp** (`boolean`) - DHCP (Boolean)
        - **enable** (`boolean`) - Enable (Boolean)
        - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **link_local_address** (`object`) - Link Local Address (String, String)
        - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
        - **link_local_zone** (`object`) - Link Local Zone (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
        - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
        - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
        - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
        - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
        - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
        - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
        - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
        - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
        - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
        - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
        - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
        - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
        - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
        - **enable** (`boolean`) - Enable (Boolean)
      - **lacp_churn_logging** (`object`) - Lacp Churn Logging (String, String)
      - **lacp_cisco_enable** (`boolean`) - Lacp Cisco Enable (Boolean)
      - **lacp_cisco_enable_link_order_signaled** (`boolean`) - Lacp Cisco Enable Link Order Signaled (Boolean)
      - **lacp_mode** (`object`) - Lacp Mode (String, String)
      - **lacp_non_revertive** (`boolean`) - Lacp Non Revertive (Boolean)
      - **lacp_period** (`object`) - Lacp Period (Integer, String, String)
      - **lacp_switchover_suppress_flaps** (`object`) - Lacp Switchover Suppress Flaps (Integer, String)
      - **lacp_system_mac** (`object`) - Lacp System MAC (String, String)
      - **lacp_system_priority** (`object`) - Lacp System Priority (Integer, String)
      - **lldp** (`boolean`) - LLDP (Boolean)
      - **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
      - **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
        - **name** (`object`) **(required)** - Name (String, String)
        - **direction** (`object`) - Direction (String, String)
        - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
        - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
        - **mirror_first** (`object`) - Mirror First (Integer, String)
        - **mirror_interval** (`object`) - Mirror Interval (String, String)
        - **port_level** (`boolean`) - Port Level (Boolean)
        - **type** (`object`) - Type (String, String)
      - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **multipoint** (`boolean`) - Multipoint (Boolean)
      - **point_to_point** (`boolean`) - Point To Point (Boolean)
      - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
      - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
        - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
        - **announce_interval** (`object`) - Announce Interval (Integer, String)
        - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
        - **clock_operation** (`object`) - Clock Operation (String, String)
        - **cos** (`object`) - CoS (Integer, String)
        - **cos_event** (`object`) - CoS Event (Integer, String)
        - **cos_general** (`object`) - CoS General (Integer, String)
        - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
        - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
        - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
        - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
        - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
        - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
        - **dscp** (`object`) - DSCP (Integer, String)
        - **dscp_event** (`object`) - DSCP Event (Integer, String)
        - **dscp_general** (`object`) - DSCP General (Integer, String)
        - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
          - **domain** (`object`) - Domain (Integer, String)
          - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **profile** (`object`) - Profile (String, String)
        - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
        - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
        - **local_priority** (`object`) - Local Priority (Integer, String)
        - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
          - **address** (`object`) **(required)** - Address (String, String)
          - **clock_class** (`object`) - Clock Class (Integer, String)
          - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
          - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
          - **multicast** (`object`) - Multicast (String, String)
          - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
          - **priority** (`object`) - Priority (Integer, String)
        - **multicast** (`object`) - Multicast (String, String)
        - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
        - **port_state** (`object`) - Port State (String, String)
        - **profile** (`object`) - Profile (String, String)
        - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
        - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
        - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
        - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
        - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
        - **sync_interval** (`object`) - Sync Interval (Integer, String)
        - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
        - **transport** (`object`) - Transport (String, String)
        - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
      - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- interface_groups
- arp_cache_limit
- arp_gratuitous_ignore
- ...
        - **id** (`object`) **(required)** - ID (String, String)
        - **interface_groups** (`object`) - Interface Groups (Array, String)
        - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
        - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
        - **arp_learning** (`object`) - ARP Learning (String, String)
        - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **dampening** (`boolean`) - Dampening (Boolean)
        - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
        - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
        - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
        - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
        - **description** (`object`) - Description (String, String)
        - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
        - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
        - **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
          - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
          - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
          - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
            - **hold_off** (`object`) - Hold Off (Integer, String)
            - **log_changes** (`boolean`) - Log Changes (Boolean)
            - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
            - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
          - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
            - **cos** (`object`) - CoS (Integer, String)
            - **domain** (`object`) **(required)** - Domain (String, String)
            - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
            - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
            - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
            - **service** (`object`) **(required)** - Service (String, String)
            - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
        - **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
          - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
            - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
            - **sampler_map** (`object`) - Sampler Map (String, String)
            - **direction** (`object`) **(required)** - Direction (String, String)
          - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
            - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
            - **sampler_map** (`object`) - Sampler Map (String, String)
            - **direction** (`object`) **(required)** - Direction (String, String)
        - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
          - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **hardware_count** (`boolean`) - Hardware Count (Boolean)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **hardware_count** (`boolean`) - Hardware Count (Boolean)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **address** (`object`) - Address (String, String)
          - **mask** (`object`) - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
          - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **vrf** (`object`) **(required)** - VRF (String, String)
          - **mask_reply** (`boolean`) - Mask Reply (Boolean)
          - **mtu** (`object`) - MTU (Integer, String)
          - **point_to_point** (`boolean`) - Point To Point (Boolean)
          - **redirects** (`boolean`) - Redirects (Boolean)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
            - **address** (`object`) **(required)** - Address (String, String)
            - **mask** (`object`) **(required)** - Mask (String, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
          - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
          - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
          - **unnumbered** (`object`) - Unnumbered (String, String)
          - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
          - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
          - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
          - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
          - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
            - **acl** (`object`) - ACL (String, String)
            - **compress** (`object`) - Compress (Integer, String)
            - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
          - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
            - **zone** (`object`) - Zone (String, String)
          - **autoconfig** (`boolean`) - Autoconfig (Boolean)
          - **dhcp** (`boolean`) - DHCP (Boolean)
          - **enable** (`boolean`) - Enable (Boolean)
          - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **route_tag** (`object`) - Route Tag (Integer, String)
            - **zone** (`object`) - Zone (String, String)
          - **link_local_address** (`object`) - Link Local Address (String, String)
          - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
          - **link_local_zone** (`object`) - Link Local Zone (String, String)
          - **mtu** (`object`) - MTU (Integer, String)
          - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
          - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
          - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
          - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
          - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
          - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
          - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
          - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
          - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
          - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
          - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
          - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
          - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
          - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
          - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
          - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
          - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
          - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
          - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
          - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
- encapsulation_dot1q_second_dot1q
- encapsulation_dot1q_vlan
          - **enable** (`boolean`) - Enable (Boolean)
          - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
          - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
        - **lldp** (`boolean`) - LLDP (Boolean)
        - **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
        - **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
        - **load_interval** (`object`) - Load Interval (Integer, String)
        - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
        - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
          - **name** (`object`) **(required)** - Name (String, String)
          - **direction** (`object`) - Direction (String, String)
          - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
          - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
          - **mirror_first** (`object`) - Mirror First (Integer, String)
          - **mirror_interval** (`object`) - Mirror Interval (String, String)
          - **port_level** (`boolean`) - Port Level (Boolean)
          - **type** (`object`) - Type (String, String)
        - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **multipoint** (`boolean`) - Multipoint (Boolean)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
          - **enable** (`boolean`) - Enable (Boolean)
          - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
          - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
          - **announce_interval** (`object`) - Announce Interval (Integer, String)
          - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
          - **clock_operation** (`object`) - Clock Operation (String, String)
          - **cos** (`object`) - CoS (Integer, String)
          - **cos_event** (`object`) - CoS Event (Integer, String)
          - **cos_general** (`object`) - CoS General (Integer, String)
          - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
          - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
          - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
          - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
          - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
          - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
          - **dscp** (`object`) - DSCP (Integer, String)
          - **dscp_event** (`object`) - DSCP Event (Integer, String)
          - **dscp_general** (`object`) - DSCP General (Integer, String)
          - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
            - **domain** (`object`) - Domain (Integer, String)
            - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
            - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
            - **profile** (`object`) - Profile (String, String)
          - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
          - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
          - **local_priority** (`object`) - Local Priority (Integer, String)
          - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
            - **address** (`object`) **(required)** - Address (String, String)
            - **clock_class** (`object`) - Clock Class (Integer, String)
            - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
            - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
            - **multicast** (`object`) - Multicast (String, String)
            - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
            - **priority** (`object`) - Priority (Integer, String)
          - **multicast** (`object`) - Multicast (String, String)
          - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
          - **port_state** (`object`) - Port State (String, String)
          - **profile** (`object`) - Profile (String, String)
          - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
          - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
          - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
          - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
          - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
          - **sync_interval** (`object`) - Sync Interval (Integer, String)
          - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
          - **transport** (`object`) - Transport (String, String)
          - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
        - **rewrite_ingress_tag_pop_one** (`boolean`) - Rewrite Ingress Tag Pop One (Boolean)
        - **rewrite_ingress_tag_pop_two** (`boolean`) - Rewrite Ingress Tag Pop Two (Boolean)
        - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
          - **name** (`object`) - Name (String, String)
        - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
          - **name** (`object`) - Name (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
          - Default: `false`
        - **vrf** (`object`) - VRF (String, String)
      - **vrf** (`object`) - VRF (String, String)
    - **bvis** (`array`) - Bvis (List - Object)

Elements:
- id (required)
- interface_groups
- arp_timeout
- arp_learning
- arp_gratuitous_ignore
...
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **arp_learning** (`object`) - ARP Learning (String, String)
      - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
      - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **dampening** (`boolean`) - Dampening (Boolean)
      - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
      - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
      - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
      - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **host_routing** (`boolean`) - Host Routing (Boolean)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **address** (`object`) - Address (String, String)
        - **mask** (`object`) - Mask (String, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) **(required)** - VRF (String, String)
        - **mask_reply** (`boolean`) - Mask Reply (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **route_tag** (`object`) - Route Tag (Integer, String)
        - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **compress** (`object`) - Compress (Integer, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **autoconfig** (`boolean`) - Autoconfig (Boolean)
        - **dhcp** (`boolean`) - DHCP (Boolean)
        - **enable** (`boolean`) - Enable (Boolean)
        - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **link_local_address** (`object`) - Link Local Address (String, String)
        - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
        - **link_local_zone** (`object`) - Link Local Zone (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
        - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
        - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
        - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
        - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
        - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
        - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
        - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
        - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
        - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
        - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
        - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
        - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
        - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
        - **name** (`object`) **(required)** - Name (String, String)
        - **direction** (`object`) - Direction (String, String)
        - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
        - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
        - **mirror_first** (`object`) - Mirror First (Integer, String)
        - **mirror_interval** (`object`) - Mirror Interval (String, String)
        - **port_level** (`boolean`) - Port Level (Boolean)
        - **type** (`object`) - Type (String, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **multipoint** (`boolean`) - Multipoint (Boolean)
      - **point_to_point** (`boolean`) - Point To Point (Boolean)
      - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
      - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
        - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
        - **announce_interval** (`object`) - Announce Interval (Integer, String)
        - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
        - **clock_operation** (`object`) - Clock Operation (String, String)
        - **cos** (`object`) - CoS (Integer, String)
        - **cos_event** (`object`) - CoS Event (Integer, String)
        - **cos_general** (`object`) - CoS General (Integer, String)
        - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
        - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
        - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
        - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
        - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
        - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
        - **dscp** (`object`) - DSCP (Integer, String)
        - **dscp_event** (`object`) - DSCP Event (Integer, String)
        - **dscp_general** (`object`) - DSCP General (Integer, String)
        - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
          - **domain** (`object`) - Domain (Integer, String)
          - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
            - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
            - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
            - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
            - **priority1** (`object`) - Priority1 (Integer, String)
            - **priority2** (`object`) - Priority2 (Integer, String)
          - **profile** (`object`) - Profile (String, String)
        - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
        - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
        - **local_priority** (`object`) - Local Priority (Integer, String)
        - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
          - **address** (`object`) **(required)** - Address (String, String)
          - **clock_class** (`object`) - Clock Class (Integer, String)
          - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
          - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
          - **multicast** (`object`) - Multicast (String, String)
          - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
          - **priority** (`object`) - Priority (Integer, String)
        - **multicast** (`object`) - Multicast (String, String)
        - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
        - **port_state** (`object`) - Port State (String, String)
        - **profile** (`object`) - Profile (String, String)
        - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
        - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
        - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
        - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
        - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
        - **sync_interval** (`object`) - Sync Interval (Integer, String)
        - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
        - **transport** (`object`) - Transport (String, String)
        - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
      - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
        - **name** (`object`) - Name (String, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **vrf** (`object`) - VRF (String, String)
    - **loopbacks** (`array`) - Loopbacks (List - Object)

Elements:
- id (required)
- interface_groups
- bandwidth
- dampening
- dampening_decay_half_l...
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **dampening** (`boolean`) - Dampening (Boolean)
      - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
      - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
      - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
      - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- mask
- algorithm
- forwarding_enable
- helper_addresses
- mask_reply
- mtu
- redire...
        - **address** (`object`) - Address (String, String)
        - **mask** (`object`) - Mask (String, String)
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) **(required)** - VRF (String, String)
        - **mask_reply** (`boolean`) - Mask Reply (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **route_tag** (`object`) - Route Tag (Integer, String)
        - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- addresses
- autoconfig
- enable
- eui64_addresses
- link_local_address
- link_local_route_tag...
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **autoconfig** (`boolean`) - Autoconfig (Boolean)
        - **enable** (`boolean`) - Enable (Boolean)
        - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **algorithm** (`object`) - Algorithm (Integer, String)
          - **route_tag** (`object`) - Route Tag (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **link_local_address** (`object`) - Link Local Address (String, String)
        - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
        - **link_local_zone** (`object`) - Link Local Zone (String, String)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
        - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
        - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
        - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
        - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **mtu** (`object`) - MTU (Integer, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **vrf** (`object`) - VRF (String, String)
    - **tunnel_ips** (`array`) - Tunnel IPs (List - Object)

Elements:
- id (required)
- interface_groups
- bandwidth
- description
- ipv4
- ipv6
- keepa...
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- forwarding_enable
- mask
- ttl_propaga...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- hardware_count
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **hardware_count** (`boolean`) - Hardware Count (Boolean)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **address** (`object`) - Address (String, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **mask** (`object`) - Mask (String, String)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- enable
- link_local_add...
        - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- interface_statistics
          - **acl** (`object`) - ACL (String, String)
          - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- zone
          - **address** (`object`) **(required)** - Address (String, String)
          - **length** (`object`) **(required)** - Length (Integer, String)
          - **zone** (`object`) - Zone (String, String)
        - **autoconfig** (`boolean`) - Autoconfig (Boolean)
        - **enable** (`boolean`) - Enable (Boolean)
        - **link_local_address** (`object`) - Link Local Address (String, String)
        - **link_local_zone** (`object`) - Link Local Zone (String, String)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
      - **keepalive** (`object`) - Keepalive (Integer, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **mtu** (`object`) - MTU (Integer, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **tunnel_bfd_destination** (`object`) - Tunnel BFD Destination (String, String)
      - **tunnel_bfd_minimum_interval** (`object`) - Tunnel BFD Minimum Interval (Integer, String)
      - **tunnel_bfd_multiplier** (`object`) - Tunnel BFD Multiplier (Integer, String)
      - **tunnel_bfd_period** (`object`) - Tunnel BFD Period (Integer, String)
      - **tunnel_bfd_retry** (`object`) - Tunnel BFD Retry (Integer, String)
      - **tunnel_destination** (`object`) - Tunnel Destination (String, String)
      - **tunnel_destination_prefix_list** (`object`) - Tunnel Destination Prefix List (String, String)
      - **tunnel_df_disable** (`boolean`) - Tunnel Df Disable (Boolean)
      - **tunnel_key** (`object`) - Tunnel Key (Integer, String)
      - **tunnel_mode** (`object`) - Tunnel Mode (String, String)
      - **tunnel_mode_gre** (`object`) - Tunnel Mode Gre (String, String)
      - **tunnel_source** (`object`) - Tunnel Source (String, String, String)
      - **tunnel_source_interface** (`object`) - Tunnel Source Interface (String, String)
      - **tunnel_tos** (`object`) - Tunnel Tos (Integer, String)
      - **tunnel_ttl** (`object`) - Tunnel TTL (Integer, String, String)
      - **tunnel_vrf** (`object`) - Tunnel VRF (String, String)
      - **vrf** (`object`) - VRF (String, String)
    - **tunnel_tes** (`array`) - Tunnel Tes (List - Object)

Elements:
- id (required)
- interface_groups
- affinity_mask
- affinity_value
- auto_bw
- au...
      - **id** (`object`) **(required)** - ID (Integer, String, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **affinity_mask** (`object`) - Affinity Mask (String, String)
      - **affinity_value** (`object`) - Affinity Value (String, String)
      - **auto_bw** (`object`) - Auto Bw (Object)

Elements:
- adjustment_threshold_min
- adjustment_threshold_percent
- collect_only
- limit_max
- limit...
        - **adjustment_threshold_min** (`object`) - Adjustment Threshold Min (Integer, String)
        - **adjustment_threshold_percent** (`object`) - Adjustment Threshold Percent (Integer, String)
        - **collect_only** (`boolean`) - Collect Only (Boolean)
        - **limit_max** (`object`) - Limit Max (Integer, String)
        - **limit_min** (`object`) - Limit Min (Integer, String)
        - **overflow_limit** (`object`) - Overflow Limit (Integer, String)
        - **overflow_min** (`object`) - Overflow Min (Integer, String)
        - **overflow_threshold** (`object`) - Overflow Threshold (Integer, String)
        - **resignal_last_bandwidth_timeout** (`object`) - Resignal Last Bandwidth Timeout (Integer, String)
        - **underflow_limit** (`object`) - Underflow Limit (Integer, String)
        - **underflow_min** (`object`) - Underflow Min (Integer, String)
        - **underflow_threshold** (`object`) - Underflow Threshold (Integer, String)
      - **autoroute_announce** (`boolean`) - Autoroute Announce (Boolean)
      - **autoroute_announce_exclude_traffic_segment_routing** (`boolean`) - Autoroute Announce Exclude Traffic Segment Routing (Boolean)
      - **autoroute_announce_include_ipv6** (`boolean`) - Autoroute Announce Include IPv6 (Boolean)
      - **autoroute_announce_metric** (`object`) - Autoroute Announce Metric (Integer, String)
      - **autoroute_announce_metric_absolute** (`object`) - Autoroute Announce Metric Absolute (Integer, String)
      - **autoroute_announce_metric_relative** (`object`) - Autoroute Announce Metric Relative (Integer, String)
      - **autoroute_destinations** (`array`) - Autoroute Destinations (List - Object)

Elements:
- address (required)
        - **address** (`object`) **(required)** - Address (String, String)
      - **backup_bw_class_type** (`object`) - Backup Bw Class Type (String, Integer, String)
      - **backup_bw_pool_type** (`object`) - Backup Bw Pool Type (String, String)
      - **backup_bw_unlimited** (`boolean`) - Backup Bw Unlimited (Boolean)
      - **backup_bw_value** (`object`) - Backup Bw Value (Integer, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **bfd_bringup_timeout** (`object`) - BFD Bringup Timeout (Integer, String)
      - **bfd_dampening_initial_wait** (`object`) - BFD Dampening Initial Wait (Integer, String)
      - **bfd_dampening_maximum_wait** (`object`) - BFD Dampening Maximum Wait (Integer, String)
      - **bfd_dampening_secondary_wait** (`object`) - BFD Dampening Secondary Wait (Integer, String)
      - **bfd_encap_gal** (`boolean`) - BFD Encap Gal (Boolean)
      - **bfd_fast_detect** (`boolean`) - BFD Fast Detect (Boolean)
      - **bfd_lsp_ping** (`object`) - BFD Lsp Ping (Integer, String, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **bfd_sbfd** (`boolean`) - BFD Sbfd (Boolean)
      - **bidirectional** (`object`) - Bidirectional (Object)

Elements:
- association_id
- corouted_fault_oam
- corouted_signaling_protection_object_disable
-...
        - **association_id** (`object`) - Association ID (Integer, String)
        - **corouted_fault_oam** (`boolean`) - Corouted Fault Oam (Boolean)
        - **corouted_signaling_protection_object_disable** (`boolean`) - Corouted Signaling Protection Object Disable (Boolean)
        - **corouted_wrap_protection** (`boolean`) - Corouted Wrap Protection (Boolean)
        - **global_id** (`object`) - Global ID (Integer, String)
        - **source_address** (`object`) - Source Address (String, String)
        - **type** (`object`) - Type (String, String)
      - **binding_sid_mpls_label** (`object`) - Binding Sid Mpls Label (Integer, String)
      - **description** (`object`) - Description (String, String)
      - **destination** (`object`) - Destination (String, String)
      - **fast_reroute** (`boolean`) - Fast Reroute (Boolean)
      - **fast_reroute_protect_bandwidth** (`boolean`) - Fast Reroute Protect Bandwidth (Boolean)
      - **fast_reroute_protect_node** (`boolean`) - Fast Reroute Protect Node (Boolean)
      - **forward_class** (`object`) - Forward Class (Integer, String)
      - **forwarding_adjacency** (`boolean`) - Forwarding Adjacency (Boolean)
      - **forwarding_adjacency_holdtime** (`object`) - Forwarding Adjacency Holdtime (Integer, String)
      - **forwarding_adjacency_include_ipv6** (`boolean`) - Forwarding Adjacency Include IPv6 (Boolean)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- forwarding_enable
- mask
- ttl_propagate_disable
- unnumbered
        - **address** (`object`) - Address (String, String)
        - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
        - **mask** (`object`) - Mask (String, String)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
        - **unnumbered** (`object`) - Unnumbered (String, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- ttl_propagate_disable
        - **enable** (`boolean`) - Enable (Boolean)
        - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **load_share** (`object`) - Load Share (Integer, String)
      - **logging_events_all** (`boolean`) - Logging Events All (Boolean)
      - **logging_events_bfd_status** (`boolean`) - Logging Events BFD Status (Boolean)
      - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
      - **logging_events_lsp_bw_change** (`boolean`) - Logging Events Lsp Bw Change (Boolean)
      - **logging_events_lsp_insufficient_bw** (`boolean`) - Logging Events Lsp Insufficient Bw (Boolean)
      - **logging_events_lsp_record_route** (`boolean`) - Logging Events Lsp Record Route (Boolean)
      - **logging_events_lsp_reoptimize** (`boolean`) - Logging Events Lsp Reoptimize (Boolean)
      - **logging_events_lsp_reoptimize_attempts** (`boolean`) - Logging Events Lsp Reoptimize Attempts (Boolean)
      - **logging_events_lsp_reroute** (`boolean`) - Logging Events Lsp Reroute (Boolean)
      - **logging_events_lsp_state** (`boolean`) - Logging Events Lsp State (Boolean)
      - **logging_events_lsp_switchover** (`boolean`) - Logging Events Lsp Switchover (Boolean)
      - **logging_events_pcalc_failure** (`boolean`) - Logging Events Pcalc Failure (Boolean)
      - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
      - **path_options** (`array`) - Path Options (List - Object)

Elements:
- preference (required)
- attribute_set
- dynamic
- explicit_path_id
- explicit_...
        - **preference** (`object`) **(required)** - Preference (Integer, String)
        - **attribute_set** (`object`) - Attribute Set (String, String)
        - **dynamic** (`boolean`) - Dynamic (Boolean)
        - **explicit_path_id** (`object`) - Explicit Path ID (Integer, String)
        - **explicit_path_name** (`object`) - Explicit Path Name (String, String)
        - **explicit_path_verbatim** (`boolean`) - Explicit Path Verbatim (Boolean)
        - **isis_level** (`object`) - ISIS Level (Integer, String)
        - **isis_process** (`object`) - ISIS Process (String, String)
        - **lockdown** (`boolean`) - Lockdown (Boolean)
        - **lockdown_sticky** (`boolean`) - Lockdown Sticky (Boolean)
        - **ospf_area** (`object`) - OSPF Area (Integer, String, String)
        - **ospf_process** (`object`) - OSPF Process (String, String)
        - **protected_by_index** (`object`) - Protected By Index (Integer, String)
        - **protected_by_index_secondary** (`object`) - Protected By Index Secondary (Integer, String)
      - **path_protection** (`boolean`) - Path Protection (Boolean)
      - **path_protection_non_revertive** (`boolean`) - Path Protection Non Revertive (Boolean)
      - **path_protection_srlg_diverse** (`boolean`) - Path Protection Srlg Diverse (Boolean)
      - **path_selection** (`object`) - Path Selection (Object)

Elements:
- cost_limit
- delay_limit
- hop_limit
- metric
- tiebreaker
        - **cost_limit** (`object`) - Cost Limit (Integer, String)
        - **delay_limit** (`object`) - Delay Limit (Integer, String)
        - **hop_limit** (`object`) - Hop Limit (Integer, String)
        - **metric** (`object`) - Metric (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (String, String)
      - **policy_classes** (`object`) - Policy Classes (Array, String)
      - **priority_hold** (`object`) - Priority Hold (Integer, String)
      - **priority_setup** (`object`) - Priority Setup (Integer, String)
      - **record_route** (`boolean`) - Record Route (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **signalled_bandwidth** (`object`) - Signalled Bandwidth (Integer, String)
      - **signalled_bandwidth_class_type** (`object`) - Signalled Bandwidth Class Type (Integer, String)
      - **signalled_bandwidth_sub_pool** (`boolean`) - Signalled Bandwidth Sub Pool (Boolean)
      - **signalled_name** (`object`) - Signalled Name (String, String)
      - **soft_preemption** (`boolean`) - Soft Preemption (Boolean)
  - **key_chains** (`array`) - Key Chains (List - Object)

Elements:
- name (required)
- timezone
- accept_tolerance
- standard_keys
- macsec_keys
    - **name** (`object`) **(required)** - Name (String, String)
    - **timezone** (`object`) - Timezone (String, String)
    - **accept_tolerance** (`object`) - Accept Tolerance (Integer, String, String)
    - **standard_keys** (`array`) - Standard Keys (List - Object)

Elements:
- name (required)
- password_type
- password
- algorithm
- accept_lifetime
- se...
      - **name** (`object`) **(required)** - Name (String, Integer, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **algorithm** (`object`) - Algorithm (String, String)
      - **accept_lifetime** (`object`) - Accept Lifetime (Object)

Elements:
- from_time (required)
- from_date (required)
- to_time
- to_date
- duration
- infin...
        - **from_time** (`object`) **(required)** - From Time (String, String)
        - **from_date** (`object`) **(required)** - From Date (String, String)
        - **to_time** (`object`) - To Time (String, String)
        - **to_date** (`object`) - To Date (String, String)
        - **duration** (`object`) - Duration (Integer, String)
        - **infinite** (`boolean`) - Infinite (Boolean)
      - **send_lifetime** (`object`) - Send Lifetime (Object)

Elements:
- from_time (required)
- from_date (required)
- to_time
- to_date
- duration
- infinit...
        - **from_time** (`object`) **(required)** - From Time (String, String)
        - **from_date** (`object`) **(required)** - From Date (String, String)
        - **to_time** (`object`) - To Time (String, String)
        - **to_date** (`object`) - To Date (String, String)
        - **duration** (`object`) - Duration (Integer, String)
        - **infinite** (`boolean`) - Infinite (Boolean)
    - **macsec_keys** (`array`) - Macsec Keys (List - Object)

Elements:
- name (required)
- password_type
- password
- algorithm (required)
- lifetime
      - **name** (`object`) **(required)** - Name (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **algorithm** (`object`) **(required)** - Algorithm (String, String)
      - **lifetime** (`object`) - Lifetime (Object)

Elements:
- from_time (required)
- from_date (required)
- to_time
- to_date
- duration
- infinite
        - **from_time** (`object`) **(required)** - From Time (String, String)
        - **from_date** (`object`) **(required)** - From Date (String, String)
        - **to_time** (`object`) - To Time (String, String)
        - **to_date** (`object`) - To Date (String, String)
        - **duration** (`object`) - Duration (Integer, String)
        - **infinite** (`boolean`) - Infinite (Boolean)
  - **l2vpn** (`object`) - L2Vpn (Object)

Elements:
- bridge_groups
- description
- load_balancing_flow
- pw_classes
- router_id
    - **bridge_groups** (`array`) - Bridge Groups (List - Object)

Elements:
- name (required)
- bridge_domains
      - **name** (`object`) **(required)** - Name (String, String)
      - **bridge_domains** (`array`) - Bridge Domains (List - Object)

Elements:
- name (required)
- evis
- interfaces
- mtu
- routed_interfaces
- srv6_evis
- ...
        - **name** (`object`) **(required)** - Name (String, String)
        - **evis** (`array`) - Evis (List - Object)

Elements:
- vpn_id (required)
          - **vpn_id** (`object`) **(required)** - VPN ID (Integer, String)
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- split_horizon_group
          - **name** (`object`) **(required)** - Name (String, String)
          - **split_horizon_group** (`boolean`) - Split Horizon Group (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **routed_interfaces** (`array`) - Routed Interfaces (List - Object)

Elements:
- name (required)
- split_horizon_group_core
          - **name** (`object`) **(required)** - Name (String, String)
          - **split_horizon_group_core** (`boolean`) - Split Horizon Group Core (Boolean)
        - **srv6_evis** (`array`) - Srv6 Evis (List - Object)

Elements:
- vpn_id (required)
          - **vpn_id** (`object`) **(required)** - VPN ID (Integer, String)
        - **storm_control_broadcast_kbps** (`object`) - Storm Control Broadcast Kbps (Integer, String)
        - **storm_control_broadcast_pps** (`object`) - Storm Control Broadcast PPS (Integer, String)
        - **storm_control_multicast_kbps** (`object`) - Storm Control Multicast Kbps (Integer, String)
        - **storm_control_multicast_pps** (`object`) - Storm Control Multicast PPS (Integer, String)
        - **storm_control_unknown_unicast_kbps** (`object`) - Storm Control Unknown Unicast Kbps (Integer, String)
        - **storm_control_unknown_unicast_pps** (`object`) - Storm Control Unknown Unicast PPS (Integer, String)
        - **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni_id (required)
          - **vni_id** (`object`) **(required)** - Vni ID (Integer, String)
    - **description** (`object`) - Description (String, String)
    - **load_balancing_flow** (`object`) - Load Balancing Flow (String, String)
    - **pw_classes** (`array`) - Pw Classes (List - Object)

Elements:
- name (required)
- encapsulation_mpls
      - **name** (`object`) **(required)** - Name (String, String)
      - **encapsulation_mpls** (`object`) - Encapsulation Mpls (Object)

Elements:
- enable
- load_balancing
- transport_mode
        - **enable** (`boolean`) - Enable (Boolean)
        - **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- flow_label
- pw_label
          - **flow_label** (`object`) - Flow Label (Object)

Elements:
- code_17
- direction
- static
            - **code_17** (`object`) - Code 17 (String, String)
            - **direction** (`object`) - Direction (String, String)
            - **static** (`boolean`) - Static (Boolean)
          - **pw_label** (`boolean`) - Pw Label (Boolean)
        - **transport_mode** (`object`) - Transport Mode (String, String)
    - **router_id** (`object`) - Router ID (String, String)
  - **lacp** (`object`) - Lacp (Object)

Elements:
- system_mac
- system_priority
    - **system_mac** (`object`) - System MAC (String, String)
    - **system_priority** (`object`) - System Priority (Integer, String)
  - **line** (`object`) - Line (Object)

Elements:
- console
- default
- templates
    - **console** (`object`) - Console (Object)

Elements:
- absolute_timeout
- access_class_egress
- access_class_ingress
- accounting_commands
- acco...
      - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
      - **access_class_egress** (`object`) - Access Class Egress (String, String)
      - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
      - **accounting_commands** (`object`) - Accounting Commands (String, String)
      - **accounting_exec** (`object`) - Accounting Exec (String, String)
      - **authorization_commands** (`object`) - Authorization Commands (String, String)
      - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
      - **authorization_exec** (`object`) - Authorization Exec (String, String)
      - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
      - **disconnect_character** (`object`) - Disconnect Character (String, String)
      - **escape_character** (`object`) - Escape Character (String, String)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **length** (`object`) - Length (Integer, String)
      - **login_authentication** (`object`) - Login Authentication (String, String)
      - **pager** (`object`) - Pager (String, String)
      - **password** (`object`) - Password (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **secret** (`object`) - Secret (String, String)
      - **secret_type** (`object`) - Secret Type (Integer, String)
      - **session_limit** (`object`) - Session Limit (Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
      - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
      - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
      - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
      - **transport_input** (`object`) - Transport Input (Array)
      - **transport_output** (`object`) - Transport Output (Array)
      - **transport_preferred** (`object`) - Transport Preferred (String, String)
      - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **width** (`object`) - Width (Integer, String)
    - **default** (`object`) - Default (Object)

Elements:
- absolute_timeout
- access_class_egress
- access_class_ingress
- accounting_commands
- acco...
      - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
      - **access_class_egress** (`object`) - Access Class Egress (String, String)
      - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
      - **accounting_commands** (`object`) - Accounting Commands (String, String)
      - **accounting_exec** (`object`) - Accounting Exec (String, String)
      - **authorization_commands** (`object`) - Authorization Commands (String, String)
      - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
      - **authorization_exec** (`object`) - Authorization Exec (String, String)
      - **autocommand** (`object`) - Autocommand (String, String)
      - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
      - **disconnect_character** (`object`) - Disconnect Character (String, String)
      - **escape_character** (`object`) - Escape Character (String, String)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **length** (`object`) - Length (Integer, String)
      - **login_authentication** (`object`) - Login Authentication (String, String)
      - **pager** (`object`) - Pager (String, String)
      - **password** (`object`) - Password (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **secret** (`object`) - Secret (String, String)
      - **secret_type** (`object`) - Secret Type (Integer, String)
      - **session_limit** (`object`) - Session Limit (Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
      - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
      - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
      - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
      - **transport_input** (`object`) - Transport Input (Array)
      - **transport_output** (`object`) - Transport Output (Array)
      - **transport_preferred** (`object`) - Transport Preferred (String, String)
      - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **width** (`object`) - Width (Integer, String)
    - **templates** (`array`) - Templates (List - Object)

Elements:
- name (required)
- absolute_timeout
- access_class_egress
- access_class_ingress
-...
      - **name** (`object`) **(required)** - Name (String, String)
      - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
      - **access_class_egress** (`object`) - Access Class Egress (String, String)
      - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
      - **accounting_commands** (`object`) - Accounting Commands (String, String)
      - **accounting_exec** (`object`) - Accounting Exec (String, String)
      - **authorization_commands** (`object`) - Authorization Commands (String, String)
      - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
      - **authorization_exec** (`object`) - Authorization Exec (String, String)
      - **autocommand** (`object`) - Autocommand (String, String)
      - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
      - **disconnect_character** (`object`) - Disconnect Character (String, String)
      - **escape_character** (`object`) - Escape Character (String, String)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **length** (`object`) - Length (Integer, String)
      - **login_authentication** (`object`) - Login Authentication (String, String)
      - **pager** (`object`) - Pager (String, String)
      - **password** (`object`) - Password (String, String)
      - **password_type** (`object`) - Password Type (Integer, String)
      - **secret** (`object`) - Secret (String, String)
      - **secret_type** (`object`) - Secret Type (Integer, String)
      - **session_limit** (`object`) - Session Limit (Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
      - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
      - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
      - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
      - **transport_input** (`object`) - Transport Input (Array)
      - **transport_output** (`object`) - Transport Output (Array)
      - **transport_preferred** (`object`) - Transport Preferred (String, String)
      - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **width** (`object`) - Width (Integer, String)
  - **linux_networking** (`object`) - Linux Networking (Object)

Elements:
- exposed_interfaces
- linux_owned_vrf
- statistics_synchronization
- vrfs
    - **exposed_interfaces** (`array`) - Exposed Interfaces (List - Object)

Elements:
- name (required)
- linux_managed
- statistics_synchronization
      - **name** (`object`) **(required)** - Name (String, String)
      - **linux_managed** (`object`) - Linux Managed (String, String)
      - **statistics_synchronization** (`object`) - Statistics Synchronization (String, String)
    - **linux_owned_vrf** (`object`) - Linux Owned VRF (String, String)
    - **statistics_synchronization** (`object`) - Statistics Synchronization (String, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family_ipv4
- address_family_ipv6
- disable
- east_west_inte...
      - **name** (`object`) **(required)** - Name (String, String)
      - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- default_route
- management_route
- software_forwarding
        - **default_route** (`object`) - Default Route (Object)

Elements:
- active_management
- interface
          - **active_management** (`boolean`) - Active Management (Boolean)
          - **interface** (`object`) - Interface (String, String)
        - **management_route** (`object`) - Management Route (Object)

Elements:
- interface
          - **interface** (`object`) - Interface (String, String)
        - **software_forwarding** (`boolean`) - Software Forwarding (Boolean)
      - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- default_route
- management_route
- software_forwarding
        - **default_route** (`object`) - Default Route (Object)

Elements:
- active_management
- interface
          - **active_management** (`boolean`) - Active Management (Boolean)
          - **interface** (`object`) - Interface (String, String)
        - **management_route** (`object`) - Management Route (Object)

Elements:
- interface
          - **interface** (`object`) - Interface (String, String)
        - **software_forwarding** (`boolean`) - Software Forwarding (Boolean)
      - **disable** (`boolean`) - Disable (Boolean)
      - **east_west_interfaces** (`array`) - East West Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
  - **lldp** (`object`) - LLDP (Object)

Elements:
- chassis_id
- chassis_id_type
- extended_show_width_enable
- holdtime
- management_enable
- pr...
    - **chassis_id** (`object`) - Chassis ID (String, String)
    - **chassis_id_type** (`object`) - Chassis ID Type (String, String)
    - **extended_show_width_enable** (`boolean`) - Extended Show Width Enable (Boolean)
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **management_enable** (`boolean`) - Management Enable (Boolean)
    - **priorityaddr_enable** (`boolean`) - Priorityaddr Enable (Boolean)
    - **reinit** (`object`) - Reinit (Integer, String)
    - **subinterfaces_enable** (`boolean`) - Subinterfaces Enable (Boolean)
    - **subinterfaces_tagged** (`boolean`) - Subinterfaces Tagged (Boolean)
    - **system_description** (`object`) - System Description (String, String)
    - **system_name** (`object`) - System Name (String, String)
    - **timer** (`object`) - Timer (Integer, String)
    - **tlv_select** (`object`) - Tlv Select (Object)

Elements:
- management_address_disable
- port_description_disable
- system_capabilities_disable
- s...
      - **management_address_disable** (`boolean`) - Management Address Disable (Boolean)
      - **port_description_disable** (`boolean`) - Port Description Disable (Boolean)
      - **system_capabilities_disable** (`boolean`) - System Capabilities Disable (Boolean)
      - **system_description_disable** (`boolean`) - System Description Disable (Boolean)
      - **system_name_disable** (`boolean`) - System Name Disable (Boolean)
  - **logging** (`object`) - Logging (Object)

Elements:
- archive
- buffered
- console
- console_facility
- container_all
- container_fetch_timestam...
    - **archive** (`object`) - Archive (Object)

Elements:
- device (required)
- filesize
- frequency
- length
- severity
- size
- threshold
      - **device** (`object`) **(required)** - Device (String, String)
      - **filesize** (`object`) - Filesize (Integer, String)
      - **frequency** (`object`) - Frequency (String, String)
      - **length** (`object`) - Length (Integer, String)
      - **severity** (`object`) - Severity (String, String)
      - **size** (`object`) - Size (Integer, String)
      - **threshold** (`object`) - Threshold (Integer, String)
    - **buffered** (`object`) - Buffered (Object)

Elements:
- discriminator_match1
- discriminator_match2
- discriminator_match3
- discriminator_nomatc...
      - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
      - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
      - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
      - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
      - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
      - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
      - **entries_count** (`object`) - Entries Count (Integer, String)
      - **level** (`object`) - Level (String, String)
      - **size** (`object`) - Size (Integer, String)
    - **console** (`object`) - Console (String, String)
    - **console_facility** (`object`) - Console Facility (String, String)
    - **container_all** (`boolean`) - Container All (Boolean)
    - **container_fetch_timestamp** (`boolean`) - Container Fetch Timestamp (Boolean)
    - **events** (`object`) - Events (Object)

Elements:
- buffer_size
- display_location
- filter_matches
- level
- precfg_suppression
- precfg_suppr...
      - **buffer_size** (`object`) - Buffer Size (Integer, String)
      - **display_location** (`boolean`) - Display Location (Boolean)
      - **filter_matches** (`array`) - Filter Matches (List - Object)

Elements:
- match (required)
        - **match** (`object`) **(required)** - Match (String, String)
      - **level** (`object`) - Level (String, String)
      - **precfg_suppression** (`object`) - Precfg Suppression (String, String)
      - **precfg_suppression_timeout** (`object`) - Precfg Suppression Timeout (Integer, String)
      - **threshold** (`object`) - Threshold (Integer, String)
    - **facility_level** (`object`) - Facility Level (String, String)
    - **files** (`array`) - Files (List - Object)

Elements:
- name (required)
- accounting_remote_facility
- discriminator_match1
- discriminator_m...
      - **name** (`object`) **(required)** - Name (String, String)
      - **accounting_remote_facility** (`object`) - Accounting Remote Facility (String, String)
      - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
      - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
      - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
      - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
      - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
      - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
      - **maxfilesize** (`object`) - Maxfilesize (Integer, String)
      - **path** (`object`) - Path (String, String)
      - **severity** (`object`) - Severity (String, String)
    - **format** (`object`) - Format (String, String)
    - **history** (`object`) - History (String, String)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- vrf (required)
- severity
- port
- operator
- facility
- source_...
      - **address** (`object`) **(required)** - Address (String, String)
      - **vrf** (`object`) **(required)** - VRF (String, String)
      - **severity** (`object`) - Severity (String, String)
      - **port** (`object`) - Port (Integer, String)
      - **operator** (`object`) - Operator (String, String)
      - **facility** (`object`) - Facility (String, String)
      - **source_address** (`object`) - Source Address (String, String)
    - **history_size** (`object`) - History Size (Integer, String)
    - **hostnameprefix** (`object`) - Hostnameprefix (String, String)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
    - **ipv4_precedence** (`object`) - Ipv4 Precedence (Integer, String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
    - **ipv6_precedence** (`object`) - IPv6 Precedence (Integer, String, String)
    - **localfilesize** (`object`) - Localfilesize (Integer, String)
    - **monitor** (`object`) - Monitor (Object)

Elements:
- discriminator_match1
- discriminator_match2
- discriminator_match3
- discriminator_nomatch...
      - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
      - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
      - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
      - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
      - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
      - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
      - **level** (`object`) - Level (String, String)
    - **source_interfaces** (`array`) - Source Interfaces (List - Object)

Elements:
- name (required)
- vrf (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **vrf** (`object`) **(required)** - VRF (String, String)
    - **suppress_duplicates** (`boolean`) - Suppress Duplicates (Boolean)
    - **suppress_rules** (`array`) - Suppress Rules (List - Object)

Elements:
- name (required)
- alarms
- all_alarms
- apply_to
      - **name** (`object`) **(required)** - Name (String, String)
      - **alarms** (`array`) - Alarms (List - Object)

Elements:
- category (required)
- code (required)
- group (required)
        - **category** (`object`) **(required)** - Category (String, String)
        - **code** (`object`) **(required)** - Code (String, String)
        - **group** (`object`) **(required)** - Group (String, String)
      - **all_alarms** (`boolean`) - All Alarms (Boolean)
      - **apply_to** (`object`) - Apply To (Object)

Elements:
- all_of_router
- source_locations
        - **all_of_router** (`boolean`) - All Of Router (Boolean)
        - **source_locations** (`array`) - Source Locations (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
    - **trap** (`object`) - Trap (String, String)
    - **yang** (`object`) - Yang (String, String)
  - **monitor_sessions** (`object`) - Monitor Sessions (Object)

Elements:
- default_capture_disable
- local_capture
- router_id
- sessions
    - **default_capture_disable** (`boolean`) - Default Capture Disable (Boolean)
    - **local_capture** (`object`) - Local Capture (Object)

Elements:
- size
- unit
      - **size** (`object`) - Size (Integer, String)
      - **unit** (`object`) - Unit (String, String)
    - **router_id** (`object`) - Router ID (Integer, String)
    - **sessions** (`array`) - Sessions (List - Object)

Elements:
- name (required)
- destination_file
- destination_interface
- destination_pseudowir...
      - **name** (`object`) **(required)** - Name (String, String)
      - **destination_file** (`object`) - Destination File (Object)

Elements:
- always_on
- buffer_type
- filter
- format
- size
        - **always_on** (`boolean`) - Always On (Boolean)
        - **buffer_type** (`object`) - Buffer Type (String, String)
        - **filter** (`object`) - Filter (String, String)
        - **format** (`object`) - Format (String, String)
        - **size** (`object`) - Size (Integer, String)
      - **destination_interface** (`object`) - Destination Interface (String, String)
      - **destination_pseudowire** (`boolean`) - Destination Pseudowire (Boolean)
      - **direction** (`object`) - Direction (String, String)
      - **discard_class** (`object`) - Discard Class (Integer, String)
      - **drops** (`object`) - Drops (Object)

Elements:
- direction
- filter
- packet_processing
- traffic_management
        - **direction** (`object`) - Direction (String, String)
        - **filter** (`object`) - Filter (String, String)
        - **packet_processing** (`boolean`) - Packet Processing (Boolean)
        - **traffic_management** (`boolean`) - Traffic Management (Boolean)
      - **inject_interface** (`object`) - Inject Interface (String, String)
      - **mirror_first** (`object`) - Mirror First (Integer, String)
      - **mirror_interval** (`object`) - Mirror Interval (String, String)
      - **protocol_capture** (`object`) - Protocol Capture (Object)

Elements:
- direction
- filter
        - **direction** (`object`) - Direction (String, String)
        - **filter** (`object`) - Filter (String, String)
      - **rate_limit_rx** (`object`) - Rate Limit RX (Integer, String)
      - **rate_limit_tx** (`object`) - Rate Limit TX (Integer, String)
      - **traffic_class** (`object`) - Traffic Class (Integer, String)
      - **type** (`object`) - Type (String, String)
  - **mpls_ldp** (`object`) - Mpls Ldp (Object)

Elements:
- router_id
- graceful_restart
- graceful_restart_reconnect_timeout
- graceful_restart_forw...
    - **router_id** (`object`) - Router ID (String, String)
    - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
    - **graceful_restart_reconnect_timeout** (`object`) - Graceful Restart Reconnect Timeout (Integer, String)
    - **graceful_restart_forwarding_state_holdtime** (`object`) - Graceful Restart Forwarding State Holdtime (Integer, String)
    - **graceful_restart_helper_peer_maintain_on_local_reset_for** (`object`) - Graceful Restart Helper Peer Maintain On Local Reset For (String, String)
    - **ltrace_buffer_multiplier** (`object`) - Ltrace Buffer Multiplier (Integer, String)
    - **default_vrf_implicit_ipv4_disable** (`boolean`) - Default VRF Implicit Ipv4 Disable (Boolean)
    - **session_backoff_time_initial** (`object`) - Session Backoff Time Initial (Integer, String)
    - **session_backoff_time_maximum** (`object`) - Session Backoff Time Maximum (Integer, String)
    - **session_holdtime** (`object`) - Session Holdtime (Integer, String)
    - **session_downstream_on_demand_with** (`object`) - Session Downstream On Demand With (String, String)
    - **session_protection** (`boolean`) - Session Protection (Boolean)
    - **session_protection_duration** (`object`) - Session Protection Duration (Integer, String)
    - **session_protection_duration_infinite** (`boolean`) - Session Protection Duration Infinite (Boolean)
    - **session_protection_for_acl** (`object`) - Session Protection For ACL (String, String)
    - **session_protection_for_acl_duration** (`object`) - Session Protection For ACL Duration (Integer, String)
    - **session_protection_for_acl_duration_infinite** (`boolean`) - Session Protection For ACL Duration Infinite (Boolean)
    - **nsr** (`boolean`) - Nsr (Boolean)
    - **entropy_label** (`boolean`) - Entropy Label (Boolean)
    - **entropy_label_add_el** (`boolean`) - Entropy Label Add El (Boolean)
    - **signalling_dscp** (`object`) - Signalling DSCP (Integer, String)
    - **igp_sync_delay_on_session_up** (`object`) - Igp Sync Delay On Session Up (Integer, String)
    - **igp_sync_delay_on_proc_restart** (`object`) - Igp Sync Delay On Proc Restart (Integer, String)
    - **capabilities_sac** (`boolean`) - Capabilities Sac (Boolean)
    - **capabilities_sac_fec128_disable** (`boolean`) - Capabilities Sac Fec128 Disable (Boolean)
    - **capabilities_sac_fec129_disable** (`boolean`) - Capabilities Sac Fec129 Disable (Boolean)
    - **capabilities_sac_ipv4_disable** (`boolean`) - Capabilities Sac Ipv4 Disable (Boolean)
    - **capabilities_sac_ipv6_disable** (`boolean`) - Capabilities Sac IPv6 Disable (Boolean)
    - **log** (`object`) - Log (Object)

Elements:
- hello_adjacency
- neighbor
- nsr
- graceful_restart
- session_protection
      - **hello_adjacency** (`boolean`) - Hello Adjacency (Boolean)
      - **neighbor** (`boolean`) - Neighbor (Boolean)
      - **nsr** (`boolean`) - Nsr (Boolean)
      - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
      - **session_protection** (`boolean`) - Session Protection (Boolean)
    - **discovery** (`object`) - Discovery (Object)

Elements:
- hello_holdtime
- hello_interval
- targeted_hello_holdtime
- targeted_hello_interval
- in...
      - **hello_holdtime** (`object`) - Hello Holdtime (Integer, String)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **targeted_hello_holdtime** (`object`) - Targeted Hello Holdtime (Integer, String)
      - **targeted_hello_interval** (`object`) - Targeted Hello Interval (Integer, String)
      - **instance_tlv_disable** (`boolean`) - Instance Tlv Disable (Boolean)
      - **ds_tlv_disable** (`boolean`) - Ds Tlv Disable (Boolean)
      - **rtr_id_arb_tlv_disable** (`boolean`) - Rtr ID Arb Tlv Disable (Boolean)
      - **quick_start_disable** (`boolean`) - Quick Start Disable (Boolean)
    - **neighbor_dual_stack_transport_connection_prefer_ipv4** (`boolean`) - Neighbor Dual Stack Transport Connection Prefer Ipv4 (Boolean)
    - **neighbor_dual_stack_transport_connection_max_wait** (`object`) - Neighbor Dual Stack Transport Connection Max Wait (Integer, String)
    - **neighbor_dual_stack_tlv_compliance** (`boolean`) - Neighbor Dual Stack Tlv Compliance (Boolean)
    - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- password
- password_disable
- pa...
      - **address** (`object`) **(required)** - Address (String, String)
      - **label_space_id** (`object`) **(required)** - Label Space ID (Integer, String)
      - **password** (`object`) - Password (String, String)
      - **password_disable** (`boolean`) - Password Disable (Boolean)
      - **password_type** (`object`) - Password Type (Integer, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- discovery_hello_holdtime
- discovery_hello_interval
- discover...
      - **name** (`object`) **(required)** - Name (String, String)
      - **discovery_hello_holdtime** (`object`) - Discovery Hello Holdtime (Integer, String)
      - **discovery_hello_interval** (`object`) - Discovery Hello Interval (Integer, String)
      - **discovery_hello_dual_stack_tlv** (`object`) - Discovery Hello Dual Stack Tlv (String, String)
      - **discovery_quick_start_disable** (`boolean`) - Discovery Quick Start Disable (Boolean)
      - **igp_sync_delay_on_session_up** (`object`) - Igp Sync Delay On Session Up (Integer, String)
      - **igp_sync_delay_on_session_up_disable** (`boolean`) - Igp Sync Delay On Session Up Disable (Boolean)
      - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- discovery_transport_address_interface
- discovery_transpor...
        - **name** (`object`) **(required)** - Name (String, String)
        - **discovery_transport_address_interface** (`boolean`) - Discovery Transport Address Interface (Boolean)
        - **discovery_transport_address_ip** (`object`) - Discovery Transport Address IP (String, String)
        - **igp_auto_config_disable** (`boolean`) - Igp Auto Config Disable (Boolean)
        - **mldp_disable** (`boolean`) - Mldp Disable (Boolean)
    - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- discovery_transport_address_ipv4
- discovery_transport_add...
      - **name** (`object`) **(required)** - Name (String, String)
      - **discovery_transport_address_ipv4** (`object`) - Discovery Transport Address Ipv4 (String, String)
      - **discovery_transport_address_ipv6** (`object`) - Discovery Transport Address IPv6 (String, String)
      - **discovery_targeted_hello_accept** (`boolean`) - Discovery Targeted Hello Accept (Boolean)
      - **discovery_targeted_hello_accept_from** (`object`) - Discovery Targeted Hello Accept From (String, String)
      - **redistribute_bgp_as** (`object`) - Redistribute BGP AS (String, String)
      - **redistribute_bgp_advertise_to** (`object`) - Redistribute BGP Advertise To (String, String)
      - **label** (`object`) - Label (Object)

Elements:
- local
- remote
        - **local** (`object`) - Local (Object)

Elements:
- allocate_for_access_list
- allocate_for_host_routes
- default_route
- implicit_null_override...
          - **allocate_for_access_list** (`object`) - Allocate For Access List (String, String)
          - **allocate_for_host_routes** (`boolean`) - Allocate For Host Routes (Boolean)
          - **default_route** (`boolean`) - Default Route (Boolean)
          - **implicit_null_override_for** (`object`) - Implicit Null Override For (String, String)
          - **advertise** (`object`) - Advertise (Object)

Elements:
- disable
- explicit_null
- explicit_null_for_acl
- explicit_null_for_acl_to_acl
- explici...
            - **disable** (`boolean`) - Disable (Boolean)
            - **explicit_null** (`boolean`) - Explicit Null (Boolean)
            - **explicit_null_for_acl** (`object`) - Explicit Null For ACL (String, String)
            - **explicit_null_for_acl_to_acl** (`object`) - Explicit Null For ACL To ACL (String, String)
            - **explicit_null_to_acl** (`object`) - Explicit Null To ACL (String, String)
            - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- for (required)
            - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
            - **access_lists** (`array`) - Access Lists (List - Object)

Elements:
- for (required)
- to
        - **remote** (`object`) - Remote (Object)

Elements:
- accept
          - **accept** (`object`) - Accept (Object)

Elements:
- neighbors
            - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- for
      - **neighbor** (`object`) - Neighbor (Object)

Elements:
- targeted
- sr_policies
        - **targeted** (`array`) - Targeted (List - Object)

Elements:
- address (required)
          - **address** (`object`) **(required)** - Address (String, String)
        - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- targeted
          - **name** (`object`) **(required)** - Name (String, String)
          - **targeted** (`boolean`) - Targeted (Boolean)
      - **traffic_eng** (`object`) - Traffic Eng (Object)

Elements:
- auto_tunnel_mesh_groups
        - **auto_tunnel_mesh_groups** (`array`) - Auto Tunnel Mesh Groups (List - String)
    - **mldp** (`object`) - Mldp (Object)

Elements:
- logging_internal
- logging_notifications
- address_family
      - **logging_internal** (`boolean`) - Logging Internal (Boolean)
      - **logging_notifications** (`boolean`) - Logging Notifications (Boolean)
      - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- carrier_supporting_carrier
- forwarding_recursive
- forwar...
        - **name** (`object`) **(required)** - Name (String, String)
        - **carrier_supporting_carrier** (`boolean`) - Carrier Supporting Carrier (Boolean)
        - **forwarding_recursive** (`boolean`) - Forwarding Recursive (Boolean)
        - **forwarding_recursive_route_policy** (`object`) - Forwarding Recursive Route Policy (String, String)
        - **make_before_break_delay** (`object`) - Make Before Break Delay (Integer, String)
        - **make_before_break_delete_delay** (`object`) - Make Before Break Delete Delay (Integer, String)
        - **make_before_break_route_policy** (`object`) - Make Before Break Route Policy (String, String)
        - **mofrr_enable** (`boolean`) - Mofrr Enable (Boolean)
        - **mofrr_route_policy** (`object`) - Mofrr Route Policy (String, String)
        - **neighbor_route_policy_in** (`object`) - Neighbor Route Policy In (String, String)
        - **neighbor_route_policy_out** (`object`) - Neighbor Route Policy Out (String, String)
        - **recursive_fec_enable** (`boolean`) - Recursive FEC Enable (Boolean)
        - **recursive_fec_route_policy** (`object`) - Recursive FEC Route Policy (String, String)
        - **rib_unicast_always** (`boolean`) - Rib Unicast Always (Boolean)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- route_policy_in
- route_policy_out
          - **address** (`object`) **(required)** - Address (String, String)
          - **route_policy_in** (`object`) - Route Policy In (String, String)
          - **route_policy_out** (`object`) - Route Policy Out (String, String)
        - **statics** (`array`) - Statics (List - Object)

Elements:
- root_address (required)
- mp2mp
- p2mp
          - **root_address** (`object`) **(required)** - Root Address (String, String)
          - **mp2mp** (`object`) - Mp2Mp (Integer, String)
          - **p2mp** (`object`) - P2Mp (Integer, String)
  - **mpls_oam** (`object`) - Mpls Oam (Object)

Elements:
- dpm
- echo
- enable
    - **dpm** (`object`) - Dpm (Object)

Elements:
- downstream_ecmp_faults
- interval
- pps
      - **downstream_ecmp_faults** (`boolean`) - Downstream Ecmp Faults (Boolean)
      - **interval** (`object`) - Interval (Integer, String)
      - **pps** (`object`) - PPS (Integer, String)
    - **echo** (`object`) - Echo (Object)

Elements:
- disable_vendor_extension
- reply_mode_control_channel_allow_reverse_lsp
- revision
      - **disable_vendor_extension** (`boolean`) - Disable Vendor Extension (Boolean)
      - **reply_mode_control_channel_allow_reverse_lsp** (`boolean`) - Reply Mode Control Channel Allow Reverse Lsp (Boolean)
      - **revision** (`object`) - Revision (Integer, String)
    - **enable** (`boolean`) - Enable (Boolean)
  - **mpls_traffic_eng** (`object`) - Mpls Traffic Eng (Object)

Elements:
- traffic_eng
    - **traffic_eng** (`boolean`) - Traffic Eng (Boolean)
  - **netconf** (`object`) - Netconf (Object)

Elements:
- tty_agent
- yang_agent
    - **tty_agent** (`object`) - Tty Agent (Object)

Elements:
- enable
- throttle_process_rate
- throttle_memory
- throttle_offload_memory
- session_tim...
      - **enable** (`boolean`) - Enable (Boolean)
      - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
      - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
      - **throttle_offload_memory** (`object`) - Throttle Offload Memory (Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
    - **yang_agent** (`object`) - Yang Agent (Object)

Elements:
- ssh (required)
- with_defaults_support
- rate_limit
- session_limit
- session_idle_time...
      - **ssh** (`boolean`) **(required)** - SSH (Boolean)
      - **with_defaults_support** (`boolean`) - With Defaults Support (Boolean)
      - **rate_limit** (`object`) - Rate Limit (Integer, String)
      - **session_limit** (`object`) - Session Limit (Integer, String)
      - **session_idle_timeout** (`object`) - Session Idle Timeout (Integer, String)
      - **session_absolute_timeout** (`object`) - Session Absolute Timeout (Integer, String)
      - **netconf_v1** (`object`) - Netconf V1 (String, String)
      - **netconf_v1_streaming_disabled** (`boolean`) - Netconf V1 Streaming Disabled (Boolean)
  - **ntp** (`object`) - NTP (Object)

Elements:
- access_groups
- admin_plane_burst
- admin_plane_iburst
- admin_plane_key
- admin_plane_maxpoll...
    - **access_groups** (`object`) - Access Groups (Object)

Elements:
- ipv4_peer
- ipv4_query_only
- ipv4_serve
- ipv4_serve_only
- ipv6_peer
- ipv6_query_...
      - **ipv4_peer** (`object`) - Ipv4 Peer (String, String)
      - **ipv4_query_only** (`object`) - Ipv4 Query Only (String, String)
      - **ipv4_serve** (`object`) - Ipv4 Serve (String, String)
      - **ipv4_serve_only** (`object`) - Ipv4 Serve Only (String, String)
      - **ipv6_peer** (`object`) - IPv6 Peer (String, String)
      - **ipv6_query_only** (`object`) - IPv6 Query Only (String, String)
      - **ipv6_serve** (`object`) - IPv6 Serve (String, String)
      - **ipv6_serve_only** (`object`) - IPv6 Serve Only (String, String)
    - **admin_plane_burst** (`boolean`) - Admin Plane Burst (Boolean)
    - **admin_plane_iburst** (`boolean`) - Admin Plane Iburst (Boolean)
    - **admin_plane_key** (`object`) - Admin Plane Key (Integer, String)
    - **admin_plane_maxpoll** (`object`) - Admin Plane Maxpoll (Integer, String)
    - **admin_plane_minpoll** (`object`) - Admin Plane Minpoll (Integer, String)
    - **admin_plane_prefer** (`boolean`) - Admin Plane Prefer (Boolean)
    - **admin_plane_version** (`object`) - Admin Plane Version (Integer, String)
    - **authenticate** (`boolean`) - Authenticate (Boolean)
    - **authentication_keys** (`array`) - Authentication Keys (List - Object)

Elements:
- key (required)
- key_type (required)
- mode (required)
- number (requir...
      - **key** (`object`) **(required)** - Key (String, String)
      - **key_type** (`object`) **(required)** - Key Type (Integer, String)
      - **mode** (`object`) **(required)** - Mode (String, String)
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **trusted** (`boolean`) - Trusted (Boolean)
    - **broadcastdelay** (`object`) - Broadcastdelay (Integer, String)
    - **drift_aging_time** (`object`) - Drift Aging Time (Integer, String)
    - **drift_file** (`object`) - Drift File (String, String)
    - **drift_filename** (`object`) - Drift Filename (String, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- broadcast_client
- broadcast_destination
- broadcast_key
- bro...
      - **name** (`object`) **(required)** - Name (String, String)
      - **broadcast_client** (`boolean`) - Broadcast Client (Boolean)
      - **broadcast_destination** (`object`) - Broadcast Destination (String, String)
      - **broadcast_key** (`object`) - Broadcast Key (Integer, String)
      - **broadcast_version** (`object`) - Broadcast Version (Integer, String)
      - **disable** (`boolean`) - Disable (Boolean)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
    - **ipv4_precedence** (`object`) - Ipv4 Precedence (Integer, String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
    - **ipv6_precedence** (`object`) - IPv6 Precedence (Integer, String, String)
    - **log_internal_sync** (`boolean`) - Log Internal Sync (Boolean)
    - **master** (`object`) - Master (Integer, String, String)
    - **max_associations** (`object`) - Max Associations (Integer, String)
    - **passive** (`boolean`) - Passive (Boolean)
    - **peers** (`array`) - Peers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- ver...
      - **address** (`object`) **(required)** - Address (String, String, String)
      - **burst** (`boolean`) - Burst (Boolean)
      - **iburst** (`boolean`) - Iburst (Boolean)
      - **key** (`object`) - Key (Integer, String)
      - **maxpoll** (`object`) - Maxpoll (Integer, String)
      - **minpoll** (`object`) - Minpoll (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **source** (`object`) - Source (String, String)
      - **version** (`object`) - Version (Integer, String)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- v...
      - **address** (`object`) **(required)** - Address (String, String, String)
      - **burst** (`boolean`) - Burst (Boolean)
      - **iburst** (`boolean`) - Iburst (Boolean)
      - **key** (`object`) - Key (Integer, String)
      - **maxpoll** (`object`) - Maxpoll (Integer, String)
      - **minpoll** (`object`) - Minpoll (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **source** (`object`) - Source (String, String)
      - **version** (`object`) - Version (Integer, String)
    - **source_interface** (`object`) - Source Interface (String, String)
    - **update_calendar** (`boolean`) - Update Calendar (Boolean)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- access_groups
- interfaces
- peers
- servers
- source_interface
      - **vrf** (`object`) **(required)** - VRF (String, String)
      - **access_groups** (`object`) - Access Groups (Object)

Elements:
- ipv4_peer
- ipv4_query_only
- ipv4_serve
- ipv4_serve_only
- ipv6_peer
- ipv6_query_...
        - **ipv4_peer** (`object`) - Ipv4 Peer (String, String)
        - **ipv4_query_only** (`object`) - Ipv4 Query Only (String, String)
        - **ipv4_serve** (`object`) - Ipv4 Serve (String, String)
        - **ipv4_serve_only** (`object`) - Ipv4 Serve Only (String, String)
        - **ipv6_peer** (`object`) - IPv6 Peer (String, String)
        - **ipv6_query_only** (`object`) - IPv6 Query Only (String, String)
        - **ipv6_serve** (`object`) - IPv6 Serve (String, String)
        - **ipv6_serve_only** (`object`) - IPv6 Serve Only (String, String)
      - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- broadcast_client
- broadcast_destination
- broadcast_key
- bro...
        - **name** (`object`) **(required)** - Name (String, String)
        - **broadcast_client** (`boolean`) - Broadcast Client (Boolean)
        - **broadcast_destination** (`object`) - Broadcast Destination (String, String)
        - **broadcast_key** (`object`) - Broadcast Key (Integer, String)
        - **broadcast_version** (`object`) - Broadcast Version (Integer, String)
        - **disable** (`boolean`) - Disable (Boolean)
      - **peers** (`array`) - Peers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- ver...
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **burst** (`boolean`) - Burst (Boolean)
        - **iburst** (`boolean`) - Iburst (Boolean)
        - **key** (`object`) - Key (Integer, String)
        - **maxpoll** (`object`) - Maxpoll (Integer, String)
        - **minpoll** (`object`) - Minpoll (Integer, String)
        - **prefer** (`boolean`) - Prefer (Boolean)
        - **source** (`object`) - Source (String, String)
        - **version** (`object`) - Version (Integer, String)
      - **servers** (`array`) - Servers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- v...
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **burst** (`boolean`) - Burst (Boolean)
        - **iburst** (`boolean`) - Iburst (Boolean)
        - **key** (`object`) - Key (Integer, String)
        - **maxpoll** (`object`) - Maxpoll (Integer, String)
        - **minpoll** (`object`) - Minpoll (Integer, String)
        - **prefer** (`boolean`) - Prefer (Boolean)
        - **source** (`object`) - Source (String, String)
        - **version** (`object`) - Version (Integer, String)
      - **source_interface** (`object`) - Source Interface (String, String)
  - **pce** (`object`) - Pce (Object)

Elements:
- address_ipv4
- address_ipv6
- api_authentication_digest
- api_sibling_ipv4
- api_users
- peer_...
    - **address_ipv4** (`object`) - Address Ipv4 (String, String)
    - **address_ipv6** (`object`) - Address IPv6 (String, String)
    - **api_authentication_digest** (`boolean`) - Api Authentication Digest (Boolean)
    - **api_sibling_ipv4** (`object`) - Api Sibling Ipv4 (String, String)
    - **api_users** (`array`) - Api Users (List - Object)

Elements:
- user_name (required)
- password_encrypted
      - **user_name** (`object`) **(required)** - User Name (String, String)
      - **password_encrypted** (`object`) - Password Encrypted (String, String)
    - **peer_filter_ipv4_access_list** (`object`) - Peer Filter Ipv4 Access List (String, String)
    - **state_sync_ipv4s** (`array`) - State Sync Ipv4S (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
  - **ptp** (`object`) - PTP (Object)

Elements:
- apts
- clock
- detect_ptsf_unusable
- double_failure_clock_class
- freerun_clock_class
- frequ...
    - **apts** (`boolean`) - Apts (Boolean)
    - **clock** (`object`) - Clock (Object)

Elements:
- clock_class
- domain
- identity_eui_64
- identity_mac
- priority1
- priority2
- profile
- pr...
      - **clock_class** (`object`) - Clock Class (Integer, String)
      - **domain** (`object`) - Domain (Integer, String)
      - **identity_eui_64** (`object`) - Identity Eui 64 (String, String)
      - **identity_mac** (`object`) - Identity MAC (String, String, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
      - **profile** (`object`) - Profile (String, String)
      - **profile_clock_type** (`object`) **(required)** - Profile Clock Type (String, String)
      - **time_source** (`object`) - Time Source (String, String)
      - **timescale** (`object`) - Timescale (String, String)
    - **detect_ptsf_unusable** (`boolean`) - Detect Ptsf Unusable (Boolean)
    - **double_failure_clock_class** (`object`) - Double Failure Clock Class (Integer, String)
    - **freerun_clock_class** (`object`) - Freerun Clock Class (Integer, String)
    - **frequency_priority** (`object`) - Frequency Priority (Integer, String)
    - **holdover_spec_clock_class** (`object`) - Holdover Spec Clock Class (Integer, String)
    - **holdover_spec_duration** (`object`) - Holdover Spec Duration (Integer, String)
    - **holdover_spec_traceable_override** (`boolean`) - Holdover Spec Traceable Override (Boolean)
    - **ipv6_verify_checksum** (`boolean`) - IPv6 Verify Checksum (Boolean)
    - **log_best_primary_clock_changes** (`boolean`) - Log Best Primary Clock Changes (Boolean)
    - **log_servo_events** (`boolean`) - Log Servo Events (Boolean)
    - **min_clock_class** (`object`) - Min Clock Class (Integer, String)
    - **network_type_high_pdv** (`boolean`) - Network Type High Pdv (Boolean)
    - **performance_monitoring** (`boolean`) - Performance Monitoring (Boolean)
    - **phase_difference_threshold_breach** (`object`) - Phase Difference Threshold Breach (Integer, String)
    - **physical_layer_frequency** (`boolean`) - Physical Layer Frequency (Boolean)
    - **profiles** (`array`) - Profiles (List - Object)

Elements:
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeou...
      - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
      - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
      - **announce_interval** (`object`) - Announce Interval (Integer, String)
      - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
      - **clock_operation** (`object`) - Clock Operation (String, String)
      - **cos** (`object`) - CoS (Integer, String)
      - **cos_event** (`object`) - CoS Event (Integer, String)
      - **cos_general** (`object`) - CoS General (Integer, String)
      - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
      - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
      - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
      - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
      - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
      - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **dscp_event** (`object`) - DSCP Event (Integer, String)
      - **dscp_general** (`object`) - DSCP General (Integer, String)
      - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
        - **domain** (`object`) - Domain (Integer, String)
        - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
          - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
          - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
          - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **class_from** (`object`) **(required)** - Class From (Integer, String)
            - **class_to** (`object`) **(required)** - Class To (Integer, String)
          - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
          - **priority1** (`object`) - Priority1 (Integer, String)
          - **priority2** (`object`) - Priority2 (Integer, String)
        - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
          - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
          - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
          - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
            - **class_from** (`object`) **(required)** - Class From (Integer, String)
            - **class_to** (`object`) **(required)** - Class To (Integer, String)
          - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
          - **priority1** (`object`) - Priority1 (Integer, String)
          - **priority2** (`object`) - Priority2 (Integer, String)
        - **profile** (`object`) - Profile (String, String)
      - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
      - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
      - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
        - **address** (`object`) **(required)** - Address (String, String)
        - **clock_class** (`object`) - Clock Class (Integer, String)
        - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
        - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
        - **multicast** (`object`) - Multicast (String, String)
        - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
      - **multicast** (`object`) - Multicast (String, String)
      - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
      - **name** (`object`) **(required)** - Name (String, String)
      - **port_state** (`object`) - Port State (String, String)
      - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
        - **address** (`object`) **(required)** - Address (String, String)
        - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
      - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String)
      - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String)
      - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
      - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
      - **sync_interval** (`object`) - Sync Interval (Integer, String)
      - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
      - **transport** (`object`) - Transport (String, String)
      - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
    - **servo_slow_tracking** (`object`) - Servo Slow Tracking (Integer, String)
    - **startup_clock_class** (`object`) - Startup Clock Class (Integer, String)
    - **time_of_day_priority** (`object`) - Time Of Day Priority (Integer, String)
    - **transparent_clock_domain_all** (`boolean`) - Transparent Clock Domain All (Boolean)
    - **uncalibrated_clock_class** (`object`) - Uncalibrated Clock Class (Integer, String)
    - **uncalibrated_traceable_override** (`boolean`) - Uncalibrated Traceable Override (Boolean)
    - **uncalibrated_unless_from_holdover** (`boolean`) - Uncalibrated Unless From Holdover (Boolean)
    - **utc_offset_baseline** (`object`) - Utc Offset Baseline (Integer, String)
    - **utc_offsets** (`array`) - Utc Offsets (List - Object)

Elements:
- date (required)
- offset_value (required)
      - **date** (`object`) **(required)** - Date (String, String)
      - **offset_value** (`object`) **(required)** - Offset Value (Integer, String)
    - **virtual_port** (`object`) - Virtual Port (Object)

Elements:
- clock_accuracy
- clock_class
- enable
- gm_threshold_breach
- local_priority
- offset...
      - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
      - **clock_class** (`object`) - Clock Class (Integer, String)
      - **enable** (`boolean`) - Enable (Boolean)
      - **gm_threshold_breach** (`object`) - Gm Threshold Breach (Integer, String)
      - **local_priority** (`object`) - Local Priority (Integer, String)
      - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
  - **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- type (required)
- classes
- description
    - **name** (`object`) **(required)** - Name (String, String)
    - **type** (`object`) **(required)** - Type (String, String)
    - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- type (required)
- bandwidth_remaining_unit
- bandwidth_remaining_...
      - **name** (`object`) **(required)** - Name (String, String)
      - **type** (`object`) **(required)** - Type (String, String)
      - **bandwidth_remaining_unit** (`object`) - Bandwidth Remaining Unit (String, String)
      - **bandwidth_remaining_value** (`object`) - Bandwidth Remaining Value (String, Integer, String)
      - **bandwidth_unit** (`object`) - Bandwidth Unit (String, String)
      - **bandwidth_value** (`object`) - Bandwidth Value (String, Integer, String)
      - **decapsulate_gre** (`boolean`) - Decapsulate Gre (Boolean)
      - **drop** (`boolean`) - Drop (Boolean)
      - **police_burst_unit** (`object`) - Police Burst Unit (String, String)
      - **police_burst_value** (`object`) - Police Burst Value (Integer, String)
      - **police_conform_action_drop** (`boolean`) - Police Conform Action Drop (Boolean)
      - **police_conform_action_set_cos** (`object`) - Police Conform Action Set CoS (Integer, String)
      - **police_conform_action_set_discard_class** (`object`) - Police Conform Action Set Discard Class (Integer, String)
      - **police_conform_action_set_dscp** (`object`) - Police Conform Action Set DSCP (String, Integer, String)
      - **police_conform_action_set_mpls_experimental_imposition** (`object`) - Police Conform Action Set Mpls Experimental Imposition (Integer, String)
      - **police_conform_action_set_mpls_experimental_topmost** (`object`) - Police Conform Action Set Mpls Experimental Topmost (Integer, String)
      - **police_conform_action_set_precedence** (`object`) - Police Conform Action Set Precedence (String, Integer, String)
      - **police_conform_action_set_qos_group** (`object`) - Police Conform Action Set QoS Group (Integer, String)
      - **police_conform_action_transmit** (`boolean`) - Police Conform Action Transmit (Boolean)
      - **police_exceed_action_drop** (`boolean`) - Police Exceed Action Drop (Boolean)
      - **police_exceed_action_set_cos** (`object`) - Police Exceed Action Set CoS (Integer, String)
      - **police_exceed_action_set_discard_class** (`object`) - Police Exceed Action Set Discard Class (Integer, String)
      - **police_exceed_action_set_dscp** (`object`) - Police Exceed Action Set DSCP (String, Integer, String)
      - **police_exceed_action_set_mpls_experimental_imposition** (`object`) - Police Exceed Action Set Mpls Experimental Imposition (Integer, String)
      - **police_exceed_action_set_mpls_experimental_topmost** (`object`) - Police Exceed Action Set Mpls Experimental Topmost (Integer, String)
      - **police_exceed_action_set_precedence** (`object`) - Police Exceed Action Set Precedence (String, Integer, String)
      - **police_exceed_action_set_qos_group** (`object`) - Police Exceed Action Set QoS Group (Integer, String)
      - **police_exceed_action_transmit** (`boolean`) - Police Exceed Action Transmit (Boolean)
      - **police_peak_burst_unit** (`object`) - Police Peak Burst Unit (String, String)
      - **police_peak_burst_value** (`object`) - Police Peak Burst Value (Integer, String)
      - **police_peak_rate_unit** (`object`) - Police Peak Rate Unit (String, String)
      - **police_peak_rate_value** (`object`) - Police Peak Rate Value (String, Integer, String)
      - **police_rate_unit** (`object`) - Police Rate Unit (String, String)
      - **police_rate_value** (`object`) - Police Rate Value (String, Integer, String)
      - **police_violate_action_drop** (`boolean`) - Police Violate Action Drop (Boolean)
      - **police_violate_action_set_cos** (`object`) - Police Violate Action Set CoS (Integer, String)
      - **police_violate_action_set_discard_class** (`object`) - Police Violate Action Set Discard Class (Integer, String)
      - **police_violate_action_set_dscp** (`object`) - Police Violate Action Set DSCP (String, Integer, String)
      - **police_violate_action_set_mpls_experimental_imposition** (`object`) - Police Violate Action Set Mpls Experimental Imposition (Integer, String)
      - **police_violate_action_set_mpls_experimental_topmost** (`object`) - Police Violate Action Set Mpls Experimental Topmost (Integer, String)
      - **police_violate_action_set_precedence** (`object`) - Police Violate Action Set Precedence (String, Integer, String)
      - **police_violate_action_set_qos_group** (`object`) - Police Violate Action Set QoS Group (Integer, String)
      - **police_violate_action_transmit** (`boolean`) - Police Violate Action Transmit (Boolean)
      - **priority_level** (`object`) - Priority Level (Integer, String)
      - **queue_limits** (`array`) - Queue Limits (List - Object)

Elements:
- unit (required)
- value (required)
        - **unit** (`object`) **(required)** - Unit (String, String)
        - **value** (`object`) **(required)** - Value (String, Integer, String)
      - **random_detect** (`array`) - Random Detect (List - Object)

Elements:
- maximum_threshold_unit (required)
- maximum_threshold_value (required)
- mini...
        - **maximum_threshold_unit** (`object`) **(required)** - Maximum Threshold Unit (String, String)
        - **maximum_threshold_value** (`object`) **(required)** - Maximum Threshold Value (Integer, String)
        - **minimum_threshold_unit** (`object`) **(required)** - Minimum Threshold Unit (String, String)
        - **minimum_threshold_value** (`object`) **(required)** - Minimum Threshold Value (Integer, String)
      - **random_detect_default** (`boolean`) - Random Detect Default (Boolean)
      - **redirect_ipv4** (`object`) - Redirect Ipv4 (Object)

Elements:
- default_route
- nexthops
        - **default_route** (`boolean`) - Default Route (Boolean)
        - **nexthops** (`array`) - Nexthops (List - Object)

Elements:
- address (required)
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) - VRF (String, String)
      - **redirect_ipv6** (`object`) - Redirect IPv6 (Object)

Elements:
- default_route
- nexthops
        - **default_route** (`boolean`) - Default Route (Boolean)
        - **nexthops** (`array`) - Nexthops (List - Object)

Elements:
- address (required)
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **vrf** (`object`) - VRF (String, String)
      - **redirect_nexthop** (`object`) - Redirect Nexthop (Object)

Elements:
- route_target
        - **route_target** (`object`) - Route Target (String, String)
      - **service_policy_name** (`object`) - Service Policy Name (String, String)
      - **set_cos** (`object`) - Set CoS (Integer, String)
      - **set_discard_class** (`object`) - Set Discard Class (Integer, String)
      - **set_dscp** (`object`) - Set DSCP (String, Integer, String)
      - **set_forward_class** (`object`) - Set Forward Class (Integer, String)
      - **set_mpls_experimental_imposition** (`object`) - Set Mpls Experimental Imposition (Integer, String)
      - **set_mpls_experimental_topmost** (`object`) - Set Mpls Experimental Topmost (Integer, String)
      - **set_precedence** (`object`) - Set Precedence (String, Integer, String)
      - **set_qos_group** (`object`) - Set QoS Group (Integer, String)
      - **set_traffic_class** (`object`) - Set Traffic Class (Integer, String)
      - **shape_average_excess_burst_size** (`object`) - Shape Average Excess Burst Size (Integer, String)
      - **shape_average_excess_burst_unit** (`object`) - Shape Average Excess Burst Unit (String, String)
      - **shape_average_rate_unit** (`object`) - Shape Average Rate Unit (String, String)
      - **shape_average_rate_value** (`object`) - Shape Average Rate Value (String, Integer, String)
    - **description** (`object`) - Description (String, String)
  - **prefix_lists** (`object`) - Prefix Lists (Object)

Elements:
- ipv4
- ipv6
    - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- name (required)
- entries
      - **name** (`object`) **(required)** - Name (String, String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- action
- exact_length
- length
- max_length
- min_length
- pr...
        - **sequence** (`object`) **(required)** - Sequence (Integer, String)
        - **action** (`object`) - Action (String, String)
        - **exact_length** (`object`) - Exact Length (Integer, String)
        - **length** (`object`) - Length (Integer, String)
        - **max_length** (`object`) - Max Length (Integer, String)
        - **min_length** (`object`) - Min Length (Integer, String)
        - **prefix** (`object`) - Prefix (String, String)
        - **remark** (`object`) - Remark (String, String)
    - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- name (required)
- entries
      - **name** (`object`) **(required)** - Name (String, String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- action
- exact_length
- length
- max_length
- min_length
- pr...
        - **sequence** (`object`) **(required)** - Sequence (Integer, String)
        - **action** (`object`) - Action (String, String)
        - **exact_length** (`object`) - Exact Length (Integer, String)
        - **length** (`object`) - Length (Integer, String)
        - **max_length** (`object`) - Max Length (Integer, String)
        - **min_length** (`object`) - Min Length (Integer, String)
        - **prefix** (`object`) - Prefix (String, String)
        - **remark** (`object`) - Remark (String, String)
        - **zone** (`object`) - Zone (Integer, String)
  - **radius_server** (`object`) - Radius Server (Object)

Elements:
- hosts
- key
- key_type
- timeout
- retransmit_retries
- retransmit_disable
- load_ba...
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- auth_port (required)
- acct_port (required)
- timeout
- retransm...
      - **address** (`object`) **(required)** - Address (String, String)
      - **auth_port** (`object`) **(required)** - Auth Port (Integer, String)
      - **acct_port** (`object`) **(required)** - Acct Port (Integer, String)
      - **timeout** (`object`) - Timeout (Integer, String)
      - **retransmit** (`object`) - Retransmit (Integer, String)
      - **key** (`object`) - Key (String, String)
      - **key_type** (`object`) - Key Type (Integer, String)
      - **test_username** (`object`) - Test Username (String, String)
      - **idle_time** (`object`) - Idle Time (Integer, String)
      - **ignore_auth_port** (`boolean`) - Ignore Auth Port (Boolean)
      - **ignore_acct_port** (`boolean`) - Ignore Acct Port (Boolean)
      - **dtls_server_trustpoint** (`object`) - Dtls Server Trustpoint (String, String)
      - **radsec_server_trustpoint** (`object`) - Radsec Server Trustpoint (String, String)
    - **key** (`object`) - Key (String, String)
    - **key_type** (`object`) - Key Type (Integer, String)
    - **timeout** (`object`) - Timeout (Integer, String)
    - **retransmit_retries** (`object`) - Retransmit Retries (Integer, String)
    - **retransmit_disable** (`boolean`) - Retransmit Disable (Boolean)
    - **load_balance_method_least_outstanding_batch_size** (`object`) - Load Balance Method Least Outstanding Batch Size (Integer, String)
    - **load_balance_method_least_outstanding_ignore_preferred_server** (`boolean`) - Load Balance Method Least Outstanding Ignore Preferred Server (Boolean)
    - **throttle** (`object`) - Throttle (Object)

Elements:
- access
- access_timeout
- accounting
      - **access** (`object`) - Access (Integer, String)
      - **access_timeout** (`object`) - Access Timeout (Integer, String)
      - **accounting** (`object`) - Accounting (Integer, String)
    - **deadtime** (`object`) - Deadtime (Integer, String)
    - **dead_criteria** (`object`) - Dead Criteria (Object)

Elements:
- time
- tries
      - **time** (`object`) - Time (Integer, String)
      - **tries** (`object`) - Tries (Integer, String)
    - **source_port_extended** (`boolean`) - Source Port Extended (Boolean)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
    - **vsa_attribute_ignore_unknown** (`boolean`) - Vsa Attribute Ignore Unknown (Boolean)
    - **disallow_null_username** (`boolean`) - Disallow Null Username (Boolean)
    - **attribute** (`object`) - Attribute (Object)

Elements:
- acct_session_id_prepend_nas_port_id
- acct_multi_session_id_include_parent_session_id
- ...
      - **acct_session_id_prepend_nas_port_id** (`boolean`) - Acct Session ID Prepend Nas Port ID (Boolean)
      - **acct_multi_session_id_include_parent_session_id** (`boolean`) - Acct Multi Session ID Include Parent Session ID (Boolean)
      - **filter_id_11_default_direction** (`object`) - Filter ID 11 Default Direction (String, String)
      - **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
- attributes
- attribute_vendor_ids
        - **name** (`object`) **(required)** - Name (String, String)
        - **attributes** (`object`) - Attributes (String, String)
        - **attribute_vendor_ids** (`array`) - Attribute Vendor Ids (List - Object)

Elements:
- id (required)
- vendor_types
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **vendor_types** (`array`) - Vendor Types (List - Object)

Elements:
- id (required)
            - **id** (`object`) **(required)** - ID (Integer, String)
  - **radius_source_interface** (`array`) - Radius Source Interface (List - Object)

Elements:
- vrf (required)
- interface (required)
    - **vrf** (`object`) **(required)** - VRF (String, String)
    - **interface** (`object`) **(required)** - Interface (String, String)
  - **route_policies** (`array`) - Route Policies (List - Object)

Elements:
- name (required)
- rpl (required)
    - **name** (`object`) **(required)** - Name (String, String)
    - **rpl** (`object`) **(required)** - Rpl (String, String)
  - **router_hsrp** (`object`) - Router Hsrp (Object)

Elements:
- interfaces
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- use_bia
- redirects_disable
- delay_minimum
- delay_reload
- b...
      - **name** (`object`) **(required)** - Name (String, String)
      - **use_bia** (`boolean`) - Use Bia (Boolean)
      - **redirects_disable** (`boolean`) - Redirects Disable (Boolean)
      - **delay_minimum** (`object`) - Delay Minimum (Integer, String)
      - **delay_reload** (`object`) - Delay Reload (Integer, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **mac_refresh** (`object`) - MAC Refresh (Integer, String)
      - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- group (required)
- version
- address
- address_learn
- priority
- preempt_delay
- time...
        - **group** (`object`) **(required)** - Group (Integer, String)
        - **version** (`object`) - Version (Integer, String)
        - **address** (`object`) - Address (String, String)
        - **address_learn** (`boolean`) - Address Learn (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
        - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
        - **timers_seconds** (`object`) - Timers Seconds (Integer, String)
        - **timers_seconds_holdtime** (`object`) - Timers Seconds Holdtime (Integer, String)
        - **timers_msec** (`object`) - Timers Msec (Integer, String)
        - **timers_msec_holdtime** (`object`) - Timers Msec Holdtime (Integer, String)
        - **mac_address** (`object`) - MAC Address (String, String)
        - **name** (`object`) - Name (String, String)
        - **bfd_fast_detect_peer_ipv4** (`object`) - BFD Fast Detect Peer Ipv4 (String, String)
        - **bfd_fast_detect_peer_interface** (`object`) - BFD Fast Detect Peer Interface (String, String)
        - **secondary_ipv4_addresses** (`array`) - Secondary Ipv4 Addresses (List - Object)

Elements:
- address (required)
          - **address** (`object`) **(required)** - Address (String, String)
        - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
        - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
      - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- group (required)
- addresses
- linklocal_address
- linklocal_address_autoconfig
- link...
        - **group** (`object`) **(required)** - Group (Integer, String)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
          - **address** (`object`) **(required)** - Address (String, String)
        - **linklocal_address** (`object`) - Linklocal Address (String, String)
        - **linklocal_address_autoconfig** (`boolean`) - Linklocal Address Autoconfig (Boolean)
        - **linklocal_address_autoconfig_legacy** (`boolean`) - Linklocal Address Autoconfig Legacy (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
        - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
        - **timers_seconds** (`object`) - Timers Seconds (Integer, String)
        - **timers_seconds_holdtime** (`object`) - Timers Seconds Holdtime (Integer, String)
        - **timers_msec** (`object`) - Timers Msec (Integer, String)
        - **timers_msec_holdtime** (`object`) - Timers Msec Holdtime (Integer, String)
        - **mac_address** (`object`) - MAC Address (String, String)
        - **name** (`object`) - Name (String, String)
        - **bfd_fast_detect_peer_ipv6** (`object`) - BFD Fast Detect Peer IPv6 (String, String)
        - **bfd_fast_detect_peer_interface** (`object`) - BFD Fast Detect Peer Interface (String, String)
        - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
        - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
  - **router_vrrp** (`object`) - Router Vrrp (Object)

Elements:
- interfaces
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- mac_refresh
- delay_minimum
- delay_reload
- bfd_minimum_inter...
      - **name** (`object`) **(required)** - Name (String, String)
      - **mac_refresh** (`object`) - MAC Refresh (Integer, String)
      - **delay_minimum** (`object`) - Delay Minimum (Integer, String)
      - **delay_reload** (`object`) - Delay Reload (Integer, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- group (required)
- version (required)
- address
- priority
- name
- text_authenticatio...
        - **group** (`object`) **(required)** - Group (Integer, String)
        - **version** (`object`) **(required)** - Version (Integer, String)
        - **address** (`object`) - Address (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **name** (`object`) - Name (String, String)
        - **text_authentication** (`object`) - Text Authentication (String, String)
        - **secondary_addresses** (`array`) - Secondary Addresses (List - Object)

Elements:
- address (required)
          - **address** (`object`) **(required)** - Address (String, String)
        - **timer_advertisement_seconds** (`object`) - Timer Advertisement Seconds (Integer, String)
        - **timer_advertisement_milliseconds** (`object`) - Timer Advertisement Milliseconds (Integer, String)
        - **timer_force** (`boolean`) - Timer Force (Boolean)
        - **preempt_disable** (`boolean`) - Preempt Disable (Boolean)
        - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
        - **accept_mode_disable** (`boolean`) - Accept Mode Disable (Boolean)
        - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) - Priority Decrement (Integer, String)
        - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
        - **bfd_fast_detect_peer_ipv4** (`object`) - BFD Fast Detect Peer Ipv4 (String, String)
        - **unicast_peer** (`object`) - Unicast Peer (String, String)
      - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- group (required)
- accept_mode_disable
- linklocal_address
- linklocal_address_autocon...
        - **group** (`object`) **(required)** - Group (Integer, String)
        - **accept_mode_disable** (`boolean`) - Accept Mode Disable (Boolean)
        - **linklocal_address** (`object`) - Linklocal Address (String, String)
        - **linklocal_address_autoconfig** (`boolean`) - Linklocal Address Autoconfig (Boolean)
        - **bfd_fast_detect_peer_ipv6** (`object`) - BFD Fast Detect Peer IPv6 (String, String)
        - **global_addresses** (`array`) - Global Addresses (List - Object)

Elements:
- address (required)
          - **address** (`object`) **(required)** - Address (String, String)
        - **name** (`object`) - Name (String, String)
        - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
        - **preempt_disable** (`boolean`) - Preempt Disable (Boolean)
        - **priority** (`object`) - Priority (Integer, String)
        - **timer_advertisement_milliseconds** (`object`) - Timer Advertisement Milliseconds (Integer, String)
        - **timer_advertisement_seconds** (`object`) - Timer Advertisement Seconds (Integer, String)
        - **timer_force** (`boolean`) - Timer Force (Boolean)
        - **unicast_peer** (`object`) - Unicast Peer (String, String)
        - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) - Priority Decrement (Integer, String)
        - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
          - **name** (`object`) **(required)** - Name (String, String)
          - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
  - **routing** (`object`) - Routing (Object)

Elements:
- bgp
- isis_processes
- ospf_processes
- static_routes
    - **bgp** (`array`) - BGP (List - Object)

Elements:
- as_number (required)
- default_metric
- mvpn
- segment_routing_srv6
- neighbors
- grace...
      - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **mvpn** (`boolean`) - Mvpn (Boolean)
      - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
        - **locator** (`object`) - Locator (String, String)
        - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- remote_as
- maximum_peers
- remote_as_list
- as_path_loopche...
        - **address** (`object`) **(required)** - Address (String, String)
        - **remote_as** (`object`) - Remote AS (String, Integer, String)
        - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
        - **remote_as_list** (`object`) - Remote AS List (String, String)
        - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
        - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
        - **use_session_group** (`object`) - Use Session Group (String, String)
        - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
        - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
        - **description** (`object`) - Description (String, String)
        - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
        - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
        - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
        - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
        - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
        - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
        - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
        - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
        - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
        - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
        - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
          - **number** (`object`) **(required)** - Number (Integer, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
        - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
        - **local_as** (`object`) - Local AS (String, Integer, String)
        - **local_as_mode** (`object`) - Local AS Mode (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
        - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
        - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
        - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
        - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
        - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
        - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
        - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
        - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
        - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
        - **local_address** (`object`) - Local Address (String, String)
        - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
        - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
        - **log_message_in** (`object`) - Log Message In (Integer, String)
        - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
        - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
        - **log_message_out** (`object`) - Log Message Out (Integer, String)
        - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
        - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
        - **update_source** (`object`) - Update Source (String, String)
        - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
        - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
        - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
        - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
        - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
        - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
        - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
        - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
        - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
        - **ttl_security** (`boolean`) - TTL Security (Boolean)
        - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
        - **session_open_mode** (`object`) - Session Open Mode (String, String)
        - **dscp** (`object`) - DSCP (Integer, String, String)
        - **precedence** (`object`) - Precedence (Integer, String, String)
        - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
        - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
        - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
        - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
        - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
        - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
        - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
        - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
        - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
        - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
        - **graceful_restart** (`object`) - Graceful Restart (String, String)
        - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
        - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
        - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
        - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
        - **enforce_first_as** (`object`) - Enforce First AS (String, String)
        - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
        - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
        - **allowas_in** (`object`) - Allowas In (Integer, String)
        - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
        - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
        - **evpn_link_bandwidth** (`boolean`) - Evpn Link Bandwidth (Boolean)
        - **evpn_link_bandwidth_per_path_number** (`object`) - Evpn Link Bandwidth Per Path Number (Integer, String)
        - **evpn_link_bandwidth_inheritance_disable** (`boolean`) - Evpn Link Bandwidth Inheritance Disable (Boolean)
        - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
          - **id** (`object`) **(required)** - ID (Integer, String)
        - **peer_node_sid_index** (`object`) - Peer Node Sid Index (Integer, String)
        - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
        - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
        - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
        - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
        - **dampening** (`object`) - Dampening (String, String)
        - **as_override** (`object`) - AS Override (String, String)
        - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
        - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
        - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
        - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
        - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
        - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
        - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
        - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
        - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
        - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
        - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
        - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
        - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
        - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
        - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
          - **activate** (`boolean`) - Activate (Boolean)
          - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
          - **local_preference** (`object`) - Local Preference (Integer, String)
          - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
          - **as_prepends** (`object`) - AS Prepends (Integer, String)
          - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
          - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
          - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
          - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
          - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
          - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
        - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
          - **name** (`object`) **(required)** - Name (String, String)
          - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
          - **weight** (`object`) - Weight (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **use_af_group** (`object`) - Use Af Group (String, String)
          - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
          - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
          - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
          - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
          - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
          - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
          - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
          - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
          - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
          - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
          - **route_policy_in** (`object`) - Route Policy In (String, String)
          - **route_policy_out** (`object`) - Route Policy Out (String, String)
          - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
          - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
          - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
          - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
          - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
          - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
          - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
          - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
          - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
          - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
          - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
          - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
          - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
          - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
          - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
          - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
          - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
          - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
          - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
          - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
          - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
          - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
          - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
          - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
          - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
          - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
          - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
          - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
          - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
          - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
          - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
          - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
          - **allowas_in** (`object`) - Allowas In (Integer, String)
          - **site_of_origin** (`object`) - Site Of Origin (String, String)
          - **as_override** (`boolean`) - AS Override (Boolean)
          - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
          - **aigp** (`boolean`) - Aigp (Boolean)
          - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
          - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
          - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
          - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
          - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
          - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
          - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
          - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
          - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
          - **accept_own** (`boolean`) - Accept Own (Boolean)
          - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
          - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
          - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
          - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
          - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
          - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
          - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
      - **graceful_maintenance_activate** (`object`) - Graceful Maintenance Activate (Object)

Elements:
- all_neighbors
- retain_routes
- interfaces
- locations
        - **all_neighbors** (`boolean`) - All Neighbors (Boolean)
        - **retain_routes** (`boolean`) - Retain Routes (Boolean)
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **locations** (`array`) - Locations (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **mpls_activate_interfaces** (`array`) - Mpls Activate Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **as_league_peers** (`array`) - AS League Peers (List - Object)

Elements:
- as_number (required)
        - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
      - **attribute_filter_groups** (`array`) - Attribute Filter Groups (List - Object)

Elements:
- name (required)
- code_ranges
        - **name** (`object`) **(required)** - Name (String, String)
        - **code_ranges** (`array`) - Code Ranges (List - Object)

Elements:
- from (required)
- to (required)
- discard
- treat_as_withdraw
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
          - **discard** (`boolean`) - Discard (Boolean)
          - **treat_as_withdraw** (`boolean`) - Treat AS Withdraw (Boolean)
      - **as_lists** (`array`) - AS Lists (List - Object)

Elements:
- name (required)
- asns
        - **name** (`object`) **(required)** - Name (String, String)
        - **asns** (`array`) - Asns (List - Object)

Elements:
- as_number (required)
          - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **socket_receive_buffer_size** (`object`) - Socket Receive Buffer Size (Integer, String)
      - **socket_receive_buffer_read_size** (`object`) - Socket Receive Buffer Read Size (Integer, String)
      - **socket_send_buffer_size** (`object`) - Socket Send Buffer Size (Integer, String)
      - **socket_send_buffer_write_size** (`object`) - Socket Send Buffer Write Size (Integer, String)
      - **nexthop_mpls_forwarding_ibgp** (`boolean`) - Nexthop Mpls Forwarding Ibgp (Boolean)
      - **nexthop_validation_color_extcomm** (`object`) - Nexthop Validation Color Extcomm (String, String)
      - **nexthop_resolution_allow_default** (`boolean`) - Nexthop Resolution Allow Default (Boolean)
      - **nexthop_srte_metric_disable** (`boolean`) - Nexthop Srte Metric Disable (Boolean)
      - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
      - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
      - **slow_peer_detection_disable** (`boolean`) - Slow Peer Detection Disable (Boolean)
      - **bgp_redistribute_internal** (`boolean`) - BGP Redistribute Internal (Boolean)
      - **bgp_router_id** (`object`) - BGP Router ID (String, String)
      - **bgp_unsafe_ebgp_policy** (`boolean`) - BGP Unsafe Ebgp Policy (Boolean)
      - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
      - **bgp_read_only** (`boolean`) - BGP Read Only (Boolean)
      - **bgp_lpts_secure_binding** (`boolean`) - BGP Lpts Secure Binding (Boolean)
      - **bgp_as_path_loopcheck** (`boolean`) - BGP AS Path Loopcheck (Boolean)
      - **bgp_auto_policy_soft_reset_disable** (`boolean`) - BGP Auto Policy Soft Reset Disable (Boolean)
      - **bgp_bestpath_cost_community_ignore** (`boolean`) - BGP Bestpath Cost Community Ignore (Boolean)
      - **bgp_bestpath_compare_routerid** (`boolean`) - BGP Bestpath Compare Routerid (Boolean)
      - **bgp_bestpath_aigp_ignore** (`boolean`) - BGP Bestpath Aigp Ignore (Boolean)
      - **bgp_bestpath_igp_metric_ignore** (`boolean`) - BGP Bestpath Igp Metric Ignore (Boolean)
      - **bgp_bestpath_igp_metric_sr_policy** (`boolean`) - BGP Bestpath Igp Metric Sr Policy (Boolean)
      - **bgp_bestpath_med_missing_as_worst** (`boolean`) - BGP Bestpath Med Missing AS Worst (Boolean)
      - **bgp_bestpath_med_always** (`boolean`) - BGP Bestpath Med Always (Boolean)
      - **bgp_bestpath_as_path_ignore** (`boolean`) - BGP Bestpath AS Path Ignore (Boolean)
      - **bgp_bestpath_as_path_multipath_relax** (`boolean`) - BGP Bestpath AS Path Multipath Relax (Boolean)
      - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
      - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
      - **bgp_bestpath_sr_policy** (`object`) - BGP Bestpath Sr Policy (String, String)
      - **bgp_cluster_id** (`object`) - BGP Cluster ID (Integer, String, String)
      - **bgp_default_local_preference** (`object`) - BGP Default Local Preference (Integer, String)
      - **bgp_enforce_first_as_disable** (`boolean`) - BGP Enforce First AS Disable (Boolean)
      - **bgp_fast_external_fallover_disable** (`boolean`) - BGP Fast External Fallover Disable (Boolean)
      - **bgp_log_neighbor_changes** (`object`) - BGP Log Neighbor Changes (String, String)
      - **bgp_log_message_disable** (`boolean`) - BGP Log Message Disable (Boolean)
      - **bgp_log_memory_threshold_warning** (`object`) - BGP Log Memory Threshold Warning (Integer, String)
      - **bgp_log_memory_threshold_critical** (`object`) - BGP Log Memory Threshold Critical (Integer, String)
      - **bgp_log_total_paths** (`object`) - BGP Log Total Paths (Integer, String)
      - **bgp_log_total_paths_warn_threshold** (`object`) - BGP Log Total Paths Warn Threshold (Integer, String)
      - **bgp_multipath_use_cluster_list_length** (`boolean`) - BGP Multipath Use Cluster List Length (Boolean)
      - **bgp_multipath_as_path_ignore_onwards** (`boolean`) - BGP Multipath AS Path Ignore Onwards (Boolean)
      - **bgp_confederation_identifier** (`object`) - BGP Confederation Identifier (String, Integer, String)
      - **bgp_confederation_peers** (`array`) - BGP Confederation Peers (List - Object)

Elements:
- as_number (required)
        - **as_number** (`object`) **(required)** - AS Number (String, Integer, String)
      - **bgp_graceful_restart_enable** (`boolean`) - BGP Graceful Restart Enable (Boolean)
      - **bgp_graceful_restart_purge_time** (`object`) - BGP Graceful Restart Purge Time (Integer, String)
      - **bgp_graceful_restart_restart_time** (`object`) - BGP Graceful Restart Restart Time (Integer, String)
      - **bgp_graceful_restart_stalepath_time** (`object`) - BGP Graceful Restart Stalepath Time (Integer, String)
      - **bgp_graceful_restart_graceful_reset** (`boolean`) - BGP Graceful Restart Graceful Reset (Boolean)
      - **bgp_graceful_restart_retain_nbr_routes_disable** (`boolean`) - BGP Graceful Restart Retain Nbr Routes Disable (Boolean)
      - **bgp_install_diversion** (`boolean`) - BGP Install Diversion (Boolean)
      - **bgp_update_delay** (`object`) - BGP Update Delay (Integer, String)
      - **bgp_update_delay_always** (`boolean`) - BGP Update Delay Always (Boolean)
      - **bgp_maximum_neighbor** (`object`) - BGP Maximum Neighbor (Integer, String)
      - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
      - **bgp_origin_as_validation_time** (`object`) - BGP Origin AS Validation Time (Integer, String, String)
      - **timers_bgp_keepalive_interval** (`object`) - Timers BGP Keepalive Interval (Integer, String)
      - **timers_bgp_holddown_zero** (`boolean`) - Timers BGP Holddown Zero (Boolean)
      - **timers_bgp_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers BGP Holddown Zero Minimum Acceptable Zero (Boolean)
      - **timers_bgp_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers BGP Holddown Zero Minimum Acceptable Holdtime (Integer, String)
      - **timers_bgp_holdtime** (`object`) - Timers BGP Holdtime (Integer, String)
      - **timers_bgp_holdtime_minimum_acceptable_holdtime** (`object`) - Timers BGP Holdtime Minimum Acceptable Holdtime (Integer, String)
      - **nsr** (`object`) - Nsr (String, String)
      - **ibgp_policy_out_enforce_modifications** (`boolean`) - Ibgp Policy Out Enforce Modifications (Boolean)
      - **openconfig_rib_telemetry** (`boolean`) - Openconfig Rib Telemetry (Boolean)
      - **update_limit** (`object`) - Update Limit (Integer, String)
      - **update_in_error_handling_basic_ebgp_disable** (`boolean`) - Update In Error Handling Basic Ebgp Disable (Boolean)
      - **update_in_error_handling_basic_ibgp_disable** (`boolean`) - Update In Error Handling Basic Ibgp Disable (Boolean)
      - **update_in_error_handling_extended_ebgp** (`boolean`) - Update In Error Handling Extended Ebgp (Boolean)
      - **update_in_error_handling_extended_ibgp** (`boolean`) - Update In Error Handling Extended Ibgp (Boolean)
      - **update_out_logging** (`boolean`) - Update Out Logging (Boolean)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **rpki_routes** (`array`) - Rpki Routes (List - Object)

Elements:
- prefix (required)
- length (required)
- max_length (required)
- origin_as (requ...
        - **prefix** (`object`) **(required)** - Prefix (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **max_length** (`object`) **(required)** - Max Length (Integer, String)
        - **origin_as** (`object`) **(required)** - Origin AS (Integer, String)
      - **rpki_servers** (`array`) - Rpki Servers (List - Object)

Elements:
- address (required)
- refresh_time
- refresh_time_off
- response_time
- respons...
        - **address** (`object`) **(required)** - Address (String, String)
        - **refresh_time** (`object`) - Refresh Time (Integer, String)
        - **refresh_time_off** (`boolean`) - Refresh Time Off (Boolean)
        - **response_time** (`object`) - Response Time (Integer, String)
        - **response_time_off** (`boolean`) - Response Time Off (Boolean)
        - **purge_time** (`object`) - Purge Time (Integer, String)
        - **username** (`object`) - Username (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **transport_tcp_port** (`object`) - Transport Tcp Port (Integer, String)
        - **transport_ssh_port** (`object`) - Transport SSH Port (Integer, String)
        - **bind_source_interface** (`object`) - Bind Source Interface (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- vpnv4_unicast
- vpnv6_unicast
- vpnv4_multicast
- vpn...
        - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
          - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
          - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
          - **import_from_bridge_domain** (`boolean`) - Import From Bridge Domain (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
          - **permanent_network_route_policy** (`object`) - Permanent Network Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_labeled_unicast** (`boolean`) - Advertise Best External Labeled Unicast (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
          - **advertise_epe_bgp_labeled_unicast** (`boolean`) - Advertise Epe BGP Labeled Unicast (Boolean)
          - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
          - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
          - **allocate_label_route_policy** (`object`) - Allocate Label Route Policy (String, String)
          - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
          - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
          - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
          - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
          - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
          - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
          - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
          - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
          - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
          - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
          - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
          - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
          - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
          - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **label_mode** (`object`) - Label Mode (String, String)
          - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
          - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
          - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
          - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
          - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
          - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
          - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
          - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
          - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
          - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
          - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
          - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
          - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
          - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **match** (`object`) - Match (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **match** (`object`) - Match (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **table_policy** (`object`) - Table Policy (String, String)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
          - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
          - **prefix_ecmp_delay** (`object`) - Prefix Ecmp Delay (Integer, String)
          - **prefix_ecmp_delay_oor_threshold** (`object`) - Prefix Ecmp Delay Oor Threshold (Integer, String)
          - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
          - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
          - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
          - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
          - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
          - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
          - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
          - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
          - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **epe_backup_enable** (`boolean`) - Epe Backup Enable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
          - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
          - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
          - **segment_routing_prefix_sid_map** (`boolean`) - Segment Routing Prefix Sid Map (Boolean)
          - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
            - **locator** (`object`) - Locator (String, String)
            - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
            - **alloc_mode** (`object`) - Alloc Mode (String, String)
            - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
          - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
            - **as_set** (`boolean`) - AS Set (Boolean)
            - **description** (`object`) - Description (String, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **set_tag** (`object`) - Set Tag (Integer, String)
            - **summary_only** (`boolean`) - Summary Only (Boolean)
          - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **backdoor** (`boolean`) - Backdoor (Boolean)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **peer_set_ids** (`array`) - Peer Set Ids (List - Object)

Elements:
- peer_id (required)
- peer_sid_index
            - **peer_id** (`object`) **(required)** - Peer ID (Integer, String)
            - **peer_sid_index** (`object`) - Peer Sid Index (Integer, String)
        - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
          - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
          - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
          - **import_from_bridge_domain** (`boolean`) - Import From Bridge Domain (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
          - **permanent_network_route_policy** (`object`) - Permanent Network Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_labeled_unicast** (`boolean`) - Advertise Best External Labeled Unicast (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
          - **advertise_epe_bgp_labeled_unicast** (`boolean`) - Advertise Epe BGP Labeled Unicast (Boolean)
          - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
          - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
          - **allocate_label_route_policy** (`object`) - Allocate Label Route Policy (String, String)
          - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
          - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
          - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
          - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
          - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
          - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
          - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
          - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
          - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
          - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
          - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
          - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
          - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
          - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **label_mode** (`object`) - Label Mode (String, String)
          - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
          - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
          - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
          - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
          - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
          - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
          - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
          - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
          - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
          - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
          - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
          - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
          - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
          - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **match** (`object`) - Match (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **match** (`object`) - Match (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **table_policy** (`object`) - Table Policy (String, String)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
          - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
          - **prefix_ecmp_delay** (`object`) - Prefix Ecmp Delay (Integer, String)
          - **prefix_ecmp_delay_oor_threshold** (`object`) - Prefix Ecmp Delay Oor Threshold (Integer, String)
          - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
          - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
          - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
          - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
          - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
          - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
          - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
          - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **epe_backup_enable** (`boolean`) - Epe Backup Enable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
          - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
          - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
          - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
            - **locator** (`object`) - Locator (String, String)
            - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
            - **alloc_mode** (`object`) - Alloc Mode (String, String)
            - **alloc_mode_route_policy** (`object`) - Alloc Mode Route Policy (String, String)
          - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **as_confed_set** (`boolean`) - AS Confed Set (Boolean)
            - **as_set** (`boolean`) - AS Set (Boolean)
            - **description** (`object`) - Description (String, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **set_tag** (`object`) - Set Tag (Integer, String)
            - **summary_only** (`boolean`) - Summary Only (Boolean)
          - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **backdoor** (`boolean`) - Backdoor (Boolean)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **peer_set_ids** (`array`) - Peer Set Ids (List - Object)

Elements:
- peer_id (required)
- peer_sid_index
            - **peer_id** (`object`) **(required)** - Peer ID (Integer, String)
            - **peer_sid_index** (`object`) - Peer Sid Index (Integer, String)
        - **vpnv4_unicast** (`object`) - Vpnv4 Unicast (Object)

Elements:
- enable
- vrf_all
- additional_paths_send
- additional_paths_receive
- additional_pat...
          - **enable** (`boolean`) - Enable (Boolean)
          - **vrf_all** (`object`) - VRF All (Object)

Elements:
- segment_routing_srv6
- source_rt_import_policy
- label_mode
- label_mode_route_policy
- rn...
            - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
            - **source_rt_import_policy** (`boolean`) - Source Rt Import Policy (Boolean)
            - **label_mode** (`object`) - Label Mode (String, String)
            - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
            - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
            - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
            - **table_policy** (`object`) - Table Policy (String, String)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **label_mode_per_nexthop_received_label** (`boolean`) - Label Mode Per Nexthop Received Label (Boolean)
          - **label_mode_per_nexthop_received_label_allocate_secondary_label** (`boolean`) - Label Mode Per Nexthop Received Label Allocate Secondary Label (Boolean)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
          - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
          - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
          - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
          - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
          - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
          - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
          - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
            - **locator** (`object`) - Locator (String, String)
            - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
        - **vpnv6_unicast** (`object`) - Vpnv6 Unicast (Object)

Elements:
- enable
- vrf_all
- additional_paths_send
- additional_paths_receive
- additional_pat...
          - **enable** (`boolean`) - Enable (Boolean)
          - **vrf_all** (`object`) - VRF All (Object)

Elements:
- segment_routing_srv6
- source_rt_import_policy
- label_mode
- label_mode_route_policy
- rn...
            - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
            - **source_rt_import_policy** (`boolean`) - Source Rt Import Policy (Boolean)
            - **label_mode** (`object`) - Label Mode (String, String)
            - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
            - **rnh_install_extcomm** (`boolean`) - Rnh Install Extcomm (Boolean)
            - **rnh_install_extcomm_only** (`boolean`) - Rnh Install Extcomm Only (Boolean)
            - **table_policy** (`object`) - Table Policy (String, String)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **label_mode_per_nexthop_received_label** (`boolean`) - Label Mode Per Nexthop Received Label (Boolean)
          - **label_mode_per_nexthop_received_label_allocate_secondary_label** (`boolean`) - Label Mode Per Nexthop Received Label Allocate Secondary Label (Boolean)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
          - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
          - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **update_wait_install** (`boolean`) - Update Wait Install (Boolean)
          - **update_wait_install_delay_startup** (`object`) - Update Wait Install Delay Startup (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
          - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
          - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
          - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
            - **locator** (`object`) - Locator (String, String)
            - **usid_allocation_wide_local_id_block** (`boolean`) - Usid Allocation Wide Local ID Block (Boolean)
        - **vpnv4_multicast** (`object`) - Vpnv4 Multicast (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_adver...
          - **enable** (`boolean`) - Enable (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
        - **vpnv6_multicast** (`object`) - Vpnv6 Multicast (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_adver...
          - **enable** (`boolean`) - Enable (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
        - **l2vpn_evpn** (`object`) - L2Vpn Evpn (Object)

Elements:
- enable
- additional_paths_send
- additional_paths_receive
- additional_paths_advertise_...
          - **enable** (`boolean`) - Enable (Boolean)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
          - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
          - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
          - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
          - **nexthop_trigger_delay_critical** (`object`) - Nexthop Trigger Delay Critical (Integer, String)
          - **nexthop_trigger_delay_non_critical** (`object`) - Nexthop Trigger Delay Non Critical (Integer, String)
          - **retain_local_label** (`object`) - Retain Local Label (Integer, String)
          - **retain_route_target_all** (`boolean`) - Retain Route Target All (Boolean)
          - **retain_route_target_route_policy** (`object`) - Retain Route Target Route Policy (String, String)
          - **bgp_scan_time** (`object`) - BGP Scan Time (Integer, String)
          - **bgp_import_delay_seconds** (`object`) - BGP Import Delay Seconds (Integer, String)
          - **bgp_import_delay_milliseconds** (`object`) - BGP Import Delay Milliseconds (Integer, String)
          - **bgp_label_delay_seconds** (`object`) - BGP Label Delay Seconds (Integer, String)
          - **bgp_label_delay_milliseconds** (`object`) - BGP Label Delay Milliseconds (Integer, String)
          - **bgp_client_to_client_reflection** (`object`) - BGP Client To Client Reflection (Object)

Elements:
- disable
- cluster_ids
            - **disable** (`boolean`) - Disable (Boolean)
            - **cluster_ids** (`array`) - Cluster Ids (List - Object)

Elements:
- id (required)
- disable (required)
          - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
          - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
          - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
          - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
          - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
          - **event_prefix_route_policy** (`object`) - Event Prefix Route Policy (String, String)
          - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
          - **nexthop_resolution_prefix_length_minimum_ipv4** (`object`) - Nexthop Resolution Prefix Length Minimum Ipv4 (Integer, String)
          - **nexthop_resolution_prefix_length_minimum_ipv6** (`object`) - Nexthop Resolution Prefix Length Minimum IPv6 (Integer, String)
          - **update_limit_sub_group_ebgp** (`object`) - Update Limit Sub Group Ebgp (Integer, String)
          - **update_limit_sub_group_ibgp** (`object`) - Update Limit Sub Group Ibgp (Integer, String)
          - **update_limit_address_family** (`object`) - Update Limit Address Family (Integer, String)
          - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
          - **default_martian_check_disable** (`boolean`) - Default Martian Check Disable (Boolean)
      - **neighbor_groups** (`array`) - Neighbor Groups (List - Object)

Elements:
- name (required)
- remote_as
- remote_as_list
- maximum_peers
- as_path_loop...
        - **name** (`object`) **(required)** - Name (String, String)
        - **remote_as** (`object`) - Remote AS (String, Integer, String)
        - **remote_as_list** (`object`) - Remote AS List (String, String)
        - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
        - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
        - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
        - **use_session_group** (`object`) - Use Session Group (String, String)
        - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
        - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
        - **description** (`object`) - Description (String, String)
        - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
        - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
        - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
        - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
        - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
        - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
        - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
        - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
        - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
        - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
        - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
        - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
        - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
        - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
          - **number** (`object`) **(required)** - Number (Integer, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
        - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
        - **local_as** (`object`) - Local AS (String, Integer, String)
        - **local_as_mode** (`object`) - Local AS Mode (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
        - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
        - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
        - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
        - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
        - **dampening** (`object`) - Dampening (String, String)
        - **as_override** (`object`) - AS Override (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
        - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
        - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
        - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
        - **local_address** (`object`) - Local Address (String, String)
        - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
        - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
        - **log_message_in** (`object`) - Log Message In (Integer, String)
        - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
        - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
        - **log_message_out** (`object`) - Log Message Out (Integer, String)
        - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
        - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
        - **update_source** (`object`) - Update Source (String, String)
        - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
        - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
        - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
        - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
        - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
        - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
        - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
        - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
        - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
        - **ttl_security** (`boolean`) - TTL Security (Boolean)
        - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
        - **session_open_mode** (`object`) - Session Open Mode (String, String)
        - **dscp** (`object`) - DSCP (Integer, String, String)
        - **precedence** (`object`) - Precedence (Integer, String, String)
        - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
        - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
        - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
        - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
        - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
        - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
        - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
        - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
        - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
        - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
        - **graceful_restart** (`object`) - Graceful Restart (String, String)
        - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
        - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
        - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
        - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
        - **enforce_first_as** (`object`) - Enforce First AS (String, String)
        - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
        - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
        - **allowas_in** (`object`) - Allowas In (Integer, String)
        - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
        - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
        - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
          - **id** (`object`) **(required)** - ID (Integer, String)
        - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
        - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
        - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
        - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
        - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
        - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
        - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
        - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
        - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
        - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
        - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
        - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
        - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
        - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
        - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
          - **activate** (`boolean`) - Activate (Boolean)
          - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
          - **local_preference** (`object`) - Local Preference (Integer, String)
          - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
          - **as_prepends** (`object`) - AS Prepends (Integer, String)
          - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
          - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
          - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
          - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
          - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
          - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
        - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
          - **name** (`object`) **(required)** - Name (String, String)
          - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
          - **weight** (`object`) - Weight (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **use_af_group** (`object`) - Use Af Group (String, String)
          - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
          - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
          - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
          - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
          - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
          - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
          - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
          - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
          - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
          - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
          - **route_policy_in** (`object`) - Route Policy In (String, String)
          - **route_policy_out** (`object`) - Route Policy Out (String, String)
          - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
          - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
          - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
          - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
          - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
          - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
          - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
          - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
          - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
          - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
          - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
          - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
          - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
          - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
          - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
          - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
          - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
          - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
          - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
          - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
          - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
          - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
          - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
          - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
          - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
          - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
          - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
          - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
          - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
          - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
          - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
          - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
          - **allowas_in** (`object`) - Allowas In (Integer, String)
          - **site_of_origin** (`object`) - Site Of Origin (String, String)
          - **as_override** (`boolean`) - AS Override (Boolean)
          - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
          - **aigp** (`boolean`) - Aigp (Boolean)
          - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
          - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
          - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
          - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
          - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
          - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
          - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
          - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
          - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
          - **accept_own** (`boolean`) - Accept Own (Boolean)
          - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
          - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
          - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
          - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
          - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
          - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
          - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
      - **session_groups** (`array`) - Session Groups (List - Object)

Elements:
- name (required)
- remote_as
- remote_as_list
- maximum_peers
- send_communit...
        - **name** (`object`) **(required)** - Name (String, String)
        - **remote_as** (`object`) - Remote AS (String, Integer, String)
        - **remote_as_list** (`object`) - Remote AS List (String, String)
        - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
        - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
        - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
        - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
        - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
        - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
        - **dampening** (`object`) - Dampening (String, String)
        - **as_override** (`object`) - AS Override (String, String)
        - **use_session_group** (`object`) - Use Session Group (String, String)
        - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
        - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
        - **description** (`object`) - Description (String, String)
        - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
        - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
        - **internal_vpn_client** (`boolean`) - Internal VPN Client (Boolean)
        - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
        - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
        - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
        - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
        - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
        - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
        - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
        - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
        - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
          - **number** (`object`) **(required)** - Number (Integer, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
        - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
        - **local_as** (`object`) - Local AS (String, Integer, String)
        - **local_as_mode** (`object`) - Local AS Mode (String, String)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`object`) - Password (String, String)
        - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
        - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
        - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
        - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
        - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
        - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
        - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
        - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
        - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
        - **local_address** (`object`) - Local Address (String, String)
        - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
        - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
        - **log_message_in** (`object`) - Log Message In (Integer, String)
        - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
        - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
        - **log_message_out** (`object`) - Log Message Out (Integer, String)
        - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
        - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
        - **update_source** (`object`) - Update Source (String, String)
        - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
        - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
        - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
        - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
        - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
        - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
        - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
        - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
        - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
        - **ttl_security** (`boolean`) - TTL Security (Boolean)
        - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
        - **session_open_mode** (`object`) - Session Open Mode (String, String)
        - **dscp** (`object`) - DSCP (Integer, String, String)
        - **precedence** (`object`) - Precedence (Integer, String, String)
        - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
        - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
        - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
        - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
        - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
        - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
        - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
        - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
        - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
        - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
        - **graceful_restart** (`object`) - Graceful Restart (String, String)
        - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
        - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
        - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
        - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
        - **enforce_first_as** (`object`) - Enforce First AS (String, String)
        - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
        - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
        - **allowas_in** (`object`) - Allowas In (Integer, String)
        - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
        - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
        - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
          - **id** (`object`) **(required)** - ID (Integer, String)
        - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
        - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
        - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
        - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
        - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
        - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
        - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
        - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
        - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
        - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
        - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
        - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
      - **af_groups** (`array`) - Af Groups (List - Object)

Elements:
- name (required)
- address_family
        - **name** (`object`) **(required)** - Name (String, String)
        - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
          - **name** (`object`) **(required)** - Name (String, String)
          - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
          - **weight** (`object`) - Weight (Integer, String)
          - **multipath** (`boolean`) - Multipath (Boolean)
          - **use_af_group** (`object`) - Use Af Group (String, String)
          - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
          - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
          - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
          - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
          - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
          - **default_originate** (`boolean`) - Default Originate (Boolean)
          - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
          - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
          - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
          - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
          - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
          - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
          - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
          - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
          - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
          - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
          - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
          - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
          - **route_policy_in** (`object`) - Route Policy In (String, String)
          - **route_policy_out** (`object`) - Route Policy Out (String, String)
          - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
          - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
          - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
          - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
          - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
          - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
          - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
          - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
          - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
          - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
          - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
          - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
          - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
          - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
          - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
          - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
          - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
          - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
          - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
          - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
          - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
          - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
          - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
          - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
          - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
          - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
          - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
          - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
          - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
          - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
          - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
          - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
          - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
          - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
          - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
          - **allowas_in** (`object`) - Allowas In (Integer, String)
          - **site_of_origin** (`object`) - Site Of Origin (String, String)
          - **as_override** (`boolean`) - AS Override (Boolean)
          - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
          - **aigp** (`boolean`) - Aigp (Boolean)
          - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
          - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
          - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
          - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
          - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
          - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
          - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
          - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
          - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
          - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
          - **accept_own** (`boolean`) - Accept Own (Boolean)
          - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
          - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
          - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
          - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
          - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
          - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
          - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- mpls_activate_interfaces
- default_information_originate
- default_m...
        - **name** (`object`) **(required)** - Name (String, String)
        - **mpls_activate_interfaces** (`array`) - Mpls Activate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
        - **default_metric** (`object`) - Default Metric (Integer, String)
        - **socket_receive_buffer_size** (`object`) - Socket Receive Buffer Size (Integer, String)
        - **socket_receive_buffer_read_size** (`object`) - Socket Receive Buffer Read Size (Integer, String)
        - **socket_send_buffer_size** (`object`) - Socket Send Buffer Size (Integer, String)
        - **socket_send_buffer_write_size** (`object`) - Socket Send Buffer Write Size (Integer, String)
        - **nexthop_mpls_forwarding_ibgp** (`boolean`) - Nexthop Mpls Forwarding Ibgp (Boolean)
        - **nexthop_resolution_allow_default** (`boolean`) - Nexthop Resolution Allow Default (Boolean)
        - **timers_bgp_keepalive_interval** (`object`) - Timers BGP Keepalive Interval (Integer, String)
        - **timers_bgp_holddown_zero** (`boolean`) - Timers BGP Holddown Zero (Boolean)
        - **timers_bgp_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers BGP Holddown Zero Minimum Acceptable Zero (Boolean)
        - **timers_bgp_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers BGP Holddown Zero Minimum Acceptable Holdtime (Integer, String)
        - **timers_bgp_holdtime** (`object`) - Timers BGP Holdtime (Integer, String)
        - **timers_bgp_holdtime_minimum_acceptable_holdtime** (`object`) - Timers BGP Holdtime Minimum Acceptable Holdtime (Integer, String)
        - **bgp_redistribute_internal** (`boolean`) - BGP Redistribute Internal (Boolean)
        - **bgp_router_id** (`object`) - BGP Router ID (String, String)
        - **bgp_unsafe_ebgp_policy** (`boolean`) - BGP Unsafe Ebgp Policy (Boolean)
        - **bgp_auto_policy_soft_reset_disable** (`boolean`) - BGP Auto Policy Soft Reset Disable (Boolean)
        - **bgp_bestpath_cost_community_ignore** (`boolean`) - BGP Bestpath Cost Community Ignore (Boolean)
        - **bgp_bestpath_compare_routerid** (`boolean`) - BGP Bestpath Compare Routerid (Boolean)
        - **bgp_bestpath_aigp_ignore** (`boolean`) - BGP Bestpath Aigp Ignore (Boolean)
        - **bgp_bestpath_igp_metric_ignore** (`boolean`) - BGP Bestpath Igp Metric Ignore (Boolean)
        - **bgp_bestpath_med_missing_as_worst** (`boolean`) - BGP Bestpath Med Missing AS Worst (Boolean)
        - **bgp_bestpath_med_always** (`boolean`) - BGP Bestpath Med Always (Boolean)
        - **bgp_bestpath_as_path_ignore** (`boolean`) - BGP Bestpath AS Path Ignore (Boolean)
        - **bgp_bestpath_as_path_multipath_relax** (`boolean`) - BGP Bestpath AS Path Multipath Relax (Boolean)
        - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
        - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
        - **bgp_bestpath_sr_policy** (`object`) - BGP Bestpath Sr Policy (String, String)
        - **bgp_default_local_preference** (`object`) - BGP Default Local Preference (Integer, String)
        - **bgp_enforce_first_as_disable** (`boolean`) - BGP Enforce First AS Disable (Boolean)
        - **bgp_fast_external_fallover_disable** (`boolean`) - BGP Fast External Fallover Disable (Boolean)
        - **bgp_log_neighbor_changes** (`object`) - BGP Log Neighbor Changes (String, String)
        - **bgp_log_message_disable** (`boolean`) - BGP Log Message Disable (Boolean)
        - **bgp_multipath_use_cluster_list_length** (`boolean`) - BGP Multipath Use Cluster List Length (Boolean)
        - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
        - **bgp_origin_as_validation_time** (`object`) - BGP Origin AS Validation Time (Integer, String, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **rd** (`object`) **(required)** - Rd (String, String)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- remote_as
- maximum_peers
- remote_as_list
- as_path_loopche...
          - **address** (`object`) **(required)** - Address (String, String)
          - **remote_as** (`object`) - Remote AS (String, Integer, String)
          - **maximum_peers** (`object`) - Maximum Peers (Integer, String)
          - **remote_as_list** (`object`) - Remote AS List (String, String)
          - **as_path_loopcheck_out** (`object`) - AS Path Loopcheck Out (String, String)
          - **use_neighbor_group** (`object`) - Use Neighbor Group (String, String)
          - **use_session_group** (`object`) - Use Session Group (String, String)
          - **advertisement_interval_seconds** (`object`) - Advertisement Interval Seconds (Integer, String)
          - **advertisement_interval_milliseconds** (`object`) - Advertisement Interval Milliseconds (Integer, String)
          - **description** (`object`) - Description (String, String)
          - **ignore_connected_check** (`boolean`) - Ignore Connected Check (Boolean)
          - **ignore_connected_check_inheritance_disable** (`boolean`) - Ignore Connected Check Inheritance Disable (Boolean)
          - **ebgp_multihop_maximum_hop_count** (`object`) - Ebgp Multihop Maximum Hop Count (Integer, String)
          - **ebgp_multihop_mpls** (`boolean`) - Ebgp Multihop Mpls (Boolean)
          - **tcp_mss** (`object`) - Tcp Mss (Integer, String)
          - **tcp_mss_inheritance_disable** (`boolean`) - Tcp Mss Inheritance Disable (Boolean)
          - **tcp_mtu_discovery** (`boolean`) - Tcp MTU Discovery (Boolean)
          - **tcp_mtu_discovery_inheritance_disable** (`boolean`) - Tcp MTU Discovery Inheritance Disable (Boolean)
          - **tcp_ip_only_preferred** (`boolean`) - Tcp IP Only Preferred (Boolean)
          - **tcp_ip_only_preferred_inheritance_disable** (`boolean`) - Tcp IP Only Preferred Inheritance Disable (Boolean)
          - **bmp_activate_servers** (`array`) - Bmp Activate Servers (List - Object)

Elements:
- number (required)
            - **number** (`object`) **(required)** - Number (Integer, String)
          - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
          - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
          - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **keychain_inheritance_disable** (`boolean`) - Keychain Inheritance Disable (Boolean)
          - **local_as_inheritance_disable** (`boolean`) - Local AS Inheritance Disable (Boolean)
          - **local_as** (`object`) - Local AS (String, Integer, String)
          - **local_as_mode** (`object`) - Local AS Mode (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
          - **password_inheritance_disable** (`boolean`) - Password Inheritance Disable (Boolean)
          - **receive_buffer_size** (`object`) - Receive Buffer Size (Integer, String)
          - **receive_buffer_read_size** (`object`) - Receive Buffer Read Size (Integer, String)
          - **send_buffer_size** (`object`) - Send Buffer Size (Integer, String)
          - **send_buffer_write_size** (`object`) - Send Buffer Write Size (Integer, String)
          - **fast_fallover** (`boolean`) - Fast Fallover (Boolean)
          - **fast_fallover_inheritance_disable** (`boolean`) - Fast Fallover Inheritance Disable (Boolean)
          - **shutdown** (`boolean`) - Shutdown (Boolean)
          - **timers_keepalive_interval** (`object`) - Timers Keepalive Interval (Integer, String)
          - **timers_holddown_zero** (`boolean`) - Timers Holddown Zero (Boolean)
          - **timers_holddown_zero_minimum_acceptable_zero** (`boolean`) - Timers Holddown Zero Minimum Acceptable Zero (Boolean)
          - **timers_holddown_zero_minimum_acceptable_holdtime** (`object`) - Timers Holddown Zero Minimum Acceptable Holdtime (Integer, String)
          - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
          - **timers_holdtime_minimum_acceptable_holdtime** (`object`) - Timers Holdtime Minimum Acceptable Holdtime (Integer, String)
          - **local_address** (`object`) - Local Address (String, String)
          - **local_address_inheritance_disable** (`boolean`) - Local Address Inheritance Disable (Boolean)
          - **log_neighbor_changes** (`object`) - Log Neighbor Changes (String, String)
          - **log_message_in** (`object`) - Log Message In (Integer, String)
          - **log_message_in_disable** (`boolean`) - Log Message In Disable (Boolean)
          - **log_message_in_inheritance_disable** (`boolean`) - Log Message In Inheritance Disable (Boolean)
          - **log_message_out** (`object`) - Log Message Out (Integer, String)
          - **log_message_out_disable** (`boolean`) - Log Message Out Disable (Boolean)
          - **log_message_out_inheritance_disable** (`boolean`) - Log Message Out Inheritance Disable (Boolean)
          - **update_source** (`object`) - Update Source (String, String)
          - **local_address_subnet_prefix** (`object`) - Local Address Subnet Prefix (String, String)
          - **local_address_subnet_length** (`object`) - Local Address Subnet Length (Integer, String)
          - **dmz_link_bandwidth** (`boolean`) - Dmz Link Bandwidth (Boolean)
          - **dmz_link_bandwidth_inheritance_disable** (`boolean`) - Dmz Link Bandwidth Inheritance Disable (Boolean)
          - **ebgp_recv_extcommunity_dmz** (`boolean`) - Ebgp Recv Extcommunity Dmz (Boolean)
          - **ebgp_recv_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Recv Extcommunity Dmz Inheritance Disable (Boolean)
          - **ebgp_send_extcommunity_dmz** (`boolean`) - Ebgp Send Extcommunity Dmz (Boolean)
          - **ebgp_send_extcommunity_dmz_cumulative** (`boolean`) - Ebgp Send Extcommunity Dmz Cumulative (Boolean)
          - **ebgp_send_extcommunity_dmz_inheritance_disable** (`boolean`) - Ebgp Send Extcommunity Dmz Inheritance Disable (Boolean)
          - **ttl_security** (`boolean`) - TTL Security (Boolean)
          - **ttl_security_inheritance_disable** (`boolean`) - TTL Security Inheritance Disable (Boolean)
          - **session_open_mode** (`object`) - Session Open Mode (String, String)
          - **dscp** (`object`) - DSCP (Integer, String, String)
          - **precedence** (`object`) - Precedence (Integer, String, String)
          - **capability_additional_paths_send** (`boolean`) - Capability Additional Paths Send (Boolean)
          - **capability_additional_paths_send_disable** (`boolean`) - Capability Additional Paths Send Disable (Boolean)
          - **capability_additional_paths_receive** (`boolean`) - Capability Additional Paths Receive (Boolean)
          - **capability_additional_paths_receive_disable** (`boolean`) - Capability Additional Paths Receive Disable (Boolean)
          - **capability_suppress_all** (`boolean`) - Capability Suppress All (Boolean)
          - **capability_suppress_all_inheritance_disable** (`boolean`) - Capability Suppress All Inheritance Disable (Boolean)
          - **capability_suppress_extended_nexthop_encoding** (`boolean`) - Capability Suppress Extended Nexthop Encoding (Boolean)
          - **capability_suppress_extended_nexthop_encoding_inheritance_disable** (`boolean`) - Capability Suppress Extended Nexthop Encoding Inheritance Disable (Boolean)
          - **capability_suppress_four_byte_as** (`boolean`) - Capability Suppress Four Byte AS (Boolean)
          - **capability_suppress_four_byte_as_inheritance_disable** (`boolean`) - Capability Suppress Four Byte AS Inheritance Disable (Boolean)
          - **graceful_restart** (`object`) - Graceful Restart (String, String)
          - **graceful_restart_helper_only** (`boolean`) - Graceful Restart Helper Only (Boolean)
          - **graceful_restart_helper_only_inheritance_disable** (`boolean`) - Graceful Restart Helper Only Inheritance Disable (Boolean)
          - **graceful_restart_restart_time** (`object`) - Graceful Restart Restart Time (Integer, String)
          - **graceful_restart_stalepath_time** (`object`) - Graceful Restart Stalepath Time (Integer, String)
          - **enforce_first_as** (`object`) - Enforce First AS (String, String)
          - **cluster_id** (`object`) - Cluster ID (Integer, String, String)
          - **idle_watch_time** (`object`) - Idle Watch Time (Integer, String)
          - **allowas_in** (`object`) - Allowas In (Integer, String)
          - **egress_engineering** (`boolean`) - Egress Engineering (Boolean)
          - **egress_engineering_inheritance_disable** (`boolean`) - Egress Engineering Inheritance Disable (Boolean)
          - **evpn_link_bandwidth** (`boolean`) - Evpn Link Bandwidth (Boolean)
          - **evpn_link_bandwidth_per_path_number** (`object`) - Evpn Link Bandwidth Per Path Number (Integer, String)
          - **evpn_link_bandwidth_inheritance_disable** (`boolean`) - Evpn Link Bandwidth Inheritance Disable (Boolean)
          - **peer_sets** (`array`) - Peer Sets (List - Object)

Elements:
- id (required)
            - **id** (`object`) **(required)** - ID (Integer, String)
          - **peer_node_sid_index** (`object`) - Peer Node Sid Index (Integer, String)
          - **ao_key_chain** (`object`) - Ao Key Chain (String, String)
          - **ao_key_chain_include_tcp_options** (`object`) - Ao Key Chain Include Tcp Options (String, String)
          - **ao_key_chain_accept_mismatch** (`boolean`) - Ao Key Chain Accept Mismatch (Boolean)
          - **ao_inheritance_disable** (`boolean`) - Ao Inheritance Disable (Boolean)
          - **dampening** (`object`) - Dampening (String, String)
          - **as_override** (`object`) - AS Override (String, String)
          - **default_policy_action_in** (`object`) - Default Policy Action In (String, String)
          - **default_policy_action_out** (`object`) - Default Policy Action Out (String, String)
          - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
          - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
          - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
          - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
          - **update_in_filtering_message_buffers** (`object`) - Update In Filtering Message Buffers (Integer, String)
          - **update_in_filtering_message_buffers_type** (`object`) - Update In Filtering Message Buffers Type (String, String)
          - **update_in_filtering_logging_disable** (`boolean`) - Update In Filtering Logging Disable (Boolean)
          - **update_in_filtering_attribute_filter_group** (`object`) - Update In Filtering Attribute Filter Group (String, String)
          - **update_in_labeled_unicast_equivalent** (`boolean`) - Update In Labeled Unicast Equivalent (Boolean)
          - **update_in_labeled_unicast_equivalent_inheritance_disable** (`boolean`) - Update In Labeled Unicast Equivalent Inheritance Disable (Boolean)
          - **update_in_error_handling_avoid_reset** (`object`) - Update In Error Handling Avoid Reset (String, String)
          - **update_in_error_handling_treat_as_withdraw** (`object`) - Update In Error Handling Treat AS Withdraw (String, String)
          - **graceful_maintenance** (`object`) - Graceful Maintenance (Object)

Elements:
- activate
- activate_inheritance_disable
- local_preference
- local_preference...
            - **activate** (`boolean`) - Activate (Boolean)
            - **activate_inheritance_disable** (`boolean`) - Activate Inheritance Disable (Boolean)
            - **local_preference** (`object`) - Local Preference (Integer, String)
            - **local_preference_inheritance_disable** (`boolean`) - Local Preference Inheritance Disable (Boolean)
            - **as_prepends** (`object`) - AS Prepends (Integer, String)
            - **as_prepends_inheritance_disable** (`boolean`) - AS Prepends Inheritance Disable (Boolean)
            - **bandwidth_aware_percentage_threshold** (`object`) - Bandwidth Aware Percentage Threshold (Integer, String)
            - **bandwidth_aware_percentage_threshold_high** (`object`) - Bandwidth Aware Percentage Threshold High (Integer, String)
            - **bandwidth_aware_bandwidth_threshold** (`object`) - Bandwidth Aware Bandwidth Threshold (Integer, String)
            - **bandwidth_aware_bandwidth_threshold_high** (`object`) - Bandwidth Aware Bandwidth Threshold High (Integer, String)
            - **bandwidth_aware_inheritance_disable** (`boolean`) - Bandwidth Aware Inheritance Disable (Boolean)
          - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- encapsulation_type
- weight
- multipath
- use_af_group
- c...
            - **name** (`object`) **(required)** - Name (String, String)
            - **encapsulation_type** (`object`) - Encapsulation Type (String, String)
            - **weight** (`object`) - Weight (Integer, String)
            - **multipath** (`boolean`) - Multipath (Boolean)
            - **use_af_group** (`object`) - Use Af Group (String, String)
            - **capability_orf_prefix** (`object`) - Capability Orf Prefix (String, String)
            - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
            - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
            - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
            - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
            - **default_originate** (`boolean`) - Default Originate (Boolean)
            - **default_originate_route_policy** (`object`) - Default Originate Route Policy (String, String)
            - **default_originate_inheritance_disable** (`boolean`) - Default Originate Inheritance Disable (Boolean)
            - **maximum_prefix_limit** (`object`) - Maximum Prefix Limit (Integer, String)
            - **maximum_prefix_threshold** (`object`) - Maximum Prefix Threshold (Integer, String)
            - **maximum_prefix_restart** (`object`) - Maximum Prefix Restart (Integer, String)
            - **maximum_prefix_discard_extra_paths** (`boolean`) - Maximum Prefix Discard Extra Paths (Boolean)
            - **maximum_prefix_warning_only** (`boolean`) - Maximum Prefix Warning Only (Boolean)
            - **next_hop_self** (`boolean`) - Next Hop Self (Boolean)
            - **next_hop_self_inheritance_disable** (`boolean`) - Next Hop Self Inheritance Disable (Boolean)
            - **next_hop_unchanged** (`boolean`) - Next Hop Unchanged (Boolean)
            - **next_hop_unchanged_multipath** (`boolean`) - Next Hop Unchanged Multipath (Boolean)
            - **next_hop_unchanged_inheritance_disable** (`boolean`) - Next Hop Unchanged Inheritance Disable (Boolean)
            - **route_policy_in** (`object`) - Route Policy In (String, String)
            - **route_policy_out** (`object`) - Route Policy Out (String, String)
            - **orf_route_policy** (`object`) - Orf Route Policy (String, String)
            - **cluster_id_allow_equal** (`boolean`) - Cluster ID Allow Equal (Boolean)
            - **cluster_id_allow_equal_disable** (`boolean`) - Cluster ID Allow Equal Disable (Boolean)
            - **replace_private_as** (`boolean`) - Replace Private AS (Boolean)
            - **replace_private_as_internal** (`boolean`) - Replace Private AS Internal (Boolean)
            - **remove_private_as_inbound** (`boolean`) - Remove Private AS Inbound (Boolean)
            - **remove_private_as_inbound_entire_aspath** (`boolean`) - Remove Private AS Inbound Entire ASpath (Boolean)
            - **remove_private_as_inbound_inheritance_disable** (`boolean`) - Remove Private AS Inbound Inheritance Disable (Boolean)
            - **remove_private_as** (`boolean`) - Remove Private AS (Boolean)
            - **remove_private_as_entire_aspath** (`boolean`) - Remove Private AS Entire ASpath (Boolean)
            - **remove_private_as_internal** (`boolean`) - Remove Private AS Internal (Boolean)
            - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
            - **route_reflector_client_inheritance_disable** (`boolean`) - Route Reflector Client Inheritance Disable (Boolean)
            - **send_community_ebgp** (`boolean`) - Send Community Ebgp (Boolean)
            - **send_community_ebgp_inheritance_disable** (`boolean`) - Send Community Ebgp Inheritance Disable (Boolean)
            - **send_community_gshut_ebgp** (`boolean`) - Send Community Gshut Ebgp (Boolean)
            - **send_community_gshut_ebgp_inheritance_disable** (`boolean`) - Send Community Gshut Ebgp Inheritance Disable (Boolean)
            - **send_extended_community_ebgp** (`boolean`) - Send Extended Community Ebgp (Boolean)
            - **send_extended_community_ebgp_inheritance_disable** (`boolean`) - Send Extended Community Ebgp Inheritance Disable (Boolean)
            - **soft_reconfiguration_inbound** (`boolean`) - Soft Reconfiguration Inbound (Boolean)
            - **soft_reconfiguration_inbound_always** (`boolean`) - Soft Reconfiguration Inbound Always (Boolean)
            - **update_out_originator_loopcheck** (`boolean`) - Update Out Originator Loopcheck (Boolean)
            - **update_out_originator_loopcheck_disable** (`boolean`) - Update Out Originator Loopcheck Disable (Boolean)
            - **advertise_vpnv4_unicast** (`boolean`) - Advertise Vpnv4 Unicast (Boolean)
            - **advertise_vpnv4_unicast_re_originated** (`boolean`) - Advertise Vpnv4 Unicast Re Originated (Boolean)
            - **advertise_vpnv4_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv4 Unicast Re Originated Stitching Rt (Boolean)
            - **advertise_vpnv6_unicast** (`boolean`) - Advertise Vpnv6 Unicast (Boolean)
            - **advertise_vpnv6_unicast_re_originated** (`boolean`) - Advertise Vpnv6 Unicast Re Originated (Boolean)
            - **advertise_vpnv6_unicast_re_originated_stitching_rt** (`boolean`) - Advertise Vpnv6 Unicast Re Originated Stitching Rt (Boolean)
            - **advertise_l2vpn_evpn_re_originated** (`boolean`) - Advertise L2Vpn Evpn Re Originated (Boolean)
            - **advertise_l2vpn_evpn_re_originated_stitching_rt** (`boolean`) - Advertise L2Vpn Evpn Re Originated Stitching Rt (Boolean)
            - **segment_routing_srv6_prefix_sid_type4** (`boolean`) - Segment Routing Srv6 Prefix Sid Type4 (Boolean)
            - **import_stitching_rt** (`boolean`) - Import Stitching Rt (Boolean)
            - **import_stitching_rt_re_originate** (`boolean`) - Import Stitching Rt Re Originate (Boolean)
            - **import_stitching_rt_re_originate_stitching_rt** (`boolean`) - Import Stitching Rt Re Originate Stitching Rt (Boolean)
            - **import_re_originate** (`boolean`) - Import Re Originate (Boolean)
            - **allowas_in** (`object`) - Allowas In (Integer, String)
            - **site_of_origin** (`object`) - Site Of Origin (String, String)
            - **as_override** (`boolean`) - AS Override (Boolean)
            - **as_override_inheritance_disable** (`boolean`) - AS Override Inheritance Disable (Boolean)
            - **aigp** (`boolean`) - Aigp (Boolean)
            - **aigp_disable** (`boolean`) - Aigp Disable (Boolean)
            - **aigp_send_med** (`boolean`) - Aigp Send Med (Boolean)
            - **aigp_send_med_disable** (`boolean`) - Aigp Send Med Disable (Boolean)
            - **aigp_send_cost_community_disable** (`boolean`) - Aigp Send Cost Community Disable (Boolean)
            - **aigp_send_cost_community_id** (`object`) - Aigp Send Cost Community ID (Integer, String)
            - **aigp_send_cost_community_id_poi_igp_cost** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost (Boolean)
            - **aigp_send_cost_community_id_poi_igp_cost_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Igp Cost Transitive (Boolean)
            - **aigp_send_cost_community_id_poi_pre_bestpath** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath (Boolean)
            - **aigp_send_cost_community_id_poi_pre_bestpath_transitive** (`boolean`) - Aigp Send Cost Community ID Poi Pre Bestpath Transitive (Boolean)
            - **send_multicast_attributes** (`boolean`) - Send Multicast Attributes (Boolean)
            - **send_multicast_attributes_disable** (`boolean`) - Send Multicast Attributes Disable (Boolean)
            - **accept_own** (`boolean`) - Accept Own (Boolean)
            - **accept_own_inheritance_disable** (`boolean`) - Accept Own Inheritance Disable (Boolean)
            - **slow_peer_dynamic** (`boolean`) - Slow Peer Dynamic (Boolean)
            - **slow_peer_dynamic_threshold** (`object`) - Slow Peer Dynamic Threshold (Integer, String)
            - **slow_peer_dynamic_disable** (`boolean`) - Slow Peer Dynamic Disable (Boolean)
            - **slow_peer_static** (`boolean`) - Slow Peer Static (Boolean)
            - **origin_as_validation_disable** (`boolean`) - Origin AS Validation Disable (Boolean)
            - **bestpath_origin_as_allow_invalid** (`boolean`) - Bestpath Origin AS Allow Invalid (Boolean)
        - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
          - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
            - **enable** (`boolean`) - Enable (Boolean)
            - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
            - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
            - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
            - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
            - **allow_vpn_default_originate** (`boolean`) - Allow VPN Default Originate (Boolean)
            - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
            - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
            - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
            - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
            - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
            - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
            - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
            - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
            - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
            - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
            - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
            - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
            - **allocate_label_route_policy_name** (`object`) - Allocate Label Route Policy Name (String, String)
            - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
            - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
            - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
            - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
            - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
            - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
            - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
            - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
            - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
            - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
            - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
            - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
            - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
            - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
            - **label_mode** (`object`) - Label Mode (String, String)
            - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
            - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
            - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
            - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
            - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
            - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
            - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
            - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
            - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
            - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
            - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
            - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
            - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
            - **table_policy** (`object`) - Table Policy (String, String)
            - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
            - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
            - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
            - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
            - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
            - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
            - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
            - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
            - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
            - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
            - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
            - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
            - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
            - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
            - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
            - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_loc...
            - **enable** (`boolean`) - Enable (Boolean)
            - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
            - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
            - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
            - **bgp_attribute_download** (`boolean`) - BGP Attribute Download (Boolean)
            - **allow_vpn_default_originate** (`boolean`) - Allow VPN Default Originate (Boolean)
            - **additional_paths_send** (`boolean`) - Additional Paths Send (Boolean)
            - **additional_paths_send_disable** (`boolean`) - Additional Paths Send Disable (Boolean)
            - **additional_paths_receive** (`boolean`) - Additional Paths Receive (Boolean)
            - **additional_paths_receive_disable** (`boolean`) - Additional Paths Receive Disable (Boolean)
            - **additional_paths_advertise_limit** (`object`) - Additional Paths Advertise Limit (Integer, String)
            - **additional_paths_selection_route_policy** (`object`) - Additional Paths Selection Route Policy (String, String)
            - **additional_paths_selection_disable** (`boolean`) - Additional Paths Selection Disable (Boolean)
            - **advertise_best_external** (`boolean`) - Advertise Best External (Boolean)
            - **advertise_best_external_disable** (`boolean`) - Advertise Best External Disable (Boolean)
            - **advertise_local_labeled_route_safi_unicast** (`object`) - Advertise Local Labeled Route Safi Unicast (String, String)
            - **allocate_label_all** (`boolean`) - Allocate Label All (Boolean)
            - **allocate_label_all_unlabeled_path** (`boolean`) - Allocate Label All Unlabeled Path (Boolean)
            - **allocate_label_route_policy_name** (`object`) - Allocate Label Route Policy Name (String, String)
            - **allocate_label_route_policy_unlabeled_path** (`boolean`) - Allocate Label Route Policy Unlabeled Path (Boolean)
            - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
            - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
            - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
            - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
            - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
            - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
            - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
            - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
            - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
            - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
            - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
            - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
            - **maximum_paths_unique_nexthop_check_disable** (`boolean`) - Maximum Paths Unique Nexthop Check Disable (Boolean)
            - **label_mode** (`object`) - Label Mode (String, String)
            - **label_mode_route_policy** (`object`) - Label Mode Route Policy (String, String)
            - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
            - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
            - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
            - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
            - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
            - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
            - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
            - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
            - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
            - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
            - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
            - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
            - **table_policy** (`object`) - Table Policy (String, String)
            - **bgp_origin_as_validation_enable** (`boolean`) - BGP Origin AS Validation Enable (Boolean)
            - **bgp_origin_as_validation_signal_ibgp** (`boolean`) - BGP Origin AS Validation Signal Ibgp (Boolean)
            - **bgp_bestpath_origin_as_use_validity** (`boolean`) - BGP Bestpath Origin AS Use Validity (Boolean)
            - **bgp_bestpath_origin_as_allow_invalid** (`boolean`) - BGP Bestpath Origin AS Allow Invalid (Boolean)
            - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
            - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
            - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
            - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
            - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
            - **dynamic_med_interval** (`object`) - Dynamic Med Interval (Integer, String)
            - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
            - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
            - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
            - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
            - **segment_routing_srv6** (`object`) - Segment Routing Srv6 (Object)

Elements:
- locator
- usid_allocation_wide_local_id_block
- alloc_mode
- alloc_mode_route...
            - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_l...
            - **enable** (`boolean`) - Enable (Boolean)
            - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
            - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
            - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
            - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
            - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
            - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
            - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
            - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
            - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
            - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
            - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
            - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
            - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
            - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
            - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
            - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
            - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
            - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
            - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
            - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
            - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
            - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
            - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
            - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
            - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
            - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
            - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
            - **table_policy** (`object`) - Table Policy (String, String)
            - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
            - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
            - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
            - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
            - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
            - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
            - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
            - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
            - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
            - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
          - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- enable
- distance_bgp_external_route
- distance_bgp_internal_route
- distance_bgp_l...
            - **enable** (`boolean`) - Enable (Boolean)
            - **distance_bgp_external_route** (`object`) - Distance BGP External Route (Integer, String)
            - **distance_bgp_internal_route** (`object`) - Distance BGP Internal Route (Integer, String)
            - **distance_bgp_local_route** (`object`) - Distance BGP Local Route (Integer, String)
            - **maximum_paths_ebgp_multipath** (`object`) - Maximum Paths Ebgp Multipath (Integer, String)
            - **maximum_paths_ebgp_selective** (`boolean`) - Maximum Paths Ebgp Selective (Boolean)
            - **maximum_paths_ebgp_route_policy** (`object`) - Maximum Paths Ebgp Route Policy (String, String)
            - **maximum_paths_ibgp_multipath** (`object`) - Maximum Paths Ibgp Multipath (Integer, String)
            - **maximum_paths_ibgp_unequal_cost** (`boolean`) - Maximum Paths Ibgp Unequal Cost (Boolean)
            - **maximum_paths_ibgp_unequal_cost_deterministic** (`boolean`) - Maximum Paths Ibgp Unequal Cost Deterministic (Boolean)
            - **maximum_paths_ibgp_selective** (`boolean`) - Maximum Paths Ibgp Selective (Boolean)
            - **maximum_paths_ibgp_route_policy** (`object`) - Maximum Paths Ibgp Route Policy (String, String)
            - **maximum_paths_eibgp_multipath** (`object`) - Maximum Paths Eibgp Multipath (Integer, String)
            - **maximum_paths_eibgp_equal_cost** (`boolean`) - Maximum Paths Eibgp Equal Cost (Boolean)
            - **maximum_paths_eibgp_selective** (`boolean`) - Maximum Paths Eibgp Selective (Boolean)
            - **maximum_paths_eibgp_route_policy** (`object`) - Maximum Paths Eibgp Route Policy (String, String)
            - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
            - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
            - **redistribute_connected_multipath** (`boolean`) - Redistribute Connected Multipath (Boolean)
            - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
            - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
            - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
            - **redistribute_static_multipath** (`boolean`) - Redistribute Static Multipath (Boolean)
            - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
            - **redistribute_rip** (`boolean`) - Redistribute Rip (Boolean)
            - **redistribute_rip_metric** (`object`) - Redistribute Rip Metric (Integer, String)
            - **redistribute_rip_multipath** (`boolean`) - Redistribute Rip Multipath (Boolean)
            - **redistribute_rip_route_policy** (`object`) - Redistribute Rip Route Policy (String, String)
            - **table_policy** (`object`) - Table Policy (String, String)
            - **bgp_dampening_decay_half_life** (`object`) - BGP Dampening Decay Half Life (Integer, String)
            - **bgp_dampening_reuse_threshold** (`object`) - BGP Dampening Reuse Threshold (Integer, String)
            - **bgp_dampening_suppress_threshold** (`object`) - BGP Dampening Suppress Threshold (Integer, String)
            - **bgp_dampening_max_suppress_time** (`object`) - BGP Dampening Max Suppress Time (Integer, String)
            - **bgp_dampening_route_policy** (`object`) - BGP Dampening Route Policy (String, String)
            - **weight_reset_on_import** (`boolean`) - Weight Reset On Import (Boolean)
            - **nexthop_route_policy** (`object`) - Nexthop Route Policy (String, String)
            - **as_path_loopcheck_out_disable** (`boolean`) - AS Path Loopcheck Out Disable (Boolean)
            - **mvpn_single_forwarder_selection** (`object`) - Mvpn Single Forwarder Selection (String, String)
            - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- length (required)
- as_confed_set
- as_set
- descr...
            - **networks** (`array`) - Networks (List - Object)

Elements:
- address (required)
- length (required)
- backdoor
- multipath
- route_policy
            - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_eigrp** (`array`) - Redistribute Eigrp (List - Object)

Elements:
- process (required)
- match
- metric
- multipath
- route_policy
            - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- multipath
- route_policy
    - **isis_processes** (`array`) - ISIS Processes (List - Object)

Elements:
- id (required)
- segment_routing
- receive_application_flex_algo_delay_app_on...
      - **id** (`object`) **(required)** - ID (String, String)
      - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- global_block_from
- global_block_to
        - **global_block_from** (`object`) - Global Block From (Integer, String)
        - **global_block_to** (`object`) - Global Block To (Integer, String)
      - **receive_application_flex_algo_delay_app_only** (`boolean`) - Receive Application Flex Algo Delay App Only (Boolean)
      - **lsp_refresh_interval** (`object`) - Lsp Refresh Interval (Integer, String)
      - **oor_set_overload_bit_disable** (`boolean`) - Oor Set Overload Bit Disable (Boolean)
      - **set_overload_bit** (`object`) - Set Overload Bit (Object)

Elements:
- enable
- on_startup
- advertise_external
- advertise_interlevel
        - **enable** (`boolean`) - Enable (Boolean)
        - **on_startup** (`object`) - On Startup (Integer, String, String)
        - **advertise_external** (`boolean`) - Advertise External (Boolean)
        - **advertise_interlevel** (`boolean`) - Advertise Interlevel (Boolean)
      - **lsp_mtu** (`object`) - Lsp MTU (Integer, String)
      - **extended_admin_group** (`object`) - Extended Admin Group (String, String)
      - **nsr** (`boolean`) - Nsr (Boolean)
      - **nsr_restart_time** (`object`) - Nsr Restart Time (Integer, String)
      - **nsf** (`object`) - Nsf (String, String)
      - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
      - **nsf_interface_timer** (`object`) - Nsf Interface Timer (Integer, String)
      - **nsf_interface_expires** (`object`) - Nsf Interface Expires (Integer, String)
      - **lsp_check_interval** (`object`) - Lsp Check Interval (Integer, String)
      - **lsp_gen_interval** (`object`) - Lsp Gen Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
      - **adjacency_stagger** (`boolean`) - Adjacency Stagger (Boolean)
      - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
      - **adjacency_stagger_max_neighbors** (`object`) - Adjacency Stagger Max Neighbors (Integer, String)
      - **hostname_dynamic_disable** (`boolean`) - Hostname Dynamic Disable (Boolean)
      - **is_type** (`object`) - Is Type (String, String)
      - **multi_part_tlv_disable** (`object`) - Multi Part Tlv Disable (Object)

Elements:
- enable
- neighbor
- prefix_tlvs
- router_capability
        - **enable** (`boolean`) - Enable (Boolean)
        - **neighbor** (`boolean`) - Neighbor (Boolean)
        - **prefix_tlvs** (`boolean`) - Prefix Tlvs (Boolean)
        - **router_capability** (`boolean`) - Router Capability (Boolean)
      - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
      - **log_pdu_drops** (`boolean`) - Log Pdu Drops (Boolean)
      - **log_format_brief** (`boolean`) - Log Format Brief (Boolean)
      - **lsp_password** (`object`) - Lsp Password (Object)

Elements:
- accept_encrypted
- text
- hmac_md5
- keychain
        - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
        - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
        - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
        - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
- snp_send_only
- enable_poi
          - **name** (`object`) - Name (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
      - **authentication_check_disable** (`boolean`) - Authentication Check Disable (Boolean)
      - **iid_disable** (`boolean`) - Iid Disable (Boolean)
      - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
      - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
      - **protocol_shutdown** (`boolean`) - Protocol Shutdown (Boolean)
      - **min_lsp_arrival** (`object`) - Min Lsp Arrival (Object)

Elements:
- initial_wait
- secondary_wait
- maximum_wait
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
      - **max_metric** (`object`) - Max Metric (Object)

Elements:
- enable
- on_startup
- external
- interlevel
- default_route
- srv6_locator
- te
- delay
        - **enable** (`boolean`) - Enable (Boolean)
        - **on_startup** (`object`) - On Startup (Integer, String, String)
        - **external** (`boolean`) - External (Boolean)
        - **interlevel** (`boolean`) - Interlevel (Boolean)
        - **default_route** (`boolean`) - Default Route (Boolean)
        - **srv6_locator** (`boolean`) - Srv6 Locator (Boolean)
        - **te** (`boolean`) - Te (Boolean)
        - **delay** (`boolean`) - Delay (Boolean)
      - **distribute_link_state** (`boolean`) - Distribute Link State (Boolean)
      - **distribute_link_state_level** (`object`) - Distribute Link State Level (Integer, String)
      - **distribute_link_state_instance_id** (`object`) - Distribute Link State Instance ID (Integer, String)
      - **distribute_link_state_throttle** (`object`) - Distribute Link State Throttle (Integer, String)
      - **distribute_link_state_exclude_interarea** (`boolean`) - Distribute Link State Exclude Interarea (Boolean)
      - **distribute_link_state_exclude_external** (`boolean`) - Distribute Link State Exclude External (Boolean)
      - **distribute_link_state_route_policy** (`object`) - Distribute Link State Route Policy (String, String)
      - **max_lsp_lifetime** (`object`) - Max Lsp Lifetime (Integer, String)
      - **instance_id** (`object`) - Instance ID (Integer, String)
      - **hello_padding** (`object`) - Hello Padding (String, String)
      - **lsp_fast_flooding** (`boolean`) - Lsp Fast Flooding (Boolean)
      - **lsp_fast_flooding_max_lsp_tx** (`object`) - Lsp Fast Flooding Max Lsp TX (Integer, String)
      - **lsp_fast_flooding_remote_psnp_delay** (`object`) - Lsp Fast Flooding Remote Psnp Delay (Integer, String)
      - **psnp_interval** (`object`) - Psnp Interval (Integer, String)
      - **ignore_lsp_errors_disable** (`boolean`) - Ignore Lsp Errors Disable (Boolean)
      - **purge_transmit_strict** (`boolean`) - Purge Transmit Strict (Boolean)
      - **purge_transmit_strict_value** (`object`) - Purge Transmit Strict Value (String, String)
      - **srlg_admin_weight** (`object`) - Srlg Admin Weight (Integer, String)
      - **lsp_refresh_interval_per_level** (`array`) - Lsp Refresh Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_refresh_interval (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **lsp_refresh_interval** (`object`) **(required)** - Lsp Refresh Interval (Integer, String)
      - **set_overload_bit_per_level** (`array`) - Set Overload Bit Per Level (List - Object)

Elements:
- level (required)
- on_startup
- advertise_external
- advertise_i...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **on_startup** (`object`) - On Startup (Integer, String, String)
        - **advertise_external** (`boolean`) - Advertise External (Boolean)
        - **advertise_interlevel** (`boolean`) - Advertise Interlevel (Boolean)
      - **lsp_mtu_per_level** (`array`) - Lsp MTU Per Level (List - Object)

Elements:
- level (required)
- lsp_mtu (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **lsp_mtu** (`object`) **(required)** - Lsp MTU (Integer, String)
      - **multi_part_tlv_disable_per_level** (`array`) - Multi Part Tlv Disable Per Level (List - Object)

Elements:
- level (required)
- neighbor
- prefix_tlvs
- router_capabil...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **neighbor** (`boolean`) - Neighbor (Boolean)
        - **prefix_tlvs** (`boolean`) - Prefix Tlvs (Boolean)
        - **router_capability** (`boolean`) - Router Capability (Boolean)
      - **log_sizes** (`array`) - Log Sizes (List - Object)

Elements:
- type (required)
- entries (required)
        - **type** (`object`) **(required)** - Type (String, String)
        - **entries** (`object`) **(required)** - Entries (Integer, String)
      - **lsp_password_per_level** (`array`) - Lsp Password Per Level (List - Object)

Elements:
- level (required)
- accept_encrypted
- text
- hmac_md5
- keychain
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
        - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
        - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
- snp_send_only
- enable_poi
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
        - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
- snp_send_only
- enable_poi
          - **name** (`object`) - Name (String, String)
          - **send_only** (`boolean`) - Send Only (Boolean)
          - **snp_send_only** (`boolean`) - Snp Send Only (Boolean)
          - **enable_poi** (`boolean`) - Enable Poi (Boolean)
      - **lsp_check_interval_per_level** (`array`) - Lsp Check Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_check_interval (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **lsp_check_interval** (`object`) **(required)** - Lsp Check Interval (Integer, String)
      - **lsp_gen_interval_per_level** (`array`) - Lsp Gen Interval Per Level (List - Object)

Elements:
- level (required)
- initial_wait
- secondary_wait
- maximum_wait
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
      - **min_lsp_arrival_per_level** (`array`) - Min Lsp Arrival Per Level (List - Object)

Elements:
- level (required)
- initial_wait
- secondary_wait
- maximum_wait
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **initial_wait** (`object`) - Initial Wait (Integer, String)
        - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
        - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
      - **max_metric_per_level** (`array`) - Max Metric Per Level (List - Object)

Elements:
- level (required)
- on_startup
- external
- interlevel
- default_route
...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **on_startup** (`object`) - On Startup (Integer, String, String)
        - **external** (`boolean`) - External (Boolean)
        - **interlevel** (`boolean`) - Interlevel (Boolean)
        - **default_route** (`boolean`) - Default Route (Boolean)
        - **srv6_locator** (`boolean`) - Srv6 Locator (Boolean)
        - **te** (`boolean`) - Te (Boolean)
        - **delay** (`boolean`) - Delay (Boolean)
      - **max_lsp_lifetime_per_level** (`array`) - Max Lsp Lifetime Per Level (List - Object)

Elements:
- level (required)
- max_lsp_lifetime (required)
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **max_lsp_lifetime** (`object`) **(required)** - Max Lsp Lifetime (Integer, String)
      - **nets** (`array`) - Nets (List - Object)

Elements:
- id (required)
        - **id** (`object`) **(required)** - ID (String, String)
      - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position (required)
        - **name** (`object`) **(required)** - Name (String, String)
        - **bit_position** (`object`) **(required)** - Bit Position (Integer, String)
      - **srlgs** (`array`) - Srlgs (List - Object)

Elements:
- name (required)
- admin_weight
- static_ipv4_addresses
        - **name** (`object`) **(required)** - Name (String, String)
        - **admin_weight** (`object`) - Admin Weight (Integer, String)
        - **static_ipv4_addresses** (`array`) - Static Ipv4 Addresses (List - Object)

Elements:
- local_end_point (required)
- remote_end_point (required)
          - **local_end_point** (`object`) **(required)** - Local End Point (String, String)
          - **remote_end_point** (`object`) **(required)** - Remote End Point (String, String)
      - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- number (required)
- minimum_bandwidth
- maximum_delay
- priority
- metric_type
-...
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **minimum_bandwidth** (`object`) - Minimum Bandwidth (Integer, String)
        - **maximum_delay** (`object`) - Maximum Delay (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **advertise_definition** (`boolean`) - Advertise Definition (Boolean)
        - **prefix_metric** (`boolean`) - Prefix Metric (Boolean)
        - **auto_cost_reference_bandwidth** (`object`) **(required)** - Auto Cost Reference Bandwidth (Integer, String)
        - **auto_cost_reference_bandwidth_granularity** (`object`) - Auto Cost Reference Bandwidth Granularity (Integer, String)
        - **auto_cost_reference_group_mode** (`boolean`) - Auto Cost Reference Group Mode (Boolean)
        - **affinity_exclude_any** (`array`) - Affinity Exclude Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_include_any** (`array`) - Affinity Include Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_include_all** (`array`) - Affinity Include All (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_reverse_exclude_any** (`array`) - Affinity Reverse Exclude Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_reverse_include_any** (`array`) - Affinity Reverse Include Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_reverse_include_all** (`array`) - Affinity Reverse Include All (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **srlg_exclude_any** (`array`) - Srlg Exclude Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
        - **microloop_avoidance_disable** (`boolean`) - Microloop Avoidance Disable (Boolean)
        - **data_plane_segment_routing** (`boolean`) - Data Plane Segment Routing (Boolean)
        - **data_plane_ip** (`boolean`) - Data Plane IP (Boolean)
        - **ucmp_disable** (`boolean`) - Ucmp Disable (Boolean)
        - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- type (required)
- maximum_paths
- maximum_paths_route_poli...
          - **name** (`object`) **(required)** - Name (String, String)
          - **type** (`object`) **(required)** - Type (String, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **maximum_paths_route_policy** (`object`) - Maximum Paths Route Policy (String, String)
      - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- mesh_group
- mesh_group_blocked
- passive
- shutdown
- suppres...
        - **name** (`object`) **(required)** - Name (String, String)
        - **mesh_group** (`object`) - Mesh Group (Integer, String)
        - **mesh_group_blocked** (`boolean`) - Mesh Group Blocked (Boolean)
        - **passive** (`boolean`) - Passive (Boolean)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **suppressed** (`boolean`) - Suppressed (Boolean)
        - **circuit_type** (`object`) - Circuit Type (String, String)
        - **csnp_interval** (`object`) - Csnp Interval (Integer, String)
        - **hello_padding** (`object`) - Hello Padding (String, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **hello_multiplier** (`object`) - Hello Multiplier (Integer, String)
        - **lsp_interval** (`object`) - Lsp Interval (Integer, String)
        - **hello_password** (`object`) - Hello Password (Object)

Elements:
- accept_encrypted
- text
- hmac_md5
- keychain
          - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
          - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
          - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
          - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
            - **name** (`object`) - Name (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
        - **remote_psnp_delay** (`object`) - Remote Psnp Delay (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **point_to_point** (`boolean`) - Point To Point (Boolean)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **retransmit_throttle_interval** (`object`) - Retransmit Throttle Interval (Integer, String)
        - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
        - **affinity_flex_algos** (`array`) - Affinity Flex Algos (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_flex_algos_anomalies** (`array`) - Affinity Flex Algos Anomalies (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **override_metrics** (`object`) - Override Metrics (String, String)
        - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
        - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
        - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
        - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
        - **bfd_fast_detect_ipv4** (`boolean`) - BFD Fast Detect Ipv4 (Boolean)
        - **bfd_fast_detect_ipv6** (`boolean`) - BFD Fast Detect IPv6 (Boolean)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **csnp_interval_per_level** (`array`) - Csnp Interval Per Level (List - Object)

Elements:
- level (required)
- csnp_interval (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **csnp_interval** (`object`) **(required)** - Csnp Interval (Integer, String)
        - **hello_padding_per_level** (`array`) - Hello Padding Per Level (List - Object)

Elements:
- level (required)
- hello_padding (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **hello_padding** (`object`) **(required)** - Hello Padding (String, String)
        - **hello_interval_per_level** (`array`) - Hello Interval Per Level (List - Object)

Elements:
- level (required)
- hello_interval (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **hello_interval** (`object`) **(required)** - Hello Interval (Integer, String)
        - **hello_multiplier_per_level** (`array`) - Hello Multiplier Per Level (List - Object)

Elements:
- level (required)
- hello_multiplier (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **hello_multiplier** (`object`) **(required)** - Hello Multiplier (Integer, String)
        - **lsp_interval_per_level** (`array`) - Lsp Interval Per Level (List - Object)

Elements:
- level (required)
- lsp_interval (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **lsp_interval** (`object`) **(required)** - Lsp Interval (Integer, String)
        - **hello_password_per_level** (`array`) - Hello Password Per Level (List - Object)

Elements:
- level (required)
- accept_encrypted
- text
- hmac_md5
- keychain
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **accept_encrypted** (`object`) - Accept Encrypted (String, String)
          - **text** (`object`) - Text (Object)

Elements:
- password_type
- password
- send_only
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
          - **hmac_md5** (`object`) - Hmac MD5 (Object)

Elements:
- password_type
- password
- send_only
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
          - **keychain** (`object`) - Keychain (Object)

Elements:
- name
- send_only
            - **name** (`object`) - Name (String, String)
            - **send_only** (`boolean`) - Send Only (Boolean)
        - **priority_per_level** (`array`) - Priority Per Level (List - Object)

Elements:
- level (required)
- priority (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **priority** (`object`) **(required)** - Priority (Integer, String)
        - **retransmit_interval_per_level** (`array`) - Retransmit Interval Per Level (List - Object)

Elements:
- level (required)
- retransmit_interval (required)
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **retransmit_interval** (`object`) **(required)** - Retransmit Interval (Integer, String)
        - **retransmit_throttle_interval_per_level** (`array`) - Retransmit Throttle Interval Per Level (List - Object)

Elements:
- level (required)
- retransmit_throttle_interval (req...
          - **level** (`object`) **(required)** - Level (Integer, String)
          - **retransmit_throttle_interval** (`object`) **(required)** - Retransmit Throttle Interval (Integer, String)
        - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- type (required)
- metric_maximum
- metric
- te_metric_flex...
          - **name** (`object`) **(required)** - Name (String, String)
          - **type** (`object`) **(required)** - Type (String, String)
          - **metric_maximum** (`boolean`) - Metric Maximum (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **te_metric_flex_algo** (`object`) - Te Metric Flex Algo (Integer, String)
          - **bandwidth_metric_flex_algo** (`object`) - Bandwidth Metric Flex Algo (Integer, String)
          - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
          - **mpls_ldp_sync_level** (`object`) - Mpls Ldp Sync Level (Integer, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
            - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
            - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- remote_lfa_maximum_metric
- remote_lfa_tunnel_mpls_ldp
- ti_lfa
-...
            - **enable** (`boolean`) - Enable (Boolean)
            - **remote_lfa_maximum_metric** (`object`) - Remote Lfa Maximum Metric (Integer, String)
            - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
            - **ti_lfa** (`object`) - Ti Lfa (String, String)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- default
- node_protecting_index
- srlg_disjoint_index
- lc_disjoint_index
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
- level
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
- level
            - **remote_lfa_maximum_metric_per_level** (`array`) - Remote Lfa Maximum Metric Per Level (List - Object)

Elements:
- level (required)
- maximum_metric (required)
            - **remote_lfa_tunnel_mpls_ldp_per_level** (`array`) - Remote Lfa Tunnel Mpls Ldp Per Level (List - Object)

Elements:
- level (required)
            - **ti_lfa_per_level** (`array`) - Ti Lfa Per Level (List - Object)

Elements:
- level (required)
            - **tiebreaker_default_per_level** (`array`) - Tiebreaker Default Per Level (List - Object)

Elements:
- level (required)
            - **tiebreaker_node_protecting_per_level** (`array`) - Tiebreaker Node Protecting Per Level (List - Object)

Elements:
- level (required)
- index (required)
            - **tiebreaker_srlg_disjoint_per_level** (`array`) - Tiebreaker Srlg Disjoint Per Level (List - Object)

Elements:
- level (required)
- index (required)
            - **tiebreaker_lc_disjoint_per_level** (`array`) - Tiebreaker Lc Disjoint Per Level (List - Object)

Elements:
- level (required)
- index (required)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- exclude_interfaces
- lfa_candidate_interfaces
            - **enable** (`boolean`) - Enable (Boolean)
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
- level
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
- level
          - **link_group** (`object`) - Link Group (String, String)
          - **link_group_level** (`object`) - Link Group Level (Integer, String)
          - **weight** (`object`) - Weight (Integer, String)
          - **auto_metric_proactive_protect_metric** (`object`) - Auto Metric Proactive Protect Metric (Integer, String)
          - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
          - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric
- metric_maximum
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **metric_maximum** (`boolean`) - Metric Maximum (Boolean)
          - **te_metric_flex_algo_per_level** (`array`) - Te Metric Flex Algo Per Level (List - Object)

Elements:
- level (required)
- flex_algo (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **flex_algo** (`object`) **(required)** - Flex Algo (Integer, String)
          - **bandwidth_metric_flex_algo_per_level** (`array`) - Bandwidth Metric Flex Algo Per Level (List - Object)

Elements:
- level (required)
- flex_algo (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **flex_algo** (`object`) **(required)** - Flex Algo (Integer, String)
          - **generic_metric_flex_algos** (`array`) - Generic Metric Flex Algos (List - Object)

Elements:
- type (required)
- metric (required)
            - **type** (`object`) **(required)** - Type (Integer, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **generic_metric_flex_algos_per_level** (`array`) - Generic Metric Flex Algos Per Level (List - Object)

Elements:
- level (required)
- flex_algos_types
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **flex_algos_types** (`array`) - Flex Algos Types (List - Object)

Elements:
- type (required)
- metric (required)
          - **tag_per_level** (`array`) - Tag Per Level (List - Object)

Elements:
- level (required)
- tag (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) **(required)** - Tag (Integer, String)
          - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
            - **number** (`object`) **(required)** - Number (Integer, String)
            - **index** (`object`) - Index (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id
- php_disable
- explicit_null
- n_flag_clear
          - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
            - **index** (`array`) - Index (List - Object)

Elements:
- id (required)
- protected
            - **absolute** (`array`) - Absolute (List - Object)

Elements:
- id (required)
- protected
          - **fast_reroute_per_level** (`array`) - Fast Reroute Per Level (List - Object)

Elements:
- level (required)
- per_prefix
- per_link
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **per_prefix** (`boolean`) - Per Prefix (Boolean)
            - **per_link** (`boolean`) - Per Link (Boolean)
          - **weight_per_level** (`array`) - Weight Per Level (List - Object)

Elements:
- level (required)
- weight (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **weight** (`object`) **(required)** - Weight (Integer, String)
          - **auto_metric_proactive_protect_metric_per_level** (`array`) - Auto Metric Proactive Protect Metric Per Level (List - Object)

Elements:
- level (required)
- proactive_protect (requir...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **proactive_protect** (`object`) **(required)** - Proactive Protect (Integer, String)
          - **advertise_prefix_route_policy_per_level** (`array`) - Advertise Prefix Route Policy Per Level (List - Object)

Elements:
- level (required)
- route_policy
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
      - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv4_multicast
- ipv6_unicast
- ipv6_multicast
        - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_li...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance** (`object`) - Distance (Integer, String)
          - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **distance** (`object`) **(required)** - Distance (Integer, String)
            - **route_filter** (`object`) - Route Filter (String, String)
          - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
          - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
          - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
            - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
          - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
            - **asn** (`object`) **(required)** - Asn (String, Integer, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
- r...
            - **process** (`object`) **(required)** - Process (String, String)
            - **match_internal** (`boolean`) - Match Internal (Boolean)
            - **match_external** (`boolean`) - Match External (Boolean)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **router_id** (`object`) - Router ID (String, String)
          - **router_id_interface** (`object`) - Router ID Interface (String, String)
          - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
          - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
          - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
          - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
          - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
          - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- algorithm
- explici...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **level** (`object`) - Level (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **explicit** (`boolean`) - Explicit (Boolean)
            - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
            - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
            - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
            - **partition_repair** (`boolean`) - Partition Repair (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **metric_style** (`object`) - Metric Style (String, String)
          - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric_style** (`object`) **(required)** - Metric Style (String, String)
          - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
          - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
          - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
            - **source_level** (`object`) **(required)** - Source Level (Integer, String)
            - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
          - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
          - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
          - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
          - **fast_reroute_delay_interval** (`object`) - Fast Reroute Delay Interval (Integer, String)
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- priority_limit
- use_candidate_only
- srlg_protection_weighted_global
- re...
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
            - **remote_lfa_prefix_list** (`object`) - Remote Lfa Prefix List (String, String)
            - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- lc_disjoint_index
- lowest_backup_metric_index
- node_protecting_ind...
            - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
            - **srlg_protection_weighted_global_per_level** (`array`) - Srlg Protection Weighted Global Per Level (List - Object)

Elements:
- level (required)
            - **remote_lfa_prefix_list_per_level** (`array`) - Remote Lfa Prefix List Per Level (List - Object)

Elements:
- level (required)
- prefix_list (required)
            - **load_sharing_disable_per_level** (`array`) - Load Sharing Disable Per Level (List - Object)

Elements:
- level (required)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- use_candidate_only
- priority_limit
- use_candidate_only_per_level
- priorit...
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **use_candidate_only_per_level** (`array`) - Use Candidate Only Per Level (List - Object)

Elements:
- level (required)
            - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
          - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
          - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- bundle_member_adj_sid
- labeled_only
- protected_adjacency_sid_delay
- mpls
- srv6
            - **bundle_member_adj_sid** (`boolean`) - Bundle Member Adj Sid (Boolean)
            - **labeled_only** (`boolean`) - Labeled Only (Boolean)
            - **protected_adjacency_sid_delay** (`object`) - Protected Adjacency Sid Delay (Integer, String)
            - **mpls** (`object`) - Mpls (Object)

Elements:
- enable
- sr_prefer
- unlabeled_protection_prefix_list
- unlabeled_protection_route_policy
- u...
            - **srv6** (`object`) - Srv6 (Object)

Elements:
- locators
          - **partition_detect** (`object`) - Partition Detect (Object)

Elements:
- enable
- tracking
- tracking_external
            - **enable** (`boolean`) - Enable (Boolean)
            - **tracking** (`array`) - Tracking (List - Object)

Elements:
- address (required)
- ipv4
- ipv6
            - **tracking_external** (`array`) - Tracking External (List - Object)

Elements:
- address (required)
- external_address (required)
          - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
          - **mpls_traffic_eng** (`object`) - Mpls Traffic Eng (Object)

Elements:
- router_id
- router_id_interface
- igp_intact
- multicast_intact
- tunnel_restrict...
            - **router_id** (`object`) - Router ID (String, String)
            - **router_id_interface** (`object`) - Router ID Interface (String, String)
            - **igp_intact** (`boolean`) - Igp Intact (Boolean)
            - **multicast_intact** (`boolean`) - Multicast Intact (Boolean)
            - **tunnel_restricted** (`boolean`) - Tunnel Restricted (Boolean)
            - **tunnel_preferred** (`boolean`) - Tunnel Preferred (Boolean)
            - **tunnel_anycast_prefer_igp_cost** (`boolean`) - Tunnel Anycast Prefer Igp Cost (Boolean)
            - **tunnel_metric** (`object`) - Tunnel Metric (Integer, String)
            - **tunnel_metric_per_level** (`array`) - Tunnel Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) - Level (String, String)
          - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
          - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
          - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
          - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
          - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
        - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance** (`object`) - Distance (Integer, String)
          - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **distance** (`object`) **(required)** - Distance (Integer, String)
            - **route_filter** (`object`) - Route Filter (String, String)
          - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
          - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
          - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
            - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
          - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
            - **asn** (`object`) **(required)** - Asn (String, Integer, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
- r...
            - **process** (`object`) **(required)** - Process (String, String)
            - **match_internal** (`boolean`) - Match Internal (Boolean)
            - **match_external** (`boolean`) - Match External (Boolean)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
          - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
          - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
          - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
          - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
          - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- adv_unreachable
- u...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **level** (`object`) - Level (Integer, String)
            - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
            - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
            - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
            - **partition_repair** (`boolean`) - Partition Repair (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **metric_style** (`object`) - Metric Style (String, String)
          - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric_style** (`object`) **(required)** - Metric Style (String, String)
          - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
          - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
          - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
            - **source_level** (`object`) **(required)** - Source Level (Integer, String)
            - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
          - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
          - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
          - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
          - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
          - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
          - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
          - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
          - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
          - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
          - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
        - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_li...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance** (`object`) - Distance (Integer, String)
          - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **distance** (`object`) **(required)** - Distance (Integer, String)
            - **route_filter** (`object`) - Route Filter (String, String)
          - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
          - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
          - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
            - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
          - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
            - **asn** (`object`) **(required)** - Asn (String, Integer, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
-...
            - **process** (`object`) **(required)** - Process (String, String)
            - **match_internal** (`boolean`) - Match Internal (Boolean)
            - **match_external** (`boolean`) - Match External (Boolean)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **router_id** (`object`) - Router ID (String, String)
          - **router_id_interface** (`object`) - Router ID Interface (String, String)
          - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
          - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
          - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
          - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
          - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
          - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- algorithm
- explici...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **level** (`object`) - Level (Integer, String)
            - **algorithm** (`object`) - Algorithm (Integer, String)
            - **explicit** (`boolean`) - Explicit (Boolean)
            - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
            - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
            - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
            - **partition_repair** (`boolean`) - Partition Repair (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **metric_style** (`object`) - Metric Style (String, String)
          - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric_style** (`object`) **(required)** - Metric Style (String, String)
          - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
          - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
          - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
            - **source_level** (`object`) **(required)** - Source Level (Integer, String)
            - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
          - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
          - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
          - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
          - **fast_reroute_delay_interval** (`object`) - Fast Reroute Delay Interval (Integer, String)
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- priority_limit
- use_candidate_only
- srlg_protection_weighted_global
- re...
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
            - **remote_lfa_prefix_list** (`object`) - Remote Lfa Prefix List (String, String)
            - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- lc_disjoint_index
- lowest_backup_metric_index
- node_protecting_ind...
            - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
            - **srlg_protection_weighted_global_per_level** (`array`) - Srlg Protection Weighted Global Per Level (List - Object)

Elements:
- level (required)
            - **remote_lfa_prefix_list_per_level** (`array`) - Remote Lfa Prefix List Per Level (List - Object)

Elements:
- level (required)
- prefix_list (required)
            - **load_sharing_disable_per_level** (`array`) - Load Sharing Disable Per Level (List - Object)

Elements:
- level (required)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- use_candidate_only
- priority_limit
- use_candidate_only_per_level
- priorit...
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **use_candidate_only_per_level** (`array`) - Use Candidate Only Per Level (List - Object)

Elements:
- level (required)
            - **priority_limit_per_level** (`array`) - Priority Limit Per Level (List - Object)

Elements:
- level (required)
- priority_limit (required)
          - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
          - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
          - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- bundle_member_adj_sid
- labeled_only
- protected_adjacency_sid_delay
- mpls
- srv6
            - **bundle_member_adj_sid** (`boolean`) - Bundle Member Adj Sid (Boolean)
            - **labeled_only** (`boolean`) - Labeled Only (Boolean)
            - **protected_adjacency_sid_delay** (`object`) - Protected Adjacency Sid Delay (Integer, String)
            - **mpls** (`object`) - Mpls (Object)

Elements:
- enable
- sr_prefer
- unlabeled_protection_prefix_list
- unlabeled_protection_route_policy
- u...
            - **srv6** (`object`) - Srv6 (Object)

Elements:
- locators
          - **partition_detect** (`object`) - Partition Detect (Object)

Elements:
- enable
- tracking
- tracking_external
            - **enable** (`boolean`) - Enable (Boolean)
            - **tracking** (`array`) - Tracking (List - Object)

Elements:
- address (required)
- ipv4
- ipv6
            - **tracking_external** (`array`) - Tracking External (List - Object)

Elements:
- address (required)
- external_address (required)
          - **mpls_traffic_eng** (`object`) - Mpls Traffic Eng (Object)

Elements:
- router_id
- router_id_interface
- igp_intact
- multicast_intact
- tunnel_restrict...
            - **router_id** (`object`) - Router ID (String, String)
            - **router_id_interface** (`object`) - Router ID Interface (String, String)
            - **igp_intact** (`boolean`) - Igp Intact (Boolean)
            - **multicast_intact** (`boolean`) - Multicast Intact (Boolean)
            - **tunnel_restricted** (`boolean`) - Tunnel Restricted (Boolean)
            - **tunnel_preferred** (`boolean`) - Tunnel Preferred (Boolean)
            - **tunnel_anycast_prefer_igp_cost** (`boolean`) - Tunnel Anycast Prefer Igp Cost (Boolean)
            - **tunnel_metric** (`object`) - Tunnel Metric (Integer, String)
            - **tunnel_metric_per_level** (`array`) - Tunnel Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) - Level (String, String)
          - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
          - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
          - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
          - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
          - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
        - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- enable
- distance
- distance_sources
- distribute_list_prefix_list_in
- distribute_...
          - **enable** (`boolean`) - Enable (Boolean)
          - **distance** (`object`) - Distance (Integer, String)
          - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- length (required)
- distance (required)
- route_filte...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **distance** (`object`) **(required)** - Distance (Integer, String)
            - **route_filter** (`object`) - Route Filter (String, String)
          - **distribute_list_prefix_list_in** (`object`) - Distribute List Prefix List In (String, String)
          - **distribute_list_route_policy_in** (`object`) - Distribute List Route Policy In (String, String)
          - **redistribute_connected** (`object`) - Redistribute Connected (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_static** (`object`) - Redistribute Static (Object)

Elements:
- level
- metric
- route_policy
- metric_type
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level
- metric
- route_policy
- metric_type
- down_f...
            - **process** (`object`) **(required)** - Process (String, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
            - **down_flag_clear** (`boolean`) - Down Flag Clear (Boolean)
          - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- level
- metric
- route_policy
- metric_type
            - **asn** (`object`) **(required)** - Asn (String, Integer, String)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **redistribute_ospfv3** (`array`) - Redistribute Ospfv3 (List - Object)

Elements:
- process (required)
- match_internal
- match_external
- level
- metric
-...
            - **process** (`object`) **(required)** - Process (String, String)
            - **match_internal** (`boolean`) - Match Internal (Boolean)
            - **match_external** (`boolean`) - Match External (Boolean)
            - **level** (`object`) - Level (String, String)
            - **metric** (`object`) - Metric (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
          - **advertise_passive_only** (`boolean`) - Advertise Passive Only (Boolean)
          - **advertise_link_attributes** (`boolean`) - Advertise Link Attributes (Boolean)
          - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
          - **microloop_avoidance_segment_routing_route_policy** (`object`) - Microloop Avoidance Segment Routing Route Policy (String, String)
          - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
          - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- tag
- level
- adv_unreachable
- u...
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **level** (`object`) - Level (Integer, String)
            - **adv_unreachable** (`boolean`) - Adv Unreachable (Boolean)
            - **unreachable_tag** (`object`) - Unreachable Tag (Integer, String)
            - **unreachable_tag_exclude_prefixes** (`boolean`) - Unreachable Tag Exclude Prefixes (Boolean)
            - **partition_repair** (`boolean`) - Partition Repair (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_per_level** (`array`) - Metric Per Level (List - Object)

Elements:
- level (required)
- metric (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **metric_style** (`object`) - Metric Style (String, String)
          - **metric_style_per_level** (`array`) - Metric Style Per Level (List - Object)

Elements:
- level (required)
- metric_style (required)
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **metric_style** (`object`) **(required)** - Metric Style (String, String)
          - **spf_interval** (`object`) - Spf Interval (Object)

Elements:
- maximum_wait
- initial_wait
- secondary_wait
- ietf
- ietf_initial_wait
- ietf_short_...
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_initial_wait** (`object`) - Ietf Initial Wait (Integer, String)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_interval_per_level** (`array`) - Spf Interval Per Level (List - Object)

Elements:
- level (required)
- maximum_wait
- initial_wait
- secondary_wait
- ie...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_wait** (`object`) - Maximum Wait (Integer, String)
            - **initial_wait** (`object`) - Initial Wait (Integer, String)
            - **secondary_wait** (`object`) - Secondary Wait (Integer, String)
            - **ietf** (`boolean`) - Ietf (Boolean)
            - **ietf_short_wait** (`object`) - Ietf Short Wait (Integer, String)
            - **ietf_long_wait** (`object`) - Ietf Long Wait (Integer, String)
            - **ietf_learn_interval** (`object`) - Ietf Learn Interval (Integer, String)
            - **ietf_holddown_interval** (`object`) - Ietf Holddown Interval (Integer, String)
          - **spf_prefix_priority_critical** (`object`) - Spf Prefix Priority Critical (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high** (`object`) - Spf Prefix Priority High (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium** (`object`) - Spf Prefix Priority Medium (Object)

Elements:
- tag
- prefix_list
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_critical_per_level** (`array`) - Spf Prefix Priority Critical Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_high_per_level** (`array`) - Spf Prefix Priority High Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **spf_prefix_priority_medium_per_level** (`array`) - Spf Prefix Priority Medium Per Level (List - Object)

Elements:
- level (required)
- tag
- prefix_list
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **tag** (`object`) - Tag (Integer, String)
            - **prefix_list** (`object`) - Prefix List (String, String)
          - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
          - **maximum_redistributed_prefixes_per_level** (`array`) - Maximum Redistributed Prefixes Per Level (List - Object)

Elements:
- level (required)
- maximum_redistributed_prefixes ...
            - **level** (`object`) **(required)** - Level (Integer, String)
            - **maximum_redistributed_prefixes** (`object`) **(required)** - Maximum Redistributed Prefixes (Integer, String)
          - **propagate_levels** (`array`) - Propagate Levels (List - Object)

Elements:
- source_level (required)
- destination_level (required)
- route_policy
            - **source_level** (`object`) **(required)** - Source Level (Integer, String)
            - **destination_level** (`object`) **(required)** - Destination Level (Integer, String)
            - **route_policy** (`object`) - Route Policy (String, String)
          - **adjacency_check_disable** (`boolean`) - Adjacency Check Disable (Boolean)
          - **route_source_first_hop** (`boolean`) - Route Source First Hop (Boolean)
          - **attached_bit_receive_ignore** (`boolean`) - Attached Bit Receive Ignore (Boolean)
          - **attached_bit_send** (`object`) - Attached Bit Send (String, String)
          - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
          - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
          - **prefix_unreachable** (`boolean`) - Prefix Unreachable (Boolean)
          - **prefix_unreachable_adv_maximum** (`object`) - Prefix Unreachable Adv Maximum (Integer, String)
          - **prefix_unreachable_adv_lifetime** (`object`) - Prefix Unreachable Adv Lifetime (Integer, String)
          - **prefix_unreachable_adv_metric** (`object`) - Prefix Unreachable Adv Metric (Integer, String)
          - **prefix_unreachable_rx_process_enable** (`boolean`) - Prefix Unreachable RX Process Enable (Boolean)
    - **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- id (required)
- mpls_traffic_eng_router_id
- mpls_traffic_eng_router_id_inte...
      - **id** (`object`) **(required)** - ID (String, String)
      - **mpls_traffic_eng_router_id** (`object`) - Mpls Traffic Eng Router ID (String, String)
      - **mpls_traffic_eng_router_id_interface** (`object`) - Mpls Traffic Eng Router ID Interface (String, String)
      - **mpls_traffic_eng_multicast_intact** (`boolean`) - Mpls Traffic Eng Multicast Intact (Boolean)
      - **mpls_traffic_eng_autoroute_exclude_route_policy** (`object`) - Mpls Traffic Eng Autoroute Exclude Route Policy (String, String)
      - **mpls_traffic_eng_igp_intact** (`boolean`) - Mpls Traffic Eng Igp Intact (Boolean)
      - **mpls_traffic_eng_ldp_sync_update** (`boolean`) - Mpls Traffic Eng Ldp Sync Update (Boolean)
      - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
      - **mpls_ldp_sync_igp_shortcuts** (`object`) - Mpls Ldp Sync Igp Shortcuts (String, String)
      - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
      - **cost** (`object`) - Cost (Integer, String)
      - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
        - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- te_metric_incremen...
          - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
          - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
          - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
          - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
          - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
          - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
      - **hello_interval** (`object`) - Hello Interval (Integer, String)
      - **dead_interval** (`object`) - Dead Interval (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
      - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
      - **flood_reduction** (`object`) - Flood Reduction (String, String)
      - **demand_circuit** (`object`) - Demand Circuit (String, String)
      - **mtu_ignore** (`object`) - MTU Ignore (String, String)
      - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
      - **passive** (`object`) - Passive (String, String)
      - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
      - **redistribute_connected_tag** (`object`) - Redistribute Connected Tag (Integer, String)
      - **redistribute_connected_metric_type** (`object`) - Redistribute Connected Metric Type (Integer, String)
      - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
      - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
      - **redistribute_connected_metric_use_rib_metric** (`boolean`) - Redistribute Connected Metric Use Rib Metric (Boolean)
      - **redistribute_connected_lsa_type_summary** (`boolean`) - Redistribute Connected LSA Type Summary (Boolean)
      - **redistribute_connected_nssa_only** (`boolean`) - Redistribute Connected Nssa Only (Boolean)
      - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
      - **redistribute_static_tag** (`object`) - Redistribute Static Tag (Integer, String)
      - **redistribute_static_metric_type** (`object`) - Redistribute Static Metric Type (Integer, String)
      - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
      - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
      - **redistribute_static_metric_use_rib_metric** (`boolean`) - Redistribute Static Metric Use Rib Metric (Boolean)
      - **redistribute_static_lsa_type_summary** (`boolean`) - Redistribute Static LSA Type Summary (Boolean)
      - **redistribute_static_nssa_only** (`boolean`) - Redistribute Static Nssa Only (Boolean)
      - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- tag
- metric_type
- route_policy
- preserve_med
- metric
...
        - **asn** (`object`) **(required)** - Asn (String, Integer, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **metric_type** (`object`) - Metric Type (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **preserve_med** (`boolean`) - Preserve Med (Boolean)
        - **metric** (`object`) - Metric (Integer, String)
        - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
        - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
        - **nssa_only** (`boolean`) - Nssa Only (Boolean)
      - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level_1
- level_2
- level_1_2
- tag
- metric_type
- ...
        - **process** (`object`) **(required)** - Process (String, String)
        - **level_1** (`boolean`) - Level 1 (Boolean)
        - **level_2** (`boolean`) - Level 2 (Boolean)
        - **level_1_2** (`boolean`) - Level 1 2 (Boolean)
        - **tag** (`object`) - Tag (Integer, String)
        - **metric_type** (`object`) - Metric Type (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **metric** (`object`) - Metric (Integer, String)
        - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
        - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
        - **nssa_only** (`boolean`) - Nssa Only (Boolean)
      - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- tag
- metric_type
- route_policy
- match_internal
- ...
        - **process** (`object`) **(required)** - Process (String, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **metric_type** (`object`) - Metric Type (Integer, String)
        - **route_policy** (`object`) - Route Policy (String, String)
        - **match_internal** (`boolean`) - Match Internal (Boolean)
        - **match_external** (`boolean`) - Match External (Boolean)
        - **match_external_one** (`boolean`) - Match External One (Boolean)
        - **match_external_two** (`boolean`) - Match External Two (Boolean)
        - **match_nssa_external** (`boolean`) - Match Nssa External (Boolean)
        - **match_nssa_external_one** (`boolean`) - Match Nssa External One (Boolean)
        - **match_nssa_external_two** (`boolean`) - Match Nssa External Two (Boolean)
        - **metric** (`object`) - Metric (Integer, String)
        - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
        - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
        - **nssa_only** (`boolean`) - Nssa Only (Boolean)
      - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
      - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
      - **distribute_list_out_acl** (`object`) - Distribute List Out ACL (String, String)
      - **distribute_list_out_connected_acl** (`object`) - Distribute List Out Connected ACL (String, String)
      - **distribute_list_out_static_acl** (`object`) - Distribute List Out Static ACL (String, String)
      - **distribute_list_out_bgp_asn** (`object`) - Distribute List Out BGP Asn (String, Integer, String)
      - **distribute_list_out_bgp_acl** (`object`) - Distribute List Out BGP ACL (String, String)
      - **distribute_list_out_ospf_process** (`object`) - Distribute List Out OSPF Process (String, String)
      - **distribute_list_out_ospf_acl** (`object`) - Distribute List Out OSPF ACL (String, String)
      - **packet_size** (`object`) - Packet Size (Integer, String)
      - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
      - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
      - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
      - **security_ttl** (`object`) - Security TTL (String, String)
      - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
      - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
      - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
      - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
      - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- wildcard (required)
- distance (required)
- acl
        - **address** (`object`) **(required)** - Address (String, String)
        - **wildcard** (`object`) **(required)** - Wildcard (String, String)
        - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **acl** (`object`) - ACL (String, String)
      - **distance_ospf_intra_area** (`object`) - Distance OSPF Intra Area (Integer, String)
      - **distance_ospf_inter_area** (`object`) - Distance OSPF Inter Area (Integer, String)
      - **distance_ospf_external** (`object`) - Distance OSPF External (Integer, String)
      - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
      - **auto_cost_disable** (`boolean`) - Auto Cost Disable (Boolean)
      - **ignore_lsa_mospf** (`boolean`) - Ignore LSA Mospf (Boolean)
      - **capability_opaque_disable** (`boolean`) - Capability Opaque Disable (Boolean)
      - **capability_lls_disable** (`boolean`) - Capability Lls Disable (Boolean)
      - **capability_type7_prefer** (`boolean`) - Capability Type7 Prefer (Boolean)
      - **max_metric** (`object`) - Max Metric (Object)

Elements:
- router_lsa
        - **router_lsa** (`object`) - Router LSA (Object)

Elements:
- enable
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- external_lsa_...
          - **enable** (`boolean`) - Enable (Boolean)
          - **include_stub** (`boolean`) - Include Stub (Boolean)
          - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
          - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
          - **external_lsa** (`boolean`) - External LSA (Boolean)
          - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
          - **on_startup** (`object`) - On Startup (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- ...
            - **time** (`object`) - Time (Integer, String)
            - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
            - **include_stub** (`boolean`) - Include Stub (Boolean)
            - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
            - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
            - **external_lsa** (`boolean`) - External LSA (Boolean)
            - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
          - **on_switchover** (`object`) - On Switchover (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa...
            - **time** (`object`) - Time (Integer, String)
            - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
            - **include_stub** (`boolean`) - Include Stub (Boolean)
            - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
            - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
            - **external_lsa** (`boolean`) - External LSA (Boolean)
            - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
          - **on_proc_restart** (`object`) - On Proc Restart (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_l...
            - **time** (`object`) - Time (Integer, String)
            - **wait_for_bgp** (`boolean`) - Wait For BGP (Boolean)
            - **include_stub** (`boolean`) - Include Stub (Boolean)
            - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
            - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
            - **external_lsa** (`boolean`) - External LSA (Boolean)
            - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
      - **max_lsa** (`object`) - Max LSA (Integer, String)
      - **max_lsa_threshold** (`object`) - Max LSA Threshold (Integer, String)
      - **max_lsa_warning_only** (`boolean`) - Max LSA Warning Only (Boolean)
      - **max_lsa_ignore_time** (`object`) - Max LSA Ignore Time (Integer, String)
      - **max_lsa_ignore_count** (`object`) - Max LSA Ignore Count (Integer, String)
      - **max_lsa_reset_time** (`object`) - Max LSA Reset Time (Integer, String)
      - **timers** (`object`) - Timers (Object)

Elements:
- throttle
- lsa
- pacing
- graceful_shutdown
        - **throttle** (`object`) - Throttle (Object)

Elements:
- spf_initial_delay
- spf_second_delay
- spf_maximum_delay
- lsa_all_initial_delay
- lsa_al...
          - **spf_initial_delay** (`object`) - Spf Initial Delay (Integer, String)
          - **spf_second_delay** (`object`) - Spf Second Delay (Integer, String)
          - **spf_maximum_delay** (`object`) - Spf Maximum Delay (Integer, String)
          - **lsa_all_initial_delay** (`object`) - LSA All Initial Delay (Integer, String)
          - **lsa_all_minimum_delay** (`object`) - LSA All Minimum Delay (Integer, String)
          - **lsa_all_maximum_delay** (`object`) - LSA All Maximum Delay (Integer, String)
          - **fast_reroute** (`object`) - Fast Reroute (Integer, String)
        - **lsa** (`object`) - LSA (Object)

Elements:
- group_pacing
- min_arrival
- refresh
          - **group_pacing** (`object`) - Group Pacing (Integer, String)
          - **min_arrival** (`object`) - Min Arrival (Integer, String)
          - **refresh** (`object`) - Refresh (Integer, String)
        - **pacing** (`object`) - Pacing (Object)

Elements:
- flood
          - **flood** (`object`) - Flood (Integer, String)
        - **graceful_shutdown** (`object`) - Graceful Shutdown (Object)

Elements:
- initial_delay
- retain_routes
          - **initial_delay** (`object`) - Initial Delay (Integer, String)
          - **retain_routes** (`object`) - Retain Routes (Integer, String)
      - **nsf_interval** (`object`) - Nsf Interval (Integer, String)
      - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
      - **nsf_flush_delay_time** (`object`) - Nsf Flush Delay Time (Integer, String)
      - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
      - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
      - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
      - **nsf_ietf_strict_lsa_checking** (`boolean`) - Nsf Ietf Strict LSA Checking (Boolean)
      - **nsf_ietf_helper_disable** (`boolean`) - Nsf Ietf Helper Disable (Boolean)
      - **address_family_ipv4_unicast** (`boolean`) - Address Family Ipv4 Unicast (Boolean)
      - **maximum_interfaces** (`object`) - Maximum Interfaces (Integer, String)
      - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
      - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
      - **maximum_redistributed_prefixes_threshold** (`object`) - Maximum Redistributed Prefixes Threshold (Integer, String)
      - **maximum_redistributed_prefixes_warning_only** (`boolean`) - Maximum Redistributed Prefixes Warning Only (Boolean)
      - **queue_limit_high** (`object`) - Queue Limit High (Integer, String)
      - **queue_limit_medium** (`object`) - Queue Limit Medium (Integer, String)
      - **queue_limit_low** (`object`) - Queue Limit Low (Integer, String)
      - **queue_dispatch_incoming** (`object`) - Queue Dispatch Incoming (Integer, String)
      - **queue_dispatch_rate_limited_lsa** (`object`) - Queue Dispatch Rate Limited LSA (Integer, String)
      - **queue_dispatch_flush_lsa** (`object`) - Queue Dispatch Flush LSA (Integer, String)
      - **queue_dispatch_spf_lsa_limit** (`object`) - Queue Dispatch Spf LSA Limit (Integer, String)
      - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- mask (required)
- not_advertise
- tag
        - **address** (`object`) **(required)** - Address (String, String)
        - **mask** (`object`) **(required)** - Mask (String, Integer, String)
        - **not_advertise** (`boolean`) - Not Advertise (Boolean)
        - **tag** (`object`) - Tag (Integer, String)
      - **spf_prefix_priority_route_policy** (`object`) - Spf Prefix Priority Route Policy (String, String)
      - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- srlg_protection_weighted_...
        - **enable** (`boolean`) - Enable (Boolean)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
        - **srlg_protection_weighted_global** (`boolean`) - Srlg Protection Weighted Global (Boolean)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
        - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
        - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
        - **ti_lfa** (`object`) - Ti Lfa (String, String)
        - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
          - **downstream_index** (`object`) - Downstream Index (Integer, String)
          - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
          - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
          - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
          - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
          - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
          - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
          - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
          - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
          - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
          - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
          - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
          - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
          - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
          - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
          - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
        - **enable** (`boolean`) - Enable (Boolean)
        - **priority_limit** (`object`) - Priority Limit (String, String)
        - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
        - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
      - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
      - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
      - **weight** (`object`) - Weight (Integer, String)
      - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
      - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
      - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
      - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
      - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
        - **mode** (`object`) - Mode (String, String)
        - **global_block_from** (`object`) - Global Block From (Integer, String)
        - **global_block_to** (`object`) - Global Block To (Integer, String)
        - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
        - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
        - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
        - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
        - **forwarding** (`object`) - Forwarding (String, String)
      - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position
        - **name** (`object`) **(required)** - Name (String, String)
        - **bit_position** (`object`) - Bit Position (Integer, String)
      - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- number (required)
- priority
- microloop_avoidance_disable
- prefix_metric
- met...
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **microloop_avoidance_disable** (`boolean`) - Microloop Avoidance Disable (Boolean)
        - **prefix_metric** (`boolean`) - Prefix Metric (Boolean)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **advertise_definition** (`boolean`) - Advertise Definition (Boolean)
        - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
        - **affinity_exclude_any** (`array`) - Affinity Exclude Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_include_any** (`array`) - Affinity Include Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **affinity_include_all** (`array`) - Affinity Include All (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **srlg_exclude_any** (`array`) - Srlg Exclude Any (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
      - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
        - **type** (`object`) - Type (String, String)
        - **keychain** (`object`) - Keychain (String, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **algorithm** (`object`) **(required)** - Algorithm (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) **(required)** - Password (String, String)
        - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **password_type** (`object`) - Password Type (Integer, String)
          - **password** (`object`) - Password (String, String)
      - **network** (`object`) - Network (String, String)
      - **external_out** (`object`) - External Out (String, String)
      - **summary_in** (`object`) - Summary In (String, String)
      - **adjacency_stagger_disable** (`boolean`) - Adjacency Stagger Disable (Boolean)
      - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
      - **adjacency_stagger_simultaneous_neighbors** (`object`) - Adjacency Stagger Simultaneous Neighbors (Integer, String)
      - **snmp_context** (`object`) - SNMP Context (String, String)
      - **snmp_trap_rate_limit_min** (`object`) - SNMP Trap Rate Limit Min (Integer, String)
      - **snmp_trap_rate_limit_max** (`object`) - SNMP Trap Rate Limit Max (Integer, String)
      - **monitor_convergence** (`boolean`) - Monitor Convergence (Boolean)
      - **monitor_convergence_prefix_list** (`object`) - Monitor Convergence Prefix List (String, String)
      - **monitor_convergence_track_summary_routes** (`boolean`) - Monitor Convergence Track Summary Routes (Boolean)
      - **monitor_convergence_track_external_routes** (`boolean`) - Monitor Convergence Track External Routes (Boolean)
      - **monitor_convergence_track_ip_frr** (`boolean`) - Monitor Convergence Track IP Frr (Boolean)
      - **ucmp** (`boolean`) - Ucmp (Boolean)
      - **ucmp_variance** (`object`) - Ucmp Variance (Integer, String)
      - **ucmp_prefix_list** (`object`) - Ucmp Prefix List (String, String)
      - **ucmp_exclude_interfaces** (`array`) - Ucmp Exclude Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **ucmp_delay_interval** (`object`) - Ucmp Delay Interval (Integer, String)
      - **srlg_admin_weight** (`object`) - Srlg Admin Weight (Integer, String)
      - **srlg_names** (`array`) - Srlg Names (List - Object)

Elements:
- name (required)
- admin_weight
        - **name** (`object`) **(required)** - Name (String, String)
        - **admin_weight** (`object`) - Admin Weight (Integer, String)
      - **max_external_lsa** (`object`) - Max External LSA (Integer, String)
      - **max_external_lsa_threshold** (`object`) - Max External LSA Threshold (Integer, String)
      - **max_external_lsa_suppress_neighbor** (`boolean`) - Max External LSA Suppress Neighbor (Boolean)
      - **max_external_lsa_warning_only** (`boolean`) - Max External LSA Warning Only (Boolean)
      - **exchange_timer** (`object`) - Exchange Timer (Integer, String)
      - **exchange_timer_hold_time** (`object`) - Exchange Timer Hold Time (Integer, String)
      - **exchange_timer_recovery_count** (`object`) - Exchange Timer Recovery Count (Integer, String)
      - **distribute_link_state** (`boolean`) - Distribute Link State (Boolean)
      - **distribute_link_state_instance_id** (`object`) - Distribute Link State Instance ID (Integer, String)
      - **distribute_link_state_throttle** (`object`) - Distribute Link State Throttle (Integer, String)
      - **distribute_link_state_excl_external** (`boolean`) - Distribute Link State Excl External (Boolean)
      - **distribute_link_state_allow_prefix_route_policy** (`object`) - Distribute Link State Allow Prefix Route Policy (String, String)
      - **distribute_link_state_follow_on** (`object`) - Distribute Link State Follow On (Integer, String)
      - **nsr** (`object`) - Nsr (String, String)
      - **protocol_shutdown** (`object`) - Protocol Shutdown (String, String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- domain_id_type
- domain_id_value
- domain_id_secondaries
- domain_ta...
        - **name** (`object`) **(required)** - Name (String, String)
        - **domain_id_type** (`object`) - Domain ID Type (String, String)
        - **domain_id_value** (`object`) - Domain ID Value (String, String)
        - **domain_id_secondaries** (`array`) - Domain ID Secondaries (List - Object)

Elements:
- type (required)
- value (required)
          - **type** (`object`) **(required)** - Type (String, String)
          - **value** (`object`) **(required)** - Value (String, String)
        - **domain_tag** (`object`) - Domain Tag (Integer, String)
        - **disable_dn_bit_check** (`boolean`) - Disable Dn Bit Check (Boolean)
        - **log_adjacency_changes** (`object`) - Log Adjacency Changes (String, String)
        - **router_id** (`object`) - Router ID (String, String)
        - **redistribute_connected** (`boolean`) - Redistribute Connected (Boolean)
        - **redistribute_connected_tag** (`object`) - Redistribute Connected Tag (Integer, String)
        - **redistribute_connected_metric_type** (`object`) - Redistribute Connected Metric Type (Integer, String)
        - **redistribute_connected_route_policy** (`object`) - Redistribute Connected Route Policy (String, String)
        - **redistribute_connected_metric** (`object`) - Redistribute Connected Metric (Integer, String)
        - **redistribute_connected_metric_use_rib_metric** (`boolean`) - Redistribute Connected Metric Use Rib Metric (Boolean)
        - **redistribute_connected_lsa_type_summary** (`boolean`) - Redistribute Connected LSA Type Summary (Boolean)
        - **redistribute_connected_nssa_only** (`boolean`) - Redistribute Connected Nssa Only (Boolean)
        - **redistribute_static** (`boolean`) - Redistribute Static (Boolean)
        - **redistribute_static_tag** (`object`) - Redistribute Static Tag (Integer, String)
        - **redistribute_static_metric_type** (`object`) - Redistribute Static Metric Type (Integer, String)
        - **redistribute_static_route_policy** (`object`) - Redistribute Static Route Policy (String, String)
        - **redistribute_static_metric** (`object`) - Redistribute Static Metric (Integer, String)
        - **redistribute_static_metric_use_rib_metric** (`boolean`) - Redistribute Static Metric Use Rib Metric (Boolean)
        - **redistribute_static_lsa_type_summary** (`boolean`) - Redistribute Static LSA Type Summary (Boolean)
        - **redistribute_static_nssa_only** (`boolean`) - Redistribute Static Nssa Only (Boolean)
        - **redistribute_bgp** (`array`) - Redistribute BGP (List - Object)

Elements:
- asn (required)
- tag
- metric_type
- route_policy
- preserve_med
- metric
...
          - **asn** (`object`) **(required)** - Asn (String, Integer, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **metric_type** (`object`) - Metric Type (Integer, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **preserve_med** (`boolean`) - Preserve Med (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
          - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
          - **nssa_only** (`boolean`) - Nssa Only (Boolean)
        - **redistribute_isis** (`array`) - Redistribute ISIS (List - Object)

Elements:
- process (required)
- level_1
- level_2
- level_1_2
- tag
- metric_type
- ...
          - **process** (`object`) **(required)** - Process (String, String)
          - **level_1** (`boolean`) - Level 1 (Boolean)
          - **level_2** (`boolean`) - Level 2 (Boolean)
          - **level_1_2** (`boolean`) - Level 1 2 (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
          - **metric_type** (`object`) - Metric Type (Integer, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
          - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
          - **nssa_only** (`boolean`) - Nssa Only (Boolean)
        - **redistribute_ospf** (`array`) - Redistribute OSPF (List - Object)

Elements:
- process (required)
- tag
- metric_type
- route_policy
- match_internal
- ...
          - **process** (`object`) **(required)** - Process (String, String)
          - **tag** (`object`) - Tag (Integer, String)
          - **metric_type** (`object`) - Metric Type (Integer, String)
          - **route_policy** (`object`) - Route Policy (String, String)
          - **match_internal** (`boolean`) - Match Internal (Boolean)
          - **match_external** (`boolean`) - Match External (Boolean)
          - **match_external_one** (`boolean`) - Match External One (Boolean)
          - **match_external_two** (`boolean`) - Match External Two (Boolean)
          - **match_nssa_external** (`boolean`) - Match Nssa External (Boolean)
          - **match_nssa_external_one** (`boolean`) - Match Nssa External One (Boolean)
          - **match_nssa_external_two** (`boolean`) - Match Nssa External Two (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_use_rib_metric** (`boolean`) - Metric Use Rib Metric (Boolean)
          - **lsa_type_summary** (`boolean`) - LSA Type Summary (Boolean)
          - **nssa_only** (`boolean`) - Nssa Only (Boolean)
        - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
        - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
        - **distribute_list_out_acl** (`object`) - Distribute List Out ACL (String, String)
        - **distribute_list_out_connected_acl** (`object`) - Distribute List Out Connected ACL (String, String)
        - **distribute_list_out_static_acl** (`object`) - Distribute List Out Static ACL (String, String)
        - **distribute_list_out_bgp_asn** (`object`) - Distribute List Out BGP Asn (String, Integer, String)
        - **distribute_list_out_bgp_acl** (`object`) - Distribute List Out BGP ACL (String, String)
        - **distribute_list_out_ospf_process** (`object`) - Distribute List Out OSPF Process (String, String)
        - **distribute_list_out_ospf_acl** (`object`) - Distribute List Out OSPF ACL (String, String)
        - **packet_size** (`object`) - Packet Size (Integer, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **security_ttl** (`object`) - Security TTL (String, String)
        - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
        - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
        - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
        - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
        - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
        - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
        - **default_information_originate_route_policy** (`object`) - Default Information Originate Route Policy (String, String)
        - **default_metric** (`object`) - Default Metric (Integer, String)
        - **distance_sources** (`array`) - Distance Sources (List - Object)

Elements:
- address (required)
- wildcard (required)
- distance (required)
- acl
          - **address** (`object`) **(required)** - Address (String, String)
          - **wildcard** (`object`) **(required)** - Wildcard (String, String)
          - **distance** (`object`) **(required)** - Distance (Integer, String)
          - **acl** (`object`) - ACL (String, String)
        - **distance_ospf_intra_area** (`object`) - Distance OSPF Intra Area (Integer, String)
        - **distance_ospf_inter_area** (`object`) - Distance OSPF Inter Area (Integer, String)
        - **distance_ospf_external** (`object`) - Distance OSPF External (Integer, String)
        - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
        - **auto_cost_disable** (`boolean`) - Auto Cost Disable (Boolean)
        - **ignore_lsa_mospf** (`boolean`) - Ignore LSA Mospf (Boolean)
        - **capability_opaque_disable** (`boolean`) - Capability Opaque Disable (Boolean)
        - **capability_lls_disable** (`boolean`) - Capability Lls Disable (Boolean)
        - **capability_type7_prefer** (`boolean`) - Capability Type7 Prefer (Boolean)
        - **max_metric** (`object`) - Max Metric (Object)

Elements:
- router_lsa
          - **router_lsa** (`object`) - Router LSA (Object)

Elements:
- enable
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- external_lsa_...
            - **enable** (`boolean`) - Enable (Boolean)
            - **include_stub** (`boolean`) - Include Stub (Boolean)
            - **summary_lsa** (`boolean`) - Summary LSA (Boolean)
            - **summary_lsa_metric** (`object`) - Summary LSA Metric (Integer, String)
            - **external_lsa** (`boolean`) - External LSA (Boolean)
            - **external_lsa_metric** (`object`) - External LSA Metric (Integer, String)
            - **on_startup** (`object`) - On Startup (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa
- ...
            - **on_switchover** (`object`) - On Switchover (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_lsa...
            - **on_proc_restart** (`object`) - On Proc Restart (Object)

Elements:
- time
- wait_for_bgp
- include_stub
- summary_lsa
- summary_lsa_metric
- external_l...
        - **max_lsa** (`object`) - Max LSA (Integer, String)
        - **max_lsa_threshold** (`object`) - Max LSA Threshold (Integer, String)
        - **max_lsa_warning_only** (`boolean`) - Max LSA Warning Only (Boolean)
        - **max_lsa_ignore_time** (`object`) - Max LSA Ignore Time (Integer, String)
        - **max_lsa_ignore_count** (`object`) - Max LSA Ignore Count (Integer, String)
        - **max_lsa_reset_time** (`object`) - Max LSA Reset Time (Integer, String)
        - **timers** (`object`) - Timers (Object)

Elements:
- throttle
- lsa
- pacing
          - **throttle** (`object`) - Throttle (Object)

Elements:
- spf_initial_delay
- spf_second_delay
- spf_maximum_delay
- lsa_all_initial_delay
- lsa_al...
            - **spf_initial_delay** (`object`) - Spf Initial Delay (Integer, String)
            - **spf_second_delay** (`object`) - Spf Second Delay (Integer, String)
            - **spf_maximum_delay** (`object`) - Spf Maximum Delay (Integer, String)
            - **lsa_all_initial_delay** (`object`) - LSA All Initial Delay (Integer, String)
            - **lsa_all_minimum_delay** (`object`) - LSA All Minimum Delay (Integer, String)
            - **lsa_all_maximum_delay** (`object`) - LSA All Maximum Delay (Integer, String)
            - **fast_reroute** (`object`) - Fast Reroute (Integer, String)
          - **lsa** (`object`) - LSA (Object)

Elements:
- group_pacing
- min_arrival
- refresh
            - **group_pacing** (`object`) - Group Pacing (Integer, String)
            - **min_arrival** (`object`) - Min Arrival (Integer, String)
            - **refresh** (`object`) - Refresh (Integer, String)
          - **pacing** (`object`) - Pacing (Object)

Elements:
- flood
            - **flood** (`object`) - Flood (Integer, String)
        - **nsf_interval** (`object`) - Nsf Interval (Integer, String)
        - **nsf_lifetime** (`object`) - Nsf Lifetime (Integer, String)
        - **nsf_flush_delay_time** (`object`) - Nsf Flush Delay Time (Integer, String)
        - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
        - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
        - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
        - **nsf_ietf_strict_lsa_checking** (`boolean`) - Nsf Ietf Strict LSA Checking (Boolean)
        - **nsf_ietf_helper_disable** (`boolean`) - Nsf Ietf Helper Disable (Boolean)
        - **address_family_ipv4_unicast** (`boolean`) - Address Family Ipv4 Unicast (Boolean)
        - **maximum_interfaces** (`object`) - Maximum Interfaces (Integer, String)
        - **maximum_paths** (`object`) - Maximum Paths (Integer, String)
        - **maximum_redistributed_prefixes** (`object`) - Maximum Redistributed Prefixes (Integer, String)
        - **maximum_redistributed_prefixes_threshold** (`object`) - Maximum Redistributed Prefixes Threshold (Integer, String)
        - **maximum_redistributed_prefixes_warning_only** (`boolean`) - Maximum Redistributed Prefixes Warning Only (Boolean)
        - **queue_limit_high** (`object`) - Queue Limit High (Integer, String)
        - **queue_limit_medium** (`object`) - Queue Limit Medium (Integer, String)
        - **queue_limit_low** (`object`) - Queue Limit Low (Integer, String)
        - **queue_dispatch_incoming** (`object`) - Queue Dispatch Incoming (Integer, String)
        - **queue_dispatch_rate_limited_lsa** (`object`) - Queue Dispatch Rate Limited LSA (Integer, String)
        - **queue_dispatch_flush_lsa** (`object`) - Queue Dispatch Flush LSA (Integer, String)
        - **queue_dispatch_spf_lsa_limit** (`object`) - Queue Dispatch Spf LSA Limit (Integer, String)
        - **summary_prefixes** (`array`) - Summary Prefixes (List - Object)

Elements:
- address (required)
- mask (required)
- not_advertise
- tag
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, Integer, String)
          - **not_advertise** (`boolean`) - Not Advertise (Boolean)
          - **tag** (`object`) - Tag (Integer, String)
        - **spf_prefix_priority_route_policy** (`object`) - Spf Prefix Priority Route Policy (String, String)
        - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
          - **enable** (`boolean`) - Enable (Boolean)
          - **priority_limit** (`object`) - Priority Limit (String, String)
          - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **downstream_index** (`object`) - Downstream Index (Integer, String)
            - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
            - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
            - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
            - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
            - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
            - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
            - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
            - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
            - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
            - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
            - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
            - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
            - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
            - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
            - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
        - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
          - **enable** (`boolean`) - Enable (Boolean)
          - **priority_limit** (`object`) - Priority Limit (String, String)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
        - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
        - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
        - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
        - **weight** (`object`) - Weight (Integer, String)
        - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
        - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
        - **microloop_avoidance** (`object`) - Microloop Avoidance (String, String)
        - **microloop_avoidance_rib_update_delay** (`object`) - Microloop Avoidance Rib Update Delay (Integer, String)
        - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **type** (`object`) - Type (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **algorithm** (`object`) **(required)** - Algorithm (String, String)
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) **(required)** - Password (String, String)
          - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
        - **network** (`object`) - Network (String, String)
        - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
          - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- te_metric_incremen...
            - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
            - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
            - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
            - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
            - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
            - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
        - **flood_reduction** (`object`) - Flood Reduction (String, String)
        - **demand_circuit** (`object`) - Demand Circuit (String, String)
        - **mtu_ignore** (`object`) - MTU Ignore (String, String)
        - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
        - **passive** (`object`) - Passive (String, String)
        - **external_out** (`object`) - External Out (String, String)
        - **summary_in** (`object`) - Summary In (String, String)
        - **adjacency_stagger_disable** (`boolean`) - Adjacency Stagger Disable (Boolean)
        - **adjacency_stagger_initial_neighbors** (`object`) - Adjacency Stagger Initial Neighbors (Integer, String)
        - **adjacency_stagger_simultaneous_neighbors** (`object`) - Adjacency Stagger Simultaneous Neighbors (Integer, String)
        - **snmp_context** (`object`) - SNMP Context (String, String)
        - **snmp_trap** (`boolean`) - SNMP Trap (Boolean)
        - **ucmp** (`boolean`) - Ucmp (Boolean)
        - **ucmp_variance** (`object`) - Ucmp Variance (Integer, String)
        - **ucmp_prefix_list** (`object`) - Ucmp Prefix List (String, String)
        - **ucmp_exclude_interfaces** (`array`) - Ucmp Exclude Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **ucmp_delay_interval** (`object`) - Ucmp Delay Interval (Integer, String)
        - **max_external_lsa** (`object`) - Max External LSA (Integer, String)
        - **max_external_lsa_threshold** (`object`) - Max External LSA Threshold (Integer, String)
        - **max_external_lsa_suppress_neighbor** (`boolean`) - Max External LSA Suppress Neighbor (Boolean)
        - **max_external_lsa_warning_only** (`boolean`) - Max External LSA Warning Only (Boolean)
        - **exchange_timer** (`object`) - Exchange Timer (Integer, String)
        - **exchange_timer_hold_time** (`object`) - Exchange Timer Hold Time (Integer, String)
        - **exchange_timer_recovery_count** (`object`) - Exchange Timer Recovery Count (Integer, String)
        - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- default_cost
- stub
- stub_no_summary
- nssa
- nssa_no_redistribution...
          - **id** (`object`) **(required)** - ID (String, Integer, String)
          - **default_cost** (`object`) - Default Cost (Integer, String)
          - **stub** (`boolean`) - Stub (Boolean)
          - **stub_no_summary** (`boolean`) - Stub No Summary (Boolean)
          - **nssa** (`boolean`) - Nssa (Boolean)
          - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
          - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
          - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
          - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
          - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
          - **nssa_translate_type7_always** (`boolean`) - Nssa Translate Type7 Always (Boolean)
          - **route_policy_in** (`object`) - Route Policy In (String, String)
          - **route_policy_out** (`object`) - Route Policy Out (String, String)
          - **external_out** (`object`) - External Out (String, String)
          - **summary_in** (`object`) - Summary In (String, String)
          - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
            - **type** (`object`) - Type (String, String)
            - **keychain** (`object`) - Keychain (String, String)
            - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **network** (`object`) - Network (String, String)
          - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
          - **cost** (`object`) - Cost (Integer, String)
          - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
            - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **priority** (`object`) - Priority (Integer, String)
          - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
          - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
          - **flood_reduction** (`object`) - Flood Reduction (String, String)
          - **demand_circuit** (`object`) - Demand Circuit (String, String)
          - **mtu_ignore** (`object`) - MTU Ignore (String, String)
          - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
          - **passive** (`object`) - Passive (String, String)
          - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
          - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
          - **packet_size** (`object`) - Packet Size (Integer, String)
          - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
          - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
          - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
          - **security_ttl** (`object`) - Security TTL (String, String)
          - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
          - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
          - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
            - **enable** (`boolean`) - Enable (Boolean)
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
            - **enable** (`boolean`) - Enable (Boolean)
            - **priority_limit** (`object`) - Priority Limit (String, String)
            - **load_sharing_disable** (`boolean`) - Load Sharing Disable (Boolean)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
          - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
          - **weight** (`object`) - Weight (Integer, String)
          - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
          - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- address (required)
- mask (required)
- advertise
            - **address** (`object`) **(required)** - Address (String, String)
            - **mask** (`object`) **(required)** - Mask (String, Integer, String)
            - **advertise** (`boolean`) - Advertise (Boolean)
          - **virtual_links** (`array`) - Virtual Links (List - Object)

Elements:
- address (required)
- hello_interval
- dead_interval
- retransmit_interval
- t...
            - **address** (`object`) **(required)** - Address (String, String)
            - **hello_interval** (`object`) - Hello Interval (Integer, String)
            - **dead_interval** (`object`) - Dead Interval (Integer, String)
            - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
            - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **sham_links** (`array`) - Sham Links (List - Object)

Elements:
- local_address (required)
- remote_address (required)
- cost
- hello_interval
- d...
            - **local_address** (`object`) **(required)** - Local Address (String, String)
            - **remote_address** (`object`) **(required)** - Remote Address (String, String)
            - **cost** (`object`) - Cost (Integer, String)
            - **hello_interval** (`object`) - Hello Interval (Integer, String)
            - **dead_interval** (`object`) - Dead Interval (Integer, String)
            - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
            - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- authentication
- network
- mpls_ldp_sync
- cost
- cost_fallbac...
            - **name** (`object`) **(required)** - Name (String, String)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
            - **network** (`object`) - Network (String, String)
            - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
            - **cost** (`object`) - Cost (Integer, String)
            - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
- anomaly_delay
            - **hello_interval** (`object`) - Hello Interval (Integer, String)
            - **dead_interval** (`object`) - Dead Interval (Integer, String)
            - **priority** (`object`) - Priority (Integer, String)
            - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
            - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
            - **flood_reduction** (`object`) - Flood Reduction (String, String)
            - **demand_circuit** (`object`) - Demand Circuit (String, String)
            - **mtu_ignore** (`object`) - MTU Ignore (String, String)
            - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
            - **passive** (`object`) - Passive (String, String)
            - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
            - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
            - **packet_size** (`object`) - Packet Size (Integer, String)
            - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
            - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
            - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
            - **security_ttl** (`object`) - Security TTL (String, String)
            - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
            - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
            - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
            - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- priority_limit
- use_candidate_only
- exclude_interfaces
- lfa_cand...
            - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- priority_limit
- load_sharing_disable
- use_candidate_only
- tieb...
            - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
            - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
            - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
            - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
            - **weight** (`object`) - Weight (Integer, String)
            - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
            - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
            - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
            - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- priority
- poll_interval
- cost
            - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
            - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
      - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- default_cost
- stub
- stub_no_summary
- nssa
- nssa_no_redistribution...
        - **id** (`object`) **(required)** - ID (String, Integer, String)
        - **default_cost** (`object`) - Default Cost (Integer, String)
        - **stub** (`boolean`) - Stub (Boolean)
        - **stub_no_summary** (`boolean`) - Stub No Summary (Boolean)
        - **nssa** (`boolean`) - Nssa (Boolean)
        - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
        - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
        - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
        - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
        - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
        - **nssa_translate_type7_always** (`boolean`) - Nssa Translate Type7 Always (Boolean)
        - **mpls_traffic_eng** (`boolean`) - Mpls Traffic Eng (Boolean)
        - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
        - **mpls_ldp_sync_igp_shortcuts** (`object`) - Mpls Ldp Sync Igp Shortcuts (String, String)
        - **mpls_ldp_auto_config** (`boolean`) - Mpls Ldp Auto Config (Boolean)
        - **route_policy_in** (`object`) - Route Policy In (String, String)
        - **route_policy_out** (`object`) - Route Policy Out (String, String)
        - **external_out** (`object`) - External Out (String, String)
        - **summary_in** (`object`) - Summary In (String, String)
        - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
          - **mode** (`object`) - Mode (String, String)
          - **global_block_from** (`object`) - Global Block From (Integer, String)
          - **global_block_to** (`object`) - Global Block To (Integer, String)
          - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
          - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
          - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
          - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
          - **forwarding** (`object`) - Forwarding (String, String)
        - **distribute_link_state_disable** (`boolean`) - Distribute Link State Disable (Boolean)
        - **distribute_link_state_excl_nssa** (`boolean`) - Distribute Link State Excl Nssa (Boolean)
        - **distribute_link_state_excl_summary** (`boolean`) - Distribute Link State Excl Summary (Boolean)
        - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
          - **type** (`object`) - Type (String, String)
          - **keychain** (`object`) - Keychain (String, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **algorithm** (`object`) **(required)** - Algorithm (String, String)
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) **(required)** - Password (String, String)
          - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
            - **password_type** (`object`) - Password Type (Integer, String)
            - **password** (`object`) - Password (String, String)
        - **network** (`object`) - Network (String, String)
        - **cost** (`object`) - Cost (Integer, String)
        - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- anomaly_delay
          - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
            - **igp_metric_increment** (`object`) - Igp Metric Increment (Integer, String)
            - **igp_metric_multiplier** (`object`) - Igp Metric Multiplier (Integer, String)
            - **igp_metric_value** (`object`) - Igp Metric Value (Integer, String)
            - **igp_metric_disable** (`boolean`) - Igp Metric Disable (Boolean)
            - **te_metric_increment** (`object`) - Te Metric Increment (Integer, String)
            - **te_metric_multiplier** (`object`) - Te Metric Multiplier (Integer, String)
            - **te_metric_value** (`object`) - Te Metric Value (Integer, String)
            - **te_metric_disable** (`boolean`) - Te Metric Disable (Boolean)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
        - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
        - **flood_reduction** (`object`) - Flood Reduction (String, String)
        - **demand_circuit** (`object`) - Demand Circuit (String, String)
        - **mtu_ignore** (`object`) - MTU Ignore (String, String)
        - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
        - **passive** (`object`) - Passive (String, String)
        - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
        - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
        - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
        - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
        - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
        - **security_ttl** (`object`) - Security TTL (String, String)
        - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
        - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
        - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
        - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
          - **enable** (`boolean`) - Enable (Boolean)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
          - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
          - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
          - **ti_lfa** (`object`) - Ti Lfa (String, String)
          - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **downstream_index** (`object`) - Downstream Index (Integer, String)
            - **downstream_disable** (`boolean`) - Downstream Disable (Boolean)
            - **lc_disjoint_index** (`object`) - Lc Disjoint Index (Integer, String)
            - **lc_disjoint_disable** (`boolean`) - Lc Disjoint Disable (Boolean)
            - **lowest_backup_metric_index** (`object`) - Lowest Backup Metric Index (Integer, String)
            - **lowest_backup_metric_disable** (`boolean`) - Lowest Backup Metric Disable (Boolean)
            - **node_protecting_index** (`object`) - Node Protecting Index (Integer, String)
            - **node_protecting_disable** (`boolean`) - Node Protecting Disable (Boolean)
            - **primary_path_index** (`object`) - Primary Path Index (Integer, String)
            - **primary_path_disable** (`boolean`) - Primary Path Disable (Boolean)
            - **secondary_path_index** (`object`) - Secondary Path Index (Integer, String)
            - **secondary_path_disable** (`boolean`) - Secondary Path Disable (Boolean)
            - **interface_disjoint_index** (`object`) - Interface Disjoint Index (Integer, String)
            - **interface_disjoint_disable** (`boolean`) - Interface Disjoint Disable (Boolean)
            - **srlg_disjoint_index** (`object`) - Srlg Disjoint Index (Integer, String)
            - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
        - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
          - **enable** (`boolean`) - Enable (Boolean)
          - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
          - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
        - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
        - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
        - **weight** (`object`) - Weight (Integer, String)
        - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
        - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
        - **ranges** (`array`) - Ranges (List - Object)

Elements:
- address (required)
- mask (required)
- advertise
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) **(required)** - Mask (String, Integer, String)
          - **advertise** (`boolean`) - Advertise (Boolean)
        - **multi_area_interfaces** (`array`) - Multi Area Interfaces (List - Object)

Elements:
- name (required)
- authentication
- cost
- cost_fallback
- hello_inter...
          - **name** (`object`) **(required)** - Name (String, String)
          - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
            - **type** (`object`) - Type (String, String)
            - **keychain** (`object`) - Keychain (String, String)
            - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **cost** (`object`) - Cost (Integer, String)
          - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
            - **cost** (`object`) - Cost (Integer, String)
            - **threshold** (`object`) - Threshold (Integer, String)
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
          - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
          - **mtu_ignore** (`object`) - MTU Ignore (String, String)
          - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
          - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
          - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
          - **packet_size** (`object`) - Packet Size (Integer, String)
          - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
            - **enable** (`boolean`) - Enable (Boolean)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
            - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
            - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
            - **ti_lfa** (`object`) - Ti Lfa (String, String)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
            - **enable** (`boolean`) - Enable (Boolean)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
          - **passive** (`object`) - Passive (String, String)
          - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
          - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- poll_interval
- cost
            - **address** (`object`) **(required)** - Address (String, String)
            - **database_filter_all_out** (`boolean`) - Database Filter All Out (Boolean)
            - **poll_interval** (`object`) - Poll Interval (Integer, String)
            - **cost** (`object`) - Cost (Integer, String)
        - **virtual_links** (`array`) - Virtual Links (List - Object)

Elements:
- address (required)
- hello_interval
- dead_interval
- retransmit_interval
- t...
          - **address** (`object`) **(required)** - Address (String, String)
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
          - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
          - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
            - **type** (`object`) - Type (String, String)
            - **keychain** (`object`) - Keychain (String, String)
            - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- authentication
- network
- mpls_ldp_sync
- cost
- cost_fallbac...
          - **name** (`object`) **(required)** - Name (String, String)
          - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- keychain
- message_digest_keys
- key
            - **type** (`object`) - Type (String, String)
            - **keychain** (`object`) - Keychain (String, String)
            - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- algorithm (required)
- password_type
- password (requir...
            - **key** (`object`) - Key (Object)

Elements:
- password_type
- password
          - **network** (`object`) - Network (String, String)
          - **mpls_ldp_sync** (`object`) - Mpls Ldp Sync (String, String)
          - **cost** (`object`) - Cost (Integer, String)
          - **cost_fallback** (`object`) - Cost Fallback (Object)

Elements:
- cost
- threshold
- anomaly_delay
            - **cost** (`object`) - Cost (Integer, String)
            - **threshold** (`object`) - Threshold (Integer, String)
            - **anomaly_delay** (`object`) - Anomaly Delay (Object)

Elements:
- igp_metric_increment
- igp_metric_multiplier
- igp_metric_value
- igp_metric_disable...
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **priority** (`object`) - Priority (Integer, String)
          - **retransmit_interval** (`object`) - Retransmit Interval (Integer, String)
          - **transmit_delay** (`object`) - Transmit Delay (Integer, String)
          - **flood_reduction** (`object`) - Flood Reduction (String, String)
          - **demand_circuit** (`object`) - Demand Circuit (String, String)
          - **mtu_ignore** (`object`) - MTU Ignore (String, String)
          - **database_filter_all_out** (`object`) - Database Filter All Out (String, String)
          - **passive** (`object`) - Passive (String, String)
          - **distribute_list_in_acl** (`object`) - Distribute List In ACL (String, String)
          - **distribute_list_in_route_policy** (`object`) - Distribute List In Route Policy (String, String)
          - **packet_size** (`object`) - Packet Size (Integer, String)
          - **bfd_fast_detect** (`object`) - BFD Fast Detect (String, String)
          - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
          - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
          - **security_ttl** (`object`) - Security TTL (String, String)
          - **security_ttl_hops** (`object`) - Security TTL Hops (Integer, String)
          - **prefix_suppression** (`object`) - Prefix Suppression (String, String)
          - **fast_reroute_disable** (`boolean`) - Fast Reroute Disable (Boolean)
          - **fast_reroute_per_prefix** (`object`) - Fast Reroute Per Prefix (Object)

Elements:
- enable
- use_candidate_only
- remote_lfa_tunnel_mpls_ldp
- remote_lfa_disa...
            - **enable** (`boolean`) - Enable (Boolean)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **remote_lfa_tunnel_mpls_ldp** (`boolean`) - Remote Lfa Tunnel Mpls Ldp (Boolean)
            - **remote_lfa_disable** (`boolean`) - Remote Lfa Disable (Boolean)
            - **remote_lfa_maximum_cost** (`object`) - Remote Lfa Maximum Cost (Integer, String)
            - **ti_lfa** (`object`) - Ti Lfa (String, String)
            - **tiebreaker** (`object`) - Tiebreaker (Object)

Elements:
- downstream_index
- downstream_disable
- lc_disjoint_index
- lc_disjoint_disable
- lowes...
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
          - **fast_reroute_per_link** (`object`) - Fast Reroute Per Link (Object)

Elements:
- enable
- use_candidate_only
- exclude_interfaces
- lfa_candidate_interfaces
...
            - **enable** (`boolean`) - Enable (Boolean)
            - **use_candidate_only** (`object`) - Use Candidate Only (String, String)
            - **exclude_interfaces** (`array`) - Exclude Interfaces (List - Object)

Elements:
- name (required)
            - **lfa_candidate_interfaces** (`array`) - Lfa Candidate Interfaces (List - Object)

Elements:
- name (required)
            - **srlg_disjoint_disable** (`boolean`) - Srlg Disjoint Disable (Boolean)
          - **loopback_stub_network** (`object`) - Loopback Stub Network (String, String)
          - **link_down_fast_detect** (`boolean`) - Link Down Fast Detect (Boolean)
          - **prefix_sid** (`object`) - Prefix Sid (Object)

Elements:
- index
- absolute
            - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **prefix_sid_strict_spf** (`object`) - Prefix Sid Strict Spf (Object)

Elements:
- index
- absolute
            - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- mode
- global_block_from
- global_block_to
- prefix_sid_map_advertise_local
- pref...
            - **mode** (`object`) - Mode (String, String)
            - **global_block_from** (`object`) - Global Block From (Integer, String)
            - **global_block_to** (`object`) - Global Block To (Integer, String)
            - **prefix_sid_map_advertise_local** (`boolean`) - Prefix Sid Map Advertise Local (Boolean)
            - **prefix_sid_map_receive_disable** (`boolean`) - Prefix Sid Map Receive Disable (Boolean)
            - **sr_prefer** (`boolean`) - Sr Prefer (Boolean)
            - **sr_prefer_prefix_list** (`object`) - Sr Prefer Prefix List (String, String)
            - **forwarding** (`object`) - Forwarding (String, String)
          - **weight** (`object`) - Weight (Integer, String)
          - **advertise_prefix_route_policy** (`object`) - Advertise Prefix Route Policy (String, String)
          - **delay_normalize_interval** (`object`) - Delay Normalize Interval (Integer, String)
          - **delay_normalize_offset** (`object`) - Delay Normalize Offset (Integer, String)
          - **affinity_flex_algos** (`array`) - Affinity Flex Algos (List - Object)

Elements:
- name (required)
            - **name** (`object`) **(required)** - Name (String, String)
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- database_filter_all_out
- priority
- poll_interval
- cost
            - **address** (`object`) **(required)** - Address (String, String)
            - **database_filter_all_out** (`boolean`) - Database Filter All Out (Boolean)
            - **priority** (`object`) - Priority (Integer, String)
            - **poll_interval** (`object`) - Poll Interval (Integer, String)
            - **cost** (`object`) - Cost (Integer, String)
          - **prefix_sid_algorithms** (`array`) - Prefix Sid Algorithms (List - Object)

Elements:
- number (required)
- index
- absolute
            - **number** (`object`) **(required)** - Number (Integer, String)
            - **index** (`object`) - Index (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
            - **absolute** (`object`) - Absolute (Object)

Elements:
- id (required)
- explicit_null
- n_flag_clear
          - **adjacency_sids** (`object`) - Adjacency Sids (Object)

Elements:
- index
- absolute
            - **index** (`array`) - Index (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
            - **absolute** (`array`) - Absolute (List - Object)

Elements:
- id (required)
- protected
- neighbor_address
    - **static_routes** (`object`) - Static Routes (Object)

Elements:
- address_family
- vrfs
      - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
        - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- prefixes
          - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
        - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- prefixes
          - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
        - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- prefixes
          - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
        - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- prefixes
          - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- interface
- ip
- bfd_fast_detect_minimum_interval
- bfd_fast_detect_multiplier
- ...
            - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- description
- tag
- distance
- permanent
- track
- metric
            - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- next_hops
- sr_policies
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family
        - **name** (`object`) **(required)** - Name (String, String)
        - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
          - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- prefixes
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- prefixes
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- prefixes
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
          - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- prefixes
            - **prefixes** (`array`) - Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- next_hops
- sr_policies
- vrfs
  - **routing_sets** (`array`) - Routing Sets (List - Object)

Elements:
- name (required)
- type (required)
- rpl (required)
    - **name** (`object`) **(required)** - Name (String, String)
    - **type** (`object`) **(required)** - Type (String, String)
    - **rpl** (`object`) **(required)** - Rpl (String, String)
  - **segment_routing** (`object`) - Segment Routing (Object)

Elements:
- enable
- global_block_from
- global_block_to
- local_block_from
- local_block_to
-...
    - **enable** (`boolean`) - Enable (Boolean)
    - **global_block_from** (`object`) - Global Block From (Integer, String)
    - **global_block_to** (`object`) - Global Block To (Integer, String)
    - **local_block_from** (`object`) - Local Block From (Integer, String)
    - **local_block_to** (`object`) - Local Block To (Integer, String)
    - **mapping_server** (`array`) - Mapping Server (List - Object)

Elements:
- address_family (required)
- prefix_sid_maps
      - **address_family** (`object`) **(required)** - Address Family (String, String)
      - **prefix_sid_maps** (`array`) - Prefix Sid Maps (List - Object)

Elements:
- prefix (required)
- length (required)
- sid_index (required)
- range
- atta...
        - **prefix** (`object`) **(required)** - Prefix (String, String)
        - **length** (`object`) **(required)** - Length (Integer, String)
        - **sid_index** (`object`) **(required)** - Sid Index (Integer, String)
        - **range** (`object`) - Range (Integer, String)
        - **attached** (`boolean`) - Attached (Boolean)
    - **srv6** (`object`) - Srv6 (Object)

Elements:
- enable
- encapsulation
- formats
- locators
- logging_locator_status
- sid_holdtime
      - **enable** (`boolean`) - Enable (Boolean)
      - **encapsulation** (`object`) - Encapsulation (Object)

Elements:
- hop_limit
- source_address
- traffic_class
        - **hop_limit** (`object`) - Hop Limit (Integer, String, String)
        - **source_address** (`object`) - Source Address (String, String)
        - **traffic_class** (`object`) - Traffic Class (Integer, String, String)
      - **formats** (`array`) - Formats (List - Object)

Elements:
- name (required)
- usid_local_id_block_explicit_from
- usid_local_id_block_explicit_...
        - **name** (`object`) **(required)** - Name (String, String)
        - **usid_local_id_block_explicit_from** (`object`) - Usid Local ID Block Explicit From (Integer, String)
        - **usid_local_id_block_explicit_to** (`object`) - Usid Local ID Block Explicit To (Integer, String)
        - **usid_wide_local_id_block_start** (`object`) - Usid Wide Local ID Block Start (Integer, String)
      - **locators** (`array`) - Locators (List - Object)

Elements:
- algorithm
- anycast
- length
- micro_segment_behavior_unode
- name (required)
- pr...
        - **algorithm** (`object`) - Algorithm (Integer, String)
        - **anycast** (`boolean`) - Anycast (Boolean)
        - **length** (`object`) - Length (Integer, String)
        - **micro_segment_behavior_unode** (`object`) - Micro Segment Behavior Unode (String, String)
        - **name** (`object`) **(required)** - Name (String, String)
        - **prefix** (`object`) - Prefix (String, String)
      - **logging_locator_status** (`boolean`) - Logging Locator Status (Boolean)
      - **sid_holdtime** (`object`) - Sid Holdtime (Integer, String)
    - **traffic_engineering** (`object`) - Traffic Engineering (Object)

Elements:
- affinity_maps
- bfd_session_bringup
- binding_sids
- candidate_paths
- cspf_ca...
      - **affinity_maps** (`array`) - Affinity Maps (List - Object)

Elements:
- name (required)
- bit_position (required)
        - **name** (`object`) **(required)** - Name (String, String)
        - **bit_position** (`object`) **(required)** - Bit Position (Integer, String)
      - **bfd_session_bringup** (`object`) - BFD Session Bringup (Integer, String)
      - **binding_sids** (`object`) - Binding Sids (Object)

Elements:
- dynamic
- explicit
        - **dynamic** (`object`) - Dynamic (String, String)
        - **explicit** (`object`) - Explicit (String, String)
      - **candidate_paths** (`array`) - Candidate Paths (List - Object)

Elements:
- type (required)
- source_address (required)
        - **type** (`object`) **(required)** - Type (String, String)
        - **source_address** (`object`) **(required)** - Source Address (String, String)
      - **cspf_cache_size** (`object`) - Cspf Cache Size (Integer, String)
      - **distribute_link_state** (`object`) - Distribute Link State (Object)

Elements:
- enable
- report_candidate_path_inactive
- throttle
        - **enable** (`boolean`) - Enable (Boolean)
        - **report_candidate_path_inactive** (`boolean`) - Report Candidate Path Inactive (Boolean)
        - **throttle** (`object`) - Throttle (Integer, String)
      - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- admin_distances
- flex_algos
        - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- type (required)
- distance (required)
          - **type** (`object`) **(required)** - Type (String, String)
          - **distance** (`object`) **(required)** - Distance (Integer, String)
        - **flex_algos** (`array`) - Flex Algos (List - Object)

Elements:
- type (required)
- distance (required)
          - **type** (`object`) **(required)** - Type (String, Integer, String)
          - **distance** (`object`) **(required)** - Distance (Integer, String)
      - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- affinities
- metric
        - **name** (`object`) **(required)** - Name (String, String)
        - **affinities** (`array`) - Affinities (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **metric** (`object`) - Metric (Integer, String)
      - **kshortest_paths** (`object`) - Kshortest Paths (Integer, String)
      - **logging** (`object`) - Logging (Object)

Elements:
- pcep_peer_status
- policy_status
        - **pcep_peer_status** (`boolean`) - Pcep Peer Status (Boolean)
        - **policy_status** (`boolean`) - Policy Status (Boolean)
      - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
      - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
      - **path_disable_algo_checks** (`object`) - Path Disable Algo Checks (Object)

Elements:
- strict_spf
        - **strict_spf** (`object`) - Strict Spf (Object)

Elements:
- all_areas
- areas
          - **all_areas** (`boolean`) - All Areas (Boolean)
          - **areas** (`array`) - Areas (List - Object)

Elements:
- id (required)
- protocol (required)
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **protocol** (`object`) **(required)** - Protocol (String, String)
      - **pcc** (`object`) - Pcc (Object)

Elements:
- dead_timer
- delegation_timeout
- initiated_orphan
- initiated_state
- keepalive_timer
- pces
...
        - **dead_timer** (`object`) - Dead Timer (Integer, String)
        - **delegation_timeout** (`object`) - Delegation Timeout (Integer, String)
        - **initiated_orphan** (`object`) - Initiated Orphan (Integer, String)
        - **initiated_state** (`object`) - Initiated State (Integer, String)
        - **keepalive_timer** (`object`) - Keepalive Timer (Integer, String)
        - **pces** (`array`) - Pces (List - Object)

Elements:
- address (required)
- password
- password_type
- pce_group
- precedence
- tcp_ao_includ...
          - **address** (`object`) **(required)** - Address (String, String, String)
          - **password** (`object`) - Password (String, String)
          - **password_type** (`object`) - Password Type (Integer, String)
          - **pce_group** (`object`) - Pce Group (String, String)
          - **precedence** (`object`) - Precedence (Integer, String)
          - **tcp_ao_include_tcp_options** (`boolean`) - Tcp Ao Include Tcp Options (Boolean)
          - **tcp_ao_keychain** (`object`) - Tcp Ao Keychain (String, String)
        - **profiles** (`array`) - Profiles (List - Object)

Elements:
- id (required)
- auto_route
- steering_invalidation_drop
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **auto_route** (`object`) - Auto Route (Object)

Elements:
- force_sr_include
- forward_class
- include_all_ipv4
- include_all_ipv6
- metric
- metri...
            - **force_sr_include** (`boolean`) - Force Sr Include (Boolean)
            - **forward_class** (`object`) - Forward Class (Integer, String)
            - **include_all_ipv4** (`boolean`) - Include All Ipv4 (Boolean)
            - **include_all_ipv6** (`boolean`) - Include All IPv6 (Boolean)
            - **metric** (`object`) - Metric (Integer, String)
            - **metric_type** (`object`) - Metric Type (String, String)
          - **steering_invalidation_drop** (`boolean`) - Steering Invalidation Drop (Boolean)
        - **redundancy** (`object`) - Redundancy (String, String)
        - **report_all** (`boolean`) - Report All (Boolean)
        - **source_address_ipv4** (`object`) - Source Address Ipv4 (String, String)
        - **source_address_ipv6** (`object`) - Source Address IPv6 (String, String)
      - **resource_lists** (`array`) - Resource Lists (List - Object)

Elements:
- name (required)
- entries
        - **name** (`object`) **(required)** - Name (String, String)
        - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- type
          - **index** (`object`) **(required)** - Index (Integer, String)
          - **address** (`object`) - Address (String, String)
          - **type** (`object`) - Type (String, String)
      - **segment_lists** (`object`) - Segment Lists (Object)

Elements:
- mpls
- srv6
        - **mpls** (`object`) - Mpls (Object)

Elements:
- explicit_segments
          - **explicit_segments** (`array`) - Explicit Segments (List - Object)

Elements:
- name (required)
- entries
            - **name** (`object`) **(required)** - Name (String, String)
            - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- interface_identifier
- label
- type
        - **srv6** (`object`) - Srv6 (Object)

Elements:
- explicit_segments
- sid_format
- topology_check
          - **explicit_segments** (`array`) - Explicit Segments (List - Object)

Elements:
- name (required)
- entries
- topology_check
            - **name** (`object`) **(required)** - Name (String, String)
            - **entries** (`array`) - Entries (List - Object)

Elements:
- index (required)
- address
- type
            - **topology_check** (`boolean`) - Topology Check (Boolean)
          - **sid_format** (`object`) - Sid Format (String, String)
          - **topology_check** (`boolean`) - Topology Check (Boolean)
      - **separate_next_hop** (`boolean`) - Separate Next Hop (Boolean)
      - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- binding_sid_type
- locator
- maximum_sid_depth
        - **behavior** (`object`) - Behavior (String, String)
        - **binding_sid_type** (`object`) - Binding Sid Type (String, String)
        - **locator** (`object`) - Locator (String, String)
        - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
      - **steering** (`object`) - Steering (Object)

Elements:
- labeled_services
        - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable_all
- disable_bgp_sr_te
- disable_local
- disable_on_demand
- disable_pce...
          - **disable_all** (`boolean`) - Disable All (Boolean)
          - **disable_bgp_sr_te** (`boolean`) - Disable BGP Sr Te (Boolean)
          - **disable_local** (`boolean`) - Disable Local (Boolean)
          - **disable_on_demand** (`boolean`) - Disable On Demand (Boolean)
          - **disable_pcep** (`boolean`) - Disable Pcep (Boolean)
      - **te_latency** (`boolean`) - Te Latency (Boolean)
      - **timers** (`object`) - Timers (Object)

Elements:
- candidate_path_cleanup_delay
- cleanup_delay
- delete_delay
- initial_verify_restart
- init...
        - **candidate_path_cleanup_delay** (`object`) - Candidate Path Cleanup Delay (Integer, String)
        - **cleanup_delay** (`object`) - Cleanup Delay (Integer, String)
        - **delete_delay** (`object`) - Delete Delay (Integer, String)
        - **initial_verify_restart** (`object`) - Initial Verify Restart (Integer, String)
        - **initial_verify_startup** (`object`) - Initial Verify Startup (Integer, String)
        - **initial_verify_switchover** (`object`) - Initial Verify Switchover (Integer, String)
        - **install_delay** (`object`) - Install Delay (Integer, String)
        - **periodic_reoptimization** (`object`) - Periodic Reoptimization (Integer, String)
      - **on_demand** (`array`) - On Demand (List - Object)

Elements:
- bandwidth
- bfd
- color (required)
- constraints
- dynamic
- effective_metric
- m...
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **bfd** (`object`) - BFD (Object)

Elements:
- enable
- invalidation_action
- logging_session_state_change
- minimum_interval
- multiplier
- ...
          - **enable** (`boolean`) - Enable (Boolean)
          - **invalidation_action** (`object`) - Invalidation Action (String, String)
          - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
          - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
          - **multiplier** (`object`) - Multiplier (Integer, String)
          - **reverse_path_binding_label** (`object`) - Reverse Path Binding Label (Integer, String)
        - **color** (`object`) **(required)** - Color (Integer, String)
        - **constraints** (`object`) - Constraints (Object)

Elements:
- segments
          - **segments** (`object`) - Segments (Object)

Elements:
- protection_type
- sid_algorithm
            - **protection_type** (`object`) - Protection Type (String, String)
            - **sid_algorithm** (`object`) - Sid Algorithm (Integer, String)
        - **dynamic** (`object`) - Dynamic (Object)

Elements:
- affinities
- anycast_sid_inclusion
- bounds
- disjoint_path
- metric_margin
- metric_margi...
          - **affinities** (`array`) - Affinities (List - Object)

Elements:
- entries
- type (required)
            - **entries** (`array`) - Entries (List - Object)

Elements:
- name (required)
            - **type** (`object`) **(required)** - Type (String, String)
          - **anycast_sid_inclusion** (`boolean`) - Anycast Sid Inclusion (Boolean)
          - **bounds** (`array`) - Bounds (List - Object)

Elements:
- scope (required)
- type (required)
- metric (required)
            - **scope** (`object`) **(required)** - Scope (String, String)
            - **type** (`object`) **(required)** - Type (String, String)
            - **metric** (`object`) **(required)** - Metric (Integer, String)
          - **disjoint_path** (`object`) - Disjoint Path (Object)

Elements:
- fallback_disable
- group_id
- shortest_path
- sub_id
- type
            - **fallback_disable** (`boolean`) - Fallback Disable (Boolean)
            - **group_id** (`object`) - Group ID (Integer, String)
            - **shortest_path** (`boolean`) - Shortest Path (Boolean)
            - **sub_id** (`object`) - Sub ID (Integer, String)
            - **type** (`object`) - Type (String, String)
          - **metric_margin** (`object`) - Metric Margin (Integer, String)
          - **metric_margin_type** (`object`) - Metric Margin Type (String, String)
          - **metric_type** (`object`) - Metric Type (String, String)
          - **pcep** (`boolean`) - Pcep (Boolean)
        - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
          - **type** (`object`) - Type (String, String)
          - **value** (`object`) - Value (Integer, String)
        - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
        - **maximum_sid_depth** (`object`) - Maximum Sid Depth (Integer, String)
        - **pce_group** (`object`) - Pce Group (String, String)
        - **per_flow** (`object`) - Per Flow (Object)

Elements:
- default_class
- enable
- forward_classes
          - **default_class** (`object`) - Default Class (Integer, String)
          - **enable** (`boolean`) - Enable (Boolean)
          - **forward_classes** (`array`) - Forward Classes (List - Object)

Elements:
- color (required)
- id (required)
            - **color** (`object`) **(required)** - Color (Integer, String)
            - **id** (`object`) **(required)** - ID (Integer, String)
        - **performance_measurement** (`object`) - Performance Measurement (Object)

Elements:
- delay
- liveness
- reverse_path_label
- reverse_path_segment_list
          - **delay** (`object`) - Delay (Object)

Elements:
- logging_delay_exceeded
- profile
            - **logging_delay_exceeded** (`boolean`) - Logging Delay Exceeded (Boolean)
            - **profile** (`object`) - Profile (String, String)
          - **liveness** (`object`) - Liveness (Object)

Elements:
- backup_profile
- invalidation_action
- logging_session_state_change
- profile
            - **backup_profile** (`object`) - Backup Profile (String, String)
            - **invalidation_action** (`object`) - Invalidation Action (String, String)
            - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
            - **profile** (`object`) - Profile (String, String)
          - **reverse_path_label** (`object`) - Reverse Path Label (Integer, String)
          - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
        - **source_address** (`object`) - Source Address (String, String)
        - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- locator
          - **behavior** (`object`) - Behavior (String, String)
          - **locator** (`object`) - Locator (String, String)
        - **steering** (`object`) - Steering (Object)

Elements:
- invalidation_drop
- labeled_services
          - **invalidation_drop** (`boolean`) - Invalidation Drop (Boolean)
          - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable
            - **disable** (`boolean`) - Disable (Boolean)
      - **policies** (`array`) - Policies (List - Object)

Elements:
- auto_route
- bandwidth
- bfd
- binding_sid_mpls_label
- binding_sid_type
- candida...
        - **auto_route** (`object`) - Auto Route (Object)

Elements:
- force_sr_include
- forward_class
- include_all_ipv4
- include_all_ipv6
- include_prefix...
          - **force_sr_include** (`boolean`) - Force Sr Include (Boolean)
          - **forward_class** (`object`) - Forward Class (Integer, String)
          - **include_all_ipv4** (`boolean`) - Include All Ipv4 (Boolean)
          - **include_all_ipv6** (`boolean`) - Include All IPv6 (Boolean)
          - **include_prefixes** (`array`) - Include Prefixes (List - Object)

Elements:
- address (required)
- length (required)
- type (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **length** (`object`) **(required)** - Length (Integer, String)
            - **type** (`object`) **(required)** - Type (String, String)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_type** (`object`) - Metric Type (String, String)
        - **bandwidth** (`object`) - Bandwidth (Integer, String)
        - **bfd** (`object`) - BFD (Object)

Elements:
- disable
- enable
- invalidation_action
- logging_session_state_change
- minimum_interval
- mul...
          - **disable** (`boolean`) - Disable (Boolean)
          - **enable** (`boolean`) - Enable (Boolean)
          - **invalidation_action** (`object`) - Invalidation Action (String, String)
          - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
          - **minimum_interval** (`object`) - Minimum Interval (Integer, String)
          - **multiplier** (`object`) - Multiplier (Integer, String)
          - **reverse_path_binding_label** (`object`) - Reverse Path Binding Label (Integer, String)
        - **binding_sid_mpls_label** (`object`) - Binding Sid Mpls Label (Integer, String)
        - **binding_sid_type** (`object`) - Binding Sid Type (String, String)
        - **candidate_paths** (`array`) - Candidate Paths (List - Object)

Elements:
- backup_ineligible
- bidirectional_association_id
- bidirectional_corouted
-...
          - **backup_ineligible** (`boolean`) - Backup Ineligible (Boolean)
          - **bidirectional_association_id** (`object`) - Bidirectional Association ID (Integer, String)
          - **bidirectional_corouted** (`boolean`) - Bidirectional Corouted (Boolean)
          - **constraints** (`object`) - Constraints (Object)

Elements:
- affinities
- bounds
- disjoint_path
- segments
            - **affinities** (`array`) - Affinities (List - Object)

Elements:
- entries
- type (required)
            - **bounds** (`array`) - Bounds (List - Object)

Elements:
- scope (required)
- type (required)
- metric (required)
            - **disjoint_path** (`object`) - Disjoint Path (Object)

Elements:
- fallback_disable
- group_id
- shortest_path
- sub_id
- type
            - **segments** (`object`) - Segments (Object)

Elements:
- adjacency_sid_only
- protection_type
- sid_algorithm
          - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
            - **type** (`object`) - Type (String, String)
            - **value** (`object`) - Value (Integer, String)
          - **preference** (`object`) **(required)** - Preference (Integer, String)
          - **lock_duration** (`object`) - Lock Duration (Integer, String)
          - **paths** (`array`) - Paths (List - Object)

Elements:
- anycast_sid_inclusion
- hop_type
- metric_margin
- metric_margin_type
- metric_sid_li...
            - **anycast_sid_inclusion** (`boolean`) - Anycast Sid Inclusion (Boolean)
            - **hop_type** (`object`) - Hop Type (String, String)
            - **metric_margin** (`object`) - Metric Margin (Integer, String)
            - **metric_margin_type** (`object`) - Metric Margin Type (String, String)
            - **metric_sid_limit** (`object`) - Metric Sid Limit (Integer, String)
            - **metric_type** (`object`) - Metric Type (String, String)
            - **pcep** (`boolean`) - Pcep (Boolean)
            - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
            - **segment_list** (`object`) - Segment List (String, String)
            - **type** (`object`) **(required)** - Type (String, String)
            - **weight** (`object`) - Weight (Integer, String)
          - **pce_group** (`object`) - Pce Group (String, String)
          - **per_flow** (`object`) - Per Flow (Object)

Elements:
- default_class
- enable
- forward_classes
            - **default_class** (`object`) - Default Class (Integer, String)
            - **enable** (`boolean`) - Enable (Boolean)
            - **forward_classes** (`array`) - Forward Classes (List - Object)

Elements:
- color (required)
- id (required)
        - **color** (`object`) **(required)** - Color (Integer, String)
        - **effective_metric** (`object`) - Effective Metric (Object)

Elements:
- type
- value
          - **type** (`object`) - Type (String, String)
          - **value** (`object`) - Value (Integer, String)
        - **endpoint_address** (`object`) - Endpoint Address (String, String)
        - **ipv6_disable** (`boolean`) - IPv6 Disable (Boolean)
        - **max_install_standby_paths** (`object`) - Max Install Standby Paths (Integer, String)
        - **name** (`object`) **(required)** - Name (String, String)
        - **path_protection** (`boolean`) - Path Protection (Boolean)
        - **pce_group** (`object`) - Pce Group (String, String)
        - **performance_measurement** (`object`) - Performance Measurement (Object)

Elements:
- delay
- liveness
- reverse_path_label
- reverse_path_segment_list
          - **delay** (`object`) - Delay (Object)

Elements:
- logging_delay_exceeded
- profile
            - **logging_delay_exceeded** (`boolean`) - Logging Delay Exceeded (Boolean)
            - **profile** (`object`) - Profile (String, String)
          - **liveness** (`object`) - Liveness (Object)

Elements:
- backup_profile
- invalidation_action
- logging_session_state_change
- profile
            - **backup_profile** (`object`) - Backup Profile (String, String)
            - **invalidation_action** (`object`) - Invalidation Action (String, String)
            - **logging_session_state_change** (`boolean`) - Logging Session State Change (Boolean)
            - **profile** (`object`) - Profile (String, String)
          - **reverse_path_label** (`object`) - Reverse Path Label (Integer, String)
          - **reverse_path_segment_list** (`object`) - Reverse Path Segment List (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **source_address** (`object`) - Source Address (String, String)
        - **srv6** (`object`) - Srv6 (Object)

Elements:
- behavior
- locator
          - **behavior** (`object`) - Behavior (String, String)
          - **locator** (`object`) - Locator (String, String)
        - **steering** (`object`) - Steering (Object)

Elements:
- invalidation_drop
- labeled_services
          - **invalidation_drop** (`boolean`) - Invalidation Drop (Boolean)
          - **labeled_services** (`object`) - Labeled Services (Object)

Elements:
- disable
            - **disable** (`boolean`) - Disable (Boolean)
        - **transit_eligible** (`boolean`) - Transit Eligible (Boolean)
      - **traces** (`array`) - Traces (List - Object)

Elements:
- buffer (required)
- count (required)
        - **buffer** (`object`) **(required)** - Buffer (String, String)
        - **count** (`object`) **(required)** - Count (Integer, String)
  - **service** (`object`) - Service (Object)

Elements:
- timestamps
    - **timestamps** (`object`) - Timestamps (Object)

Elements:
- debug_datetime_localtime
- debug_datetime_msec
- debug_datetime_show_timezone
- debug_d...
      - **debug_datetime_localtime** (`boolean`) - Debug Datetime Localtime (Boolean)
      - **debug_datetime_msec** (`boolean`) - Debug Datetime Msec (Boolean)
      - **debug_datetime_show_timezone** (`boolean`) - Debug Datetime Show Timezone (Boolean)
      - **debug_datetime_year** (`boolean`) - Debug Datetime Year (Boolean)
      - **debug_disable** (`boolean`) - Debug Disable (Boolean)
      - **debug_uptime** (`boolean`) - Debug Uptime (Boolean)
      - **log_datetime_localtime** (`boolean`) - Log Datetime Localtime (Boolean)
      - **log_datetime_msec** (`boolean`) - Log Datetime Msec (Boolean)
      - **log_datetime_show_timezone** (`boolean`) - Log Datetime Show Timezone (Boolean)
      - **log_datetime_year** (`boolean`) - Log Datetime Year (Boolean)
      - **log_disable** (`boolean`) - Log Disable (Boolean)
      - **log_uptime** (`boolean`) - Log Uptime (Boolean)
  - **snmp_server** (`object`) - SNMP Server (Object)

Elements:
- communities
- contact
- groups
- hosts
- location
- chassis_id
- packetsize
- trap_tim...
    - **communities** (`array`) - Communities (List - Object)

Elements:
- name (required)
- ipv4_acl
- ipv6_acl
- ro
- rw
- sdrowner
- systemowner
- view
      - **name** (`object`) **(required)** - Name (String, String)
      - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
      - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
      - **ro** (`boolean`) - Ro (Boolean)
      - **rw** (`boolean`) - Rw (Boolean)
      - **sdrowner** (`boolean`) - Sdrowner (Boolean)
      - **systemowner** (`boolean`) - Systemowner (Boolean)
      - **view** (`object`) - View (String, String)
    - **contact** (`object`) - Contact (String, String)
    - **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- version (required)
- v3_security_level
- read_view
- write_view
- ...
      - **name** (`object`) **(required)** - Name (String, String)
      - **version** (`object`) **(required)** - Version (String, String)
      - **v3_security_level** (`object`) - V3 Security Level (String, String)
      - **read_view** (`object`) - Read View (String, String)
      - **write_view** (`object`) - Write View (String, String)
      - **notify_view** (`object`) - Notify View (String, String)
      - **context** (`object`) - Context (String, String)
      - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
      - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- informs
- traps
      - **address** (`object`) **(required)** - Address (String, String)
      - **informs** (`array`) - Informs (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
-...
        - **community** (`object`) **(required)** - Community (String, String)
        - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
        - **version** (`object`) **(required)** - Version (String, String)
        - **udp_port** (`object`) - Udp Port (Integer, String)
        - **v3_security_level** (`object`) - V3 Security Level (String, String)
      - **traps** (`array`) - Traps (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
- v...
        - **community** (`object`) **(required)** - Community (String, String)
        - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
        - **version** (`object`) **(required)** - Version (String, String)
        - **udp_port** (`object`) - Udp Port (Integer, String)
        - **v3_security_level** (`object`) - V3 Security Level (String, String)
    - **location** (`object`) - Location (String, String)
    - **chassis_id** (`object`) - Chassis ID (String, String)
    - **packetsize** (`object`) - Packetsize (Integer, String)
    - **trap_timeout** (`object`) - Trap Timeout (Integer, String)
    - **queue_length** (`object`) - Queue Length (Integer, String)
    - **throttle_time** (`object`) - Throttle Time (Integer, String)
    - **overload_control** (`object`) - Overload Control (Integer, String)
    - **overload_throttle_rate** (`object`) - Overload Throttle Rate (Integer, String)
    - **trap_source** (`object`) - Trap Source (String, String)
    - **trap_source_ipv4** (`object`) - Trap Source Ipv4 (String, String)
    - **trap_source_ipv6** (`object`) - Trap Source IPv6 (String, String)
    - **trap_source_port** (`object`) - Trap Source Port (Integer, String)
    - **trap_throttle_time** (`object`) - Trap Throttle Time (Integer, String)
    - **trap_authentication_vrf_disable** (`boolean`) - Trap Authentication VRF Disable (Boolean)
    - **trap_delay_timer** (`object`) - Trap Delay Timer (Integer, String)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
    - **drop_unknown_user** (`boolean`) - Drop Unknown User (Boolean)
    - **drop_report_acl_ipv4** (`object`) - Drop Report ACL Ipv4 (String, String)
    - **drop_report_acl_ipv6** (`object`) - Drop Report ACL IPv6 (String, String)
    - **engine_ids** (`object`) - Engine Ids (Object)

Elements:
- local
- remote
      - **local** (`object`) - Local (String, String)
      - **remote** (`array`) - Remote (List - Object)

Elements:
- address (required)
- id (required)
- udp_port (required)
        - **address** (`object`) **(required)** - Address (String, String)
        - **id** (`object`) **(required)** - ID (String, String)
        - **udp_port** (`object`) **(required)** - Udp Port (Integer, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- notification_linkupdown_enable
- notification_linkupdown_disab...
      - **name** (`object`) **(required)** - Name (String, String)
      - **notification_linkupdown_enable** (`boolean`) - Notification Linkupdown Enable (Boolean)
      - **notification_linkupdown_disable** (`boolean`) - Notification Linkupdown Disable (Boolean)
      - **index_persistence** (`boolean`) - Index Persistence (Boolean)
    - **mibs** (`object`) - Mibs (Object)

Elements:
- cbqosmib_cache
- cbqosmib_cache_refresh_time
- cbqosmib_cache_service_policy_count
- cbqosmib...
      - **cbqosmib_cache** (`boolean`) - Cbqosmib Cache (Boolean)
      - **cbqosmib_cache_refresh_time** (`object`) - Cbqosmib Cache Refresh Time (Integer, String)
      - **cbqosmib_cache_service_policy_count** (`object`) - Cbqosmib Cache Service Policy Count (Integer, String)
      - **cbqosmib_persist** (`boolean`) - Cbqosmib Persist (Boolean)
      - **cbqosmib_member_stats** (`boolean`) - Cbqosmib Member Stats (Boolean)
      - **ifindex_persist** (`boolean`) - Ifindex Persist (Boolean)
      - **trap_link_ietf** (`boolean`) - Trap Link Ietf (Boolean)
      - **ifmib_ifalias_long** (`boolean`) - Ifmib Ifalias Long (Boolean)
      - **ifmib_stats_cache** (`boolean`) - Ifmib Stats Cache (Boolean)
      - **ifmib_ipsubscriber** (`boolean`) - Ifmib Ipsubscriber (Boolean)
      - **ifmib_internal_cache_max_duration** (`object`) - Ifmib Internal Cache Max Duration (Integer, String)
      - **rfmib_entphyindex** (`boolean`) - Rfmib Entphyindex (Boolean)
      - **sensormib_cache** (`boolean`) - Sensormib Cache (Boolean)
      - **mplstemib_cache_timers_garbage_collect** (`object`) - Mplstemib Cache Timers Garbage Collect (Integer, String)
      - **mplstemib_cache_timers_refresh** (`object`) - Mplstemib Cache Timers Refresh (Integer, String)
      - **mplsp2mpmib_cache_timer** (`object`) - Mplsp2Mpmib Cache Timer (Integer, String)
      - **frrmib_cache_timer** (`object`) - Frrmib Cache Timer (Integer, String)
      - **cmplsteextmib_cache_timer** (`object`) - Cmplsteextmib Cache Timer (Integer, String)
      - **cmplsteextstdmib_cache_timer** (`object`) - Cmplsteextstdmib Cache Timer (Integer, String)
      - **mroutemib_send_all_vrf** (`boolean`) - Mroutemib Send All VRF (Boolean)
      - **notification_log_mib_default** (`boolean`) - Notification Log Mib Default (Boolean)
      - **notification_log_mib_global_age_out** (`object`) - Notification Log Mib Global Age Out (Integer, String)
      - **notification_log_mib_global_size** (`object`) - Notification Log Mib Global Size (Integer, String)
      - **notification_log_mib_disable** (`boolean`) - Notification Log Mib Disable (Boolean)
      - **notification_log_mib_size** (`object`) - Notification Log Mib Size (Integer, String)
      - **entityindex_persist** (`boolean`) - Entityindex Persist (Boolean)
    - **oid_poll_stats** (`boolean`) - Oid Poll Stats (Boolean)
    - **timeouts_subagent** (`object`) - Timeouts Subagent (Integer, String)
    - **timeouts_duplicate** (`object`) - Timeouts Duplicate (Integer, String)
    - **timeouts_in_qdrop** (`object`) - Timeouts In Qdrop (Integer, String)
    - **timeouts_threshold** (`object`) - Timeouts Threshold (Integer, String)
    - **timeouts_pdu_stats** (`object`) - Timeouts Pdu Stats (Integer, String)
    - **logging_threshold_oid_processing** (`object`) - Logging Threshold Oid Processing (Integer, String)
    - **logging_threshold_pdu_processing** (`object`) - Logging Threshold Pdu Processing (Integer, String)
    - **inform_retries** (`object`) - Inform Retries (Integer, String)
    - **inform_timeout** (`object`) - Inform Timeout (Integer, String)
    - **inform_pending** (`object`) - Inform Pending (Integer, String)
    - **traps** (`object`) - Traps (Object)

Elements:
- snmp_authentication
- snmp_coldstart
- snmp_warmstart
- snmp_linkup
- snmp_linkdown
- snmp_a...
      - **snmp_authentication** (`boolean`) - SNMP Authentication (Boolean)
      - **snmp_coldstart** (`boolean`) - SNMP Coldstart (Boolean)
      - **snmp_warmstart** (`boolean`) - SNMP Warmstart (Boolean)
      - **snmp_linkup** (`boolean`) - SNMP Linkup (Boolean)
      - **snmp_linkdown** (`boolean`) - SNMP Linkdown (Boolean)
      - **snmp_all** (`boolean`) - SNMP All (Boolean)
      - **l2vpn_all** (`boolean`) - L2Vpn All (Boolean)
      - **l2vpn_vc_up** (`boolean`) - L2Vpn Vc Up (Boolean)
      - **l2vpn_vc_down** (`boolean`) - L2Vpn Vc Down (Boolean)
      - **l2vpn_cisco** (`boolean`) - L2Vpn Cisco (Boolean)
      - **vpls_all** (`boolean`) - Vpls All (Boolean)
      - **vpls_status** (`boolean`) - Vpls Status (Boolean)
      - **vpls_full_raise** (`boolean`) - Vpls Full Raise (Boolean)
      - **vpls_full_clear** (`boolean`) - Vpls Full Clear (Boolean)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **config** (`boolean`) - Config (Boolean)
      - **cfm** (`boolean`) - Cfm (Boolean)
      - **ethernet_oam_events** (`boolean`) - Ethernet Oam Events (Boolean)
      - **rf** (`boolean`) - Rf (Boolean)
      - **sensor** (`boolean`) - Sensor (Boolean)
      - **mpls_l3vpn_all** (`boolean`) - Mpls L3Vpn All (Boolean)
      - **mpls_l3vpn_vrf_up** (`boolean`) - Mpls L3Vpn VRF Up (Boolean)
      - **mpls_l3vpn_vrf_down** (`boolean`) - Mpls L3Vpn VRF Down (Boolean)
      - **mpls_l3vpn_mid_threshold_exceeded** (`boolean`) - Mpls L3Vpn Mid Threshold Exceeded (Boolean)
      - **mpls_l3vpn_max_threshold_exceeded** (`boolean`) - Mpls L3Vpn Max Threshold Exceeded (Boolean)
      - **mpls_l3vpn_max_threshold_cleared** (`boolean`) - Mpls L3Vpn Max Threshold Cleared (Boolean)
      - **mpls_l3vpn_max_threshold_reissue_notif_time** (`object`) - Mpls L3Vpn Max Threshold Reissue Notif Time (Integer, String)
      - **mpls_traffic_eng_cisco** (`boolean`) - Mpls Traffic Eng Cisco (Boolean)
      - **mpls_traffic_eng_cisco_ext_bringup_fail** (`boolean`) - Mpls Traffic Eng Cisco EXT Bringup Fail (Boolean)
      - **mpls_traffic_eng_cisco_ext_insuff_bw** (`boolean`) - Mpls Traffic Eng Cisco EXT Insuff Bw (Boolean)
      - **mpls_traffic_eng_cisco_ext_preempt** (`boolean`) - Mpls Traffic Eng Cisco EXT Preempt (Boolean)
      - **mpls_traffic_eng_cisco_ext_reroute_pending** (`boolean`) - Mpls Traffic Eng Cisco EXT Reroute Pending (Boolean)
      - **mpls_traffic_eng_cisco_ext_reroute_pending_clear** (`boolean`) - Mpls Traffic Eng Cisco EXT Reroute Pending Clear (Boolean)
      - **mpls_traffic_eng_down** (`boolean`) - Mpls Traffic Eng Down (Boolean)
      - **mpls_traffic_eng_p2mp_down** (`boolean`) - Mpls Traffic Eng P2Mp Down (Boolean)
      - **mpls_traffic_eng_p2mp_up** (`boolean`) - Mpls Traffic Eng P2Mp Up (Boolean)
      - **mpls_traffic_eng_reoptimize** (`boolean`) - Mpls Traffic Eng Reoptimize (Boolean)
      - **mpls_traffic_eng_reroute** (`boolean`) - Mpls Traffic Eng Reroute (Boolean)
      - **mpls_traffic_eng_up** (`boolean`) - Mpls Traffic Eng Up (Boolean)
      - **ntp** (`boolean`) - NTP (Boolean)
      - **bgp_cbgp_two** (`object`) - BGP Cbgp Two (String, String)
      - **bgp_enable** (`object`) - BGP Enable (String, String)
      - **hsrp** (`boolean`) - Hsrp (Boolean)
      - **isis_database_overload** (`boolean`) - ISIS Database Overload (Boolean)
      - **isis_manual_address_drops** (`boolean`) - ISIS Manual Address Drops (Boolean)
      - **isis_corrupted_lsp_detected** (`boolean`) - ISIS Corrupted Lsp Detected (Boolean)
      - **isis_attempt_to_exceed_max_sequence** (`boolean`) - ISIS Attempt To Exceed Max Sequence (Boolean)
      - **isis_id_len_mismatch** (`boolean`) - ISIS ID Len Mismatch (Boolean)
      - **isis_max_area_addresses_mismatch** (`boolean`) - ISIS Max Area Addresses Mismatch (Boolean)
      - **isis_own_lsp_purge** (`boolean`) - ISIS Own Lsp Purge (Boolean)
      - **isis_sequence_number_skip** (`boolean`) - ISIS Sequence Number Skip (Boolean)
      - **isis_authentication_type_failure** (`boolean`) - ISIS Authentication Type Failure (Boolean)
      - **isis_authentication_failure** (`boolean`) - ISIS Authentication Failure (Boolean)
      - **isis_version_skew** (`boolean`) - ISIS Version Skew (Boolean)
      - **isis_area_mismatch** (`boolean`) - ISIS Area Mismatch (Boolean)
      - **isis_rejected_adjacency** (`boolean`) - ISIS Rejected Adjacency (Boolean)
      - **isis_lsp_too_large_to_propagate** (`boolean`) - ISIS Lsp Too Large To Propagate (Boolean)
      - **isis_orig_lsp_buff_size_mismatch** (`boolean`) - ISIS Orig Lsp Buff Size Mismatch (Boolean)
      - **isis_protocols_supported_mismatch** (`boolean`) - ISIS Protocols Supported Mismatch (Boolean)
      - **isis_adjacency_change** (`boolean`) - ISIS Adjacency Change (Boolean)
      - **isis_lsp_error_detected** (`boolean`) - ISIS Lsp Error Detected (Boolean)
      - **isis_all** (`boolean`) - ISIS All (Boolean)
      - **vrrp_events** (`boolean`) - Vrrp Events (Boolean)
      - **alarm** (`boolean`) - Alarm (Boolean)
      - **bridgemib** (`boolean`) - Bridgemib (Boolean)
      - **copy_complete** (`boolean`) - Copy Complete (Boolean)
      - **entity** (`boolean`) - Entity (Boolean)
      - **cisco_entity_ext** (`boolean`) - Cisco Entity EXT (Boolean)
      - **entity_redundancy_all** (`boolean`) - Entity Redundancy All (Boolean)
      - **entity_redundancy_switchover** (`boolean`) - Entity Redundancy Switchover (Boolean)
      - **entity_redundancy_status** (`boolean`) - Entity Redundancy Status (Boolean)
      - **entity_state_switchover** (`boolean`) - Entity State Switchover (Boolean)
      - **entity_state_operstatus** (`boolean`) - Entity State Operstatus (Boolean)
      - **flash_insertion** (`boolean`) - Flash Insertion (Boolean)
      - **flash_removal** (`boolean`) - Flash Removal (Boolean)
      - **fru_ctrl** (`boolean`) - Fru Ctrl (Boolean)
      - **ipsla** (`boolean`) - Ipsla (Boolean)
      - **mpls_ldp_down** (`boolean`) - Mpls Ldp Down (Boolean)
      - **mpls_ldp_up** (`boolean`) - Mpls Ldp Up (Boolean)
      - **mpls_ldp_threshold** (`boolean`) - Mpls Ldp Threshold (Boolean)
      - **pim_neighbor_change** (`boolean`) - Pim Neighbor Change (Boolean)
      - **pim_interface_state_change** (`boolean`) - Pim Interface State Change (Boolean)
      - **pim_invalid_message_received** (`boolean`) - Pim Invalid Message Received (Boolean)
      - **pim_rp_mapping_change** (`boolean`) - Pim Rp Mapping Change (Boolean)
      - **power** (`boolean`) - Power (Boolean)
      - **syslog** (`boolean`) - Syslog (Boolean)
      - **system** (`boolean`) - System (Boolean)
    - **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- group (required)
- version (required)
- ipv4_acl
- ipv6_acl
- syste...
      - **name** (`object`) **(required)** - Name (String, String)
      - **group** (`object`) **(required)** - Group (String, String)
      - **version** (`object`) **(required)** - Version (String, String)
      - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
      - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
      - **systemowner** (`boolean`) - Systemowner (Boolean)
      - **v3_authentication** (`object`) - V3 Authentication (Object)

Elements:
- algorithm (required)
- encryption_type
- password (required)
        - **algorithm** (`object`) **(required)** - Algorithm (String, String)
        - **encryption_type** (`object`) - Encryption Type (String, String)
        - **password** (`object`) **(required)** - Password (String, String)
      - **v3_privacy** (`object`) - V3 Privacy (Object)

Elements:
- algorithm (required)
- encryption_type
- password (required)
        - **algorithm** (`object`) **(required)** - Algorithm (String, String)
        - **encryption_type** (`object`) - Encryption Type (String, String)
        - **password** (`object`) **(required)** - Password (String, String)
    - **views** (`array`) - Views (List - Object)

Elements:
- name (required)
- mibs
      - **name** (`object`) **(required)** - Name (String, String)
      - **mibs** (`array`) - Mibs (List - Object)

Elements:
- id (required)
- scope (required)
        - **id** (`object`) **(required)** - ID (String, String)
        - **scope** (`object`) **(required)** - Scope (String, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- hosts
- contexts
      - **vrf** (`object`) **(required)** - VRF (String, String)
      - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- informs
- traps
        - **address** (`object`) **(required)** - Address (String, String)
        - **informs** (`array`) - Informs (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
-...
          - **community** (`object`) **(required)** - Community (String, String)
          - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
          - **version** (`object`) **(required)** - Version (String, String)
          - **udp_port** (`object`) - Udp Port (Integer, String, String)
          - **v3_security_level** (`object`) - V3 Security Level (String, String)
        - **traps** (`array`) - Traps (List - Object)

Elements:
- community (required)
- encryption_type (required)
- version (required)
- udp_port
- v...
          - **community** (`object`) **(required)** - Community (String, String)
          - **encryption_type** (`object`) **(required)** - Encryption Type (String, String)
          - **version** (`object`) **(required)** - Version (String, String)
          - **udp_port** (`object`) - Udp Port (Integer, String, String)
          - **v3_security_level** (`object`) - V3 Security Level (String, String)
      - **contexts** (`array`) - Contexts (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
  - **ssh** (`object`) - SSH (Object)

Elements:
- client
- server
- timeout
    - **client** (`object`) - Client (Object)

Elements:
- algorithms
- disable_hmacs
- dscp
- enable_ciphers
- rekey_time
- rekey_volume
- source_int...
      - **algorithms** (`object`) - Algorithms (Object)

Elements:
- ciphers
- key_exchanges
        - **ciphers** (`object`) - Ciphers (Array, String)
        - **key_exchanges** (`object`) - Key Exchanges (Array, String)
      - **disable_hmacs** (`object`) - Disable Hmacs (Array, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **enable_ciphers** (`object`) - Enable Ciphers (Array, String)
      - **rekey_time** (`object`) - Rekey Time (Integer, String)
      - **rekey_volume** (`object`) - Rekey Volume (Integer, String)
      - **source_interface** (`object`) - Source Interface (String, String)
      - **tcp_window_scale** (`object`) - Tcp Window Scale (Integer, String)
      - **v1** (`boolean`) - V1 (Boolean)
      - **v2** (`boolean`) - V2 (Boolean)
      - **vrf** (`object`) - VRF (String, String)
    - **server** (`object`) - Server (Object)

Elements:
- algorithms
- disable_hmacs
- dscp
- enable_ciphers
- logging
- max_auth_limit
- netconf_por...
      - **algorithms** (`object`) - Algorithms (Object)

Elements:
- ciphers
- host_keys
- key_exchanges
        - **ciphers** (`object`) - Ciphers (Array, String)
        - **host_keys** (`object`) - Host Keys (Array, String)
        - **key_exchanges** (`object`) - Key Exchanges (Array, String)
      - **disable_hmacs** (`object`) - Disable Hmacs (Array, String)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **enable_ciphers** (`object`) - Enable Ciphers (Array, String)
      - **logging** (`boolean`) - Logging (Boolean)
      - **max_auth_limit** (`object`) - Max Auth Limit (Integer, String)
      - **netconf_port** (`object`) - Netconf Port (Integer, String)
      - **netconf_vrfs** (`array`) - Netconf VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
        - **name** (`object`) **(required)** - Name (String, String)
        - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
        - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
      - **netconf_xml** (`boolean`) - Netconf Xml (Boolean)
      - **port** (`object`) - Port (Integer, String)
      - **port_forwarding_local** (`boolean`) - Port Forwarding Local (Boolean)
      - **rate_limit** (`object`) - Rate Limit (Integer, String)
      - **rekey_time** (`object`) - Rekey Time (Integer, String)
      - **rekey_volume** (`object`) - Rekey Volume (Integer, String)
      - **session_limit** (`object`) - Session Limit (Integer, String)
      - **tcp_window_scale** (`object`) - Tcp Window Scale (Integer, String)
      - **usernames** (`array`) - Usernames (List - Object)

Elements:
- name (required)
- keystring
        - **name** (`object`) **(required)** - Name (String, String)
        - **keystring** (`object`) - Keystring (String, String)
      - **v1** (`boolean`) - V1 (Boolean)
      - **v2** (`boolean`) - V2 (Boolean)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
        - **name** (`object`) **(required)** - Name (String, String)
        - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
        - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
    - **timeout** (`object`) - Timeout (Integer, String)
  - **tacacs_server** (`object`) - Tacacs Server (Object)

Elements:
- holddown_time
- hosts
- ipv4_dscp
- ipv6_dscp
- key
- key_type
- timeout
    - **holddown_time** (`object`) - Holddown Time (Integer, String)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- holddown_time
- key
- key_type
- port
- single_connection
- sing...
      - **address** (`object`) **(required)** - Address (String, String)
      - **holddown_time** (`object`) - Holddown Time (Integer, String)
      - **key** (`object`) - Key (String, String)
      - **key_type** (`object`) - Key Type (Integer, String)
      - **port** (`object`) - Port (Integer, String)
      - **single_connection** (`boolean`) - Single Connection (Boolean)
      - **single_connection_idle_timeout** (`object`) - Single Connection Idle Timeout (Integer, String)
      - **timeout** (`object`) - Timeout (Integer, String)
    - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
    - **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
    - **key** (`object`) - Key (String, String)
    - **key_type** (`object`) - Key Type (Integer, String)
    - **timeout** (`object`) - Timeout (Integer, String)
  - **tacacs_source_interface** (`array`) - Tacacs Source Interface (List - Object)

Elements:
- vrf
- interface (required)
    - **vrf** (`object`) - VRF (String, String)
    - **interface** (`object`) **(required)** - Interface (String, String)
  - **tcp** (`object`) - Tcp (Object)

Elements:
- accept_rate
- ao
- mss
- path_mtu_discovery
- path_mtu_discovery_age_timer
- receive_queue
- s...
    - **accept_rate** (`object`) - Accept Rate (Integer, String)
    - **ao** (`object`) - Ao (Object)

Elements:
- enable
- keychains
      - **enable** (`boolean`) - Enable (Boolean)
      - **keychains** (`array`) - Keychains (List - Object)

Elements:
- name (required)
- keys
        - **name** (`object`) **(required)** - Name (String, String)
        - **keys** (`array`) - Keys (List - Object)

Elements:
- id (required)
- receive_id (required)
- send_id (required)
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **receive_id** (`object`) **(required)** - Receive ID (Integer, String)
          - **send_id** (`object`) **(required)** - Send ID (Integer, String)
    - **mss** (`object`) - Mss (Integer, String)
    - **path_mtu_discovery** (`boolean`) - Path MTU Discovery (Boolean)
    - **path_mtu_discovery_age_timer** (`object`) - Path MTU Discovery Age Timer (Integer, String, String)
    - **receive_queue** (`object`) - Receive Queue (Integer, String)
    - **selective_ack** (`boolean`) - Selective Ack (Boolean)
    - **synwait_time** (`object`) - Synwait Time (Integer, String)
    - **throttle** (`object`) - Throttle (Integer, String)
    - **throttle_high_water_mark** (`object`) - Throttle High Water Mark (Integer, String)
    - **timestamp** (`boolean`) - Timestamp (Boolean)
    - **window_size** (`object`) - Window Size (Integer, String)
  - **telemetry_model_driven** (`object`) - Telemetry Model Driven (Object)

Elements:
- destination_groups
- gnmi
- include_empty_values
- include_select_leaves_on...
    - **destination_groups** (`array`) - Destination Groups (List - Object)

Elements:
- name (required)
- destinations
- vrf
      - **name** (`object`) **(required)** - Name (String, String)
      - **destinations** (`array`) - Destinations (List - Object)

Elements:
- address (required)
- port (required)
- address_family
- encoding
- grpc_gzip
-...
        - **address** (`object`) **(required)** - Address (String, String)
        - **port** (`object`) **(required)** - Port (Integer, String)
        - **address_family** (`object`) - Address Family (String, String)
        - **encoding** (`object`) - Encoding (String, String)
        - **grpc_gzip** (`boolean`) - Grpc Gzip (Boolean)
        - **grpc_no_tls** (`boolean`) - Grpc No TLS (Boolean)
        - **grpc_tls_hostname** (`object`) - Grpc TLS Hostname (String, String)
        - **protocol** (`object`) - Protocol (String, String)
        - **udp_packetsize** (`object`) - Udp Packetsize (Integer, String)
      - **vrf** (`object`) - VRF (String, String)
    - **gnmi** (`object`) - Gnmi (Object)

Elements:
- bundling
- bundling_size
- heartbeat_always
- target_defined_cadence_factor
- target_defined_...
      - **bundling** (`boolean`) - Bundling (Boolean)
      - **bundling_size** (`object`) - Bundling Size (Integer, String)
      - **heartbeat_always** (`boolean`) - Heartbeat Always (Boolean)
      - **target_defined_cadence_factor** (`object`) - Target Defined Cadence Factor (Integer, String)
      - **target_defined_minimum_cadence** (`object`) - Target Defined Minimum Cadence (Integer, String)
    - **include_empty_values** (`boolean`) - Include Empty Values (Boolean)
    - **include_select_leaves_on_events** (`boolean`) - Include Select Leaves On Events (Boolean)
    - **max_containers_per_path** (`object`) - Max Containers Per Path (Integer, String)
    - **max_sensor_paths** (`object`) - Max Sensor Paths (Integer, String)
    - **sensor_groups** (`array`) - Sensor Groups (List - Object)

Elements:
- name (required)
- sensor_paths
      - **name** (`object`) **(required)** - Name (String, String)
      - **sensor_paths** (`array`) - Sensor Paths (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
    - **strict_timer** (`boolean`) - Strict Timer (Boolean)
    - **subscriptions** (`array`) - Subscriptions (List - Object)

Elements:
- name (required)
- destination_ids
- send_retry
- send_retry_duration
- sensor...
      - **name** (`object`) **(required)** - Name (String, String)
      - **destination_ids** (`array`) - Destination Ids (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
      - **send_retry** (`object`) - Send Retry (Integer, String)
      - **send_retry_duration** (`object`) - Send Retry Duration (Integer, String)
      - **sensor_group_ids** (`array`) - Sensor Group Ids (List - Object)

Elements:
- name (required)
- heartbeat_always
- heartbeat_interval
- mode
- sample_in...
        - **name** (`object`) **(required)** - Name (String, String)
        - **heartbeat_always** (`boolean`) - Heartbeat Always (Boolean)
        - **heartbeat_interval** (`object`) - Heartbeat Interval (Integer, String)
        - **mode** (`object`) - Mode (String, String)
        - **sample_interval** (`object`) - Sample Interval (Integer, String)
        - **strict_timer** (`boolean`) - Strict Timer (Boolean)
      - **source_interface** (`object`) - Source Interface (String, String)
      - **source_qos_marking** (`object`) - Source QoS Marking (String, String)
    - **tcp_send_timeout** (`object`) - Tcp Send Timeout (Integer, String)
  - **telnet** (`object`) - Telnet (Object)

Elements:
- source_interface_ipv4
- source_interface_ipv6
- vrfs
    - **source_interface_ipv4** (`object`) - Source Interface Ipv4 (String, String)
    - **source_interface_ipv6** (`object`) - Source Interface IPv6 (String, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv4_dscp
- ipv4_max_servers
- ipv6_access_list
-...
      - **name** (`object`) **(required)** - Name (String, String)
      - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
      - **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String)
      - **ipv4_max_servers** (`object`) - Ipv4 Max Servers (Integer, String)
      - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
      - **ipv6_max_servers** (`object`) - IPv6 Max Servers (Integer, String)
  - **tpa** (`object`) - Tpa (Object)

Elements:
- logging
- statistics
- vrfs
    - **logging** (`object`) - Logging (Object)

Elements:
- file_max_size_kb
- rotation_max_files
      - **file_max_size_kb** (`object`) - File Max Size Kb (Integer, String)
      - **rotation_max_files** (`object`) - Rotation Max Files (Integer, String)
    - **statistics** (`object`) - Statistics (Object)

Elements:
- disable
- max_intf_events
- max_lpts_events
- update_frequency
      - **disable** (`boolean`) - Disable (Boolean)
      - **max_intf_events** (`object`) - Max Intf Events (Integer, String)
      - **max_lpts_events** (`object`) - Max Lpts Events (Integer, String)
      - **update_frequency** (`object`) - Update Frequency (Integer, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- address_family_ipv4
- address_family_ipv6
- east_west_interfaces
      - **name** (`object`) **(required)** - Name (String, String)
      - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- default_route_mgmt
- update_source
- update_source_active_management
        - **default_route_mgmt** (`boolean`) - Default Route MGMT (Boolean)
        - **update_source** (`object`) - Update Source (String, String)
        - **update_source_active_management** (`boolean`) - Update Source Active Management (Boolean)
      - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- default_route_mgmt
- update_source
- update_source_active_management
        - **default_route_mgmt** (`boolean`) - Default Route MGMT (Boolean)
        - **update_source** (`object`) - Update Source (String, String)
        - **update_source_active_management** (`boolean`) - Update Source Active Management (Boolean)
      - **east_west_interfaces** (`array`) - East West Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`object`) **(required)** - Name (String, String)
  - **tftp** (`object`) - Tftp (Object)

Elements:
- client
- server
    - **client** (`object`) - Client (Object)

Elements:
- vrfs
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- dscp
- retries
- source_interface
- timeout
        - **name** (`object`) **(required)** - Name (String, String)
        - **dscp** (`object`) - DSCP (String, Integer, String)
        - **retries** (`object`) - Retries (Integer, String)
        - **source_interface** (`object`) - Source Interface (String, String)
        - **timeout** (`object`) - Timeout (Integer, String)
    - **server** (`object`) - Server (Object)

Elements:
- vrfs
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv4_dscp
- ipv4_homedir
- ipv4_max_servers
- ipv...
        - **name** (`object`) **(required)** - Name (String, String)
        - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
        - **ipv4_dscp** (`object`) - Ipv4 DSCP (String, Integer, String)
        - **ipv4_homedir** (`object`) - Ipv4 Homedir (String, String)
        - **ipv4_max_servers** (`object`) - Ipv4 Max Servers (String, Integer, String)
        - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
        - **ipv6_dscp** (`object`) - IPv6 DSCP (String, Integer, String)
        - **ipv6_homedir** (`object`) - IPv6 Homedir (String, String)
        - **ipv6_max_servers** (`object`) - IPv6 Max Servers (String, Integer, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- description
- fallback_vrf
- evpn_route_sync
- address_family
- rd
-...
    - **name** (`object`) **(required)** - Name (String, String)
    - **description** (`object`) - Description (String, String)
    - **fallback_vrf** (`object`) - Fallback VRF (String, String)
    - **evpn_route_sync** (`object`) - Evpn Route Sync (Integer, String)
    - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv6_unicast
- ipv4_multicast
- ipv6_multicast
- ipv4_flowspec
- ipv...
      - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_advert...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
      - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_advert...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
      - **ipv4_multicast** (`object`) - Ipv4 Multicast (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_adve...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
      - **ipv6_multicast** (`object`) - IPv6 Multicast (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_adve...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
      - **ipv4_flowspec** (`object`) - Ipv4 Flowspec (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_adver...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
      - **ipv6_flowspec** (`object`) - IPv6 Flowspec (Object)

Elements:
- enable
- import_route_policy
- export_route_policy
- import_from_bridge_domain_adver...
        - **enable** (`boolean`) - Enable (Boolean)
        - **import_route_policy** (`object`) - Import Route Policy (String, String)
        - **export_route_policy** (`object`) - Export Route Policy (String, String)
        - **import_from_bridge_domain_advertise_as_vpn** (`boolean`) - Import From Bridge Domain Advertise AS VPN (Boolean)
        - **import_from_vrf_advertise_as_vpn** (`boolean`) - Import From VRF Advertise AS VPN (Boolean)
        - **import_from_vrf_allow_backup** (`boolean`) - Import From VRF Allow Backup (Boolean)
        - **import_from_vrf_allow_best_external** (`boolean`) - Import From VRF Allow Best External (Boolean)
        - **import_from_default_vrf_advertise_as_vpn** (`boolean`) - Import From Default VRF Advertise AS VPN (Boolean)
        - **import_from_default_vrf_route_policy** (`object`) - Import From Default VRF Route Policy (String, String)
        - **export_to_vrf_allow_imported_vpn** (`boolean`) - Export To VRF Allow Imported VPN (Boolean)
        - **export_to_vrf_allow_backup** (`boolean`) - Export To VRF Allow Backup (Boolean)
        - **export_to_vrf_allow_best_external** (`boolean`) - Export To VRF Allow Best External (Boolean)
        - **export_to_default_vrf_route_policy** (`object`) - Export To Default VRF Route Policy (String, String)
        - **export_to_default_vrf_allow_imported_vpn** (`boolean`) - Export To Default VRF Allow Imported VPN (Boolean)
        - **max_prefix_limit** (`object`) - Max Prefix Limit (Integer, String)
        - **max_prefix_threshold** (`object`) - Max Prefix Threshold (Integer, String)
        - **import_route_targets** (`array`) - Import Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
        - **export_route_targets** (`array`) - Export Route Targets (List - Object)

Elements:
- rt (required)
- stitching
          - **rt** (`object`) **(required)** - Rt (String, String)
          - **stitching** (`object`) - Stitching (String, String)
    - **rd** (`object`) - Rd (String, String)
    - **vpn_id** (`object`) - VPN ID (String, String, String)
    - **remote_route_filtering_disable** (`boolean`) - Remote Route Filtering Disable (Boolean)
  - **vty_pools** (`object`) - Vty Pools (Object)

Elements:
- default
- eem
- user_defined
    - **default** (`object`) - Default (Object)

Elements:
- from_number
- line_template
- to_number
      - **from_number** (`object`) - From Number (Integer, String)
      - **line_template** (`object`) - Line Template (String, String)
      - **to_number** (`object`) - To Number (Integer, String)
    - **eem** (`object`) - Eem (Object)

Elements:
- from_number
- line_template
- to_number
      - **from_number** (`object`) - From Number (Integer, String)
      - **line_template** (`object`) - Line Template (String, String)
      - **to_number** (`object`) - To Number (Integer, String)
    - **user_defined** (`array`) - User Defined (List - Object)

Elements:
- name (required)
- from_number
- line_template
- to_number
      - **name** (`object`) **(required)** - Name (String, String)
      - **from_number** (`object`) - From Number (Integer, Integer, String)
      - **line_template** (`object`) - Line Template (String, String)
      - **to_number** (`object`) - To Number (Integer, Integer, String)
  - **xml_agent** (`object`) - Xml Agent (Object)

Elements:
- enable (required)
- ipv6_enable
- iteration
- session_timeout
- streaming_size
- throttl...
    - **enable** (`boolean`) **(required)** - Enable (Boolean)
    - **ipv6_enable** (`boolean`) - IPv6 Enable (Boolean)
    - **iteration** (`object`) - Iteration (String, Integer, String)
    - **session_timeout** (`object`) - Session Timeout (Integer, String)
    - **streaming_size** (`object`) - Streaming Size (Integer, String)
    - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
    - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
    - **tty** (`object`) - Tty (Object)

Elements:
- enable
- iteration
- session_timeout
- streaming_size
- throttle_memory
- throttle_process_rat...
      - **enable** (`boolean`) - Enable (Boolean)
      - **iteration** (`object`) - Iteration (String, Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **streaming_size** (`object`) - Streaming Size (Integer, String)
      - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
      - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
    - **ssl** (`object`) - Ssl (Object)

Elements:
- enable
- iteration
- session_timeout
- streaming_size
- throttle_memory
- throttle_process_rat...
      - **enable** (`boolean`) - Enable (Boolean)
      - **iteration** (`object`) - Iteration (String, Integer, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **streaming_size** (`object`) - Streaming Size (Integer, String)
      - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
      - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- shutdown
        - **name** (`object`) **(required)** - Name (String, String)
        - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
- shutdown
      - **name** (`object`) **(required)** - Name (String, String)
      - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
      - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- **templates** (`array`) - Templates (List - String)