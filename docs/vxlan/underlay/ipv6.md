# VXLAN: Underlay - ipv6

_Generated: 2026-08-18 11:29_

IPv6 (Object)

Elements:
- enable_ipv6_link_local_address
- underlay_subnet_mask
- underlay_routing_loopback_ip_range
- underlay_vtep_loopback_ip_range
- underlay_rp_loopback_ip_range
- underlay_subnet_ip_range

## Attributes

- **enable_ipv6_link_local_address** (`boolean`) - Enable IPv6 Link Local Address (Boolean)
- Default value: true
  - Default: `true`
- **underlay_subnet_mask** (`integer`) - Underlay Subnet Mask (Integer)
- Default value: 126
- Allowed values: 126, 127
  - Allowed: `126`, `127` | Default: `126`
- **underlay_routing_loopback_ip_range** (`string`) - Underlay Routing Loopback IP Range (String)
- Default value: fd00::a02:0/119
- IPv4 or IPv6 address
  - Default: `fd00::a02:0/119`
- **underlay_vtep_loopback_ip_range** (`string`) - Underlay Vtep Loopback IP Range (String)
- Default value: fd00::a03:0/118
- IPv4 or IPv6 address
  - Default: `fd00::a03:0/118`
- **underlay_rp_loopback_ip_range** (`string`) - Underlay Rp Loopback IP Range (String)
- Default value: fd00::254:254:0/118
- IPv4 or IPv6 address
  - Default: `fd00::254:254:0/118`
- **underlay_subnet_ip_range** (`string`) - Underlay Subnet IP Range (String)
- Default value: fd00::a04:0/112
- IPv4 or IPv6 address
  - Default: `fd00::a04:0/112`