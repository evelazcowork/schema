# NX-OS Banner Configuration

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/banner/
> Retrieved: 2026-08-18

## Overview

The Banner feature enables configuration of text messages displayed to network users during device access on NX-OS platforms. This provides mechanisms for legal notices, usage warnings, and operational information before and after authentication.

## Data Model Structure

### Configuration Class
**Location:** `nxos.devices.configuration`

| Attribute | Type | Mandatory | Default | Description |
|-----------|------|-----------|---------|-------------|
| `banner` | Class | No | — | Container for banner messages |

### Banner Class
**Location:** `nxos.devices.configuration.banner`

| Attribute | Type | Mandatory | Default | Constraint | Description |
|-----------|------|-----------|---------|-----------|-------------|
| `motd` | String | No | — | No length specified | Message displayed at initial connection; typically contains legal disclaimers and authorized-access warnings |
| `exec` | String | No | — | No length specified | Message displayed after successful authentication; communicates operational information to authenticated administrators |

## Key Characteristics

- **MOTD Banner:** Shown pre-authentication at connection initiation
- **Exec Banner:** Shown post-authentication following successful login
- Both fields accept multi-line text strings
- Supports security compliance requirements for authorized-use notifications
- Essential for establishing legal standing regarding unauthorized access policies

## Configuration Notes

- Neither banner message is mandatory; both are optional
- Messages support standard text with newlines and formatting
- Intended for administrative and compliance communication
- Applied device-wide to all connection methods where applicable
