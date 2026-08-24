# IOSXR: flow

Flow (Object)

Elements:
- exporters
- monitors
- samplers

## Attributes

- **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
- destination_address
- destination_vrf
- dfbit_set
- dscp
- pack...
  - **name** (`object`) **(required)** - Name (String, String)
  - **destination_address** (`object`) - Destination Address (String, String, String)
  - **destination_vrf** (`object`) - Destination VRF (String, String)
  - **dfbit_set** (`boolean`) - Dfbit Set (Boolean)
  - **dscp** (`object`) - DSCP (Integer, String)
  - **packet_length** (`object`) - Packet Length (Integer, String)
  - **router_id** (`object`) - Router ID (String, String, String)
  - **source_address** (`object`) - Source Address (String, String, String)
  - **source_interface** (`object`) - Source Interface (String, String)
  - **transport** (`object`) - Transport (Object)

Elements:
- udp_destination
    - **udp_destination** (`object`) - Udp Destination (Integer, String)
  - **version** (`object`) - Version (Object)

Elements:
- format
- options
- template
    - **format** (`object`) - Format (String, String)
    - **options** (`object`) - Options (Object)

Elements:
- class_table_timeout
- interface_table_timeout
- sampler_table_timeout
- vrf_table_timeout
      - **class_table_timeout** (`object`) - Class Table Timeout (Integer, String)
      - **interface_table_timeout** (`object`) - Interface Table Timeout (Integer, String)
      - **sampler_table_timeout** (`object`) - Sampler Table Timeout (Integer, String)
      - **vrf_table_timeout** (`object`) - VRF Table Timeout (Integer, String)
    - **template** (`object`) - Template (Object)

Elements:
- data_timeout
- options_timeout
- timeout
      - **data_timeout** (`object`) - Data Timeout (Integer, String)
      - **options_timeout** (`object`) - Options Timeout (Integer, String)
      - **timeout** (`object`) - Timeout (Integer, String)
- **monitors** (`array`) - Monitors (List - Object)

Elements:
- name (required)
- cache
- exporters
- options
- record
  - **name** (`object`) **(required)** - Name (String, String)
  - **cache** (`object`) - Cache (Object)

Elements:
- entries
- hw_timeout_inactive
- timeout_active
- timeout_inactive
- timeout_rate_limit
- tim...
    - **entries** (`object`) - Entries (Integer, String)
    - **hw_timeout_inactive** (`object`) - Hw Timeout Inactive (Integer, String)
    - **timeout_active** (`object`) - Timeout Active (Integer, String)
    - **timeout_inactive** (`object`) - Timeout Inactive (Integer, String)
    - **timeout_rate_limit** (`object`) - Timeout Rate Limit (Integer, String)
    - **timeout_update** (`object`) - Timeout Update (Integer, String)
    - **type** (`object`) - Type (String, String)
  - **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **options** (`object`) - Options (Object)

Elements:
- bgpattr
- filtered
- outbundlemember
- outphysint
- sflow
- sflow_extended_gateway
- sflow...
    - **bgpattr** (`boolean`) - Bgpattr (Boolean)
    - **filtered** (`boolean`) - Filtered (Boolean)
    - **outbundlemember** (`boolean`) - Outbundlemember (Boolean)
    - **outphysint** (`boolean`) - Outphysint (Boolean)
    - **sflow** (`boolean`) - Sflow (Boolean)
    - **sflow_extended_gateway** (`boolean`) - Sflow Extended Gateway (Boolean)
    - **sflow_extended_ipv4_tunnel_egress** (`boolean`) - Sflow Extended Ipv4 Tunnel Egress (Boolean)
    - **sflow_extended_ipv6_tunnel_egress** (`boolean`) - Sflow Extended IPv6 Tunnel Egress (Boolean)
    - **sflow_extended_router** (`boolean`) - Sflow Extended Router (Boolean)
    - **sflow_if_counters_polling_interval** (`object`) - Sflow If Counters Polling Interval (Integer, String)
    - **sflow_input_ifindex** (`object`) - Sflow Input Ifindex (String, String)
    - **sflow_output_ifindex** (`object`) - Sflow Output Ifindex (String, String)
    - **sflow_sample_header_size** (`object`) - Sflow Sample Header Size (Integer, String)
  - **record** (`object`) - Record (Object)

