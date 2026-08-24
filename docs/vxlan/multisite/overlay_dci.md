# VXLAN: Multisite - Overlay DCI

_Generated: 2026-08-18 11:29_

Overlay Dci (Object)

Elements:
- deployment_method
- ipv4_dci_subnet_range
- ipv4_dci_subnet_mask
- route_server
- underlay_autoconfig
- enable_bgp_send_community
- enable_bgp_log_neighbor_change
- enable_bgp_bfd
- delay_restore
- enable_ebgp_password
- ebgp_password
- ebgp_password_encryption_type
- enable_trm

## Attributes

- **deployment_method** (`string`) - Deployment Method (String)
- Default value: Direct_To_BGWS
- Allowed values: Manual, Centralized_To_Route_Server, Direct...
  - Allowed: `Manual`, `Centralized_To_Route_Server`, `Direct_To_BGWS` | Default: `Direct_To_BGWS`
- **ipv4_dci_subnet_range** (`string`) - Ipv4 Dci Subnet Range (String)
- Default value: 10.10.1.0/24
- IPv4 or IPv6 address
  - Default: `10.10.1.0/24`
- **ipv4_dci_subnet_mask** (`integer`) - Ipv4 Dci Subnet Mask (Integer)
- Default value: 30
- Minimum value: 8
- Maximum value: 31
  - Default: `30` | Range: 8 - 31
- **route_server** (`object`) - Route Server (Object)

Elements:
- peers
- redistribute_direct
- ip_tag
  - **peers** (`array`) - Peers (List - Object)

Elements:
- ip_address (required)
- bgp_asn (required)
    - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
    - **bgp_asn** (`string`) **(required)** - BGP Asn (String)
      - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
  - **redistribute_direct** (`boolean`) - Redistribute Direct (Boolean)
- Default value: false
    - Default: `false`
  - **ip_tag** (`integer`) - IP Tag (Integer)
- Default value: 54321
- Maximum value: 4294967295
    - Default: `54321` | Range: .. - 4294967295
- **underlay_autoconfig** (`boolean`) - Underlay Autoconfig (Boolean)
- Default value: true
  - Default: `true`
- **enable_bgp_send_community** (`boolean`) - Enable BGP Send Community (Boolean)
- Default value: false
  - Default: `false`
- **enable_bgp_log_neighbor_change** (`boolean`) - Enable BGP Log Neighbor Change (Boolean)
- Default value: false
  - Default: `false`
- **enable_bgp_bfd** (`boolean`) - Enable BGP BFD (Boolean)
- Default value: false
  - Default: `false`
- **delay_restore** (`integer`) - Delay Restore (Integer)
- Default value: 300
- Minimum value: 30
- Maximum value: 1000
  - Default: `300` | Range: 30 - 1000
- **enable_ebgp_password** (`boolean`) - Enable Ebgp Password (Boolean)
- Default value: false
  - Default: `false`
- **ebgp_password** (`string`) - Ebgp Password (String)
- **ebgp_password_encryption_type** (`integer`) - Ebgp Password Encryption Type (Integer)
- Allowed values: 3, 6, 7
  - Allowed: `3`, `6`, `7`
- **enable_trm** (`boolean`) - Enable Trm (Boolean)
- Default value: false
  - Default: `false`