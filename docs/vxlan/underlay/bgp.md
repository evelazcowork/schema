# VXLAN: Underlay - bgp

_Generated: 2026-08-18 11:29_

BGP (Object)

Elements:
- authentication_enable
- authentication_key_type
- authentication_key
- max_paths

## Attributes

- **authentication_enable** (`boolean`) - Authentication Enable (Boolean)
- Default value: false
  - Default: `false`
- **authentication_key_type** (`integer`) - Authentication Key Type (Integer)
- Default value: 3
- Allowed values: 3, 6, 7
  - Allowed: `3`, `6`, `7` | Default: `3`
- **authentication_key** (`string`) - Authentication Key (String)
- **max_paths** (`integer`) - Max Paths (Integer)
- Default value: 4
- Minimum value: 1
- Maximum value: 64
  - Default: `4` | Range: 1 - 64