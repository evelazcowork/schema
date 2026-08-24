# IOSXR: l2vpn

L2Vpn (Object)

Elements:
- bridge_groups
- description
- load_balancing_flow
- pw_classes
- router_id

## Attributes

- **bridge_groups** (`array`) - Bridge Groups (List - Object)

Elements:
- name (required)
- bridge_domains
  - **name** (`object`) **(required)** - Name (String, String)
  - **bridge_domains** (`array`) - Bridge Domains (List - Object)

Elements:
- name (required)
- evis
- interfaces
- mtu
- routed_interfaces
- srv6_evis
- ...
    - **name** (`object`) **(required)** - Name (String, String)
    - **evis** (`array`) - Evis (List - Object)

Elements:
- vpn_id (required)
      - **vpn_id** (`object`) **(required)** - VPN ID (Integer, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- split_horizon_group
      - **name** (`object`) **(required)** - Name (String, String)
      - **split_horizon_group** (`boolean`) - Split Horizon Group (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
    - **routed_interfaces** (`array`) - Routed Interfaces (List - Object)

Elements:
- name (required)
- split_horizon_group_core
      - **name** (`object`) **(required)** - Name (String, String)
      - **split_horizon_group_core** (`boolean`) - Split Horizon Group Core (Boolean)
    - **srv6_evis** (`array`) - Srv6 Evis (List - Object)

Elements:
- vpn_id (required)
      - **vpn_id** (`object`) **(required)** - VPN ID (Integer, String)
    - **storm_control_broadcast_kbps** (`object`) - Storm Control Broadcast Kbps (Integer, String)
    - **storm_control_broadcast_pps** (`object`) - Storm Control Broadcast PPS (Integer, String)
    - **storm_control_multicast_kbps** (`object`) - Storm Control Multicast Kbps (Integer, String)
    - **storm_control_multicast_pps** (`object`) - Storm Control Multicast PPS (Integer, String)
    - **storm_control_unknown_unicast_kbps** (`object`) - Storm Control Unknown Unicast Kbps (Integer, String)
    - **storm_control_unknown_unicast_pps** (`object`) - Storm Control Unknown Unicast PPS (Integer, String)
    - **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni_id (required)
      - **vni_id** (`object`) **(required)** - Vni ID (Integer, String)
- **description** (`object`) - Description (String, String)
- **load_balancing_flow** (`object`) - Load Balancing Flow (String, String)
- **pw_classes** (`array`) - Pw Classes (List - Object)

Elements:
- name (required)
- encapsulation_mpls
  - **name** (`object`) **(required)** - Name (String, String)
  - **encapsulation_mpls** (`object`) - Encapsulation Mpls (Object)

Elements:
- enable
- load_balancing
- transport_mode
    - **enable** (`boolean`) - Enable (Boolean)
    - **load_balancing** (`object`) - Load Balancing (Object)

Elements:
- flow_label
- pw_label
      - **flow_label** (`object`) - Flow Label (Object)

Elements:
- code_17
- direction
- static
        - **code_17** (`object`) - Code 17 (String, String)
        - **direction** (`object`) - Direction (String, String)
        - **static** (`boolean`) - Static (Boolean)
      - **pw_label** (`boolean`) - Pw Label (Boolean)
    - **transport_mode** (`object`) - Transport Mode (String, String)
- **router_id** (`object`) - Router ID (String, String)