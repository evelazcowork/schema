<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/banner/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE Banner Configuration

## Overview

Banner messages are informational displays that present important notices, warnings, or legal disclaimers to users at various points during device access and interaction.

## Data Model Structure

### configuration (iosxe.devices)

| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| banner | Class | No | — |

### banner (iosxe.devices.configuration)

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| exec | String | No | Displayed after successful login in EXEC mode |
| login | String | No | Shown before user authentication |
| motd | String | No | General announcement, displayed pre-login |
| prompt_timeout | String | No | Warning message for session inactivity timeout |

## Purpose & Use Cases

Banner types support:
- **Security warnings** and legal compliance
- **Maintenance notifications** for system downtime
- **User guidance** during login and session transitions
- **Regulatory requirements** enforcement

## Configuration Example

```yaml
iosxe:
  devices:
    - name: Device1
      configuration:
        banner:
          login: |
            ******************************************
            * WARNING: Unauthorized access prohibited*
            ******************************************
          exec: "Welcome to Device1"
          motd: "System maintenance scheduled Sunday 2AM-4AM"
          prompt_timeout: "Session timeout in 5 minutes"
```

## Key Characteristics

- All banner attributes are **optional** strings
- Banners use `^C` delimiters in CLI representation
- Multi-line content supported via YAML pipe (`|`) syntax
- Multiple devices can have distinct banner configurations
