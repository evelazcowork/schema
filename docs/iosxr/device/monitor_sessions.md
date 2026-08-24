# IOSXR: monitor_sessions

Monitor Sessions (Object)

Elements:
- default_capture_disable
- local_capture
- router_id
- sessions

## Attributes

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