# SDWAN: sites

Sites (List - Object)

Elements:
- id (required)
- routers (required)

## Attributes

- **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 4294967295
  - Range: 1 - 4294967295
- **routers** (`array`) **(required)** - Routers (List - Object)

Elements:
- chassis_id (required)
- management_ip_variable
- configuration_group
- configuratio...
  - **chassis_id** (`string`) **(required)** - Chassis ID (String)
  - **management_ip_variable** (`string`) - Management IP Variable (String)
    - Pattern: `^[^"~`$&+,]{1,255}$`
  - **configuration_group** (`string`) - Configuration Group (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **configuration_group_deploy** (`boolean`) - Configuration Group Deploy (Boolean)
- Default value: true
    - Default: `true`
  - **policy_group** (`string`) - Policy Group (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **policy_group_deploy** (`boolean`) - Policy Group Deploy (Boolean)
- Default value: true
    - Default: `true`
  - **tags** (`array`) - Tags (List - String)
  - **topology_label** (`string`) - Topology Label (String)
  - **model** (`string`) - Model (String)
- Allowed values: ASR-1001-HX, ASR-1001-X, ASR-1002-HX, ASR-1002-X, ASR-1006-X, C1101-4P, C1101-4PLTEP, C...
    - Allowed: `ASR-1001-HX`, `ASR-1001-X`, `ASR-1002-HX`, `ASR-1002-X`, `ASR-1006-X`, `C1101-4P`, `C1101-4PLTEP`, `C1101-4PLTEPW`, `C1109-2PLTEGB`, `C1109-2PLTEUS`, `C1109-2PLTEVZ`, `C1109-4PLTE2P`, `C1109-4PLTE2PW`, `C1111-4P`, `C1111-4PLTEEA`, `... +94 more`
  - **device_template** (`string`) - Device Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **device_variables** (`object`) - Device Variables (Object)
- Map (key-value pairs)
  - **policy_variables** (`object`) - Policy Variables (Object)
- Map (key-value pairs)