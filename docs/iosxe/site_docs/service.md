<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/service/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE Service Configuration

## Overview

Service configuration manages global system-level features affecting device functionality and security, including password encryption, timestamp formatting, TCP keepalives, and system services.

## Data Model Structure

### configuration (iosxe.devices)

| Attribute | Type | Required | Default | Notes |
|-----------|------|----------|---------|-------|
| **service** | Class `[service]` | No | — | Container for service settings |

### service (iosxe.devices.configuration)

| Attribute | Type | Constraint | Required | Default | Description |
|-----------|------|-----------|----------|---------|-------------|
| **pad** | Boolean | `true`, `false` | No | — | Enables packet assembler/disassembler service |
| **password_encryption** | Boolean | `true`, `false` | No | — | Encrypts all plaintext passwords in the configuration |
| **password_recovery** | Boolean | `true`, `false` | No | — | Enables/disables password recovery mechanism |
| **timestamps** | Class `[timestamps]` | — | No | — | Timestamp configuration container |
| **dhcp** | Boolean | `true`, `false` | No | — | DHCP service enable/disable |
| **dhcp_config** | Boolean | `true`, `false` | No | — | DHCP configuration service |
| **tcp_keepalives_in** | Boolean | `true`, `false` | No | — | TCP keepalives for inbound connections |
| **tcp_keepalives_out** | Boolean | `true`, `false` | No | — | TCP keepalives for outbound connections |
| **compress_config** | Boolean | `true`, `false` | No | — | Compresses the configuration file when saved or transferred |
| **sequence_numbers** | Boolean | `true`, `false` | No | — | Adds sequence numbers to syslog messages and debug output |
| **call_home** | Boolean | `true`, `false` | No | — | Enables Call Home feature for proactive device support |

### timestamps (iosxe.devices.configuration.service)

| Attribute | Type | Constraint | Required | Default | Description |
|-----------|------|-----------|----------|---------|-------------|
| **enable** | Boolean | `true`, `false` | No | — | Master timestamp enable |
| **debug** | Boolean | `true`, `false` | No | — | Debug message timestamps |
| **debug_datetime** | Boolean | `true`, `false` | No | — | Debug datetime format |
| **debug_datetime_msec** | Boolean | `true`, `false` | No | — | Debug timestamps with milliseconds |
| **debug_datetime_localtime** | Boolean | `true`, `false` | No | — | Debug timestamps using local time |
| **debug_datetime_show_timezone** | Boolean | `true`, `false` | No | — | Show timezone in debug timestamps |
| **debug_datetime_year** | Boolean | `true`, `false` | No | — | Include year in debug timestamps |
| **debug_uptime** | Boolean | `true`, `false` | No | — | Debug timestamps using device uptime |
| **log** | Boolean | `true`, `false` | No | — | Log message timestamps |
| **log_datetime** | Boolean | `true`, `false` | No | — | Log datetime format |
| **log_datetime_msec** | Boolean | `true`, `false` | No | — | Log timestamps with milliseconds |
| **log_datetime_localtime** | Boolean | `true`, `false` | No | — | Log timestamps using local time |
| **log_datetime_show_timezone** | Boolean | `true`, `false` | No | — | Show timezone in log timestamps |
| **log_datetime_year** | Boolean | `true`, `false` | No | — | Include year in log timestamps |
| **log_uptime** | Boolean | `true`, `false` | No | — | Log timestamps using device uptime |

## Key Features

- **Security**: Password encryption and recovery control
- **Diagnostics**: Configurable timestamp formats for troubleshooting
- **Network**: TCP keepalive settings and DHCP service management
- **Operations**: Configuration compression and sequence numbering

## Usage Notes

All attributes are optional booleans. Enable/disable functionality by setting to `true`/`false`. Timestamp settings support granular control over debug and syslog message formatting, including timezone information and millisecond precision.
