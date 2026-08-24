# VXLAN: Underlay - multicast

_Generated: 2026-08-18 11:29_

Multicast (Object)

Elements:
- rendezvous_points
- rp_mode
- underlay_rp_loopback_id
- ipv4
- ipv6
- underlay_primary_rp_loopback_id
- underlay_backup_rp_loopback_id
- underlay_second_backup_rp_loopback_id
- underlay_third_backup_rp_loopback_id
- enable_mvpn_vri_id_range
- mvpn_vri_id_range

## Attributes

- **rendezvous_points** (`integer`) - Rendezvous Points (Integer)
- Default value: 2
- Allowed values: 2, 4
  - Allowed: `2`, `4` | Default: `2`
- **rp_mode** (`string`) - Rp Mode (String)
- Default value: asm
- Allowed values: asm, bidir
  - Allowed: `asm`, `bidir` | Default: `asm`
- **underlay_rp_loopback_id** (`integer`) - Underlay Rp Loopback ID (Integer)
- Default value: 254
- Maximum value: 1023
  - Default: `254` | Range: .. - 1023
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- anycast_rp
- group_subnet
- authentication_enable
- authentication_key
- trm_enable
- trm_def...
  - **anycast_rp** (`string`) - Anycast Rp (String)
- IPv4 or IPv6 address
  - **group_subnet** (`string`) - Group Subnet (String)
- Default value: 239.1.1.0/25
- IPv4 or IPv6 address
    - Default: `239.1.1.0/25`
  - **authentication_enable** (`boolean`) - Authentication Enable (Boolean)
- Default value: false
    - Default: `false`
  - **authentication_key** (`string`) - Authentication Key (String)
  - **trm_enable** (`boolean`) - Trm Enable (Boolean)
- Default value: false
    - Default: `false`
  - **trm_default_group** (`string`) - Trm Default Group (String)
- Default value: 239.1.1.0
- IPv4 or IPv6 address
    - Default: `239.1.1.0`
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- group_subnet
- trmv6_enable
- trmv6_default_group
  - **group_subnet** (`string`) - Group Subnet (String)
- Default value: ff1e::/121
- IPv4 or IPv6 address
    - Default: `ff1e::/121`
  - **trmv6_enable** (`boolean`) - Trmv6 Enable (Boolean)
- Default value: false
    - Default: `false`
  - **trmv6_default_group** (`string`) - Trmv6 Default Group (String)
- Default value: ff1e::
- IPv4 or IPv6 address
    - Default: `ff1e::`
- **underlay_primary_rp_loopback_id** (`integer`) - Underlay Primary Rp Loopback ID (Integer)
- Default value: 2
- Maximum value: 1023
  - Default: `2` | Range: .. - 1023
- **underlay_backup_rp_loopback_id** (`integer`) - Underlay Backup Rp Loopback ID (Integer)
- Default value: 3
- Maximum value: 1023
  - Default: `3` | Range: .. - 1023
- **underlay_second_backup_rp_loopback_id** (`integer`) - Underlay Second Backup Rp Loopback ID (Integer)
- Default value: 4
- Maximum value: 1023
  - Default: `4` | Range: .. - 1023
- **underlay_third_backup_rp_loopback_id** (`integer`) - Underlay Third Backup Rp Loopback ID (Integer)
- Default value: 5
- Maximum value: 1023
  - Default: `5` | Range: .. - 1023
- **enable_mvpn_vri_id_range** (`boolean`) - Enable Mvpn Vri ID Range (Boolean)
- Default value: true
  - Default: `true`
- **mvpn_vri_id_range** (`object`) - Mvpn Vri ID Range (Object)

Elements:
- from (required)
- to
  - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 65535
    - Range: 1 - 65535
  - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 65535
    - Range: 1 - 65535