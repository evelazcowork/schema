# NXOS: spanning_tree

Spanning Tree (Object)

Elements:
- bridge_assurance
- fcoe
- l2gateway_stp_domain_id
- lc_issu
- loopguard
- mode
- pathcost_method
- port_type_edge_default
- port_type_edge_bpdufilter_default
- port_type_edge_bpduguard_default
- vlans

## Attributes

- **bridge_assurance** (`boolean`) - Bridge Assurance (Boolean)
- **fcoe** (`boolean`) - Fcoe (Boolean)
- **l2gateway_stp_domain_id** (`object`) - L2Gateway Stp Domain ID (Integer, String)
- **lc_issu** (`object`) - Lc Issu (String, String)
- **loopguard** (`boolean`) - Loopguard (Boolean)
- **mode** (`object`) - Mode (String, String)
- **pathcost_method** (`object`) - Pathcost Method (String, String)
- **port_type_edge_default** (`boolean`) - Port Type Edge Default (Boolean)
- **port_type_edge_bpdufilter_default** (`boolean`) - Port Type Edge Bpdufilter Default (Boolean)
- **port_type_edge_bpduguard_default** (`boolean`) - Port Type Edge Bpduguard Default (Boolean)
- **vlans** (`array`) - Vlans (List - Object)

Elements:
- vlans (required)
- forward_time
- hello_time
- max_age
- priority
- root
- diameter
  - **vlans** (`object`) **(required)** - Vlans (Object)

Elements:
- ids
- ranges
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
  - **forward_time** (`object`) - Forward Time (Integer, String)
  - **hello_time** (`object`) - Hello Time (Integer, String)
  - **max_age** (`object`) - Max Age (Integer, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **root** (`object`) - Root (String, String)
  - **diameter** (`object`) - Diameter (Integer, String)