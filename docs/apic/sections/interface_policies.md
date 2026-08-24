# APIC: interface_policies

Interface Policies (Object)

Elements:
- nodes

## Attributes

- **nodes** (`array`) - Nodes (List - Object)

Elements:
- id (required)
- interfaces
- fexes
  - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 4000
    - Range: 1 - 4000
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- port (required)
- description
- module
- policy_group
- fex_id
- type
- sub_port...
    - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1
- Maximum value: 127
      - Range: 1 - 127
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **module** (`integer`) - Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
      - Default: `1` | Range: 1 - 9
    - **policy_group** (`string`) - Policy Group (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **fex_id** (`integer`) - FEX ID (Integer)
- Minimum value: 101
- Maximum value: 199
      - Range: 101 - 199
    - **type** (`string`) - Type (String)
- Allowed values: uplink, downlink
      - Allowed: `uplink`, `downlink`
    - **sub_ports** (`array`) - Sub Ports (List - Object)

Elements:
- port (required)
- description
- module
- policy_group
- fex_id
- shutdown
- expec...
      - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **module** (`integer`) - Module (Integer)
- Minimum value: 1
- Maximum value: 9
        - Range: 1 - 9
      - **policy_group** (`string`) - Policy Group (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **fex_id** (`integer`) - FEX ID (Integer)
- Minimum value: 101
- Maximum value: 199
        - Range: 101 - 199
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **expected_state** (`object`) - Expected State (Object)

Elements:
- lldp_neighbor
        - **lldp_neighbor** (`string`) - LLDP Neighbor (String)
      - **port_channel_member_policy** (`string`) - Port Channel Member Policy (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **breakout** (`string`) - Breakout (String)
- Allowed values: 100g-2x, 100g-4x, 10g-4x, 25g-4x, 50g-8x, none
      - Allowed: `100g-2x`, `100g-4x`, `10g-4x`, `25g-4x`, `50g-8x`, `none`
    - **fabric** (`boolean`) - Fabric (Boolean)
- Default value: false
      - Default: `false`
    - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
      - Default: `false`
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- lldp_neighbor
      - **lldp_neighbor** (`string`) - LLDP Neighbor (String)
    - **port_channel_member_policy** (`string`) - Port Channel Member Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **fexes** (`array`) - FEXes (List - Object)

Elements:
- id (required)
- interfaces
    - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 101
- Maximum value: 199
      - Range: 101 - 199
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- port (required)
- description
- module
- policy_group
- shutdown
- expected_stat...
      - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **module** (`integer`) - Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **policy_group** (`string`) - Policy Group (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **shutdown** (`boolean`) - Shutdown (Boolean)
- Default value: false
        - Default: `false`
      - **expected_state** (`object`) - Expected State (Object)

Elements:
- lldp_neighbor
        - **lldp_neighbor** (`string`) - LLDP Neighbor (String)
      - **port_channel_member_policy** (`string`) - Port Channel Member Policy (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`