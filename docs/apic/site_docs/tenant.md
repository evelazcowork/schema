# Tenant

_Source: https://netascode.cisco.com/docs/data_models/apic/tenants/tenant/_
_Fetched: 2026-08-18_

## Overview

A Tenant functions as a logical container to segment and isolate network resources, policies, and configurations within ACI. Tenants enable multiple organizations or departments to securely share physical infrastructure while maintaining independent network and security policies.

**GUI Location:** `Tenants`

## Data Model Structure

### tenants (apic)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **alias** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **managed** | Boolean | `true`, `false` | No | `true` |
| **security_domains** | List | String array with pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |

## Usage Examples

### Basic Tenant
```yaml
apic:
  tenants:
    - name: ABC
      alias: ABC-ALIAS
      description: My Description
      security_domains:
        - SECURITY-DOMAIN1
```

### Multi-Domain Tenant
```yaml
apic:
  tenants:
    - name: FINANCE
      alias: FIN-ALIAS
      description: Finance Department Tenant
      security_domains:
        - FIN_SEC_DOMAIN
        - AUDIT_SEC_DOMAIN
```

## Important Notes

- The `managed` attribute is primarily relevant for Terraform operations
- When `managed: true` (default), the system actively manages tenant lifecycle
- Multiple security domains can be associated with a single tenant
