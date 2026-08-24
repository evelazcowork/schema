# IOSXE: vlan

Vlan (Object)

Elements:
- access_maps
- vlans
- filters
- groups

## Attributes

- **access_maps** (`array`) - Access Maps (List - Object)

Elements:
- name (required)
- sequence (required)
- match_ipv6_addresses
- match_ipv4_addre...
  - **name** (`string`) **(required)** - Name (String)
  - **sequence** (`object`) **(required)** - Sequence (Integer, String)
  - **match_ipv6_addresses** (`object`) - Match IPv6 Addresses (Array, String)
  - **match_ipv4_addresses** (`object`) - Match Ipv4 Addresses (Array, String)
  - **action** (`object`) - Action (String, String)
- **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- vni
- access_vfi
- evpn_instance
- evpn_instance_vni
- evpn_instance_...
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **vni** (`object`) - Vni (Integer, String)
  - **access_vfi** (`string`) - Access Vfi (String)
  - **evpn_instance** (`object`) - Evpn Instance (Integer, String)
  - **evpn_instance_vni** (`object`) - Evpn Instance Vni (Integer, String)
  - **evpn_instance_protected** (`boolean`) - Evpn Instance Protected (Boolean)
  - **evpn_instance_profile** (`object`) - Evpn Instance Profile (String, String)
  - **evpn_instance_profile_protected** (`boolean`) - Evpn Instance Profile Protected (Boolean)
  - **remote_span** (`boolean`) - Remote Span (Boolean)
  - **private_vlan_primary** (`boolean`) - Private Vlan Primary (Boolean)
  - **private_vlan_association** (`string`) - Private Vlan Association (String)
  - **private_vlan_community** (`boolean`) - Private Vlan Community (Boolean)
  - **private_vlan_isolated** (`boolean`) - Private Vlan Isolated (Boolean)
  - **name** (`string`) - Name (String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
- **filters** (`array`) - Filters (List - Object)

Elements:
- name (required)
- vlan_lists
  - **name** (`string`) **(required)** - Name (String)
  - **vlan_lists** (`object`) - Vlan Lists (Array, String)
- **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- vlan_lists
  - **name** (`string`) **(required)** - Name (String)
  - **vlan_lists** (`object`) - Vlan Lists (Array, String)