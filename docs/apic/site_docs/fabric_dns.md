# DNS Policy (Fabric Policies)

_Source: https://netascode.cisco.com/docs/data_models/apic/fabric_policies/dns_policy/_
_Fetched: 2026-08-18_

## Overview

Configuration for DNS settings in ACI fabric, located at `Fabric` → `Fabric Policies` → `Policies` → `Global` → `DNS Profiles`.

## Data Model Structure

### fabric_policies (Root Level)

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| **dns_policies** | List | No | Container for DNS policy configurations |

### dns_policies

| Attribute | Type | Required | Constraint | Default |
|-----------|------|----------|-----------|---------|
| **name** | String | Yes | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | — |
| **mgmt_epg** | Choice | No | Options: `inb`, `oob` | `inb` |
| **providers** | List | No | DNS server entries | — |
| **domains** | List | No | Domain search configuration | — |

### providers (DNS Server Entries)

| Attribute | Type | Required | Constraint | Default |
|-----------|------|----------|-----------|---------|
| **ip** | IP Address | Yes | Valid IPv4/IPv6 address | — |
| **preferred** | Boolean | No | Values: `true`, `false` | `false` |

### domains (Domain Search)

| Attribute | Type | Required | Constraint | Default |
|-----------|------|----------|-----------|---------|
| **name** | String | Yes | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | — |
| **default** | Boolean | No | Values: `true`, `false` | `true` |

## Configuration Example

```yaml
apic:
  fabric_policies:
    dns_policies:
      - name: DNS-1
        mgmt_epg: oob
        providers:
          - ip: 1.1.1.1
            preferred: true
        domains:
          - name: cisco.com
            default: true
```

## Key Parameters

- **mgmt_epg**: Specifies management endpoint group—"inb" for in-band or "oob" for out-of-band networking
- **providers**: Multiple DNS servers can be configured; set `preferred: true` to designate primary server
- **domains**: Domain entries for DNS search; `default: true` marks default search domain
