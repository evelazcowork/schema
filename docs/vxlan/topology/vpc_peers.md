# VXLAN: Topology - vPC Peers

_Generated: 2026-08-18 11:29_

vPC Peers (List - Object)

Elements:
- peer1 (required)
- peer1_peerlink_interfaces
- peer2 (required)
- peer2_peerlink_interfaces
- fabric_peering
- domain_id
- vtep_vip
- keepalive_hold_time
- peer1_keepalive_ipv4
- peer2_keepalive_ipv4
- peer1_domain_conf
- peer2_domain_conf
- keepalive_vrf

## Attributes

- **peer1** (`string`) **(required)** - Peer1 (String)
- **peer1_peerlink_interfaces** (`array`) - Peer1 Peerlink Interfaces (List - Object)

Elements:
- name (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^(?:e|eth(?:ernet)?)\d(?:\/\d+){1,2}$`
- **peer2** (`string`) **(required)** - Peer2 (String)
- **peer2_peerlink_interfaces** (`array`) - Peer2 Peerlink Interfaces (List - Object)

Elements:
- name (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^(?:e|eth(?:ernet)?)\d(?:\/\d+){1,2}$`
- **fabric_peering** (`boolean`) - Fabric Peering (Boolean)
- **domain_id** (`integer`) - Domain ID (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 1000
  - Default: `1` | Range: 1 - 1000
- **vtep_vip** (`string`) - Vtep Vip (String)
- IPv4 or IPv6 address
- **keepalive_hold_time** (`integer`) - Keepalive Hold Time (Integer)
- Default value: 3
- Minimum value: 3
- Maximum value: 10
  - Default: `3` | Range: 3 - 10
- **peer1_keepalive_ipv4** (`string`) - Peer1 Keepalive Ipv4 (String)
- IPv4 or IPv6 address
- **peer2_keepalive_ipv4** (`string`) - Peer2 Keepalive Ipv4 (String)
- IPv4 or IPv6 address
- **peer1_domain_conf** (`string`) - Peer1 Domain Conf (String)
- **peer2_domain_conf** (`string`) - Peer2 Domain Conf (String)
- **keepalive_vrf** (`string`) - Keepalive VRF (String)