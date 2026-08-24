# VXLAN: Underlay - ipv4

_Generated: 2026-08-18 11:29_

Ipv4 (Object)

Elements:
- fabric_interface_numbering
- subnet_mask
- underlay_routing_loopback_ip_range
- underlay_vtep_loopback_ip_range
- underlay_rp_loopback_ip_range
- underlay_subnet_ip_range

## Attributes

- **fabric_interface_numbering** (`string`) - Fabric Interface Numbering (String)
- Default value: p2p
- Allowed values: p2p, unnumbered
  - Allowed: `p2p`, `unnumbered` | Default: `p2p`
- **subnet_mask** (`integer`) - Subnet Mask (Integer)
- Default value: 30
- Minimum value: 30
- Maximum value: 31
  - Default: `30` | Range: 30 - 31
- **underlay_routing_loopback_ip_range** (`string`) - Underlay Routing Loopback IP Range (String)
- Default value: 10.2.0.0/22
- IPv4 or IPv6 address
  - Default: `10.2.0.0/22`
- **underlay_vtep_loopback_ip_range** (`string`) - Underlay Vtep Loopback IP Range (String)
- Default value: 10.3.0.0/22
- IPv4 or IPv6 address
  - Default: `10.3.0.0/22`
- **underlay_rp_loopback_ip_range** (`string`) - Underlay Rp Loopback IP Range (String)
- Default value: 10.254.254.0/24
- IPv4 or IPv6 address
  - Default: `10.254.254.0/24`
- **underlay_subnet_ip_range** (`string`) - Underlay Subnet IP Range (String)
- Default value: 10.4.0.0/16
- IPv4 or IPv6 address
  - Default: `10.4.0.0/16`