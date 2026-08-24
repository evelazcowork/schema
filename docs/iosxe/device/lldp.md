# IOSXE: lldp

LLDP (Object)

Elements:
- run
- holdtime
- timer
- ipv4_management_addresses
- ipv6_management_addresses
- management_vlan
- system_names

## Attributes

- **run** (`boolean`) - Run (Boolean)
- **holdtime** (`object`) - Holdtime (Integer, String)
- **timer** (`object`) - Timer (Integer, String)
- **ipv4_management_addresses** (`object`) - Ipv4 Management Addresses (Array, String)
- **ipv6_management_addresses** (`object`) - IPv6 Management Addresses (Array, String)
- **management_vlan** (`object`) - Management Vlan (Integer, String)
- **system_names** (`array`) - System Names (List - Object)

Elements:
- switch_id (required)
- name
  - **switch_id** (`object`) **(required)** - Switch ID (Integer, String)
  - **name** (`string`) - Name (String)