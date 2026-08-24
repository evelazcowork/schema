# IOSXR: bmp_server

Bmp Server (Object)

Elements:
- all
- servers

## Attributes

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