# NDO: fabric_templates

Fabric Templates (Object)

Elements:
- fabric_policies

## Attributes

- **fabric_policies** (`array`) - Fabric Policies (List - Object)

Elements:
- name (required)
- vlan_pools
- physical_domains
- l3_domains
- mcp_global_p...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **vlan_pools** (`array`) - Vlan Pools (List - Object)

Elements:
- name (required)
- description
- ranges
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from
- to
      - **from** (`integer`) - From (Integer)
- Minimum value: 1
- Maximum value: 4094
        - Range: 1 - 4094
      - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 4094
        - Range: 1 - 4094
  - **physical_domains** (`array`) - Physical Domains (List - Object)

Elements:
- name (required)
- description
- vlan_pool (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **vlan_pool** (`string`) **(required)** - Vlan Pool (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **l3_domains** (`array`) - L3 Domains (List - Object)

Elements:
- name (required)
- description
- vlan_pool (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **vlan_pool** (`string`) **(required)** - Vlan Pool (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **mcp_global_policy** (`object`) - MCP Global Policy (Object)

Elements:
- name (required)
- description
- admin_state
- enable_mcp_pdu_per_vlan
- key (req...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
      - Default: `false`
    - **enable_mcp_pdu_per_vlan** (`boolean`) - Enable MCP Pdu Per Vlan (Boolean)
- Default value: false
      - Default: `false`
    - **key** (`string`) **(required)** - Key (String)
    - **loop_detection** (`integer`) - Loop Detection (Integer)
- Default value: 3
- Minimum value: 1
- Maximum value: 255
      - Default: `3` | Range: 1 - 255
    - **transmission_frequency_sec** (`integer`) - Transmission Frequency Sec (Integer)
- Default value: 2
- Maximum value: 300
      - Default: `2` | Range: .. - 300
    - **transmission_frequency_msec** (`integer`) - Transmission Frequency Msec (Integer)
- Maximum value: 999
      - Range: .. - 999
    - **initial_delay** (`integer`) - Initial Delay (Integer)
- Default value: 180
- Maximum value: 1800
      - Default: `180` | Range: .. - 1800
    - **port_disable_protection** (`boolean`) - Port Disable Protection (Boolean)
- Default value: true
      - Default: `true`
  - **synce_interface_policies** (`array`) - Synce Interface Policies (List - Object)

Elements:
- name (required)
- description
- admin_state
- sync_state_message
-...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
      - Default: `false`
    - **sync_state_message** (`boolean`) - Sync State Message (Boolean)
- Default value: false
      - Default: `false`
    - **selection_input** (`boolean`) - Selection Input (Boolean)
- Default value: false
      - Default: `false`
    - **source_priority** (`integer`) - Source Priority (Integer)
- Default value: 100
- Maximum value: 254
      - Default: `100` | Range: .. - 254
    - **wait_to_restore** (`integer`) - Wait To Restore (Integer)
- Default value: 5
- Maximum value: 12
      - Default: `5` | Range: .. - 12
  - **interfaces_settings** (`array`) - Interfaces Settings (List - Object)

Elements:
- name (required)
- description
- type
- link_level
- l2_interface
- cdp
...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **type** (`string`) - Type (String)
- Default value: physical
- Allowed values: physical, port-channel
      - Allowed: `physical`, `port-channel` | Default: `physical`
    - **link_level** (`object`) - Link Level (Object)

Elements:
- speed
- auto
- auto_enforce
- fec_mode
- debounce_interval
- bring_up_delay
      - **speed** (`string`) - Speed (String)
- Default value: inherit
- Allowed values: 100M, 1G, 10G, 25G, 40G, 50G, 100G, 200G, 400G, inherit
        - Allowed: `100M`, `1G`, `10G`, `25G`, `40G`, `50G`, `100G`, `200G`, `400G`, `inherit` | Default: `inherit`
      - **auto** (`boolean`) - Auto (Boolean)
- Default value: true
        - Default: `true`
      - **auto_enforce** (`boolean`) - Auto Enforce (Boolean)
- Default value: false
        - Default: `false`
      - **fec_mode** (`string`) - FEC Mode (String)
- Default value: inherit
- Allowed values: inherit, disabled, cl91-rs-fec, cl74-fc-fec, auto-fec, ieee...
        - Allowed: `inherit`, `disabled`, `cl91-rs-fec`, `cl74-fc-fec`, `auto-fec`, `ieee-rs-fec`, `cons16-rs-fec`, `kp-fec` | Default: `inherit`
      - **debounce_interval** (`integer`) - Debounce Interval (Integer)
- Default value: 100
- Maximum value: 5000
        - Default: `100` | Range: .. - 5000
      - **bring_up_delay** (`integer`) - Bring Up Delay (Integer)
- Maximum value: 10000
        - Range: .. - 10000
    - **l2_interface** (`object`) - L2 Interface (Object)

Elements:
- vlan_scope
- qinq
- reflective_relay
      - **vlan_scope** (`string`) - Vlan Scope (String)
- Default value: global
- Allowed values: global, portlocal
        - Allowed: `global`, `portlocal` | Default: `global`
      - **qinq** (`string`) - Qinq (String)
- Default value: disabled
- Allowed values: disabled, edgePort, corePort, doubleQtagPort
        - Allowed: `disabled`, `edgePort`, `corePort`, `doubleQtagPort` | Default: `disabled`
      - **reflective_relay** (`boolean`) - Reflective Relay (Boolean)
- Default value: false
        - Default: `false`
    - **cdp** (`object`) - CDP (Object)

Elements:
- admin_state
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
        - Default: `false`
    - **lldp** (`object`) - LLDP (Object)

Elements:
- admin_state
- transmit_state
- receive_state
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
        - Default: `true`
      - **transmit_state** (`boolean`) - Transmit State (Boolean)
- Default value: true
        - Default: `true`
      - **receive_state** (`boolean`) - Receive State (Boolean)
- Default value: true
        - Default: `true`
    - **stp** (`object`) - Stp (Object)

Elements:
- bpdu_filter
- bpdu_guard
      - **bpdu_filter** (`boolean`) - BPDU Filter (Boolean)
- Default value: false
        - Default: `false`
      - **bpdu_guard** (`boolean`) - BPDU Guard (Boolean)
- Default value: false
        - Default: `false`
    - **llfc** (`object`) - Llfc (Object)

Elements:
- transmit_state
- receive_state
      - **transmit_state** (`boolean`) - Transmit State (Boolean)
- Default value: false
        - Default: `false`
      - **receive_state** (`boolean`) - Receive State (Boolean)
- Default value: false
        - Default: `false`
    - **mcp** (`object`) - MCP (Object)

Elements:
- admin_state
- strict_mode
- initial_delay_time
- transmission_frequency_sec
- transmission_fre...
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
        - Default: `true`
      - **strict_mode** (`boolean`) - Strict Mode (Boolean)
- Default value: false
        - Default: `false`
      - **initial_delay_time** (`integer`) - Initial Delay Time (Integer)
- Default value: 180
- Maximum value: 1800
        - Default: `180` | Range: .. - 1800
      - **transmission_frequency_sec** (`integer`) - Transmission Frequency Sec (Integer)
- Default value: 2
- Maximum value: 300
        - Default: `2` | Range: .. - 300
      - **transmission_frequency_msec** (`integer`) - Transmission Frequency Msec (Integer)
- Default value: 500
- Maximum value: 999
        - Default: `500` | Range: .. - 999
      - **grace_period_sec** (`integer`) - Grace Period Sec (Integer)
- Default value: 3
- Maximum value: 300
        - Default: `3` | Range: .. - 300
      - **grace_period_msec** (`integer`) - Grace Period Msec (Integer)
- Maximum value: 999
        - Range: .. - 999
    - **pfc** (`object`) - Pfc (Object)

Elements:
- admin_state
- auto
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
        - Default: `false`
      - **auto** (`boolean`) - Auto (Boolean)
- Default value: true
        - Default: `true`
    - **port_channel** (`object`) - Port Channel (Object)

Elements:
- mode
- suspend_individual
- graceful_convergence
- fast_select_standby
- load_defer
-...
      - **mode** (`string`) - Mode (String)
- Default value: static-channel-mode-on
- Allowed values: lacp-active, lacp-passive, static-channel-mode-o...
        - Allowed: `lacp-active`, `lacp-passive`, `static-channel-mode-on`, `mac-pinning`, `mac-pinning-physical-nic-load`, `use-explicit-failover-order` | Default: `static-channel-mode-on`
      - **suspend_individual** (`boolean`) - Suspend Individual (Boolean)
- Default value: true
        - Default: `true`
      - **graceful_convergence** (`boolean`) - Graceful Convergence (Boolean)
- Default value: true
        - Default: `true`
      - **fast_select_standby** (`boolean`) - Fast Select Standby (Boolean)
- Default value: true
        - Default: `true`
      - **load_defer** (`boolean`) - Load Defer (Boolean)
- Default value: false
        - Default: `false`
      - **symmetric_hash** (`boolean`) - Symmetric Hash (Boolean)
- Default value: false
        - Default: `false`
      - **min_links** (`integer`) - Min Links (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 16
        - Default: `1` | Range: 1 - 16
      - **max_links** (`integer`) - Max Links (Integer)
- Default value: 16
- Minimum value: 1
- Maximum value: 64
        - Default: `16` | Range: 1 - 64
      - **load_balance_hashing** (`string`) - Load Balance Hashing (String)
- Allowed values: destination-ip, layer-4-destination-ip, layer-4-source-ip, source-ip
        - Allowed: `destination-ip`, `layer-4-destination-ip`, `layer-4-source-ip`, `source-ip`
    - **domains** (`array`) - Domains (List - String)
    - **synce_policy** (`string`) - Synce Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **sites** (`array`) - Sites (List - String)
  - **deploy_order** (`integer`) - Deploy Order (Integer)
Terraform only
- Minimum value: 1
- Maximum value: 3
    - Range: 1 - 3