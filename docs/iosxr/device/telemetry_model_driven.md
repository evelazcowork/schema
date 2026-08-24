# IOSXR: telemetry_model_driven

Telemetry Model Driven (Object)

Elements:
- destination_groups
- gnmi
- include_empty_values
- include_select_leaves_on_events
- max_containers_per_path
- max_sensor_paths
- sensor_groups
- strict_timer
- subscriptions
- tcp_send_timeout

## Attributes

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