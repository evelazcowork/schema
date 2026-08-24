# Physical Domain

_Source: https://netascode.cisco.com/docs/data_models/apic/access_policies/physical_domain/_
_Fetched: 2026-08-18_

## Overview

Physical Domains in Cisco ACI associate physical infrastructure with VLAN pools and security domains, enabling proper network segmentation and resource allocation.

**Location in GUI:** `Fabric` » `Access Policies` » `Physical and External Domains` » `Physical Domains`

## Data Model Structure

### access_policies (apic)

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| **physical_domains** | List | `[physical_domains]` | No | — |

### physical_domains (apic.access_policies)

| Attribute | Type | Constraint | Mandatory | Default | Description |
|-----------|------|-----------|-----------|---------|-------------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — | Physical domain identifier; alphanumeric with underscores, dots, colons, hyphens; 1-64 characters max |
| **vlan_pool** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — | Associated VLAN pool reference; must match existing pool name using same naming constraints |
| **security_domains** | List | String array with regex `^[a-zA-Z0-9_.:-]{1,64}$` | No | — | Optional list of security domains for additional segmentation; each entry follows same naming constraints |

## Configuration Examples

### Basic Physical Domain
```yaml
apic:
  access_policies:
    physical_domains:
      - name: PHY1
        vlan_pool: STATIC1
```

### Production Environment with Security Domains
```yaml
apic:
  access_policies:
    vlan_pools:
      - name: PROD_VLANS
        allocation: dynamic
    physical_domains:
      - name: PROD_PHY
        vlan_pool: PROD_VLANS
        security_domains:
          - PROD_SEC
          - AUDIT_SEC
```

## Key Constraints

- Physical domain names support alphanumeric characters plus underscores, dots, colons, and hyphens (max 64 characters)
- VLAN pool reference must correspond to an existing pool in the fabric configuration
- Security domains are optional but recommended for multi-tenant or compliance-driven deployments
- Multiple security domains can be assigned for layered access control
