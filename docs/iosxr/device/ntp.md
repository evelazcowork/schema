# IOSXR: ntp

NTP (Object)

Elements:
- access_groups
- admin_plane_burst
- admin_plane_iburst
- admin_plane_key
- admin_plane_maxpoll
- admin_plane_minpoll
- admin_plane_prefer
- admin_plane_version
- authenticate
- authentication_keys
- broadcastdelay
- drift_aging_time
- drift_file
- drift_filename
- interfaces
- ipv4_dscp
- ipv4_precedence
- ipv6_dscp
- ipv6_precedence
- log_internal_sync
- master
- max_associations
- passive
- peers
- servers
- source_interface
- update_calendar
- vrfs

## Attributes

- **access_groups** (`object`) - Access Groups (Object)

Elements:
- ipv4_peer
- ipv4_query_only
- ipv4_serve
- ipv4_serve_only
- ipv6_peer
- ipv6_query_...
  - **ipv4_peer** (`object`) - Ipv4 Peer (String, String)
  - **ipv4_query_only** (`object`) - Ipv4 Query Only (String, String)
  - **ipv4_serve** (`object`) - Ipv4 Serve (String, String)
  - **ipv4_serve_only** (`object`) - Ipv4 Serve Only (String, String)
  - **ipv6_peer** (`object`) - IPv6 Peer (String, String)
  - **ipv6_query_only** (`object`) - IPv6 Query Only (String, String)
  - **ipv6_serve** (`object`) - IPv6 Serve (String, String)
  - **ipv6_serve_only** (`object`) - IPv6 Serve Only (String, String)
- **admin_plane_burst** (`boolean`) - Admin Plane Burst (Boolean)
- **admin_plane_iburst** (`boolean`) - Admin Plane Iburst (Boolean)
- **admin_plane_key** (`object`) - Admin Plane Key (Integer, String)
- **admin_plane_maxpoll** (`object`) - Admin Plane Maxpoll (Integer, String)
- **admin_plane_minpoll** (`object`) - Admin Plane Minpoll (Integer, String)
- **admin_plane_prefer** (`boolean`) - Admin Plane Prefer (Boolean)
- **admin_plane_version** (`object`) - Admin Plane Version (Integer, String)
- **authenticate** (`boolean`) - Authenticate (Boolean)
- **authentication_keys** (`array`) - Authentication Keys (List - Object)

