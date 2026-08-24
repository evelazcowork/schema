# VXLAN: Topology - Fabric Links

_Generated: 2026-08-18 11:29_

Fabric Links (List - Object)

Elements:
- source_device (required)
- source_interface (required)
- source_description
- dest_device (required)
- dest_interface (required)
- destination_description
- template
- admin_state
- mtu
- ipv4
- peer1_freeform
- peer2_freeform

## Attributes

- **source_device** (`string`) **(required)** - Source Device (String)
- **source_interface** (`string`) **(required)** - Source Interface (String)
  - Pattern: `(?i)^(?:e|eth(?:ernet)?)\d(?:\/\d+){1,2}|vlan(?:[1-9]|[1-9]\d{1,2}|[1-3]\d{3}|40[0-8]|409[0-4]:?)$`
- **source_description** (`string`) - Source Description (String)
- **dest_device** (`string`) **(required)** - Dest Device (String)
- **dest_interface** (`string`) **(required)** - Dest Interface (String)
  - Pattern: `(?i)^(?:e|eth(?:ernet)?)\d(?:\/\d+){1,2}|vlan(?:[1-9]|[1-9]\d{1,2}|[1-3]\d{3}|40[0-8]|409[0-4]:?)$`
- **destination_description** (`string`) - Destination Description (String)
- **template** (`string`) - Template (String)
- **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
  - Default: `true`
- **mtu** (`integer`) - MTU (Integer)
- Default value: 9216
- Minimum value: 1500
- Maximum value: 9216
  - Default: `9216` | Range: 1500 - 9216
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- subnet (required)
- source_ipv4 (required)
- dest_ipv4 (required)
  - **subnet** (`string`) **(required)** - Subnet (String)
- IPv4 or IPv6 address
  - **source_ipv4** (`string`) **(required)** - Source Ipv4 (String)
- IPv4 or IPv6 address
  - **dest_ipv4** (`string`) **(required)** - Dest Ipv4 (String)
- IPv4 or IPv6 address
- **peer1_freeform** (`string`) - Peer1 Freeform (String)
- **peer2_freeform** (`string`) - Peer2 Freeform (String)