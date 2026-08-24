# IOSXE: cts

Cts (Object)

Elements:
- authorization_list
- role_based_enforcement
- role_based_enforcement_logging_interval
- role_based_enforcement_vlans
- role_based_permissions_default_acl_name
- sgt
- sxp_connection_peers_ipv4
- sxp_default_password
- sxp_default_password_type
- sxp
- sxp_listener_hold_max_time
- sxp_listener_hold_min_time
- sxp_retry_period
- sxp_speaker_hold_time

## Attributes

- **authorization_list** (`string`) - Authorization List (String)
- **role_based_enforcement** (`boolean`) - Role Based Enforcement (Boolean)
- **role_based_enforcement_logging_interval** (`object`) - Role Based Enforcement Logging Interval (Integer, String)
- **role_based_enforcement_vlans** (`object`) - Role Based Enforcement Vlans (Object)

Elements:
- ids
- ranges
  - **ids** (`object`) - Ids (Array, String)
  - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
    - **from** (`object`) **(required)** - From (Integer, String)
    - **to** (`object`) **(required)** - To (Integer, String)
- **role_based_permissions_default_acl_name** (`object`) - Role Based Permissions Default ACL Name (Array, String)
- **sgt** (`object`) - SGT (Integer, String)
- **sxp_connection_peers_ipv4** (`array`) - Sxp Connection Peers Ipv4 (List - Object)

Elements:
- ip (required)
- vrf
- connection_mode
- hold_time
- max_time
- op...
  - **ip** (`object`) **(required)** - IP (String, String)
  - **vrf** (`string`) - VRF (String)
  - **connection_mode** (`object`) - Connection Mode (String, String)
  - **hold_time** (`object`) - Hold Time (Integer, String)
  - **max_time** (`object`) - Max Time (Integer, String)
  - **option** (`object`) - Option (String, String)
  - **password** (`object`) - Password (String, String)
  - **source_ip** (`object`) - Source IP (String, String)
- **sxp_default_password** (`string`) - Sxp Default Password (String)
- **sxp_default_password_type** (`object`) - Sxp Default Password Type (String, String)
- **sxp** (`boolean`) - Sxp (Boolean)
- **sxp_listener_hold_max_time** (`object`) - Sxp Listener Hold Max Time (Integer, String)
- **sxp_listener_hold_min_time** (`object`) - Sxp Listener Hold Min Time (Integer, String)
- **sxp_retry_period** (`object`) - Sxp Retry Period (Integer, String)
- **sxp_speaker_hold_time** (`object`) - Sxp Speaker Hold Time (Integer, String)