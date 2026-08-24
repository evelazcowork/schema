# IOSXR: ssh

SSH (Object)

Elements:
- client
- server
- timeout

## Attributes

- **client** (`object`) - Client (Object)

Elements:
- algorithms
- disable_hmacs
- dscp
- enable_ciphers
- rekey_time
- rekey_volume
- source_int...
  - **algorithms** (`object`) - Algorithms (Object)

Elements:
- ciphers
- key_exchanges
    - **ciphers** (`object`) - Ciphers (Array, String)
    - **key_exchanges** (`object`) - Key Exchanges (Array, String)
  - **disable_hmacs** (`object`) - Disable Hmacs (Array, String)
  - **dscp** (`object`) - DSCP (Integer, String)
  - **enable_ciphers** (`object`) - Enable Ciphers (Array, String)
  - **rekey_time** (`object`) - Rekey Time (Integer, String)
  - **rekey_volume** (`object`) - Rekey Volume (Integer, String)
  - **source_interface** (`object`) - Source Interface (String, String)
  - **tcp_window_scale** (`object`) - Tcp Window Scale (Integer, String)
  - **v1** (`boolean`) - V1 (Boolean)
  - **v2** (`boolean`) - V2 (Boolean)
  - **vrf** (`object`) - VRF (String, String)
- **server** (`object`) - Server (Object)

Elements:
- algorithms
- disable_hmacs
- dscp
- enable_ciphers
- logging
- max_auth_limit
- netconf_por...
  - **algorithms** (`object`) - Algorithms (Object)

Elements:
- ciphers
- host_keys
- key_exchanges
    - **ciphers** (`object`) - Ciphers (Array, String)
    - **host_keys** (`object`) - Host Keys (Array, String)
    - **key_exchanges** (`object`) - Key Exchanges (Array, String)
  - **disable_hmacs** (`object`) - Disable Hmacs (Array, String)
  - **dscp** (`object`) - DSCP (Integer, String)
  - **enable_ciphers** (`object`) - Enable Ciphers (Array, String)
  - **logging** (`boolean`) - Logging (Boolean)
  - **max_auth_limit** (`object`) - Max Auth Limit (Integer, String)
  - **netconf_port** (`object`) - Netconf Port (Integer, String)
  - **netconf_vrfs** (`array`) - Netconf VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
    - **name** (`object`) **(required)** - Name (String, String)
    - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
    - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
  - **netconf_xml** (`boolean`) - Netconf Xml (Boolean)
  - **port** (`object`) - Port (Integer, String)
  - **port_forwarding_local** (`boolean`) - Port Forwarding Local (Boolean)
  - **rate_limit** (`object`) - Rate Limit (Integer, String)
  - **rekey_time** (`object`) - Rekey Time (Integer, String)
  - **rekey_volume** (`object`) - Rekey Volume (Integer, String)
  - **session_limit** (`object`) - Session Limit (Integer, String)
  - **tcp_window_scale** (`object`) - Tcp Window Scale (Integer, String)
  - **usernames** (`array`) - Usernames (List - Object)

Elements:
- name (required)
- keystring
    - **name** (`object`) **(required)** - Name (String, String)
    - **keystring** (`object`) - Keystring (String, String)
  - **v1** (`boolean`) - V1 (Boolean)
  - **v2** (`boolean`) - V2 (Boolean)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_access_list
- ipv6_access_list
    - **name** (`object`) **(required)** - Name (String, String)
    - **ipv4_access_list** (`object`) - Ipv4 Access List (String, String)
    - **ipv6_access_list** (`object`) - IPv6 Access List (String, String)
- **timeout** (`object`) - Timeout (Integer, String)