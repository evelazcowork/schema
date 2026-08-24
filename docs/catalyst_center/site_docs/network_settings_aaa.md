# Catalyst Center: AAA Servers
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/network_settings/aaa_servers/_
_Date: 2026-08-18_

## Overview
AAA Server settings configure RADIUS and TACACS+ server credentials for network device authentication and client/endpoint authentication at the site level.

**Location in GUI**: Design > Network Settings > Servers

## Class: `network_settings.aaa_servers`

| Attribute | Type | Required | Default | Notes |
|-----------|------|----------|---------|-------|
| `name` | String | **Yes** | — | Server group identifier |
| `client_and_endpoint_aaa` | Class | No | — | Client auth config |
| `network_aaa` | Class | No | — | Network device auth config |

### client_and_endpoint_aaa

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `server_type` | Choice | **Yes** | `ISE`, `AAA` |
| `protocol` | Choice | **Yes** | `TACACS`, `RADIUS` |
| `primary_ip` | IP | No | IPv4 address |
| `secondary_ip` | IP | No | IPv4 address |
| `pan` | IP | No | Primary Administration Node address |
| `shared_secret` | String | No | Authentication credential |

### network_aaa

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `server_type` | Choice | **Yes** | `ISE`, `AAA` |
| `protocol` | Choice | **Yes** | `TACACS`, `RADIUS` |
| `primary_ip` | IP | No | IPv4 address |
| `secondary_ip` | IP | No | IPv4 address |
| `pan` | IP | No | Primary Administration Node address |
| `shared_secret` | String | No | Authentication credential |

## Key Notes
- Settings operate at the site hierarchy level and inherit downward
- Supports both SDA fabric and non-fabric deployments
- Distinct from global "Authentication and Policy Servers" configuration
- PAN configuration available for ISE deployments
