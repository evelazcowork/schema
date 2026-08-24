<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/logging/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE Logging Configuration Documentation

## Overview

The Logging feature captures, categorizes, and distributes system messages across multiple destinations with configurable severity levels.

## Class Hierarchy

```
configuration (iosxe.devices)
└── logging (iosxe.devices.configuration)
    ├── source_interfaces_vrf
    └── hosts
        └── transport_tls_ports
```

## Logging Parameters

### Core Logging Settings

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `monitor_severity` | String | Severity level | No | — |
| `console` | Boolean | true/false | No | — |
| `console_severity` | String | Severity level | No | — |
| `trap` | Boolean | true/false | No | — |
| `trap_severity` | String | Severity level | No | — |

### Buffer Configuration

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `buffered_size` | Integer | 4096–2147483647 | No | — |
| `buffered_severity` | String | Severity level | No | — |

### History Logging

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `history_size` | Integer | 0–65535 | No | — |
| `history_severity` | String | Severity level | No | — |

### Syslog Configuration

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `facility` | Choice | auth, cron, daemon, kern, local0–7, lpr, mail, news, sys9–14, syslog, user, uucp | No | — |
| `origin_id_type` | Choice | hostname, ip, ipv6 | No | — |
| `origin_id_name` | String | — | No | — |

### File Logging

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `file_name` | String | — | No | — |
| `file_max_size` | Integer | 0–4294967295 | No | — |
| `file_min_size` | Integer | 0–4294967295 | No | — |
| `file_severity` | String | Severity level | No | — |

### Source Interface Configuration

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, TwoGigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, TwentyFiveGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet | No | — |
| `source_interface_id` | String or Integer | min: 0 | No | — |

### Remote Host Configuration

The `hosts` list element supports:

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `ip` | IP Address | Valid IPv4/IPv6 | **Yes** | — |
| `vrf` | String | — | No | — |
| `transport_udp_ports` | List | 1–65535 | No | — |
| `transport_tcp_ports` | List | 1–65535 | No | — |
| `transport_tls_ports` | List | — | No | — |

### TLS Transport Configuration

The `transport_tls_ports` element supports:

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `port` | Integer | 1025–65535 | **Yes** | — |
| `profile` | String | Profile name | No | — |

### VRF Source Interface Configuration

The `source_interfaces_vrf` list element supports:

| Parameter | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `vrf` | String | — | **Yes** | — |
| `interface_type` | Choice | Same interface types as source_interface_type | No | — |
| `interface_id` | String or Integer | min: 0 | No | — |

## Key Features

- **Multiple output destinations:** console, buffer, file, remote syslog servers
- **Flexible transport:** UDP, TCP, and TLS with configurable ports
- **Severity filtering:** per-destination message filtering
- **VRF support:** separate logging configuration per virtual routing instance
- **Origin identification:** hostname, IP, or IPv6-based message tagging
- **TLS profiles:** secure syslog transport with certificate-based authentication
