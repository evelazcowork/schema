# VXLAN: Overlay - vrf_attach_groups

_Generated: 2026-08-18 11:29_

VRF Attach Groups (List - Object)

Elements:
- name (required)
- switches

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **switches** (`array`) - Switches (List - Object)

Elements:
- hostname (required)
- loopback_id
- loopback_ipv4
- loopback_ipv6
- freeform_confi...
  - **hostname** (`string`) **(required)** - Hostname (String)
  - **loopback_id** (`integer`) - Loopback ID (Integer)
- Maximum value: 1023
    - Range: .. - 1023
  - **loopback_ipv4** (`string`) - Loopback Ipv4 (String)
- IPv4 or IPv6 address
  - **loopback_ipv6** (`string`) - Loopback IPv6 (String)
- IPv4 or IPv6 address
  - **freeform_config** (`string`) - Freeform Config (String)