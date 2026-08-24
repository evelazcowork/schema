# IOSXE: cdp

CDP (Object)

Elements:
- holdtime
- timer
- run
- filter_tlv
- tlv_lists

## Attributes

- **holdtime** (`object`) - Holdtime (Integer, String)
- **timer** (`object`) - Timer (Integer, String)
- **run** (`boolean`) - Run (Boolean)
- **filter_tlv** (`string`) - Filter Tlv (String)
- **tlv_lists** (`array`) - Tlv Lists (List - Object)

Elements:
- name (required)
- vtp_mgmt_domain
- cos
- duplex
- trust
- version
  - **name** (`string`) **(required)** - Name (String)
  - **vtp_mgmt_domain** (`boolean`) - Vtp MGMT Domain (Boolean)
  - **cos** (`boolean`) - CoS (Boolean)
  - **duplex** (`boolean`) - Duplex (Boolean)
  - **trust** (`boolean`) - Trust (Boolean)
  - **version** (`boolean`) - Version (Boolean)