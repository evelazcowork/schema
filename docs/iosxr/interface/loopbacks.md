# IOSXR: Interface - loopbacks

_Generated: 2026-08-18 11:22_

Loopbacks (List - Object)

Elements:
- id (required)
- interface_groups
- bandwidth
- dampening
- dampening_decay_half_life
- dampening_reuse_threshold
- dampening_suppress_threshold
- dampening_max_suppress_time
- description
- ipv4
- ipv6
- load_interval
- logging_events_link_status
- mtu
- shutdown
- vrf

## Attributes

- **id** (`object`) **(required)** - ID (Integer, String, String)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **dampening** (`boolean`) - Dampening (Boolean)
- **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
- **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
- **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
- **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
- **description** (`object`) - Description (String, String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- mask
- algorithm
- forwarding_enable
- helper_addresses
- mask_reply
- mtu
- redire...
  - **address** (`object`) - Address (String, String)
  - **mask** (`object`) - Mask (String, String)
  - **algorithm** (`object`) - Algorithm (Integer, String)
  - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
  - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **vrf** (`object`) **(required)** - VRF (String, String)
  - **mask_reply** (`boolean`) - Mask Reply (Boolean)
  - **mtu** (`object`) - MTU (Integer, String)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **route_tag** (`object`) - Route Tag (Integer, String)
  - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
    - **address** (`object`) **(required)** - Address (String, String)
    - **mask** (`object`) **(required)** - Mask (String, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
  - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **unnumbered** (`object`) - Unnumbered (String, String)
  - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
  - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- addresses
- autoconfig
- enable
- eui64_addresses
- link_local_address
- link_local_route_tag...
  - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
    - **address** (`object`) **(required)** - Address (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
    - **zone** (`object`) - Zone (String, String)
  - **autoconfig** (`boolean`) - Autoconfig (Boolean)
  - **enable** (`boolean`) - Enable (Boolean)
  - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
    - **address** (`object`) **(required)** - Address (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
    - **zone** (`object`) - Zone (String, String)
  - **link_local_address** (`object`) - Link Local Address (String, String)
  - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
  - **link_local_zone** (`object`) - Link Local Zone (String, String)
  - **mtu** (`object`) - MTU (Integer, String)
  - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
  - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
  - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
  - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
  - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
- **mtu** (`object`) - MTU (Integer, String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **vrf** (`object`) - VRF (String, String)