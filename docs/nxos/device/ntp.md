# NXOS: ntp

NTP (Object)

Elements:
- authenticate
- logging
- logging_level
- master
- master_stratum
- passive
- allow_control
- allow_private
- allow_control_rate_limit
- source_interface_type
- source_interface_id
- access_group_match_all
- access_group_peer
- access_group_query_only
- access_group_serve
- access_group_serve_only
- servers
- peers

## Attributes

- **authenticate** (`boolean`) - Authenticate (Boolean)
- **logging** (`boolean`) - Logging (Boolean)
- **logging_level** (`object`) - Logging Level (String, String)
- **master** (`boolean`) - Master (Boolean)
- **master_stratum** (`object`) - Master Stratum (Integer, String)
- **passive** (`boolean`) - Passive (Boolean)
- **allow_control** (`boolean`) - Allow Control (Boolean)
- **allow_private** (`boolean`) - Allow Private (Boolean)
- **allow_control_rate_limit** (`object`) - Allow Control Rate Limit (Integer, String)
- **source_interface_type** (`object`) - Source Interface Type (String, String)
- **source_interface_id** (`object`) - Source Interface ID (String, Integer)
- **access_group_match_all** (`boolean`) - Access Group Match All (Boolean)
- **access_group_peer** (`string`) - Access Group Peer (String)
- **access_group_query_only** (`string`) - Access Group Query Only (String)
- **access_group_serve** (`string`) - Access Group Serve (String)
- **access_group_serve_only** (`string`) - Access Group Serve Only (String)
- **servers** (`array`) - Servers (List - Object)

Elements:
- ip (required)
- use_vrf
- key
- prefer
- minpoll
- maxpoll
  - **ip** (`object`) **(required)** - IP (String, String)
  - **use_vrf** (`string`) - Use VRF (String)
  - **key** (`object`) - Key (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **minpoll** (`object`) - Minpoll (Integer, String)
  - **maxpoll** (`object`) - Maxpoll (Integer, String)
- **peers** (`array`) - Peers (List - Object)

Elements:
- ip (required)
- use_vrf
- key
- prefer
- minpoll
- maxpoll
  - **ip** (`object`) **(required)** - IP (String, String)
  - **use_vrf** (`string`) - Use VRF (String)
  - **key** (`object`) - Key (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **minpoll** (`object`) - Minpoll (Integer, String)
  - **maxpoll** (`object`) - Maxpoll (Integer, String)