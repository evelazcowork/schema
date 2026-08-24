# NXOS: arp

ARP (Object)

Elements:
- timeout
- cache_limit
- cache_syslog_rate
- cache_intf_limit
- adjacency_route_distance
- cos
- off_list_timeout
- evpn_timeout
- suppression_timeout
- allow_static_arp_outside_subnet
- unnum_svi_sw_replication
- rarp_fabric_forwarding
- rarp_fabric_forwarding_rate_limit
- outside_subnet
- inspection

## Attributes

- **timeout** (`object`) - Timeout (Integer, String)
- **cache_limit** (`object`) - Cache Limit (Integer, String)
- **cache_syslog_rate** (`object`) - Cache Syslog Rate (Integer, String)
- **cache_intf_limit** (`object`) - Cache Intf Limit (Integer, String)
- **adjacency_route_distance** (`object`) - Adjacency Route Distance (Integer, String)
- **cos** (`object`) - CoS (Integer, String)
- **off_list_timeout** (`object`) - Off List Timeout (Integer, String)
- **evpn_timeout** (`object`) - Evpn Timeout (Integer, String)
- **suppression_timeout** (`object`) - Suppression Timeout (Integer, String)
- **allow_static_arp_outside_subnet** (`boolean`) - Allow Static ARP Outside Subnet (Boolean)
- **unnum_svi_sw_replication** (`boolean`) - Unnum SVI Sw Replication (Boolean)
- **rarp_fabric_forwarding** (`boolean`) - Rarp Fabric Forwarding (Boolean)
- **rarp_fabric_forwarding_rate_limit** (`object`) - Rarp Fabric Forwarding Rate Limit (Integer, String)
- **outside_subnet** (`boolean`) - Outside Subnet (Boolean)
- **inspection** (`object`) - Inspection (Object)

Elements:
- log_buffer_entries
- validate_dst_mac
- validate_ip
- validate_src_mac
  - **log_buffer_entries** (`object`) - Log Buffer Entries (Integer, String)
  - **validate_dst_mac** (`boolean`) - Validate Dst MAC (Boolean)
  - **validate_ip** (`boolean`) - Validate IP (Boolean)
  - **validate_src_mac** (`boolean`) - Validate Src MAC (Boolean)