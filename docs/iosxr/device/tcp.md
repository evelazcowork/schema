# IOSXR: tcp

Tcp (Object)

Elements:
- accept_rate
- ao
- mss
- path_mtu_discovery
- path_mtu_discovery_age_timer
- receive_queue
- selective_ack
- synwait_time
- throttle
- throttle_high_water_mark
- timestamp
- window_size

## Attributes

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