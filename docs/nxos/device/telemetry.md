# NXOS: telemetry

Telemetry (Object)

Elements:
- batch_dme_events
- merge_subscriptions
- destination_profile_use_vrf
- destination_groups
- sensor_groups
- subscriptions

## Attributes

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