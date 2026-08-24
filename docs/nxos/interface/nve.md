# NXOS: Interface - nve

_Generated: 2026-08-18 11:22_

Nve (Object)

Elements:
- shutdown
- advertise_virtual_rmac
- anycast_source_interface_type
- anycast_source_interface_id
- description
- fabric_ready_time
- source_interface_hold_down_time
- host_reachability_protocol
- global_ingress_replication_protocol_bgp
- global_mcast_group_l2
- global_mcast_group_l3
- multicast_routing_source_interface_type
- multicast_routing_source_interface_id
- multisite_border_gateway_interface_type
- multisite_border_gateway_interface_id
- multisite_virtual_rmac
- source_interface_type
- source_interface_id
- global_suppress_arp
- suppress_mac_route
- suppress_nd
- virtual_rmac
- vnis

## Attributes

- **shutdown** (`boolean`) - Shutdown (Boolean)
- **advertise_virtual_rmac** (`boolean`) - Advertise Virtual Rmac (Boolean)
- **anycast_source_interface_type** (`object`) - Anycast Source Interface Type (String, String)
- **anycast_source_interface_id** (`object`) - Anycast Source Interface ID (String, Integer)
- **description** (`string`) - Description (String)
- **fabric_ready_time** (`object`) - Fabric Ready Time (Integer, String)
- **source_interface_hold_down_time** (`object`) - Source Interface Hold Down Time (Integer, String)
- **host_reachability_protocol** (`object`) - Host Reachability Protocol (String, String)
- **global_ingress_replication_protocol_bgp** (`boolean`) - Global Ingress Replication Protocol BGP (Boolean)
- **global_mcast_group_l2** (`object`) - Global Mcast Group L2 (String, String)
- **global_mcast_group_l3** (`object`) - Global Mcast Group L3 (String, String)
- **multicast_routing_source_interface_type** (`object`) - Multicast Routing Source Interface Type (String, String)
- **multicast_routing_source_interface_id** (`object`) - Multicast Routing Source Interface ID (String, Integer)
- **multisite_border_gateway_interface_type** (`object`) - Multisite Border Gateway Interface Type (String, String)
- **multisite_border_gateway_interface_id** (`object`) - Multisite Border Gateway Interface ID (String, Integer)
- **multisite_virtual_rmac** (`string`) - Multisite Virtual Rmac (String)
- **source_interface_type** (`object`) - Source Interface Type (String, String)
- **source_interface_id** (`object`) - Source Interface ID (String, Integer)
- **global_suppress_arp** (`boolean`) - Global Suppress ARP (Boolean)
- **suppress_mac_route** (`boolean`) - Suppress MAC Route (Boolean)
- **suppress_nd** (`boolean`) - Suppress ND (Boolean)
- **virtual_rmac** (`string`) - Virtual Rmac (String)
- **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni (required)
- associate_vrf
- mcast_group
- multisite_ingress_replication
- multisi...
  - **vni** (`object`) **(required)** - Vni (Integer, String)
  - **associate_vrf** (`boolean`) - Associate VRF (Boolean)
  - **mcast_group** (`object`) - Mcast Group (String, String)
  - **multisite_ingress_replication** (`object`) - Multisite Ingress Replication (String, String)
  - **multisite_mcast_group** (`object`) - Multisite Mcast Group (String, String)
  - **spine_anycast_gateway** (`boolean`) - Spine Anycast Gateway (Boolean)
  - **suppress_arp** (`boolean`) - Suppress ARP (Boolean)
  - **ingress_replication_protocol** (`object`) - Ingress Replication Protocol (String, String)