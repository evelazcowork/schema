# NXOS: logging

Logging (Object)

Elements:
- level
- facilities
- logfile_name
- logfile_severity
- logfile_size
- logfile_persistent_threshold
- source_interface_type
- source_interface_id
- timestamp
- monitor
- monitor_severity
- console
- console_severity
- origin_id_type
- origin_id_value
- servers

## Attributes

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