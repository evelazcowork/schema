# IOSXE: device_sensor

Device Sensor (Object)

Elements:
- notify_all_changes
- dhcp_filter_lists
- lldp_filter_lists
- cdp_filter_lists
- filter_spec_cdp_includes
- filter_spec_cdp_excludes
- filter_spec_dhcp_includes
- filter_spec_dhcp_excludes
- filter_spec_lldp_includes
- filter_spec_lldp_excludes

## Attributes

- **notify_all_changes** (`boolean`) - Notify All Changes (Boolean)
- **dhcp_filter_lists** (`array`) - DHCP Filter Lists (List - Object)

Elements:
- name (required)
- option_name_class_identifier
- option_name_client_fqdn
...
  - **name** (`string`) **(required)** - Name (String)
  - **option_name_class_identifier** (`boolean`) - Option Name Class Identifier (Boolean)
  - **option_name_client_fqdn** (`boolean`) - Option Name Client FQDN (Boolean)
  - **option_name_client_identifier** (`boolean`) - Option Name Client Identifier (Boolean)
  - **option_name_default_ip_ttl** (`boolean`) - Option Name Default IP TTL (Boolean)
  - **option_name_host_name** (`boolean`) - Option Name Host Name (Boolean)
  - **option_name_parameter_request_list** (`boolean`) - Option Name Parameter Request List (Boolean)
  - **option_name_requested_address** (`boolean`) - Option Name Requested Address (Boolean)
- **lldp_filter_lists** (`array`) - LLDP Filter Lists (List - Object)

Elements:
- name (required)
- tlv_name_port_description
- tlv_name_port_id
- tlv_name...
  - **name** (`string`) **(required)** - Name (String)
  - **tlv_name_port_description** (`boolean`) - Tlv Name Port Description (Boolean)
  - **tlv_name_port_id** (`boolean`) - Tlv Name Port ID (Boolean)
  - **tlv_name_system_description** (`boolean`) - Tlv Name System Description (Boolean)
  - **tlv_name_system_capabilities** (`boolean`) - Tlv Name System Capabilities (Boolean)
  - **tlv_name_system_name** (`boolean`) - Tlv Name System Name (Boolean)
- **cdp_filter_lists** (`array`) - CDP Filter Lists (List - Object)

Elements:
- name (required)
- tlv_name_device_name
- tlv_name_address_type
- tlv_name_...
  - **name** (`string`) **(required)** - Name (String)
  - **tlv_name_device_name** (`boolean`) - Tlv Name Device Name (Boolean)
  - **tlv_name_address_type** (`boolean`) - Tlv Name Address Type (Boolean)
  - **tlv_name_port_id_type** (`boolean`) - Tlv Name Port ID Type (Boolean)
  - **tlv_name_capabilities_type** (`boolean`) - Tlv Name Capabilities Type (Boolean)
  - **tlv_name_platform_type** (`boolean`) - Tlv Name Platform Type (Boolean)
- **filter_spec_cdp_includes** (`object`) - Filter Spec CDP Includes (Array, String)
- **filter_spec_cdp_excludes** (`object`) - Filter Spec CDP Excludes (Array, String)
- **filter_spec_dhcp_includes** (`object`) - Filter Spec DHCP Includes (Array, String)
- **filter_spec_dhcp_excludes** (`object`) - Filter Spec DHCP Excludes (Array, String)
- **filter_spec_lldp_includes** (`object`) - Filter Spec LLDP Includes (Array, String)
- **filter_spec_lldp_excludes** (`object`) - Filter Spec LLDP Excludes (Array, String)