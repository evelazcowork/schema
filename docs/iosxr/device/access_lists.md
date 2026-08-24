# IOSXR: access_lists

Access Lists (Object)

Elements:
- options
- ipv4
- ipv6

## Attributes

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