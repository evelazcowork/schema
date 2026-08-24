# NXOS: evpn

Evpn (Object)

Elements:
- multisite_border_gateway
- vnis

## Attributes

- **multisite_border_gateway** (`object`) - Multisite Border Gateway (Object)

Elements:
- site_id (required)
- dci_advertise_pip
- delay_restore_time
- df_election...
  - **site_id** (`object`) **(required)** - Site ID (Integer, String)
  - **dci_advertise_pip** (`boolean`) - Dci Advertise Pip (Boolean)
  - **delay_restore_time** (`object`) - Delay Restore Time (Integer, String)
  - **df_election_time** (`object`) - Df Election Time (Number, String)
  - **fabric_advertise_pip** (`boolean`) - Fabric Advertise Pip (Boolean)
  - **split_horizon_per_site** (`boolean`) - Split Horizon Per Site (Boolean)
- **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni (required)
- rd
- route_target_both_auto
- route_target_imports
- route_target_exp...
  - **vni** (`object`) **(required)** - Vni (Integer, String)
  - **rd** (`string`) - Rd (String)
  - **route_target_both_auto** (`boolean`) - Route Target Both Auto (Boolean)
  - **route_target_imports** (`object`) - Route Target Imports (Array, String)
  - **route_target_exports** (`object`) - Route Target Exports (Array, String)
  - **table_map** (`string`) - Table Map (String)
  - **table_map_filter** (`boolean`) - Table Map Filter (Boolean)