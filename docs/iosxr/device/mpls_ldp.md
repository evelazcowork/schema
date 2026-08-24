# IOSXR: mpls_ldp

Mpls Ldp (Object)

Elements:
- router_id
- graceful_restart
- graceful_restart_reconnect_timeout
- graceful_restart_forwarding_state_holdtime
- graceful_restart_helper_peer_maintain_on_local_reset_for
- ltrace_buffer_multiplier
- default_vrf_implicit_ipv4_disable
- session_backoff_time_initial
- session_backoff_time_maximum
- session_holdtime
- session_downstream_on_demand_with
- session_protection
- session_protection_duration
- session_protection_duration_infinite
- session_protection_for_acl
- session_protection_for_acl_duration
- session_protection_for_acl_duration_infinite
- nsr
- entropy_label
- entropy_label_add_el
- signalling_dscp
- igp_sync_delay_on_session_up
- igp_sync_delay_on_proc_restart
- capabilities_sac
- capabilities_sac_fec128_disable
- capabilities_sac_fec129_disable
- capabilities_sac_ipv4_disable
- capabilities_sac_ipv6_disable
- log
- discovery
- neighbor_dual_stack_transport_connection_prefer_ipv4
- neighbor_dual_stack_transport_connection_max_wait
- neighbor_dual_stack_tlv_compliance
- neighbors
- interfaces
- address_family
- mldp

## Attributes

- **router_id** (`object`) - Router ID (String, String)
- **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
- **graceful_restart_reconnect_timeout** (`object`) - Graceful Restart Reconnect Timeout (Integer, String)
- **graceful_restart_forwarding_state_holdtime** (`object`) - Graceful Restart Forwarding State Holdtime (Integer, String)
- **graceful_restart_helper_peer_maintain_on_local_reset_for** (`object`) - Graceful Restart Helper Peer Maintain On Local Reset For (String, String)
- **ltrace_buffer_multiplier** (`object`) - Ltrace Buffer Multiplier (Integer, String)
- **default_vrf_implicit_ipv4_disable** (`boolean`) - Default VRF Implicit Ipv4 Disable (Boolean)
- **session_backoff_time_initial** (`object`) - Session Backoff Time Initial (Integer, String)
- **session_backoff_time_maximum** (`object`) - Session Backoff Time Maximum (Integer, String)
- **session_holdtime** (`object`) - Session Holdtime (Integer, String)
- **session_downstream_on_demand_with** (`object`) - Session Downstream On Demand With (String, String)
- **session_protection** (`boolean`) - Session Protection (Boolean)
- **session_protection_duration** (`object`) - Session Protection Duration (Integer, String)
- **session_protection_duration_infinite** (`boolean`) - Session Protection Duration Infinite (Boolean)
- **session_protection_for_acl** (`object`) - Session Protection For ACL (String, String)
- **session_protection_for_acl_duration** (`object`) - Session Protection For ACL Duration (Integer, String)
- **session_protection_for_acl_duration_infinite** (`boolean`) - Session Protection For ACL Duration Infinite (Boolean)
- **nsr** (`boolean`) - Nsr (Boolean)
- **entropy_label** (`boolean`) - Entropy Label (Boolean)
- **entropy_label_add_el** (`boolean`) - Entropy Label Add El (Boolean)
- **signalling_dscp** (`object`) - Signalling DSCP (Integer, String)
- **igp_sync_delay_on_session_up** (`object`) - Igp Sync Delay On Session Up (Integer, String)
- **igp_sync_delay_on_proc_restart** (`object`) - Igp Sync Delay On Proc Restart (Integer, String)
- **capabilities_sac** (`boolean`) - Capabilities Sac (Boolean)
- **capabilities_sac_fec128_disable** (`boolean`) - Capabilities Sac Fec128 Disable (Boolean)
- **capabilities_sac_fec129_disable** (`boolean`) - Capabilities Sac Fec129 Disable (Boolean)
- **capabilities_sac_ipv4_disable** (`boolean`) - Capabilities Sac Ipv4 Disable (Boolean)
- **capabilities_sac_ipv6_disable** (`boolean`) - Capabilities Sac IPv6 Disable (Boolean)
- **log** (`object`) - Log (Object)

Elements:
- hello_adjacency
- neighbor
- nsr
- graceful_restart
- session_protection
  - **hello_adjacency** (`boolean`) - Hello Adjacency (Boolean)
  - **neighbor** (`boolean`) - Neighbor (Boolean)
  - **nsr** (`boolean`) - Nsr (Boolean)
  - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
  - **session_protection** (`boolean`) - Session Protection (Boolean)
