# IOSXR: Interface - tunnel_ips

_Generated: 2026-08-18 11:22_

Tunnel IPs (List - Object)

Elements:
- id (required)
- interface_groups
- bandwidth
- description
- ipv4
- ipv6
- keepalive
- load_interval
- logging_events_link_status
- mtu
- shutdown
- tunnel_bfd_destination
- tunnel_bfd_minimum_interval
- tunnel_bfd_multiplier
- tunnel_bfd_period
- tunnel_bfd_retry
- tunnel_destination
- tunnel_destination_prefix_list
- tunnel_df_disable
- tunnel_key
- tunnel_mode
- tunnel_mode_gre
- tunnel_source
- tunnel_source_interface
- tunnel_tos
- tunnel_ttl
- tunnel_vrf
- vrf

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **description** (`object`) - Description (String, String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- forwarding_enable
- mask
- ttl_propaga...
  - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- hardware_count
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **hardware_count** (`boolean`) - Hardware Count (Boolean)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- hardware_count
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **hardware_count** (`boolean`) - Hardware Count (Boolean)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **address** (`object`) - Address (String, String)
  - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
  - **mask** (`object`) - Mask (String, String)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **unnumbered** (`object`) - Unnumbered (String, String)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- enable
- link_local_add...
  - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- zone
    - **address** (`object`) **(required)** - Address (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **zone** (`object`) - Zone (String, String)
  - **autoconfig** (`boolean`) - Autoconfig (Boolean)
  - **enable** (`boolean`) - Enable (Boolean)
  - **link_local_address** (`object`) - Link Local Address (String, String)
  - **link_local_zone** (`object`) - Link Local Zone (String, String)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
- **keepalive** (`object`) - Keepalive (Integer, String)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
- **mtu** (`object`) - MTU (Integer, String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **tunnel_bfd_destination** (`object`) - Tunnel BFD Destination (String, String)
- **tunnel_bfd_minimum_interval** (`object`) - Tunnel BFD Minimum Interval (Integer, String)
- **tunnel_bfd_multiplier** (`object`) - Tunnel BFD Multiplier (Integer, String)
- **tunnel_bfd_period** (`object`) - Tunnel BFD Period (Integer, String)
- **tunnel_bfd_retry** (`object`) - Tunnel BFD Retry (Integer, String)
- **tunnel_destination** (`object`) - Tunnel Destination (String, String)
- **tunnel_destination_prefix_list** (`object`) - Tunnel Destination Prefix List (String, String)
- **tunnel_df_disable** (`boolean`) - Tunnel Df Disable (Boolean)
- **tunnel_key** (`object`) - Tunnel Key (Integer, String)
- **tunnel_mode** (`object`) - Tunnel Mode (String, String)
- **tunnel_mode_gre** (`object`) - Tunnel Mode Gre (String, String)
- **tunnel_source** (`object`) - Tunnel Source (String, String, String)
- **tunnel_source_interface** (`object`) - Tunnel Source Interface (String, String)
- **tunnel_tos** (`object`) - Tunnel Tos (Integer, String)
- **tunnel_ttl** (`object`) - Tunnel TTL (Integer, String, String)
- **tunnel_vrf** (`object`) - Tunnel VRF (String, String)
- **vrf** (`object`) - VRF (String, String)