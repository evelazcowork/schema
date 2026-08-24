# NXOS: analytics

Analytics (Object)

Elements:
- shutdown
- flow_timeout
- flow_profiles
- flow_events
- flow_filters
- flow_records
- flow_exporters
- flow_monitors
- flow_system_config
- flow_traffic_analytics

## Attributes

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