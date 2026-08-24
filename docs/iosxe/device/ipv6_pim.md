# IOSXE: ipv6_pim

IPv6 Pim (Object)

Elements:
- rp_address
- rp_address_access_list
- rp_address_bidir
- vrfs

## Attributes

- **rp_address** (`object`) - Rp Address (String, String)
- **rp_address_access_list** (`string`) - Rp Address Access List (String)
- **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- rp_address
- rp_address_access_list
- rp_address_bidir
  - **vrf** (`string`) **(required)** - VRF (String)
    - Pattern: `^[a-zA-Z0-9_-]+$`
  - **rp_address** (`object`) - Rp Address (String, String)
  - **rp_address_access_list** (`string`) - Rp Address Access List (String)
  - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)