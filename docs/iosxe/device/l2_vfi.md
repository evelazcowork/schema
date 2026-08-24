# IOSXE: l2_vfi

L2 Vfi (Object)

Elements:
- name (required)
- mode
- vpn_id
- neighbors

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **mode** (`object`) - Mode (String, String)
- **vpn_id** (`object`) - VPN ID (Integer, String)
- **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip_address (required)
- encapsulation
  - **ip_address** (`object`) **(required)** - IP Address (String, String)
  - **encapsulation** (`object`) - Encapsulation (String, String)