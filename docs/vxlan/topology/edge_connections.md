# VXLAN: Topology - Edge Connections

_Generated: 2026-08-18 11:29_

Edge Connections (List - Object)

Elements:
- dest_fabric (required)
- dest_device (required)
- dest_interface
- source_device (required)
- source_interface (required)
- source_interface_enabled
- source_interface_mtu
- local_ip (required)
- neighbor_ip (required)
- bgp_section

## Attributes

- **dest_fabric** (`string`) **(required)** - Dest Fabric (String)
- **dest_device** (`string`) **(required)** - Dest Device (String)
- **dest_interface** (`string`) - Dest Interface (String)
- **source_device** (`string`) **(required)** - Source Device (String)
- **source_interface** (`string`) **(required)** - Source Interface (String)
- **source_interface_enabled** (`boolean`) - Source Interface Enabled (Boolean)
- Default value: true
  - Default: `true`
- **source_interface_mtu** (`integer`) - Source Interface MTU (Integer)
- Default value: 9216
- Minimum value: 1500
- Maximum value: 9216
  - Default: `9216` | Range: 1500 - 9216
- **local_ip** (`string`) **(required)** - Local IP (String)
- IPv4 or IPv6 address
- **neighbor_ip** (`string`) **(required)** - Neighbor IP (String)
- IPv4 or IPv6 address
- **bgp_section** (`object`) - BGP Section (Object)

Elements:
- bgp_password_enable
- bgp_password
- neighbor_asn (required)
- routing_tag
- descripti...
  - **bgp_password_enable** (`boolean`) - BGP Password Enable (Boolean)
- Default value: true
    - Default: `true`
  - **bgp_password** (`string`) - BGP Password (String)
  - **neighbor_asn** (`string`) **(required)** - Neighbor Asn (String)
    - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
  - **routing_tag** (`integer`) - Routing Tag (Integer)
- Maximum value: 4294967295
    - Range: .. - 4294967295
  - **description** (`string`) - Description (String)
  - **peer_template_freeform** (`string`) - Peer Template Freeform (String)
  - **interface_freeform** (`string`) - Interface Freeform (String)
  - **bgp_freeform** (`string`) - BGP Freeform (String)