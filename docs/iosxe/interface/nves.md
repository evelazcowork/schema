# IOSXE: Interface - nves

_Generated: 2026-08-18 11:22_

Nves (List - Object)

Elements:
- id (required)
- description
- shutdown
- host_reachability_protocol_bgp
- source_interface_type
- source_interface_id
- vni_vrfs
- vnis

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String)
- **description** (`string`) - Description (String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **host_reachability_protocol_bgp** (`boolean`) - Host Reachability Protocol BGP (Boolean)
- **source_interface_type** (`object`) - Source Interface Type (String, String)
- **source_interface_id** (`object`) - Source Interface ID (String, Integer)
- **vni_vrfs** (`array`) - Vni VRFs (List - Object)

Elements:
- vni_from (required)
- vni_to
- vrf
  - **vni_from** (`object`) **(required)** - Vni From (Integer, String)
  - **vni_to** (`object`) - Vni To (Integer, String)
  - **vrf** (`string`) - VRF (String)
- **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni_from (required)
- vni_to
- ipv4_multicast_group
- ingress_replication
- local_rout...
  - **vni_from** (`object`) **(required)** - Vni From (Integer, String)
  - **vni_to** (`object`) - Vni To (Integer, String)
  - **ipv4_multicast_group** (`object`) - Ipv4 Multicast Group (String, String)
  - **ingress_replication** (`boolean`) - Ingress Replication (Boolean)
  - **local_routing** (`boolean`) - Local Routing (Boolean)