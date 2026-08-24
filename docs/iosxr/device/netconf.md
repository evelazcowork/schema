# IOSXR: netconf

Netconf (Object)

Elements:
- tty_agent
- yang_agent

## Attributes

- **tty_agent** (`object`) - Tty Agent (Object)

Elements:
- enable
- throttle_process_rate
- throttle_memory
- throttle_offload_memory
- session_tim...
  - **enable** (`boolean`) - Enable (Boolean)
  - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
  - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
  - **throttle_offload_memory** (`object`) - Throttle Offload Memory (Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
- **yang_agent** (`object`) - Yang Agent (Object)

Elements:
- ssh (required)
- with_defaults_support
- rate_limit
- session_limit
- session_idle_time...
  - **ssh** (`boolean`) **(required)** - SSH (Boolean)
  - **with_defaults_support** (`boolean`) - With Defaults Support (Boolean)
  - **rate_limit** (`object`) - Rate Limit (Integer, String)
  - **session_limit** (`object`) - Session Limit (Integer, String)
  - **session_idle_timeout** (`object`) - Session Idle Timeout (Integer, String)
  - **session_absolute_timeout** (`object`) - Session Absolute Timeout (Integer, String)
  - **netconf_v1** (`object`) - Netconf V1 (String, String)
  - **netconf_v1_streaming_disabled** (`boolean`) - Netconf V1 Streaming Disabled (Boolean)