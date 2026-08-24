# NDO Schema Endpoint Group

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/endpoint_group/
> Fetched: 2026-08-18

## Overview

The Endpoint Group is a configuration element in NDO schema management.

**GUI Location:** `Application Management` > `Schemas`

## Endpoint Group Attributes (`ndo.schemas.templates.application_profiles.endpoint_groups`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **useg** | Boolean | — | No | `false` |
| **intra_epg_isolation** | Boolean | — | No | `false` |
| **proxy_arp** | Boolean | — | No | `false` |
| **preferred_group** | Boolean | — | No | `false` |
| **bridge_domain** | Object | — | No | — |
| **vrf** | Object | — | No | — |
| **subnets** | List | — | No | — |
| **contracts** | Object | — | No | — |
| **sites** | List | — | No | — |

## Bridge Domain Reference (`endpoint_groups.bridge_domain`)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes |
| **schema** | String | — | No |
| **template** | String | — | No |

## VRF Reference (`endpoint_groups.vrf`)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes |
| **schema** | String | — | No |
| **template** | String | — | No |

## Subnets (Template-Level) (`endpoint_groups.subnets`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **ip** | IP Address | Valid CIDR | Yes | — |
| **scope** | Choice | `private`, `public` | No | `private` |
| **shared** | Boolean | — | No | `false` |
| **no_default_gateway** | Boolean | — | No | `false` |
| **primary** | Boolean | — | No | `false` |

## Contracts (`endpoint_groups.contracts`)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **consumers** | List | Contract references | No |
| **providers** | List | Contract references | No |

**Consumer/Provider Contract Objects:**

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes |
| **schema** | String | — | No |
| **template** | String | — | No |

## Site-Specific Configuration (`endpoint_groups.sites`)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | — | Yes |
| **physical_domains** | List | — | No |
| **vmware_vmm_domains** | List | — | No |
| **static_ports** | List | — | No |
| **static_leafs** | List | — | No |
| **subnets** | List | — | No |
| **selectors** | List | — | No |

### Physical Domains (`sites.physical_domains`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **deployment_immediacy** | Choice | `immediate`, `lazy` | No | `lazy` |
| **resolution_immediacy** | Choice | `immediate`, `lazy`, `pre-provision` | No | `immediate` |

### VMware VMM Domains (`sites.vmware_vmm_domains`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **deployment_immediacy** | Choice | `immediate`, `lazy` | No | `lazy` |
| **resolution_immediacy** | Choice | `immediate`, `lazy`, `pre-provision` | No | `pre-provision` |
| **custom_epg_name** | String | Pattern: `^.{1,80}$` | No | — |
| **vlan_mode** | Choice | `static`, `dynamic` | No | `dynamic` |
| **vlan** | Integer | Range: 1-4096 | No | — |
| **u_segmentation** | Boolean | — | No | `false` |
| **useg_vlan** | Integer | Range: 1-4096 | No | — |

### Static Ports (`sites.static_ports`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **type** | Choice | `port`, `vpc`, `pc` | No | `port` |
| **pod** | Integer | Range: 1-255 | No | — |
| **node** | Integer | Range: 1-4000 | No | — |
| **fex** | Integer | Range: 101-199 | No | — |
| **fex_2** | Integer | Range: 101-199 | No | — |
| **node_1** | Integer | Range: 1-4000 | No | — |
| **node_2** | Integer | Range: 1-4000 | No | — |
| **port** | Integer | Range: 1-127 | No | — |
| **sub_port** | Integer | Range: 1-16 | No | — |
| **module** | Integer | Range: 1-9 | No | — |
| **channel** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **vlan** | Integer | Range: 1-4096 | Yes | — |
| **useg_vlan** | Integer | Range: 1-4096 | No | — |
| **deployment_immediacy** | Choice | `immediate`, `lazy` | No | `lazy` |
| **mode** | Choice | `regular`, `native`, `untagged` | No | `regular` |

### Static Leafs (`sites.static_leafs`)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **pod** | Integer | Range: 1-255 | No |
| **node** | Integer | Range: 1-4000 | Yes |
| **vlan** | Integer | Range: 1-4096 | Yes |

### Site-Level Subnets (`sites.subnets`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **ip** | IP Address | Valid CIDR | Yes | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **scope** | Choice | `private`, `public` | No | `private` |
| **shared** | Boolean | — | No | `false` |
| **no_default_gateway** | Boolean | — | No | `false` |
| **primary** | Boolean | — | No | `false` |
