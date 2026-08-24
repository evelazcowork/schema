# SD-WAN: Transport Feature Profile
_Source: https://netascode.cisco.com/docs/data_models/sdwan/feature_profiles/transport/_
_Date: 2026-08-18_

## Overview
The Transport Feature Profile enables configuration of the WAN (wide area network) side settings within SD-WAN deployments.

## Class: `sdwan.feature_profiles.transport_profiles`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | Pattern: `^[^&<>! "]{1,128}$` |
| **description** | String | No | Free-text |

## Example
```yaml
sdwan:
  feature_profiles:
    transport_profiles:
      - name: transport
        description: basic transport profile
```
