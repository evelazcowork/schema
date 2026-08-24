# SD-WAN: Service Feature Profile
_Source: https://netascode.cisco.com/docs/data_models/sdwan/feature_profiles/service/_
_Date: 2026-08-18_

## Overview
The service feature profile enables configuration of service-side (LAN) settings on WAN Edge routers within SD-WAN deployments.

## Class: `sdwan.feature_profiles.service_profiles`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | Pattern: `^[^&<>! "]{1,128}$` |
| **description** | String | No | Free-text |

## Example
```yaml
sdwan:
  feature_profiles:
    service_profiles:
      - name: service
        description: basic service profile
```

## Notes
- Name validation prevents special characters that could cause XML/API parsing issues
- The service feature profile functions as a container for service-side LAN configuration
