# VXLAN: Underlay - general

_Generated: 2026-08-18 11:29_

General (Object)

Elements:
- routing_protocol
- enable_ipv6_underlay
- replication_mode
- manual_underlay_allocation
- underlay_routing_loopback_id
- underlay_vtep_loopback_id
- underlay_routing_protocol_tag
- intra_fabric_interface_mtu
- layer2_host_interface_mtu
- unshut_host_interfaces

## Attributes

- **routing_protocol** (`string`) - Routing Protocol (String)
- Default value: ospf
- Allowed values: ospf, is-is
  - Allowed: `ospf`, `is-is` | Default: `ospf`
- **enable_ipv6_underlay** (`boolean`) - Enable IPv6 Underlay (Boolean)
- Default value: false
  - Default: `false`
- **replication_mode** (`string`) - Replication Mode (String)
- Default value: multicast
- Allowed values: multicast, ingress
  - Allowed: `multicast`, `ingress` | Default: `multicast`
- **manual_underlay_allocation** (`boolean`) - Manual Underlay Allocation (Boolean)
- Default value: false
  - Default: `false`
- **underlay_routing_loopback_id** (`integer`) - Underlay Routing Loopback ID (Integer)
- Maximum value: 1023
  - Range: .. - 1023
- **underlay_vtep_loopback_id** (`integer`) - Underlay Vtep Loopback ID (Integer)
- Default value: 1
- Maximum value: 1023
  - Default: `1` | Range: .. - 1023
- **underlay_routing_protocol_tag** (`string`) - Underlay Routing Protocol Tag (String)
- Default value: UNDERLAY
  - Default: `UNDERLAY`
- **intra_fabric_interface_mtu** (`integer`) - Intra Fabric Interface MTU (Integer)
- Default value: 9216
- Maximum value: 9216
  - Default: `9216` | Range: .. - 9216
- **layer2_host_interface_mtu** (`integer`) - Layer2 Host Interface MTU (Integer)
- Default value: 9216
- Maximum value: 9216
  - Default: `9216` | Range: .. - 9216
- **unshut_host_interfaces** (`boolean`) - Unshut Host Interfaces (Boolean)
- Default value: true
  - Default: `true`