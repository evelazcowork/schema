# IOSXE: multicast

Multicast (Object)

Elements:
- multipath
- multipath_s_g_hash
- vrfs

## Attributes

- **multipath** (`boolean`) - Multipath (Boolean)
- **multipath_s_g_hash** (`object`) - Multipath S G Hash (String, String)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- multipath
- multipath_s_g_hash
  - **vrf** (`string`) **(required)** - VRF (String)
  - **multipath** (`boolean`) - Multipath (Boolean)
  - **multipath_s_g_hash** (`object`) - Multipath S G Hash (String, String)