# Contract

_Source: https://netascode.cisco.com/docs/data_models/apic/tenants/contract/_
_Fetched: 2026-08-18_

## Overview

Contracts define communication policies between EPGs in Cisco ACI tenants, governing traffic flow through filters and optionally service graphs.

**Location:** `Tenants` → `[Tenant Name]` → `Contracts` → `Standard`

## contracts (apic.tenants)

| Name | Type | Constraint | Required | Default |
|------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **alias** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Max 128 chars | No | — |
| **scope** | Choice | `application-profile`, `tenant`, `context`, `global` | No | `context` |
| **qos_class** | Choice | `level1-6`, `unspecified` | No | `unspecified` |
| **target_dscp** | Any | DSCP values or integer 0-63 | No | `unspecified` |
| **subjects** | List | `[subjects]` | No | — |

## subjects (apic.tenants.contracts)

| Name | Type | Constraint | Required | Default |
|------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **alias** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Max 128 chars | No | — |
| **qos_class** | Choice | `level1-6`, `unspecified` | No | `unspecified` |
| **target_dscp** | Any | DSCP values or integer 0-63 | No | `unspecified` |
| **service_graph** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **reverse_filter_ports** | Boolean | `true`, `false` | No | `true` |
| **filters** | List | `[filters]` | No | — |
| **consumer_to_provider** | Object | Directional policy | No | — |
| **provider_to_consumer** | Object | Directional policy | No | — |

## filters (apic.tenants.contracts.subjects)

| Name | Type | Constraint | Required | Default |
|------|------|-----------|----------|---------|
| **filter** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **action** | Choice | `permit`, `deny` | No | `permit` |
| **priority** | Choice | `default`, `level1`, `level2`, `level3` | No | `default` |
| **log** | Boolean | `true`, `false` | No | `false` |
| **no_stats** | Boolean | `true`, `false` | No | `false` |

## consumer_to_provider / provider_to_consumer

| Name | Type | Constraint | Required | Default |
|------|------|-----------|----------|---------|
| **qos_class** | Choice | `level1-6`, `unspecified` | No | `unspecified` |
| **target_dscp** | Any | DSCP values or integer 0-63 | No | `unspecified` |
| **service_graph** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **filters** | List | `[filters]` | No | — |

## Usage Patterns

- **Simple filter-based**: Permits traffic matching defined criteria directly between EPGs
- **Service graph**: Redirects matching traffic through appliances for inspection/transformation
- **Multi-subject**: Combines different traffic treatments within a single contract
