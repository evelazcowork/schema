# NTP Configuration - NX-OS Data Model

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/ntp/
> Retrieved: 2026-08-18

## Overview

The NTP module enables time synchronization across NX-OS devices through configurable servers and peers, with support for authentication, master mode fallback, access controls, and logging.

## Configuration Structure

### Root Level: `ntp`

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `authenticate` | Boolean | No | true/false | — |
| `logging` | Boolean | No | true/false | — |
| `logging_level` | Choice | No | emergency, alert, critical, error, warning, notif, inform, debug | — |
| `master` | Boolean | No | true/false | — |
| `master_stratum` | Integer | No | 1-15 | — |
| `passive` | Boolean | No | true/false | — |
| `allow_control` | Boolean | No | true/false | — |
| `allow_private` | Boolean | No | true/false | — |
| `allow_control_rate_limit` | Integer | No | 1-65535 | — |
| `source_interface_type` | Choice | No | ethernet, loopback, mgmt, port-channel, vlan, vni | — |
| `source_interface_id` | String/Integer | No | — | — |
| `access_group_match_all` | Boolean | No | true/false | — |
| `access_group_peer` | String | No | — | — |
| `access_group_query_only` | String | No | — | — |
| `access_group_serve` | String | No | — | — |
| `access_group_serve_only` | String | No | — | — |
| `servers` | List | No | See servers schema | — |
| `peers` | List | No | See peers schema | — |

### Server/Peer Entry Schema

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `ip` | IP Address | Yes | Valid IPv4 format | — |
| `use_vrf` / `vrf` | String | No | — | — |
| `key` | Integer | No | 1-65535 | — |
| `prefer` | Boolean | No | true/false | — |
| `minpoll` / `min_poll` | Integer | No | 4-16 | — |
| `maxpoll` / `max_poll` | Integer | No | 4-16 | — |

## Key Features

- **Authentication**: Enable secure time source verification
- **Master Mode**: Configure device as NTP authority with stratum level (1-15)
- **Source Selection**: Specify interface for NTP communications
- **Access Controls**: Restrict peer/query/serve operations via ACLs
- **Polling Intervals**: Fine-tune update frequency (4-16 represents 2^4 to 2^16 seconds)

## Usage Notes

Multiple servers/peers supported for redundancy; at least one preferred server recommended for optimal synchronization.
