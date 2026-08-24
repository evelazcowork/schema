# NXOS: qos

QoS (Object)

Elements:
- class_maps
- policy_maps
- queuing_policy_maps
- system_service_policy_queuing_output
- system_service_policy_queuing_output_statistics
- network_class_maps
- network_policy_maps
- system_service_policy_network
- system_service_policy_network_statistics

## Attributes

- **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- match_type
- match_dscp_values
  - **name** (`string`) **(required)** - Name (String)
  - **match_type** (`object`) - Match Type (String, String)
  - **match_dscp_values** (`object`) - Match DSCP Values (Array, String)
- **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
  - **name** (`string`) **(required)** - Name (String)
  - **match_type** (`object`) - Match Type (String, String)
  - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- set_qos_group
- police
    - **name** (`string`) **(required)** - Name (String)
    - **set_qos_group** (`object`) - Set QoS Group (Integer, String)
    - **police** (`object`) - Police (Object)

Elements:
- cir_rate (required)
- cir_unit
- bc_rate
- bc_unit
- pir_rate
- pir_unit
- be_rate
- be_uni...
      - **cir_rate** (`object`) **(required)** - Cir Rate (Integer, String)
      - **cir_unit** (`object`) - Cir Unit (String, String)
      - **bc_rate** (`object`) - Bc Rate (Integer, String)
      - **bc_unit** (`object`) - Bc Unit (String, String)
      - **pir_rate** (`object`) - Pir Rate (Integer, String)
      - **pir_unit** (`object`) - Pir Unit (String, String)
      - **be_rate** (`object`) - Be Rate (Integer, String)
      - **be_unit** (`object`) - Be Unit (String, String)
      - **conform_action** (`object`) - Conform Action (String, String)
      - **conform_set_cos** (`object`) - Conform Set CoS (Integer, String)
      - **conform_set_dscp** (`object`) - Conform Set DSCP (Integer, String)
      - **conform_set_precedence** (`object`) - Conform Set Precedence (String, String)
      - **conform_set_qos_group** (`object`) - Conform Set QoS Group (Integer, String)
      - **exceed_action** (`object`) - Exceed Action (String, String)
      - **exceed_set_cos** (`object`) - Exceed Set CoS (Integer, String)
      - **exceed_set_dscp** (`object`) - Exceed Set DSCP (Integer, String)
      - **exceed_set_precedence** (`object`) - Exceed Set Precedence (String, String)
      - **exceed_set_qos_group** (`object`) - Exceed Set QoS Group (Integer, String)
      - **violate_action** (`object`) - Violate Action (String, String)
      - **violate_set_cos** (`object`) - Violate Set CoS (Integer, String)
      - **violate_set_dscp** (`object`) - Violate Set DSCP (Integer, String)
      - **violate_set_precedence** (`object`) - Violate Set Precedence (String, String)
      - **violate_set_qos_group** (`object`) - Violate Set QoS Group (Integer, String)
- **queuing_policy_maps** (`array`) - Queuing Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
  - **name** (`string`) **(required)** - Name (String)
  - **match_type** (`object`) - Match Type (String, String)
  - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- priority_level
- bandwidth_remaining_percent
    - **name** (`string`) **(required)** - Name (String)
    - **priority_level** (`object`) - Priority Level (Integer, String)
    - **bandwidth_remaining_percent** (`object`) - Bandwidth Remaining Percent (Integer, String)
- **system_service_policy_queuing_output** (`string`) - System Service Policy Queuing Output (String)
- **system_service_policy_queuing_output_statistics** (`boolean`) - System Service Policy Queuing Output Statistics (Boolean)
- **network_class_maps** (`array`) - Network Class Maps (List - Object)

Elements:
- name (required)
- match_type
- match_cos_values
  - **name** (`string`) **(required)** - Name (String)
  - **match_type** (`object`) - Match Type (String, String)
  - **match_cos_values** (`object`) - Match CoS Values (Array, String)
- **network_policy_maps** (`array`) - Network Policy Maps (List - Object)

Elements:
- name (required)
- match_type
- classes
  - **name** (`string`) **(required)** - Name (String)
  - **match_type** (`object`) - Match Type (String, String)
  - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- mtu
- no_drop
- pause_pfc_cos
- pause_receive
- pause_buffer_size...
    - **name** (`string`) **(required)** - Name (String)
    - **mtu** (`object`) - MTU (Integer, String)
    - **no_drop** (`boolean`) - No Drop (Boolean)
    - **pause_pfc_cos** (`object`) - Pause Pfc CoS (Array, String)
    - **pause_receive** (`boolean`) - Pause Receive (Boolean)
    - **pause_buffer_size** (`object`) - Pause Buffer Size (Integer, String)
    - **pause_headroom** (`object`) - Pause Headroom (Integer, String)
    - **pause_dynamic** (`object`) - Pause Dynamic (Integer, String)
    - **pause_threshold** (`object`) - Pause Threshold (Integer, String)
    - **pause_resume_threshold** (`object`) - Pause Resume Threshold (Integer, String)
    - **pause_resume_offset** (`object`) - Pause Resume Offset (Integer, String)
- **system_service_policy_network** (`string`) - System Service Policy Network (String)
- **system_service_policy_network_statistics** (`boolean`) - System Service Policy Network Statistics (Boolean)