Elements:
- key (required)
- key_type (required)
- mode (required)
- number (requir...
  - **key** (`object`) **(required)** - Key (String, String)
  - **key_type** (`object`) **(required)** - Key Type (Integer, String)
  - **mode** (`object`) **(required)** - Mode (String, String)
  - **number** (`object`) **(required)** - Number (Integer, String)
  - **trusted** (`boolean`) - Trusted (Boolean)
- **broadcastdelay** (`object`) - Broadcastdelay (Integer, String)
- **drift_aging_time** (`object`) - Drift Aging Time (Integer, String)
- **drift_file** (`object`) - Drift File (String, String)
- **drift_filename** (`object`) - Drift Filename (String, String)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- broadcast_client
- broadcast_destination
- broadcast_key
- bro...
  - **name** (`object`) **(required)** - Name (String, String)
  - **broadcast_client** (`boolean`) - Broadcast Client (Boolean)
  - **broadcast_destination** (`object`) - Broadcast Destination (String, String)
  - **broadcast_key** (`object`) - Broadcast Key (Integer, String)
  - **broadcast_version** (`object`) - Broadcast Version (Integer, String)
  - **disable** (`boolean`) - Disable (Boolean)
- **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
- **ipv4_precedence** (`object`) - Ipv4 Precedence (Integer, String, String)
- **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
- **ipv6_precedence** (`object`) - IPv6 Precedence (Integer, String, String)
- **log_internal_sync** (`boolean`) - Log Internal Sync (Boolean)
- **master** (`object`) - Master (Integer, String, String)
- **max_associations** (`object`) - Max Associations (Integer, String)
- **passive** (`boolean`) - Passive (Boolean)
- **peers** (`array`) - Peers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- ver...
  - **address** (`object`) **(required)** - Address (String, String, String)
  - **burst** (`boolean`) - Burst (Boolean)
  - **iburst** (`boolean`) - Iburst (Boolean)
  - **key** (`object`) - Key (Integer, String)
  - **maxpoll** (`object`) - Maxpoll (Integer, String)
  - **minpoll** (`object`) - Minpoll (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **source** (`object`) - Source (String, String)
  - **version** (`object`) - Version (Integer, String)
- **servers** (`array`) - Servers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- v...
  - **address** (`object`) **(required)** - Address (String, String, String)
  - **burst** (`boolean`) - Burst (Boolean)
  - **iburst** (`boolean`) - Iburst (Boolean)
  - **key** (`object`) - Key (Integer, String)
  - **maxpoll** (`object`) - Maxpoll (Integer, String)
  - **minpoll** (`object`) - Minpoll (Integer, String)
  - **prefer** (`boolean`) - Prefer (Boolean)
  - **source** (`object`) - Source (String, String)
  - **version** (`object`) - Version (Integer, String)
- **source_interface** (`object`) - Source Interface (String, String)
- **update_calendar** (`boolean`) - Update Calendar (Boolean)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- access_groups
- interfaces
- peers
- servers
- source_interface
  - **vrf** (`object`) **(required)** - VRF (String, String)
  - **access_groups** (`object`) - Access Groups (Object)

Elements:
- ipv4_peer
- ipv4_query_only
- ipv4_serve
- ipv4_serve_only
- ipv6_peer
- ipv6_query_...
    - **ipv4_peer** (`object`) - Ipv4 Peer (String, String)
    - **ipv4_query_only** (`object`) - Ipv4 Query Only (String, String)
    - **ipv4_serve** (`object`) - Ipv4 Serve (String, String)
    - **ipv4_serve_only** (`object`) - Ipv4 Serve Only (String, String)
    - **ipv6_peer** (`object`) - IPv6 Peer (String, String)
    - **ipv6_query_only** (`object`) - IPv6 Query Only (String, String)
    - **ipv6_serve** (`object`) - IPv6 Serve (String, String)
    - **ipv6_serve_only** (`object`) - IPv6 Serve Only (String, String)
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- broadcast_client
- broadcast_destination
- broadcast_key
- bro...
    - **name** (`object`) **(required)** - Name (String, String)
    - **broadcast_client** (`boolean`) - Broadcast Client (Boolean)
    - **broadcast_destination** (`object`) - Broadcast Destination (String, String)
    - **broadcast_key** (`object`) - Broadcast Key (Integer, String)
    - **broadcast_version** (`object`) - Broadcast Version (Integer, String)
    - **disable** (`boolean`) - Disable (Boolean)
  - **peers** (`array`) - Peers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- ver...
    - **address** (`object`) **(required)** - Address (String, String, String)
    - **burst** (`boolean`) - Burst (Boolean)
    - **iburst** (`boolean`) - Iburst (Boolean)
    - **key** (`object`) - Key (Integer, String)
    - **maxpoll** (`object`) - Maxpoll (Integer, String)
    - **minpoll** (`object`) - Minpoll (Integer, String)
    - **prefer** (`boolean`) - Prefer (Boolean)
    - **source** (`object`) - Source (String, String)
    - **version** (`object`) - Version (Integer, String)
  - **servers** (`array`) - Servers (List - Object)

Elements:
- address (required)
- burst
- iburst
- key
- maxpoll
- minpoll
- prefer
- source
- v...
    - **address** (`object`) **(required)** - Address (String, String, String)
    - **burst** (`boolean`) - Burst (Boolean)
    - **iburst** (`boolean`) - Iburst (Boolean)
    - **key** (`object`) - Key (Integer, String)
    - **maxpoll** (`object`) - Maxpoll (Integer, String)
    - **minpoll** (`object`) - Minpoll (Integer, String)
    - **prefer** (`boolean`) - Prefer (Boolean)
    - **source** (`object`) - Source (String, String)
    - **version** (`object`) - Version (Integer, String)
  - **source_interface** (`object`) - Source Interface (String, String)