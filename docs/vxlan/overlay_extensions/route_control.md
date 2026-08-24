# VXLAN: Overlay Extensions - route_control

_Generated: 2026-08-18 11:29_

Route Control (Object)

Elements:
- route_maps
- ipv4_prefix_lists
- ipv6_prefix_lists
- standard_community_lists
- extended_community_lists
- mac_list
- ip_as_path_access_lists
- ipv4_access_lists
- ipv6_access_lists
- time_range
- ipv4_object_groups
- ipv6_object_groups
- groups
- switches

## Attributes

- **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- description
- match
- set
- continue
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 65535
      - Range: 1 - 65535
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **description** (`string`) - Description (String)
    - **match** (`array`) - Match (List - Object)

Elements:
- as_number
- as_path_list
- community_list
- evpn_route_types
- extended_community_lis...
      - **as_number** (`array`) - AS Number (List - Object)

Elements:
- from (required)
- to
        - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 4294967295
          - Range: 1 - 4294967295
        - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 4294967295
          - Range: 1 - 4294967295
      - **as_path_list** (`string`) - AS Path List (String)
        - Pattern: `^[A-Za-z0-9-_]{1,63}$`
      - **community_list** (`object`) - Community List (Object)

Elements:
- community (required)
- exact_match
        - **community** (`string`) **(required)** - Community (String)
          - Pattern: `^[A-Za-z0-9-_]{1,63}$`
        - **exact_match** (`boolean`) - Exact Match (Boolean)
      - **evpn_route_types** (`array`) - Evpn Route Types (List - String)
      - **extended_community_list** (`object`) - Extended Community List (Object)

