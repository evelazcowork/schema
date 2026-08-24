# NXOS: vlan

Vlan (Object)

Elements:
- vlans

## Attributes

- **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- vn_segment
- name
- state_active
- bridge_mode
- untagged
- policy_en...
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **vn_segment** (`object`) - Vn Segment (Integer, String)
  - **name** (`string`) - Name (String)
  - **state_active** (`boolean`) - State Active (Boolean)
  - **bridge_mode** (`object`) - Bridge Mode (String, String)
  - **untagged** (`boolean`) - Untagged (Boolean)
  - **policy_enforce_vlan** (`boolean`) - Policy Enforce Vlan (Boolean)
  - **cross_connect** (`boolean`) - Cross Connect (Boolean)
  - **long_name** (`boolean`) - Long Name (Boolean)
  - **mac_packet_classify** (`boolean`) - MAC Packet Classify (Boolean)
  - **mode** (`object`) - Mode (String, String)
  - **vrf** (`string`) - VRF (String)