# VXLAN: Topology - Switches

_Generated: 2026-08-18 11:29_

Switches (List - Object)

Elements:
- name (required)
- serial_number
- role
- management
- poap
- routing_loopback_id
- vtep_loopback_id
- interface_breakouts
- interfaces

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **serial_number** (`string`) - Serial Number (String)
  - Pattern: `^[a-zA-Z0-9_.:-]{1,16}$`
- **role** (`string`) - Role (String)
- Allowed values: spine, leaf, border, border_spine, border_gateway, border_gateway_spine, super_spine, bo...
  - Allowed: `spine`, `leaf`, `border`, `border_spine`, `border_gateway`, `border_gateway_spine`, `super_spine`, `border_super_spine`, `border_gateway_super_spine`, `tor`, `core_router`, `edge_router`
- **management** (`object`) - Management (Object)

Elements:
- default_gateway_v4
- default_gateway_v6
- management_ipv4_address
- management_ipv6_add...
  - **default_gateway_v4** (`string`) - Default Gateway V4 (String)
- IPv4 or IPv6 address
  - **default_gateway_v6** (`string`) - Default Gateway V6 (String)
- IPv4 or IPv6 address
  - **management_ipv4_address** (`string`) - Management Ipv4 Address (String)
- IPv4 or IPv6 address
  - **management_ipv6_address** (`string`) - Management IPv6 Address (String)
- IPv4 or IPv6 address
  - **subnet_mask_ipv4** (`integer`) - Subnet Mask Ipv4 (Integer)
- Minimum value: 8
- Maximum value: 30
    - Range: 8 - 30
  - **subnet_mask_ipv6** (`integer`) - Subnet Mask IPv6 (Integer)
- Minimum value: 16
- Maximum value: 128
    - Range: 16 - 128
  - **username** (`string`) - Username (String)
  - **password** (`string`) - Password (String)
- **poap** (`object`) - Poap (Object)

Elements:
- bootstrap
- preprovision
- discovery_creds
- discovery_username
- discovery_password
  - **bootstrap** (`boolean`) - Bootstrap (Boolean)
- Default value: false
    - Default: `false`
  - **preprovision** (`object`) - Preprovision (Object)

Elements:
- serial_number
- model (required)
- version (required)
- modulesModel (required)
    - **serial_number** (`string`) - Serial Number (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,16}$`
    - **model** (`string`) **(required)** - Model (String)
    - **version** (`string`) **(required)** - Version (String)
    - **modulesModel** (`array`) **(required)** - Modulesmodel (List - String)
  - **discovery_creds** (`boolean`) - Discovery Creds (Boolean)
- Default value: false
    - Default: `false`
  - **discovery_username** (`string`) - Discovery Username (String)
  - **discovery_password** (`string`) - Discovery Password (String)
- **routing_loopback_id** (`integer`) - Routing Loopback ID (Integer)
- Maximum value: 1023
  - Range: .. - 1023
- **vtep_loopback_id** (`integer`) - Vtep Loopback ID (Integer)
- Default value: 1
- Maximum value: 1023
  - Default: `1` | Range: .. - 1023
- **interface_breakouts** (`array`) - Interface Breakouts (List - Object)

Elements:
- module
- from
- to
- map
- enable_during_bootstrap
  - **module** (`integer`) - Module (Integer)
- Default value: 1
- Maximum value: 32
    - Default: `1` | Range: .. - 32
  - **from** (`integer`) - From (Integer)
- Default value: 1
- Maximum value: 256
    - Default: `1` | Range: .. - 256
  - **to** (`integer`) - To (Integer)
- Default value: 1
- Maximum value: 256
    - Default: `1` | Range: .. - 256
  - **map** (`string`) - Map (String)
- Default value: 10g-4x
- Allowed values: 10g-4x, 25g-4x, 50g-2x, 50g-4x, 100g-2x, 100g-2x-pam4, 100g-4x, 2...
    - Allowed: `10g-4x`, `25g-4x`, `50g-2x`, `50g-4x`, `100g-2x`, `100g-2x-pam4`, `100g-4x`, `200g-2x` | Default: `10g-4x`
  - **enable_during_bootstrap** (`boolean`) - Enable During Bootstrap (Boolean)
- Default value: false
    - Default: `false`
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- mode (required)
- description
- mtu
- speed
- enabled
- enable...