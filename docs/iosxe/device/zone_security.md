# IOSXE: zone_security

Zone Security (Object)

Elements:
- zones

## Attributes

- **zones** (`array`) - Zones (List - Object)

Elements:
- name (required)
- description
- protection
- vpns
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **protection** (`string`) - Protection (String)
  - **vpns** (`array`) - Vpns (List - Object)

Elements:
- id (required)
    - **id** (`object`) **(required)** - ID (Integer, String)