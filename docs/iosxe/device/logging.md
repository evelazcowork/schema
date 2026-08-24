# IOSXE: logging

Logging (Object)

Elements:
- monitor_severity
- buffered_size
- buffered_severity
- buffered_size_legacy
- buffered_severity_legacy
- console
- console_severity
- facility
- history_size
- history_severity
- trap
- trap_severity
- origin_id_type
- origin_id_name
- file_name
- file_max_size
- file_min_size
- file_severity
- source_interface_type
- source_interface_id
- count
- persistent_url
- persistent_size
- persistent_filesize
- rate_limit_all
- source_interfaces_vrf
- hosts

## Attributes

- **monitor_severity** (`string`) - Monitor Severity (String)
- **buffered_size** (`object`) - Buffered Size (Integer, String)
- **buffered_severity** (`string`) - Buffered Severity (String)
- **buffered_size_legacy** (`object`) - Buffered Size Legacy (Integer, String)
- **buffered_severity_legacy** (`string`) - Buffered Severity Legacy (String)
- **console** (`boolean`) - Console (Boolean)
- **console_severity** (`string`) - Console Severity (String)
- **facility** (`object`) - Facility (String, String)
- **history_size** (`object`) - History Size (Integer, String)
- **history_severity** (`string`) - History Severity (String)
- **trap** (`boolean`) - Trap (Boolean)
- **trap_severity** (`string`) - Trap Severity (String)
- **origin_id_type** (`object`) - Origin ID Type (String, String)
- **origin_id_name** (`string`) - Origin ID Name (String)
- **file_name** (`string`) - File Name (String)
- **file_max_size** (`object`) - File Max Size (Integer, String)
- **file_min_size** (`object`) - File Min Size (Integer, String)
- **file_severity** (`string`) - File Severity (String)
- **source_interface_type** (`object`) - Source Interface Type (String, String)
- **source_interface_id** (`object`) - Source Interface ID (String, Integer)
- **count** (`boolean`) - Count (Boolean)
- **persistent_url** (`string`) - Persistent Url (String)
- **persistent_size** (`object`) - Persistent Size (Integer, String)
- **persistent_filesize** (`object`) - Persistent Filesize (Integer, String)
- **rate_limit_all** (`object`) - Rate Limit All (Integer, String)
- **source_interfaces_vrf** (`array`) - Source Interfaces VRF (List - Object)

Elements:
- vrf (required)
- interface_type
- interface_id
  - **vrf** (`string`) **(required)** - VRF (String)
  - **interface_type** (`object`) - Interface Type (String, String)
  - **interface_id** (`object`) - Interface ID (String, Integer)
- **hosts** (`array`) - Hosts (List - Object)

Elements:
- ip (required)
- vrf
- transport_udp_ports
- transport_tcp_ports
- transport_tls_ports
  - **ip** (`object`) **(required)** - IP (String, String)
  - **vrf** (`string`) - VRF (String)
  - **transport_udp_ports** (`array`) - Transport Udp Ports (List - Integer)
  - **transport_tcp_ports** (`array`) - Transport Tcp Ports (List - Integer)
  - **transport_tls_ports** (`array`) - Transport TLS Ports (List - Object)

Elements:
- port (required)
- profile
    - **port** (`object`) **(required)** - Port (Integer, String)
    - **profile** (`string`) - Profile (String)