Elements:
- community (required)
- exact_match
        - **community** (`string`) **(required)** - Community (String)
          - Pattern: `^[A-Za-z0-9-_]{1,63}$`
        - **exact_match** (`boolean`) - Exact Match (Boolean)
      - **interface** (`array`) - Interface (List - String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address_prefix_list
- next_hop_prefix_list
- route_src_prefix_list
        - **address_prefix_list** (`array`) - Address Prefix List (List - String)
        - **next_hop_prefix_list** (`array`) - Next Hop Prefix List (List - String)
        - **route_src_prefix_list** (`array`) - Route Src Prefix List (List - String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- address_prefix_list
- next_hop_prefix_list
- route_src_prefix_list
        - **address_prefix_list** (`array`) - Address Prefix List (List - String)
        - **next_hop_prefix_list** (`array`) - Next Hop Prefix List (List - String)
        - **route_src_prefix_list** (`array`) - Route Src Prefix List (List - String)
      - **mac_list** (`string`) - MAC List (String)
        - Pattern: `^[A-Za-z0-9-_]{1,63}$`
      - **metric** (`object`) - Metric (Object)

Elements:
- metric
- deviation_operator
- deviation_value
        - **metric** (`integer`) - Metric (Integer)
- Maximum value: 4294967295
          - Range: .. - 4294967295
        - **deviation_operator** (`string`) - Deviation Operator (String)
- Allowed values: +, -, +-
          - Allowed: `+`, `-`, `+-`
        - **deviation_value** (`integer`) - Deviation Value (Integer)
- Maximum value: 4294967295
          - Range: .. - 4294967295
      - **ospf_area** (`integer`) - OSPF Area (Integer)
- Maximum value: 4294967295
        - Range: .. - 4294967295
      - **route_types** (`array`) - Route Types (List - String)
      - **source_protocol** (`string`) - Source Protocol (String)
        - Pattern: `^[A-Za-z0-9-_]{1,32}$`
      - **tag** (`array`) - Tag (List - Integer)
    - **set** (`array`) - Set (List - Object)

Elements:
- as_path
- community_list
- community
- dampening
- distance
- evpn
- extended_community...
      - **as_path** (`object`) - AS Path (Object)

Elements:
- as_number
- prepend
- prepend_last_as_count
- none
- replace
- tag
- local_as
- remote_as
        - **as_number** (`object`) - AS Number (Array, Array)
        - **prepend** (`object`) - Prepend (Array, Array)
        - **prepend_last_as_count** (`integer`) - Prepend Last AS Count (Integer)
- Minimum value: 1
- Maximum value: 10
          - Range: 1 - 10
        - **none** (`boolean`) - None (Boolean)
        - **replace** (`object`) - Replace (Object)

Elements:
- as_number
- private_as
          - **as_number** (`object`) - AS Number (String, String)
          - **private_as** (`boolean`) - Private AS (Boolean)
        - **tag** (`boolean`) - Tag (Boolean)
        - **local_as** (`boolean`) - Local AS (Boolean)
        - **remote_as** (`boolean`) - Remote AS (Boolean)
      - **community_list** (`string`) - Community List (String)
        - Pattern: `^[A-Za-z0-9-_]{1,63}$`
      - **community** (`array`) - Community (List - String)
      - **dampening** (`object`) - Dampening (Object)

Elements:
- half_life (required)
- reuse_penalty (required)
- suppress_penalty (required)
- max_supp...
        - **half_life** (`integer`) **(required)** - Half Life (Integer)
- Minimum value: 1
- Maximum value: 45
          - Range: 1 - 45
        - **reuse_penalty** (`integer`) **(required)** - Reuse Penalty (Integer)
- Minimum value: 1
- Maximum value: 2000
          - Range: 1 - 2000
        - **suppress_penalty** (`integer`) **(required)** - Suppress Penalty (Integer)
- Minimum value: 1
- Maximum value: 2000
          - Range: 1 - 2000
        - **max_suppress_time** (`integer`) **(required)** - Max Suppress Time (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
      - **distance** (`object`) - Distance (Object)

Elements:
- igp_ebgp (required)
- internal
- local
        - **igp_ebgp** (`integer`) **(required)** - Igp Ebgp (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
        - **internal** (`integer`) - Internal (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
        - **local** (`integer`) - Local (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
      - **evpn** (`object`) - Evpn (Object)

Elements:
- gateway_ip
        - **gateway_ip** (`object`) - Gateway IP (String, String)
      - **extended_community_list** (`string`) - Extended Community List (String)
        - Pattern: `^[A-Za-z0-9-_]{1,63}$`
      - **extended_community** (`object`) - Extended Community (Object)

Elements:
- 4byteas_generic
- color
- cost
- evpn_rmac
- rt
        - **4byteas_generic** (`object`) - 4Byteas Generic (Object)

Elements:
- option
- transitivity
          - **option** (`string`) - Option (String)
- Allowed values: additive, none
            - Allowed: `additive`, `none`
          - **transitivity** (`array`) - Transitivity (List - Object)

Elements:
- transitive (required)
- extended_community (required)
            - **transitive** (`boolean`) **(required)** - Transitive (Boolean)
            - **extended_community** (`string`) **(required)** - Extended Community (String)
              - Pattern: `^([0-9]{1,5}:[0-9]{1,5})$`
        - **color** (`object`) - Color (Object)

Elements:
- color (required)
- co_flag
          - **color** (`integer`) **(required)** - Color (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **co_flag** (`string`) - Co Flag (String)
- Allowed values: 00, 01
            - Allowed: `00`, `01`
        - **cost** (`array`) - Cost (List - Object)

Elements:
- community_id (required)
- type
- cost (required)
          - **community_id** (`integer`) **(required)** - Community ID (Integer)
- Maximum value: 255
            - Range: .. - 255
          - **type** (`string`) - Type (String)
- Allowed values: igp, pre-bestpath
            - Allowed: `igp`, `pre-bestpath`
          - **cost** (`integer`) **(required)** - Cost (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
        - **evpn_rmac** (`object`) - Evpn Rmac (String, String, String, String)
        - **rt** (`object`) - Rt (Object)

Elements:
- additive
- rt_list
          - **additive** (`boolean`) - Additive (Boolean)
          - **rt_list** (`array`) - Rt List (List - String)
      - **forwarding_address** (`boolean`) - Forwarding Address (Boolean)
      - **interface** (`string`) - Interface (String)
        - Pattern: `(?i)^(n|null)([0])$`
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address_prefix_list
- next_hop
- precedence
        - **address_prefix_list** (`string`) - Address Prefix List (String)
          - Pattern: `^[A-Za-z0-9-_]{1,63}$`
        - **next_hop** (`object`) - Next Hop (Object)

Elements:
- address
- drop_on_fail
- force_order
- load_share
- peer_address
- redist_unchanged
- unc...
          - **address** (`string`) - Address (String)
- IPv4 or IPv6 address
          - **drop_on_fail** (`boolean`) - Drop On Fail (Boolean)
          - **force_order** (`boolean`) - Force Order (Boolean)
          - **load_share** (`boolean`) - Load Share (Boolean)
          - **peer_address** (`boolean`) - Peer Address (Boolean)
          - **redist_unchanged** (`boolean`) - Redist Unchanged (Boolean)
          - **unchanged** (`boolean`) - Unchanged (Boolean)
          - **verify_availability** (`boolean`) - Verify Availability (Boolean)
        - **precedence** (`object`) - Precedence (Integer, String)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- address_prefix_list
- next_hop
- precedence
        - **address_prefix_list** (`string`) - Address Prefix List (String)
          - Pattern: `^[A-Za-z0-9-_]{1,63}$`
        - **next_hop** (`object`) - Next Hop (Object)

Elements:
- address
- drop_on_fail
- force_order
- load_share
- peer_address
- redist_unchanged
- unc...
          - **address** (`string`) - Address (String)
- IPv4 or IPv6 address
          - **drop_on_fail** (`boolean`) - Drop On Fail (Boolean)
          - **force_order** (`boolean`) - Force Order (Boolean)
          - **load_share** (`boolean`) - Load Share (Boolean)
          - **peer_address** (`boolean`) - Peer Address (Boolean)
          - **redist_unchanged** (`boolean`) - Redist Unchanged (Boolean)
          - **unchanged** (`boolean`) - Unchanged (Boolean)
          - **verify_availability** (`boolean`) - Verify Availability (Boolean)
        - **precedence** (`object`) - Precedence (Integer, String)
      - **level** (`string`) - Level (String)
- Allowed values: level-1, level-1-2, level-2
        - Allowed: `level-1`, `level-1-2`, `level-2`
      - **local_preference** (`integer`) - Local Preference (Integer)
- Maximum value: 4294967295
        - Range: .. - 4294967295
      - **metric** (`object`) - Metric (Object)

Elements:
- bandwidth (required)
- delay
- reliability
- load
- mtu
        - **bandwidth** (`integer`) **(required)** - Bandwidth (Integer)
- Minimum value: 1
- Maximum value: 4294967295
          - Range: 1 - 4294967295
        - **delay** (`integer`) - Delay (Integer)
- Minimum value: 1
- Maximum value: 4294967295
          - Range: 1 - 4294967295
        - **reliability** (`integer`) - Reliability (Integer)
- Maximum value: 255
          - Range: .. - 255
        - **load** (`integer`) - Load (Integer)
- Maximum value: 255
          - Range: .. - 255
        - **mtu** (`integer`) - MTU (Integer)
- Minimum value: 1
- Maximum value: 16777215
          - Range: 1 - 16777215
      - **metric_type** (`string`) - Metric Type (String)
- Allowed values: external, internal, type-1, type-2
        - Allowed: `external`, `internal`, `type-1`, `type-2`
      - **nssa_only** (`boolean`) - Nssa Only (Boolean)
      - **origin** (`string`) - Origin (String)
- Allowed values: egp, igp, incomplete
        - Allowed: `egp`, `igp`, `incomplete`
      - **path_selection** (`string`) - Path Selection (String)
- Allowed values: all, backup, best2, multipaths
        - Allowed: `all`, `backup`, `best2`, `multipaths`
      - **tag** (`integer`) - Tag (Integer)
- Maximum value: 4294967295
        - Range: .. - 4294967295
      - **weight** (`integer`) - Weight (Integer)
- Maximum value: 65535
        - Range: .. - 65535
    - **continue** (`integer`) - Continue (Integer)
- Minimum value: 1
- Maximum value: 65535
      - Range: 1 - 65535
- **ipv4_prefix_lists** (`array`) - Ipv4 Prefix Lists (List - Object)

Elements:
- name (required)
- description
- entries
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **description** (`string`) - Description (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- prefix (required)
- eq
- ge
- le
- m...
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
    - **eq** (`integer`) - Eq (Integer)
- Minimum value: 1
- Maximum value: 32
      - Range: 1 - 32
    - **ge** (`integer`) - Ge (Integer)
- Minimum value: 1
- Maximum value: 32
      - Range: 1 - 32
    - **le** (`integer`) - Le (Integer)
- Minimum value: 1
- Maximum value: 32
      - Range: 1 - 32
    - **mask** (`string`) - Mask (String)
- IPv4 or IPv6 address
- **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
- description
- entries
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **description** (`string`) - Description (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- prefix (required)
- eq
- ge
- le
- m...
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
    - **eq** (`integer`) - Eq (Integer)
- Minimum value: 1
- Maximum value: 128
      - Range: 1 - 128
    - **ge** (`integer`) - Ge (Integer)
- Minimum value: 1
- Maximum value: 128
      - Range: 1 - 128
    - **le** (`integer`) - Le (Integer)
- Minimum value: 1
- Maximum value: 128
      - Range: 1 - 128
    - **mask** (`string`) - Mask (String)
- IPv4 or IPv6 address
- **standard_community_lists** (`array`) - Standard Community Lists (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- communities
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **communities** (`array`) - Communities (List - String)
- **extended_community_lists** (`array`) - Extended Community Lists (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- communities
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **communities** (`object`) - Communities (Object)

Elements:
- 4byteas_generic
- rmac
- rt
- soo
      - **4byteas_generic** (`array`) - 4Byteas Generic (List - Object)

Elements:
- transitive (required)
- extended_community_number_list (required)
        - **transitive** (`boolean`) **(required)** - Transitive (Boolean)
        - **extended_community_number_list** (`string`) **(required)** - Extended Community Number List (String)
          - Pattern: `^([0-9]{1,5}:[0-9]{1,5})$`
      - **rmac** (`array`) - Rmac (List - String)
      - **rt** (`array`) - Rt (List - String)
      - **soo** (`array`) - Soo (List - String)
- **mac_list** (`array`) - MAC List (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- mac (required)
- mac_mask
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **mac** (`object`) **(required)** - MAC (String, String, String, String)
    - **mac_mask** (`object`) - MAC Mask (String, String, String, String)
- **ip_as_path_access_lists** (`array`) - IP AS Path Access Lists (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- seq_number (required)
- operation (required)
- bgp_as_paths_regex (required)
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) **(required)** - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **bgp_as_paths_regex** (`string`) **(required)** - BGP AS Paths Regex (String)
- **ipv4_access_lists** (`array`) - Ipv4 Access Lists (List - Object)

Elements:
- name (required)
- entries
- statistics_per_entry
- fragments
- ignore_rou...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- operation
- remark
- protocol
- source
- destination
- filt...
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **remark** (`string`) - Remark (String)
    - **protocol** (`object`) - Protocol (Integer, String)
    - **source** (`object`) - Source (Object)

Elements:
- ip
- wildcard
- addrgroup
- any
- host
- port_number
      - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
      - **wildcard** (`string`) - Wildcard (String)
- IPv4 or IPv6 address
      - **addrgroup** (`string`) - Addrgroup (String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
      - **port_number** (`object`) - Port Number (Object)

Elements:
- operator
- port
- from
- to
        - **operator** (`string`) - Operator (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **from** (`integer`) - From (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **to** (`integer`) - To (Integer)
- Maximum value: 65535
          - Range: .. - 65535
    - **destination** (`object`) - Destination (Object)

Elements:
- ip
- wildcard
- addrgroup
- any
- host
- port_number
      - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
      - **wildcard** (`string`) - Wildcard (String)
- IPv4 or IPv6 address
      - **addrgroup** (`string`) - Addrgroup (String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
      - **port_number** (`object`) - Port Number (Object)

Elements:
- operator
- port
- from
- to
        - **operator** (`string`) - Operator (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **from** (`integer`) - From (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **to** (`integer`) - To (Integer)
- Maximum value: 65535
          - Range: .. - 65535
    - **filtering_options** (`array`) - Filtering Options (List - Object)

Elements:
- flags
- dscp
- http_method
- tcp_option_length
- tcp_flags_mask
- ttl
- u...
      - **flags** (`array`) - Flags (List - Object)

Elements:
- establish
- ack
- fin
- psh
- rst
- syn
- urg
        - **establish** (`boolean`) - Establish (Boolean)
        - **ack** (`boolean`) - Ack (Boolean)
        - **fin** (`boolean`) - Fin (Boolean)
        - **psh** (`boolean`) - Psh (Boolean)
        - **rst** (`boolean`) - Rst (Boolean)
        - **syn** (`boolean`) - Syn (Boolean)
        - **urg** (`boolean`) - Urg (Boolean)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **http_method** (`object`) - Http Method (Integer, String)
      - **tcp_option_length** (`integer`) - Tcp Option Length (Integer)
- Maximum value: 40
        - Range: .. - 40
      - **tcp_flags_mask** (`integer`) - Tcp Flags Mask (Integer)
- Maximum value: 63
        - Range: .. - 63
      - **ttl** (`integer`) - TTL (Integer)
- Maximum value: 255
        - Range: .. - 255
      - **udf** (`object`) - Udf (Object)

Elements:
- name
- value
- mask
        - **name** (`string`) - Name (String)
        - **value** (`integer`) - Value (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **mask** (`integer`) - Mask (Integer)
- Maximum value: 65535
          - Range: .. - 65535
      - **packet_length** (`object`) - Packet Length (Object)

Elements:
- operation
- size
- from
- to
        - **operation** (`string`) - Operation (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **size** (`integer`) - Size (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
        - **from** (`integer`) - From (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
        - **to** (`integer`) - To (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
      - **time_range** (`string`) - Time Range (String)
      - **precedence** (`object`) - Precedence (Integer, String)
      - **set_erspan_dscp** (`integer`) - Set Erspan DSCP (Integer)
- Minimum value: 1
- Maximum value: 63
        - Range: 1 - 63
      - **set_erspan_gre_proto** (`integer`) - Set Erspan Gre Proto (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
      - **load_share** (`boolean`) - Load Share (Boolean)
      - **fragments** (`boolean`) - Fragments (Boolean)
    - **log** (`boolean`) - Log (Boolean)
  - **statistics_per_entry** (`boolean`) - Statistics Per Entry (Boolean)
  - **fragments** (`string`) - Fragments (String)
- Allowed values: deny-all, permit-all
    - Allowed: `deny-all`, `permit-all`
  - **ignore_routable** (`boolean`) - Ignore Routable (Boolean)
- **ipv6_access_lists** (`array`) - IPv6 Access Lists (List - Object)

Elements:
- name (required)
- entries
- statistics_per_entry
- fragments
- ignore_rou...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- operation
- remark
- protocol
- source
- destination
- filt...
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967294
      - Range: 1 - 4294967294
    - **operation** (`string`) - Operation (String)
- Allowed values: permit, deny
      - Allowed: `permit`, `deny`
    - **remark** (`string`) - Remark (String)
    - **protocol** (`object`) - Protocol (Integer, String)
    - **source** (`object`) - Source (Object)

Elements:
- ip
- wildcard
- addrgroup
- any
- host
- port_number
      - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
      - **wildcard** (`string`) - Wildcard (String)
- IPv4 or IPv6 address
      - **addrgroup** (`string`) - Addrgroup (String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
      - **port_number** (`object`) - Port Number (Object)

Elements:
- operator
- port
- from
- to
        - **operator** (`string`) - Operator (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **from** (`integer`) - From (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **to** (`integer`) - To (Integer)
- Maximum value: 65535
          - Range: .. - 65535
    - **destination** (`object`) - Destination (Object)

Elements:
- ip
- wildcard
- addrgroup
- any
- host
- port_number
      - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
      - **wildcard** (`string`) - Wildcard (String)
- IPv4 or IPv6 address
      - **addrgroup** (`string`) - Addrgroup (String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
      - **port_number** (`object`) - Port Number (Object)

Elements:
- operator
- port
- from
- to
        - **operator** (`string`) - Operator (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **from** (`integer`) - From (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **to** (`integer`) - To (Integer)
- Maximum value: 65535
          - Range: .. - 65535
    - **filtering_options** (`array`) - Filtering Options (List - Object)

Elements:
- flags
- dscp
- tcp_flags_mask
- ttl
- udf
- packet_length
- time_range
- ...
      - **flags** (`array`) - Flags (List - Object)

Elements:
- establish
- ack
- fin
- psh
- rst
- syn
- urg
        - **establish** (`boolean`) - Establish (Boolean)
        - **ack** (`boolean`) - Ack (Boolean)
        - **fin** (`boolean`) - Fin (Boolean)
        - **psh** (`boolean`) - Psh (Boolean)
        - **rst** (`boolean`) - Rst (Boolean)
        - **syn** (`boolean`) - Syn (Boolean)
        - **urg** (`boolean`) - Urg (Boolean)
      - **dscp** (`object`) - DSCP (Integer, String)
      - **tcp_flags_mask** (`integer`) - Tcp Flags Mask (Integer)
- Maximum value: 63
        - Range: .. - 63
      - **ttl** (`integer`) - TTL (Integer)
- Maximum value: 255
        - Range: .. - 255
      - **udf** (`object`) - Udf (Object)

Elements:
- name
- value
- mask
        - **name** (`string`) - Name (String)
        - **value** (`integer`) - Value (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **mask** (`integer`) - Mask (Integer)
- Maximum value: 65535
          - Range: .. - 65535
      - **packet_length** (`object`) - Packet Length (Object)

Elements:
- operation
- size
- from
- to
        - **operation** (`string`) - Operation (String)
- Allowed values: eq, gt, lt, neq, range
          - Allowed: `eq`, `gt`, `lt`, `neq`, `range`
        - **size** (`integer`) - Size (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
        - **from** (`integer`) - From (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
        - **to** (`integer`) - To (Integer)
- Minimum value: 20
- Maximum value: 9210
          - Range: 20 - 9210
      - **time_range** (`string`) - Time Range (String)
      - **precedence** (`object`) - Precedence (Integer, String)
      - **load_share** (`boolean`) - Load Share (Boolean)
      - **fragments** (`boolean`) - Fragments (Boolean)
    - **log** (`boolean`) - Log (Boolean)
  - **statistics_per_entry** (`boolean`) - Statistics Per Entry (Boolean)
  - **fragments** (`string`) - Fragments (String)
- Allowed values: deny-all, permit-all
    - Allowed: `deny-all`, `permit-all`
  - **ignore_routable** (`boolean`) - Ignore Routable (Boolean)
  - **extension_header** (`string`) - Extension Header (String)
- Allowed values: permit-all, deny-all
    - Allowed: `permit-all`, `deny-all`
- **time_range** (`array`) - Time Range (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- periodic
- absolute
- remark
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **periodic** (`object`) - Periodic (Object)

Elements:
- day (required)
- start_hours (required)
- start_minutes
- start_seconds
- end_hours (requ...
      - **day** (`array`) **(required)** - Day (List - String)
      - **start_hours** (`integer`) **(required)** - Start Hours (Integer)
- Maximum value: 24
        - Range: .. - 24
      - **start_minutes** (`integer`) - Start Minutes (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **start_seconds** (`integer`) - Start Seconds (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **end_hours** (`integer`) **(required)** - End Hours (Integer)
- Maximum value: 24
        - Range: .. - 24
      - **end_minutes** (`integer`) - End Minutes (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **end_seconds** (`integer`) - End Seconds (Integer)
- Maximum value: 59
        - Range: .. - 59
    - **absolute** (`object`) - Absolute (Object)

Elements:
- start_day
- start_month
- start_year
- end_day
- end_month
- end_year
- start_hours
- sta...
      - **start_day** (`integer`) - Start Day (Integer)
- Minimum value: 1
- Maximum value: 31
        - Range: 1 - 31
      - **start_month** (`string`) - Start Month (String)
- Allowed values: January, February, March, April, May, June, July, August, September, October, Nov...
        - Allowed: `January`, `February`, `March`, `April`, `May`, `June`, `July`, `August`, `September`, `October`, `November`, `December`
      - **start_year** (`integer`) - Start Year (Integer)
- Minimum value: 2000
- Maximum value: 2037
        - Range: 2000 - 2037
      - **end_day** (`integer`) - End Day (Integer)
- Minimum value: 1
- Maximum value: 31
        - Range: 1 - 31
      - **end_month** (`string`) - End Month (String)
- Allowed values: January, February, March, April, May, June, July, August, September, October, Novem...
        - Allowed: `January`, `February`, `March`, `April`, `May`, `June`, `July`, `August`, `September`, `October`, `November`, `December`
      - **end_year** (`integer`) - End Year (Integer)
- Minimum value: 2000
- Maximum value: 2037
        - Range: 2000 - 2037
      - **start_hours** (`integer`) - Start Hours (Integer)
- Maximum value: 24
        - Range: .. - 24
      - **start_minutes** (`integer`) - Start Minutes (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **start_seconds** (`integer`) - Start Seconds (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **end_hours** (`integer`) - End Hours (Integer)
- Maximum value: 24
        - Range: .. - 24
      - **end_minutes** (`integer`) - End Minutes (Integer)
- Maximum value: 59
        - Range: .. - 59
      - **end_seconds** (`integer`) - End Seconds (Integer)
- Maximum value: 59
        - Range: .. - 59
    - **remark** (`string`) - Remark (String)
- **ipv4_object_groups** (`array`) - Ipv4 Object Groups (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- host
- ip
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
    - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
- **ipv6_object_groups** (`array`) - IPv6 Object Groups (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,63}$`
  - **entries** (`array`) - Entries (List - Object)

Elements:
- seq_number (required)
- host
- ip
    - **seq_number** (`integer`) **(required)** - Seq Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
      - Range: 1 - 4294967295
    - **host** (`string`) - Host (String)
- IPv4 or IPv6 address
    - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
- **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- route_maps
- ipv4_prefix_lists
- ipv6_prefix_lists
- standard_comm...
  - **name** (`string`) **(required)** - Name (String)
  - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv4_prefix_lists** (`array`) - Ipv4 Prefix Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **standard_community_lists** (`array`) - Standard Community Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **extended_community_lists** (`array`) - Extended Community Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **mac_list** (`array`) - MAC List (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ip_as_path_access_lists** (`array`) - IP AS Path Access Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv4_access_lists** (`array`) - Ipv4 Access Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv6_access_lists** (`array`) - IPv6 Access Lists (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **time_range** (`array`) - Time Range (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv4_object_groups** (`array`) - Ipv4 Object Groups (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
  - **ipv6_object_groups** (`array`) - IPv6 Object Groups (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
- **switches** (`array`) - Switches (List - Object)

Elements:
- name (required)
- groups (required)
  - **name** (`string`) **(required)** - Name (String)
  - **groups** (`array`) **(required)** - Groups (List - String)