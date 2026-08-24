# NDO Schema VRF

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/vrf/
> Fetched: 2026-08-18

## Overview

Virtual Routing and Forwarding (VRF) configuration in NDO within schemas and templates.

**Path:** `ndo.schemas.templates.vrfs`

## Core Attributes

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **data_plane_learning** | Boolean | — | No | `true` |
| **preferred_group** | Boolean | — | No | `false` |
| **l3_multicast** | Boolean | — | No | `false` |
| **vzany** | Boolean | — | No | `false` |
| **site_aware_policy_enforcement** | Boolean | — | No | `false` |
| **sites** | List | — | No | — |
| **contracts** | Class | — | No | — |

## Sub-Components

### Sites Configuration (`ndo.schemas.templates.vrfs.sites`)

| Attribute | Type | Required |
|-----------|------|----------|
| **name** | String | Yes |
| **regions** | List | No |

### Regions (`ndo.schemas.templates.vrfs.sites.regions`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | Yes | — |
| **hub_network** | Boolean | — | No | `false` |
| **hub_network_name** | String | — | No | — |
| **hub_network_tenant** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **vpn_gateway** | Boolean | — | No | `false` |
| **cidrs** | List | — | No | — |

### CIDR Blocks (`ndo.schemas.templates.vrfs.sites.regions.cidrs`)

| Attribute | Type | Required |
|-----------|------|----------|
| **ip** | IP Address | Yes |
| **subnets** | List | No |

### Subnets (`ndo.schemas.templates.vrfs.sites.regions.cidrs.subnets`)

| Attribute | Type | Required |
|-----------|------|----------|
| **ip** | IP Address | Yes |
| **zone** | String | No |
| **name** | String | No |

### Contract References (consumers/providers)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes |
| **schema** | String | — | No |
| **template** | String | — | No |

## Key Features

- **Site-aware Policy Enforcement**: Enable for stretched VRF deployments supporting PBR and vzAny across multiple sites
- **Data Plane Learning**: Controls dynamic MAC learning (enabled by default)
- **Preferred Group**: Policy optimization setting
- **L3 Multicast**: Layer 3 multicast enablement
- **vzAny**: Contract wildcard consumer/provider
