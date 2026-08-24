# IOSXR: lldp

LLDP (Object)

Elements:
- chassis_id
- chassis_id_type
- extended_show_width_enable
- holdtime
- management_enable
- priorityaddr_enable
- reinit
- subinterfaces_enable
- subinterfaces_tagged
- system_description
- system_name
- timer
- tlv_select

## Attributes

- **chassis_id** (`object`) - Chassis ID (String, String)
- **chassis_id_type** (`object`) - Chassis ID Type (String, String)
- **extended_show_width_enable** (`boolean`) - Extended Show Width Enable (Boolean)
- **holdtime** (`object`) - Holdtime (Integer, String)
- **management_enable** (`boolean`) - Management Enable (Boolean)
- **priorityaddr_enable** (`boolean`) - Priorityaddr Enable (Boolean)
- **reinit** (`object`) - Reinit (Integer, String)
- **subinterfaces_enable** (`boolean`) - Subinterfaces Enable (Boolean)
- **subinterfaces_tagged** (`boolean`) - Subinterfaces Tagged (Boolean)
- **system_description** (`object`) - System Description (String, String)
- **system_name** (`object`) - System Name (String, String)
- **timer** (`object`) - Timer (Integer, String)
- **tlv_select** (`object`) - Tlv Select (Object)

Elements:
- management_address_disable
- port_description_disable
- system_capabilities_disable
- s...
  - **management_address_disable** (`boolean`) - Management Address Disable (Boolean)
  - **port_description_disable** (`boolean`) - Port Description Disable (Boolean)
  - **system_capabilities_disable** (`boolean`) - System Capabilities Disable (Boolean)
  - **system_description_disable** (`boolean`) - System Description Disable (Boolean)
  - **system_name_disable** (`boolean`) - System Name Disable (Boolean)