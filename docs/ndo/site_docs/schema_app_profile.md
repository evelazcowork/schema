# NDO Schema Application Profile

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/application_profile/
> Fetched: 2026-08-18

## Overview

The Application Profile is a container for organizing endpoint groups within NDO templates.

**GUI Location:** `Application Management` > `Schemas`

## Attributes (`ndo.schemas.templates.application_profiles`)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |

## Examples

### Basic Creation
```yaml
ndo:
  schemas:
    - name: Azure
      templates:
        - name: Site_A
          tenant: Azure
          application_profiles:
            - name: Prod
```

### Multi-Site Deployment
```yaml
ndo:
  schemas:
    - name: Azure
      templates:
        - name: Site_A
          tenant: Azure
          application_profiles:
            - name: Prod
        - name: Site_B
          tenant: Azure
          application_profiles:
            - name: Dev
        - name: Site_AB
          tenant: Azure
          application_profiles:
            - name: Shared
```

## Relationships

- **Parent**: Template within a schema
- **Child**: Endpoint Groups (defined separately)
- **Scope**: Template-level organizational unit
