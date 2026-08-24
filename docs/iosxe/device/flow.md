# IOSXE: flow

Flow (Object)

Elements:
- exporters
- monitors
- records

## Attributes

- **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
- description
- destination_ip
- export_protocol
- option_applica...
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **destination_ip** (`object`) - Destination IP (String, String)
  - **export_protocol** (`object`) - Export Protocol (String, String)
  - **option_application_attributes_timeout** (`object`) - Option Application Attributes Timeout (Integer, String)
  - **option_application_table_timeout** (`object`) - Option Application Table Timeout (Integer, String)
  - **option_interface_table_timeout** (`object`) - Option Interface Table Timeout (Integer, String)
  - **option_sampler_table** (`boolean`) - Option Sampler Table (Boolean)
  - **option_vrf_table_timeout** (`object`) - Option VRF Table Timeout (Integer, String)
  - **source_loopback** (`object`) - Source Loopback (Integer, String)
  - **source_gigabit_ethernet** (`object`) - Source Gigabit Ethernet (String, String)
  - **source_two_gigabit_ethernet** (`object`) - Source Two Gigabit Ethernet (String, String)
  - **source_five_gigabit_ethernet** (`object`) - Source Five Gigabit Ethernet (String, String)
  - **source_ten_gigabit_ethernet** (`object`) - Source Ten Gigabit Ethernet (String, String)
  - **source_twenty_five_gigabit_ethernet** (`object`) - Source Twenty Five Gigabit Ethernet (String, String)
  - **source_forty_gigabit_ethernet** (`object`) - Source Forty Gigabit Ethernet (String, String)
  - **source_hundred_gigabit_ethernet** (`object`) - Source Hundred Gigabit Ethernet (String, String)
  - **source_vlan** (`object`) - Source Vlan (Integer, String)
  - **source_port_channel** (`object`) - Source Port Channel (Integer, String)
  - **transport_udp** (`object`) - Transport Udp (Integer, String)
  - **template_data_timeout** (`object`) - Template Data Timeout (Integer, String)
  - **ttl** (`object`) - TTL (Integer, String)
- **monitors** (`array`) - Monitors (List - Object)

Elements:
- name (required)
- description
- exporters
- cache_timeout_active
- cache_timeout_i...
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **exporters** (`object`) - Exporters (Array, String)
  - **cache_timeout_active** (`object`) - Cache Timeout Active (Integer, String)
  - **cache_timeout_inactive** (`object`) - Cache Timeout Inactive (Integer, String)
  - **record** (`string`) - Record (String)
- **records** (`array`) - Records (List - Object)

Elements:
- name (required)
- description
- match
- collect
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **match** (`object`) - Match (Object)

Elements:
- application_name
- connection_client_ipv4_address
- connection_client_ipv6_address
- connect...
    - **application_name** (`boolean`) - Application Name (Boolean)
    - **connection_client_ipv4_address** (`boolean`) - Connection Client Ipv4 Address (Boolean)
    - **connection_client_ipv6_address** (`boolean`) - Connection Client IPv6 Address (Boolean)
    - **connection_server_ipv4_address** (`boolean`) - Connection Server Ipv4 Address (Boolean)
    - **connection_server_ipv6_address** (`boolean`) - Connection Server IPv6 Address (Boolean)
    - **connection_server_transport_port** (`boolean`) - Connection Server Transport Port (Boolean)
    - **datalink_mac_source_address_input** (`boolean`) - Datalink MAC Source Address Input (Boolean)
    - **datalink_mac_destination_address_input** (`boolean`) - Datalink MAC Destination Address Input (Boolean)
    - **datalink_vlan** (`object`) - Datalink Vlan (String, String)
    - **datalink_source_vlan_id** (`boolean`) - Datalink Source Vlan ID (Boolean)
    - **datalink_destination_vlan_id** (`boolean`) - Datalink Destination Vlan ID (Boolean)
    - **flow_direction** (`boolean`) - Flow Direction (Boolean)
    - **flow_observation_point** (`boolean`) - Flow Observation Point (Boolean)
    - **interface_input** (`boolean`) - Interface Input (Boolean)
    - **ipv4_destination_address** (`boolean`) - Ipv4 Destination Address (Boolean)
    - **ipv4_protocol** (`boolean`) - Ipv4 Protocol (Boolean)
    - **ipv4_source_address** (`boolean`) - Ipv4 Source Address (Boolean)
    - **ipv4_tos** (`boolean`) - Ipv4 Tos (Boolean)
    - **ipv4_ttl** (`boolean`) - Ipv4 TTL (Boolean)
    - **ipv4_version** (`boolean`) - Ipv4 Version (Boolean)
    - **ipv6_destination_address** (`boolean`) - IPv6 Destination Address (Boolean)
    - **ipv6_protocol** (`boolean`) - IPv6 Protocol (Boolean)
    - **ipv6_source_address** (`boolean`) - IPv6 Source Address (Boolean)
    - **ipv6_version** (`boolean`) - IPv6 Version (Boolean)
    - **transport_destination_port** (`boolean`) - Transport Destination Port (Boolean)
    - **transport_source_port** (`boolean`) - Transport Source Port (Boolean)
    - **routing_vrf_input** (`boolean`) - Routing VRF Input (Boolean)
    - **vxlan_vnid** (`boolean`) - Vxlan Vnid (Boolean)
    - **vxlan_vtep_input** (`boolean`) - Vxlan Vtep Input (Boolean)
    - **vxlan_vtep_output** (`boolean`) - Vxlan Vtep Output (Boolean)
  - **collect** (`object`) - Collect (Object)

Elements:
- connection_initiator
- connection_new_connections
- connection_server_counter_bytes_networ...
    - **connection_initiator** (`boolean`) - Connection Initiator (Boolean)
    - **connection_new_connections** (`boolean`) - Connection New Connections (Boolean)
    - **connection_server_counter_bytes_network_long** (`boolean`) - Connection Server Counter Bytes Network Long (Boolean)
    - **connection_server_counter_packets_long** (`boolean`) - Connection Server Counter Packets Long (Boolean)
    - **counter_bytes_long** (`boolean`) - Counter Bytes Long (Boolean)
    - **counter_packets_long** (`boolean`) - Counter Packets Long (Boolean)
    - **datalink_mac_source_address_input** (`boolean`) - Datalink MAC Source Address Input (Boolean)
    - **flow_direction** (`boolean`) - Flow Direction (Boolean)
    - **interface_output** (`boolean`) - Interface Output (Boolean)
    - **timestamp_absolute_first** (`boolean`) - Timestamp Absolute First (Boolean)
    - **timestamp_absolute_last** (`boolean`) - Timestamp Absolute Last (Boolean)
    - **transport_tcp_flags** (`boolean`) - Transport Tcp Flags (Boolean)