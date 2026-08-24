# NXOS: netflow

Netflow (Object)

Elements:
- exporters
- records
- monitors
- hardware_profiles
- class_maps

## Attributes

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