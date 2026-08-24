# NDO Schema

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/schema/
> Fetched: 2026-08-18

## Overview

A schema serves as a logical container for policies, providing organizational structure for application templates that define network configurations for specific applications to be deployed across multiple sites. Policy associations for tenants occur at the application template level rather than the schema level.

**GUI Location:** `Manage` > `Tenant Templates[Application]` or `Application Management` > `Schemas`

## Schema Object

### Attributes

| Attribute | Type | Constraints | Required | Default | Description |
|-----------|------|-------------|----------|---------|-------------|
| **name** | String | Pattern: `^[a-zA-Z0-9\s+_.:-]{1,64}$` (for Tenant Templates) / `^[a-zA-Z0-9_.:-]{1,64}$` (for Application Management) | Yes | — | Schema identifier; max 64 characters |

### Key Differences by Context

**Tenant Templates Context:**
- Allows whitespace and plus signs in the name pattern
- Used for grouping tenant-level policies

**Application Management Context:**
- Excludes whitespace and plus signs from name pattern
- Used for organizing application-level schema definitions

## Examples

### Tenant Template Schema

```yaml
ndo:
  schemas:
    - name: site1-schema
```

### Application Management Schema

```yaml
ndo:
  schemas:
    - name: ABC
```

## Related Components

- **Parent Context:** NDO
- **Child Objects:** Application templates, policies
- **Association Level:** Policies associate at the application template level, not directly at the schema level
