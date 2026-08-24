# VXLAN Overlay VRF Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/overlay/overlay_vrf/_
_Fetched: 2026-08-18_

## Overview

Defines VRF configuration for VXLAN overlay networks. `name` and `vrf_id` are immutable after creation.

## VRF Object (`vrfs`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-----------|----------|---------|
| `name` | String | — | **Yes** | — |
| `vrf_id` | Integer | 1–16,777,214 | No | — |
| `vlan_id` | Integer | 1–4,094 | No | — |
| `vrf_vlan_name` | String | — | No | — |
| `vrf_intf_desc` | String | — | No | "Configured by Ansible NetAsCode" |
| `vrf_description` | String | — | No | "Configured by Ansible NetAsCode" |
| `vrf_int_mtu` | Integer | 1,500–9,216 | No | 9,216 |
| `loopback_route_tag` | Integer | 0–4,294,967,295 | No | 12,345 |
| `max_bgp_paths` | Integer | 1–128 | No | 1 |
| `max_ibgp_paths` | Integer | 1–128 | No | 2 |
| `ipv6_linklocal_enable` | Boolean | true/false | No | true |
| `adv_host_routes` | Boolean | true/false | No | false |
| `adv_default_routes` | Boolean | true/false | No | true |
| `static_default_route` | Boolean | true/false | No | true |
| `bgp_password` | String | — | No | — |
| `bgp_password_encryption_type` | Choice | 3, 7 | No | — |
| `disable_rt_auto` | Boolean | true/false | No | false |
| `export_evpn_rt` | String | — | No | — |
| `export_mvpn_rt` | String | — | No | — |
| `export_vpn_rt` | String | — | No | — |
| `import_evpn_rt` | String | — | No | — |
| `import_mvpn_rt` | String | — | No | — |
| `import_vpn_rt` | String | — | No | — |
| `netflow_enable` | Boolean | true/false | No | false |
| `netflow_monitor` | String | — | No | — |
| `no_rp` | Boolean | true/false | No | false |
| `overlay_multicast_group` | IP | — | No | — |
| `redist_direct_routemap` | String | — | No | "FABRIC-RMAP-REDIST-SUBNET" |
| `ipv6_redist_direct_routemap` | String | — | No | "FABRIC-RMAP-REDIST-SUBNET" |
| `rp_address` | IP | — | No | — |
| `rp_external` | Boolean | true/false | No | false |
| `rp_loopback_id` | Integer | 0–1,023 | No | — |
| `trm_enable` | Boolean | true/false | No | false |
| `trm_bgw_msite` | Boolean | true/false | No | false |
| `enable_l3_vni_no_vlan` | Boolean | true/false | No | — |
| `underlay_mcast_ip` | IP | — | No | — |
| `vrf_attach_group` | String | — | No | — |

## VRF Attachment Groups

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-----------|----------|---------|
| `name` | String | — | **Yes** | — |
| `switches` | List | — | No | — |

### Switch Entry

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-----------|----------|---------|
| `hostname` | String | — | **Yes** | — |
| `loopback_id` | Integer | 0–1,023 | No | — |
| `loopback_ipv4` | IP | — | No | — |
| `loopback_ipv6` | IP | — | No | — |
| `freeform_config` | String | — | No | — |

## Key Notes

- **Immutable fields**: `name` and `vrf_id` — delete and recreate if changes needed
- **Deletion safety**: Disabled by default; enable with `vrf_delete_mode: true`
- **Attachment groups**: Organize switch membership (e.g., "all_leaf", "leaf1", "leaf2")
