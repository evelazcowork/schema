# APIC: node_policies

Node Policies (Object)

Elements:
- inb_endpoint_group
- oob_endpoint_group
- update_groups
- vpc_groups
- nodes
- expected_state

## Attributes

- **inb_endpoint_group** (`string`) - INB Endpoint Group (String)
- Default value: default
  - Default: `default` | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **oob_endpoint_group** (`string`) - OOB Endpoint Group (String)
- Default value: default
  - Default: `default` | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **update_groups** (`array`) - Update Groups (List - Object)

Elements:
- name (required)
- scheduler
- target_version
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **scheduler** (`string`) - Scheduler (String)
- Default value: default
    - Default: `default` | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **target_version** (`string`) - Target Version (String)
    - Pattern: `n\d+-\d+\.\d+\(\w+\)`
- **vpc_groups** (`object`) - vPC Groups (Object)

Elements:
- mode
- groups
  - **mode** (`string`) - Mode (String)
- Default value: explicit
- Allowed values: explicit, consecutive, reciprocal
    - Allowed: `explicit`, `consecutive`, `reciprocal` | Default: `explicit`
  - **groups** (`array`) - Groups (List - Object)

Elements:
- id (required)
- name
- switch_1 (required)
- switch_2 (required)
- policy
    - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 1000
      - Range: 1 - 1000
    - **name** (`string`) - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **switch_1** (`integer`) **(required)** - Switch 1 (Integer)
- Minimum value: 1
- Maximum value: 16000
      - Range: 1 - 16000
    - **switch_2** (`integer`) **(required)** - Switch 2 (Integer)
- Minimum value: 1
- Maximum value: 16000
      - Range: 1 - 16000
    - **policy** (`string`) - Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **nodes** (`array`) - Nodes (List - Object)

Elements:
- id (required)
- pod
- role (required)
- set_role
- type
- serial_number
- name
- oob_...
  - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 4000
    - Range: 1 - 4000
  - **pod** (`integer`) - Pod (Integer)
- Default value: 1
- Maximum value: 255
    - Default: `1` | Range: .. - 255
  - **role** (`string`) **(required)** - Role (String)
- Allowed values: leaf, spine, apic
    - Allowed: `leaf`, `spine`, `apic`
  - **set_role** (`boolean`) - Set Role (Boolean)
- Default value: false
    - Default: `false`
  - **type** (`string`) - Type (String)
- Allowed values: tier-2-leaf, remote-leaf-wan, virtual, border-gateway
    - Allowed: `tier-2-leaf`, `remote-leaf-wan`, `virtual`, `border-gateway`
  - **serial_number** (`string`) - Serial Number (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,16}$`
  - **name** (`string`) - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **oob_address** (`string`) - OOB Address (String)
- IPv4 or IPv6 address
  - **oob_gateway** (`string`) - OOB Gateway (String)
- IPv4 or IPv6 address
  - **oob_v6_address** (`string`) - OOB V6 Address (String)
- IPv4 or IPv6 address
  - **oob_v6_gateway** (`string`) - OOB V6 Gateway (String)
- IPv4 or IPv6 address
  - **inb_address** (`string`) - INB Address (String)
- IPv4 or IPv6 address
  - **inb_gateway** (`string`) - INB Gateway (String)
- IPv4 or IPv6 address
  - **inb_v6_address** (`string`) - INB V6 Address (String)
- IPv4 or IPv6 address
  - **inb_v6_gateway** (`string`) - INB V6 Gateway (String)
- IPv4 or IPv6 address
  - **update_group** (`string`) - Update Group (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **fabric_policy_group** (`string`) - Fabric Policy Group (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **access_policy_group** (`string`) - Access Policy Group (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **remote_pool_id** (`integer`) - Remote Pool ID (Integer)
- Minimum value: 1
- Maximum value: 255
    - Range: 1 - 255
  - **security_domains** (`array`) - Security Domains (List - String)
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- psu_count
    - **psu_count** (`integer`) - PSU Count (Integer)
- Minimum value: 1
- Maximum value: 10
      - Range: 1 - 10
- **expected_state** (`object`) - Expected State (Object)

Elements:
- nodes_status
  - **nodes_status** (`string`) - Nodes Status (String)
- Allowed values: active, inactive, disabled, unknown, undiscovered
    - Allowed: `active`, `inactive`, `disabled`, `unknown`, `undiscovered`