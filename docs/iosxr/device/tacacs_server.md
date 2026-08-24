# IOSXR: tacacs_server

Tacacs Server (Object)

Elements:
- holddown_time
- hosts
- ipv4_dscp
- ipv6_dscp
- key
- key_type
- timeout

## Attributes

- **holddown_time** (`object`) - Holddown Time (Integer, String)
- **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- holddown_time
- key
- key_type
- port
- single_connection
- sing...
  - **address** (`object`) **(required)** - Address (String, String)
  - **holddown_time** (`object`) - Holddown Time (Integer, String)
  - **key** (`object`) - Key (String, String)
  - **key_type** (`object`) - Key Type (Integer, String)
  - **port** (`object`) - Port (Integer, String)
  - **single_connection** (`boolean`) - Single Connection (Boolean)
  - **single_connection_idle_timeout** (`object`) - Single Connection Idle Timeout (Integer, String)
  - **timeout** (`object`) - Timeout (Integer, String)
- **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
- **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
- **key** (`object`) - Key (String, String)
- **key_type** (`object`) - Key Type (Integer, String)
- **timeout** (`object`) - Timeout (Integer, String)