- **discovery** (`object`) - Discovery (Object)

Elements:
- hello_holdtime
- hello_interval
- targeted_hello_holdtime
- targeted_hello_interval
- in...
  - **hello_holdtime** (`object`) - Hello Holdtime (Integer, String)
  - **hello_interval** (`object`) - Hello Interval (Integer, String)
  - **targeted_hello_holdtime** (`object`) - Targeted Hello Holdtime (Integer, String)
  - **targeted_hello_interval** (`object`) - Targeted Hello Interval (Integer, String)
  - **instance_tlv_disable** (`boolean`) - Instance Tlv Disable (Boolean)
  - **ds_tlv_disable** (`boolean`) - Ds Tlv Disable (Boolean)
  - **rtr_id_arb_tlv_disable** (`boolean`) - Rtr ID Arb Tlv Disable (Boolean)
  - **quick_start_disable** (`boolean`) - Quick Start Disable (Boolean)
- **neighbor_dual_stack_transport_connection_prefer_ipv4** (`boolean`) - Neighbor Dual Stack Transport Connection Prefer Ipv4 (Boolean)
- **neighbor_dual_stack_transport_connection_max_wait** (`object`) - Neighbor Dual Stack Transport Connection Max Wait (Integer, String)
- **neighbor_dual_stack_tlv_compliance** (`boolean`) - Neighbor Dual Stack Tlv Compliance (Boolean)
- **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- password
- password_disable
- pa...
  - **address** (`object`) **(required)** - Address (String, String)
  - **label_space_id** (`object`) **(required)** - Label Space ID (Integer, String)
  - **password** (`object`) - Password (String, String)
  - **password_disable** (`boolean`) - Password Disable (Boolean)
  - **password_type** (`object`) - Password Type (Integer, String)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- discovery_hello_holdtime
- discovery_hello_interval
- discover...
  - **name** (`object`) **(required)** - Name (String, String)
  - **discovery_hello_holdtime** (`object`) - Discovery Hello Holdtime (Integer, String)
  - **discovery_hello_interval** (`object`) - Discovery Hello Interval (Integer, String)
  - **discovery_hello_dual_stack_tlv** (`object`) - Discovery Hello Dual Stack Tlv (String, String)
  - **discovery_quick_start_disable** (`boolean`) - Discovery Quick Start Disable (Boolean)
  - **igp_sync_delay_on_session_up** (`object`) - Igp Sync Delay On Session Up (Integer, String)
  - **igp_sync_delay_on_session_up_disable** (`boolean`) - Igp Sync Delay On Session Up Disable (Boolean)
  - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- discovery_transport_address_interface
- discovery_transpor...
    - **name** (`object`) **(required)** - Name (String, String)
    - **discovery_transport_address_interface** (`boolean`) - Discovery Transport Address Interface (Boolean)
    - **discovery_transport_address_ip** (`object`) - Discovery Transport Address IP (String, String)
    - **igp_auto_config_disable** (`boolean`) - Igp Auto Config Disable (Boolean)
    - **mldp_disable** (`boolean`) - Mldp Disable (Boolean)
- **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- discovery_transport_address_ipv4
- discovery_transport_add...
  - **name** (`object`) **(required)** - Name (String, String)
  - **discovery_transport_address_ipv4** (`object`) - Discovery Transport Address Ipv4 (String, String)
  - **discovery_transport_address_ipv6** (`object`) - Discovery Transport Address IPv6 (String, String)
  - **discovery_targeted_hello_accept** (`boolean`) - Discovery Targeted Hello Accept (Boolean)
  - **discovery_targeted_hello_accept_from** (`object`) - Discovery Targeted Hello Accept From (String, String)
  - **redistribute_bgp_as** (`object`) - Redistribute BGP AS (String, String)
  - **redistribute_bgp_advertise_to** (`object`) - Redistribute BGP Advertise To (String, String)
  - **label** (`object`) - Label (Object)

Elements:
- local
- remote
    - **local** (`object`) - Local (Object)

Elements:
- allocate_for_access_list
- allocate_for_host_routes
- default_route
- implicit_null_override...
      - **allocate_for_access_list** (`object`) - Allocate For Access List (String, String)
      - **allocate_for_host_routes** (`boolean`) - Allocate For Host Routes (Boolean)
      - **default_route** (`boolean`) - Default Route (Boolean)
      - **implicit_null_override_for** (`object`) - Implicit Null Override For (String, String)
      - **advertise** (`object`) - Advertise (Object)

