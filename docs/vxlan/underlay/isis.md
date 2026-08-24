# VXLAN: Underlay - isis

_Generated: 2026-08-18 11:29_

ISIS (Object)

Elements:
- level
- net_area_number
- network_point_to_point
- authentication_keychain_name
- authentication_enable
- authentication_key_id
- authentication_key
- overload_bit
- overload_bit_elapsed_time

## Attributes

- **level** (`string`) - Level (String)
- Default value: level-2
- Allowed values: level-1, level-2
  - Allowed: `level-1`, `level-2` | Default: `level-2`
- **net_area_number** (`string`) - Net Area Number (String)
- Default value: 0001
  - Default: `0001` | Pattern: `^[0-9a-fA-F]{4}$`
- **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
- Default value: true
  - Default: `true`
- **authentication_keychain_name** (`string`) - Authentication Keychain Name (String)
- **authentication_enable** (`boolean`) - Authentication Enable (Boolean)
- Default value: false
  - Default: `false`
- **authentication_key_id** (`integer`) - Authentication Key ID (Integer)
- Default value: 127
  - Default: `127`
- **authentication_key** (`string`) - Authentication Key (String)
- **overload_bit** (`boolean`) - Overload Bit (Boolean)
- Default value: true
  - Default: `true`
- **overload_bit_elapsed_time** (`integer`) - Overload Bit Elapsed Time (Integer)
- Default value: 60
- Minimum value: 5
- Maximum value: 86400
  - Default: `60` | Range: 5 - 86400