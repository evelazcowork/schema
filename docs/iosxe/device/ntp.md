# IOSXE: ntp

NTP (Object)

Elements:
- authenticate
- logging
- access_group_peer_acl
- access_group_query_only_acl
- access_group_serve_acl
- access_group_serve_only_acl
- authentication_keys
- clock_period
- master
- master_stratum
- passive
- update_calendar
- source_interface_type
- source_interface_id
- servers
- peers

## Attributes

- **authenticate** (`boolean`) - Authenticate (Boolean)
- **logging** (`boolean`) - Logging (Boolean)
- **access_group_peer_acl** (`string`) - Access Group Peer ACL (String)
- **access_group_query_only_acl** (`string`) - Access Group Query Only ACL (String)
- **access_group_serve_acl** (`string`) - Access Group Serve ACL (String)
- **access_group_serve_only_acl** (`string`) - Access Group Serve Only ACL (String)
- **authentication_keys** (`array`) - Authentication Keys (List - Object)

Elements:
- number (required)
- trusted
- mode
- key
- encryption_type
  - **number** (`object`) **(required)** - Number (Integer, String)
  - **trusted** (`boolean`) - Trusted (Boolean)
  - **mode** (`object`) - Mode (String, String)
  - **key** (`string`) - Key (String)
  - **encryption_type** (`object`) - Encryption Type (Integer, String)
- **clock_period** (`object`) - Clock Period (Integer, String)
- **master** (`boolean`) - Master (Boolean)
- **master_stratum** (`object`) - Master Stratum (Integer, String)
- **passive** (`boolean`) - Passive (Boolean)
- **update_calendar** (`boolean`) - Update Calendar (Boolean)
- **source_interface_type** (`object`) - Source Interface Type (String, String)
- **source_interface_id** (`object`) - Source Interface ID (String, Integer)
- **servers** (`array`) - Servers (List - Object)

Elements:
- ip (required)
- vrf
- source_interface_type
- source_interface_id
- key
- prefer
- ...
  - **ip** (`object`) **(required)** - IP (String, String)
  - **vrf** (`string`) - VRF (String)
  - **source_interface_type** (`object`) - Source Interface Type (String, String)
  - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
  - **key** (`object`) - Key (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **version** (`object`) - Version (Integer, String)
  - **burst** (`boolean`) - Burst (Boolean)
  - **iburst** (`boolean`) - Iburst (Boolean)
  - **periodic** (`boolean`) - Periodic (Boolean)
- **peers** (`array`) - Peers (List - Object)

Elements:
- ip (required)
- vrf
- source_interface_type
- source_interface_id
- key
- prefer
- ve...
  - **ip** (`object`) **(required)** - IP (String, String)
  - **vrf** (`string`) - VRF (String)
  - **source_interface_type** (`object`) - Source Interface Type (String, String)
  - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
  - **key** (`object`) - Key (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **version** (`object`) - Version (Integer, String)