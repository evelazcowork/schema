# CATALYST_CENTER: lan_automation

Lan Automation (Object)

Elements:
- devices
- links

## Attributes

- **devices** (`array`) - Devices (List - Object)

Elements:
- name (required)
- status (required)
- discovered_device_site_name_hierarchy (requir...
  - **name** (`string`) **(required)** - Name (String)
  - **status** (`string`) **(required)** - Status (String)
- Allowed values: START, STOP
    - Allowed: `START`, `STOP`
  - **discovered_device_site_name_hierarchy** (`string`) **(required)** - Discovered Device Site Name Hierarchy (String)
  - **primary_device_management_ip_address** (`string`) **(required)** - Primary Device Management IP Address (String)
- IPv4 or IPv6 address
  - **secondary_device_management_ip_address** (`string`) - Secondary Device Management IP Address (String)
- IPv4 or IPv6 address
  - **primary_device_interface_names** (`array`) - Primary Device Interface Names (List - String)
  - **ip_pools** (`array`) - IP Pools (List - Object)

Elements:
- name (required)
- role
    - **name** (`string`) **(required)** - Name (String)
    - **role** (`string`) - Role (String)
- Allowed values: PRINCIPAL_IP_ADDRESS_POOL, LINK_OVERLAPPING_IP_POOL
      - Allowed: `PRINCIPAL_IP_ADDRESS_POOL`, `LINK_OVERLAPPING_IP_POOL`
  - **multicast_enabled** (`boolean`) - Multicast Enabled (Boolean)
  - **host_name_prefix** (`string`) - Host Name Prefix (String)
  - **isis_domain_password** (`string`) - ISIS Domain Password (String)
  - **advertise_lan_automation_routes_into_bgp** (`boolean`) - Advertise Lan Automation Routes Into BGP (Boolean)
  - **discovery_level** (`integer`) - Discovery Level (Integer)
- Minimum value: 1
- Maximum value: 5
    - Range: 1 - 5
  - **discovery_timeout** (`integer`) - Discovery Timeout (Integer)
- Minimum value: 20
- Maximum value: 10080
    - Range: 20 - 10080
  - **discovery_devices** (`array`) - Discovery Devices (List - Object)

Elements:
- device_serial_number (required)
- device_host_name
- device_site_name_hie...
    - **device_serial_number** (`string`) **(required)** - Device Serial Number (String)
    - **device_host_name** (`string`) - Device Host Name (String)
    - **device_site_name_hierarchy** (`string`) - Device Site Name Hierarchy (String)
    - **device_management_ip_address** (`string`) - Device Management IP Address (String)
- IPv4 or IPv6 address
- **links** (`array`) - Links (List - Object)

Elements:
- name (required)
- action (required)
- primary_device_management_ip_address (required)...
  - **name** (`string`) **(required)** - Name (String)
  - **action** (`string`) **(required)** - Action (String)
- Allowed values: ADD_LINK, DELETE_LINK
    - Allowed: `ADD_LINK`, `DELETE_LINK`
  - **primary_device_management_ip_address** (`string`) **(required)** - Primary Device Management IP Address (String)
- IPv4 or IPv6 address
  - **primary_device_interface_name** (`string`) **(required)** - Primary Device Interface Name (String)
  - **secondary_device_management_ip_address** (`string`) **(required)** - Secondary Device Management IP Address (String)
- IPv4 or IPv6 address
  - **secondary_device_interface_name** (`string`) **(required)** - Secondary Device Interface Name (String)
  - **ip_pool_name** (`string`) - IP Pool Name (String)