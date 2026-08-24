# NX-OS Logging Configuration Reference

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/logging/
> Retrieved: 2026-08-18

## Overview

The logging configuration manages system message handling on NX-OS devices, supporting centralized collection with severity-based filtering of operational and diagnostic messages.

## Core Configuration Structure

### Root Element: `logging`
**Location:** `nxos.devices[].configuration.logging`
**Type:** Class
**Mandatory:** No

## Configuration Attributes

| Attribute | Type | Constraint | Mandatory | Default | Description |
|-----------|------|-----------|-----------|---------|-------------|
| **level** | Choice | `emergencies`, `alerts`, `critical`, `errors`, `warnings`, `notifications`, `information`, `debugging` | No | — | Global log severity threshold |
| **facilities** | List | `[facilities]` | No | — | Per-facility severity overrides |
| **logfile_name** | String | — | No | — | Local logfile destination name |
| **logfile_severity** | Choice | Same as level | No | — | Logfile-specific severity |
| **logfile_size** | Integer | Min: 4096, Max: 4194304 bytes | No | — | Maximum logfile size |
| **logfile_persistent_threshold** | Integer | Min: 0, Max: 99 (percentage) | No | — | Persistent storage threshold |
| **source_interface_type** | Choice | `ethernet`, `loopback`, `mgmt`, `port-channel`, `vlan`, `vni` | No | — | Source interface category |
| **source_interface_id** | String/Integer | Min: 0 | No | — | Source interface identifier |
| **timestamp** | Choice | `microseconds`, `milliseconds`, `seconds` | No | — | Log message timestamp precision |
| **monitor** | Boolean | `true`, `false` | No | — | Enable terminal monitor output |
| **monitor_severity** | Choice | Same as level | No | — | Monitor-specific severity |
| **console** | Boolean | `true`, `false` | No | — | Enable console output |
| **console_severity** | Choice | Same as level | No | — | Console-specific severity |
| **origin_id_type** | Choice | `hostname`, `ip`, `string` | No | — | Origin identifier method |
| **origin_id_value** | String | — | No | — | Origin identifier value |
| **servers** | List | `[servers]` | No | — | Remote syslog servers |

## Facilities Sub-element

**Location:** `logging.facilities[]`

| Attribute | Type | Constraint | Mandatory | Description |
|-----------|------|-----------|-----------|-------------|
| **name** | Choice | `spanning-tree`, `session-mgr`, `radius`, `security`, `plugin`, `cdp`, `bootvar`, `aaa`, `interface-vlan`, `vshd`, `cfs`, `monitor`, `ntp`, `acllog`, `track`, `pltfm-config`, `lacp`, `otm` | Yes | Facility identifier |
| **level** | Choice | Same as root level | No | Facility-specific severity override |

## Servers Sub-element

**Location:** `logging.servers[]`

| Attribute | Type | Constraint | Mandatory | Description |
|-----------|------|-----------|-----------|-------------|
| **host** | String | — | Yes | Syslog server hostname/IP |
| **severity** | Choice | Same as root level | No | Server-specific severity |
| **port** | Integer | Min: 1, Max: 65535 | No | UDP/TCP/TLS port number |
| **use_vrf** | String | — | No | VRF for server connectivity |
| **facility** | Choice | `kern`, `user`, `mail`, `daemon`, `auth`, `syslog`, `lpr`, `news`, `uucp`, `cron`, `authpriv`, `ftp`, `local0-local7` | No | Syslog facility code |
| **transport** | Choice | `udp`, `tcp`, `tls` | No | Communication protocol |
| **trustpoint_client_identity** | String | — | No | TLS certificate reference |

## Key Use Cases

- **Global severity filtering** at device level
- **Facility-specific overrides** for granular control
- **Remote syslog integration** with VRF support
- **Multi-transport support** (UDP/TCP/TLS)
- **Local logfile management** with size and persistence thresholds
- **Console and monitor outputs** with independent severity levels
- **Origin identification** for multi-device environments