Elements:
- disable
- explicit_null
- explicit_null_for_acl
- explicit_null_for_acl_to_acl
- explici...
        - **disable** (`boolean`) - Disable (Boolean)
        - **explicit_null** (`boolean`) - Explicit Null (Boolean)
        - **explicit_null_for_acl** (`object`) - Explicit Null For ACL (String, String)
        - **explicit_null_for_acl_to_acl** (`object`) - Explicit Null For ACL To ACL (String, String)
        - **explicit_null_to_acl** (`object`) - Explicit Null To ACL (String, String)
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- for (required)
          - **address** (`object`) **(required)** - Address (String, String)
          - **label_space_id** (`object`) **(required)** - Label Space ID (Integer, String)
          - **for** (`object`) **(required)** - For (String, String)
        - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`object`) **(required)** - Name (String, String)
        - **access_lists** (`array`) - Access Lists (List - Object)

Elements:
- for (required)
- to
          - **for** (`object`) **(required)** - For (String, String)
          - **to** (`object`) - To (String, String)
    - **remote** (`object`) - Remote (Object)

Elements:
- accept
      - **accept** (`object`) - Accept (Object)

Elements:
- neighbors
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- label_space_id (required)
- for
          - **address** (`object`) **(required)** - Address (String, String)
          - **label_space_id** (`object`) **(required)** - Label Space ID (Integer, String)
          - **for** (`object`) - For (String, String)
  - **neighbor** (`object`) - Neighbor (Object)

Elements:
- targeted
- sr_policies
    - **targeted** (`array`) - Targeted (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **sr_policies** (`array`) - Sr Policies (List - Object)

Elements:
- name (required)
- targeted
      - **name** (`object`) **(required)** - Name (String, String)
      - **targeted** (`boolean`) - Targeted (Boolean)
  - **traffic_eng** (`object`) - Traffic Eng (Object)

Elements:
- auto_tunnel_mesh_groups
    - **auto_tunnel_mesh_groups** (`array`) - Auto Tunnel Mesh Groups (List - String)
- **mldp** (`object`) - Mldp (Object)

Elements:
- logging_internal
- logging_notifications
- address_family
  - **logging_internal** (`boolean`) - Logging Internal (Boolean)
  - **logging_notifications** (`boolean`) - Logging Notifications (Boolean)
  - **address_family** (`array`) - Address Family (List - Object)

Elements:
- name (required)
- carrier_supporting_carrier
- forwarding_recursive
- forwar...
    - **name** (`object`) **(required)** - Name (String, String)
    - **carrier_supporting_carrier** (`boolean`) - Carrier Supporting Carrier (Boolean)
    - **forwarding_recursive** (`boolean`) - Forwarding Recursive (Boolean)
    - **forwarding_recursive_route_policy** (`object`) - Forwarding Recursive Route Policy (String, String)
    - **make_before_break_delay** (`object`) - Make Before Break Delay (Integer, String)
    - **make_before_break_delete_delay** (`object`) - Make Before Break Delete Delay (Integer, String)
    - **make_before_break_route_policy** (`object`) - Make Before Break Route Policy (String, String)
    - **mofrr_enable** (`boolean`) - Mofrr Enable (Boolean)
    - **mofrr_route_policy** (`object`) - Mofrr Route Policy (String, String)
    - **neighbor_route_policy_in** (`object`) - Neighbor Route Policy In (String, String)
    - **neighbor_route_policy_out** (`object`) - Neighbor Route Policy Out (String, String)
    - **recursive_fec_enable** (`boolean`) - Recursive FEC Enable (Boolean)
    - **recursive_fec_route_policy** (`object`) - Recursive FEC Route Policy (String, String)
    - **rib_unicast_always** (`boolean`) - Rib Unicast Always (Boolean)
    - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- address (required)
- route_policy_in
- route_policy_out
      - **address** (`object`) **(required)** - Address (String, String)
      - **route_policy_in** (`object`) - Route Policy In (String, String)
      - **route_policy_out** (`object`) - Route Policy Out (String, String)
    - **statics** (`array`) - Statics (List - Object)

Elements:
- root_address (required)
- mp2mp
- p2mp
      - **root_address** (`object`) **(required)** - Root Address (String, String)
      - **mp2mp** (`object`) - Mp2Mp (Integer, String)
      - **p2mp** (`object`) - P2Mp (Integer, String)