Elements:
- datalink_record
- default_mdi
- default_rtp
- ipv4
- ipv4_as
- ipv4_as_tos
- ipv4_bgp_nexth...
    - **datalink_record** (`boolean`) - Datalink Record (Boolean)
    - **default_mdi** (`boolean`) - Default Mdi (Boolean)
    - **default_rtp** (`boolean`) - Default Rtp (Boolean)
    - **ipv4** (`boolean`) - Ipv4 (Boolean)
    - **ipv4_as** (`boolean`) - Ipv4 AS (Boolean)
    - **ipv4_as_tos** (`boolean`) - Ipv4 AS Tos (Boolean)
    - **ipv4_bgp_nexthop_tos** (`boolean`) - Ipv4 BGP Nexthop Tos (Boolean)
    - **ipv4_destination** (`boolean`) - Ipv4 Destination (Boolean)
    - **ipv4_destination_prefix** (`boolean`) - Ipv4 Destination Prefix (Boolean)
    - **ipv4_destination_prefix_tos** (`boolean`) - Ipv4 Destination Prefix Tos (Boolean)
    - **ipv4_destination_tos** (`boolean`) - Ipv4 Destination Tos (Boolean)
    - **ipv4_extended** (`boolean`) - Ipv4 Extended (Boolean)
    - **ipv4_gtp** (`boolean`) - Ipv4 Gtp (Boolean)
    - **ipv4_l2_l3** (`boolean`) - Ipv4 L2 L3 (Boolean)
    - **ipv4_peer_as** (`boolean`) - Ipv4 Peer AS (Boolean)
    - **ipv4_prefix** (`boolean`) - Ipv4 Prefix (Boolean)
    - **ipv4_prefix_port** (`boolean`) - Ipv4 Prefix Port (Boolean)
    - **ipv4_prefix_tos** (`boolean`) - Ipv4 Prefix Tos (Boolean)
    - **ipv4_protocol_port** (`boolean`) - Ipv4 Protocol Port (Boolean)
    - **ipv4_protocol_port_tos** (`boolean`) - Ipv4 Protocol Port Tos (Boolean)
    - **ipv4_source_prefix** (`boolean`) - Ipv4 Source Prefix (Boolean)
    - **ipv4_source_prefix_tos** (`boolean`) - Ipv4 Source Prefix Tos (Boolean)
    - **ipv6** (`boolean`) - IPv6 (Boolean)
    - **ipv6_destination** (`boolean`) - IPv6 Destination (Boolean)
    - **ipv6_extended** (`boolean`) - IPv6 Extended (Boolean)
    - **ipv6_gtp** (`boolean`) - IPv6 Gtp (Boolean)
    - **ipv6_l2_l3** (`boolean`) - IPv6 L2 L3 (Boolean)
    - **ipv6_peer_as** (`boolean`) - IPv6 Peer AS (Boolean)
    - **ipv6_srv6** (`boolean`) - IPv6 Srv6 (Boolean)
    - **map_t** (`boolean`) - Map T (Boolean)
    - **mpls** (`boolean`) - Mpls (Boolean)
    - **mpls_ipv4_fields** (`boolean`) - Mpls Ipv4 Fields (Boolean)
    - **mpls_ipv4_ipv6_fields** (`boolean`) - Mpls Ipv4 IPv6 Fields (Boolean)
    - **mpls_ipv6_fields** (`boolean`) - Mpls IPv6 Fields (Boolean)
    - **mpls_labels** (`object`) - Mpls Labels (Integer, String)
    - **sflow** (`boolean`) - Sflow (Boolean)
- **samplers** (`array`) - Samplers (List - Object)

Elements:
- name (required)
- out_of
- random
  - **name** (`object`) **(required)** - Name (String, String)
  - **out_of** (`object`) - Out Of (Integer, String)
  - **random** (`object`) - Random (Integer, String)