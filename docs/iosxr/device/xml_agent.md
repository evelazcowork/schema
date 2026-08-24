# IOSXR: xml_agent

Xml Agent (Object)

Elements:
- enable (required)
- ipv6_enable
- iteration
- session_timeout
- streaming_size
- throttle_memory
- throttle_process_rate
- tty
- ssl
- vrfs

## Attributes

- **enable** (`boolean`) **(required)** - Enable (Boolean)
- **ipv6_enable** (`boolean`) - IPv6 Enable (Boolean)
- **iteration** (`object`) - Iteration (String, Integer, String)
- **session_timeout** (`object`) - Session Timeout (Integer, String)
- **streaming_size** (`object`) - Streaming Size (Integer, String)
- **throttle_memory** (`object`) - Throttle Memory (Integer, String)
- **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
- **tty** (`object`) - Tty (Object)

Elements:
- enable
- iteration
- session_timeout
- streaming_size
- throttle_memory
- throttle_process_rat...
  - **enable** (`boolean`) - Enable (Boolean)
  - **iteration** (`object`) - Iteration (String, Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **streaming_size** (`object`) - Streaming Size (Integer, String)
  - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
  - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
- **ssl** (`object`) - Ssl (Object)

Elements:
- enable
- iteration
- session_timeout
- streaming_size
- throttle_memory
- throttle_process_rat...
  - **enable** (`boolean`) - Enable (Boolean)
  - **iteration** (`object`) - Iteration (String, Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **streaming_size** (`object`) - Streaming Size (Integer, String)
  - **throttle_memory** (`object`) - Throttle Memory (Integer, String)
  - **throttle_process_rate** (`object`) - Throttle Process Rate (Integer, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- shutdown
    - **name** (`object`) **(required)** - Name (String, String)
    - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
    - **shutdown** (`boolean`) - Shutdown (Boolean)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
- shutdown
  - **name** (`object`) **(required)** - Name (String, String)
  - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
  - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)