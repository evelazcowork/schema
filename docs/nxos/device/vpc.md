# NXOS: vpc

vPC (Object)

Elements:
- domain_id (required)
- auto_recovery
- auto_recovery_reload_delay
- delay_restore
- delay_restore_orphan_port
- delay_restore_interface_vlan
- delay_peer_link
- dscp
- dual_active_exclude_interface_vlans
- fast_convergence
- graceful_consistency_check
- layer3_peer_router
- layer3_peer_router_syslog
- layer3_peer_router_syslog_interval
- mac_address_bpdu_source_version_2
- peer_gateway
- peer_gateway_exclude_vlans
- virtual_peer_link_destination
- peer_switch
- role_priority
- system_mac
- system_priority
- track
- virtual_peer_link_source
- keepalive
- ip_arp_synchronize
- ipv6_nd_synchronize
- peer_link_port_channel

## Attributes

- **domain_id** (`object`) **(required)** - Domain ID (Integer, String)
- **auto_recovery** (`boolean`) - Auto Recovery (Boolean)
- **auto_recovery_reload_delay** (`object`) - Auto Recovery Reload Delay (Integer, String)
- **delay_restore** (`object`) - Delay Restore (Integer, String)
- **delay_restore_orphan_port** (`object`) - Delay Restore Orphan Port (Integer, String)
- **delay_restore_interface_vlan** (`object`) - Delay Restore Interface Vlan (Integer, String)
- **delay_peer_link** (`object`) - Delay Peer Link (Integer, String)
- **dscp** (`object`) - DSCP (Integer, String)
- **dual_active_exclude_interface_vlans** (`object`) - Dual Active Exclude Interface Vlans (Object)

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
- **fast_convergence** (`boolean`) - Fast Convergence (Boolean)
- **graceful_consistency_check** (`boolean`) - Graceful Consistency Check (Boolean)
- **layer3_peer_router** (`boolean`) - Layer3 Peer Router (Boolean)
- **layer3_peer_router_syslog** (`boolean`) - Layer3 Peer Router Syslog (Boolean)
- **layer3_peer_router_syslog_interval** (`object`) - Layer3 Peer Router Syslog Interval (Integer, String)
- **mac_address_bpdu_source_version_2** (`boolean`) - MAC Address BPDU Source Version 2 (Boolean)
- **peer_gateway** (`boolean`) - Peer Gateway (Boolean)
- **peer_gateway_exclude_vlans** (`object`) - Peer Gateway Exclude Vlans (Object)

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
- **virtual_peer_link_destination** (`object`) - Virtual Peer Link Destination (String, String)
- **peer_switch** (`boolean`) - Peer Switch (Boolean)
- **role_priority** (`object`) - Role Priority (Integer, String)
- **system_mac** (`string`) - System MAC (String)
- **system_priority** (`object`) - System Priority (Integer, String)
- **track** (`object`) - Track (Integer, String)
- **virtual_peer_link_source** (`object`) - Virtual Peer Link Source (String, String)
- **keepalive** (`object`) - Keepalive (Object)

Elements:
- destination_ip (required)
- source_ip (required)
- hold_timeout
- interval
- timeout
- u...
  - **destination_ip** (`object`) **(required)** - Destination IP (String, String)
  - **source_ip** (`object`) **(required)** - Source IP (String, String)
  - **hold_timeout** (`object`) - Hold Timeout (Integer, String)
  - **interval** (`object`) - Interval (Integer, String)
  - **timeout** (`object`) - Timeout (Integer, String)
  - **udp_port** (`object`) - Udp Port (Integer, String)
  - **vrf** (`string`) - VRF (String)
  - **precedence** (`object`) - Precedence (Integer, String, String)
  - **tos** (`object`) - Tos (Integer, String, String)
  - **tos_byte** (`object`) - Tos Byte (Integer, String)
- **ip_arp_synchronize** (`boolean`) - IP ARP Synchronize (Boolean)
- **ipv6_nd_synchronize** (`boolean`) - IPv6 ND Synchronize (Boolean)
- **peer_link_port_channel** (`object`) - Peer Link Port Channel (Integer, String)