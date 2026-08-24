# SNMP Pod Policy (Fabric Policies)

_Source: https://netascode.cisco.com/docs/data_models/apic/fabric_policies/snmp_policy/_
_Fetched: 2026-08-18_

## Overview

The SNMP Pod Policy enables network monitoring configuration at the fabric pod level in Cisco ACI. Located in `Fabric Policies` » `Policies` » `Pod` » `SNMP`.

## Data Model Structure

### `pod_policies` (apic.fabric_policies)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **snmp_policies** | List | `[snmp_policies]` | No | — |

### `snmp_policies` (apic.fabric_policies.pod_policies)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **admin_state** | Boolean | `true` or `false` | No | `true` |
| **location** | String | Length: 0–512 chars | No | — |
| **contact** | String | Length: 0–255 chars | No | — |
| **users** | List | `[users]` | No | — |
| **communities** | List | String, length 0–32 | No | — |
| **trap_forwarders** | List | `[trap_forwarders]` | No | — |
| **clients** | List | `[clients]` | No | — |

### `users` (SNMPv3 User Credentials)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **privacy_type** | Choice | `none`, `des`, `aes-128` | No | `aes-128` |
| **privacy_key** | String | Length: 8–130 chars | No | — |
| **authorization_type** | Choice | `hmac-md5-96`, `hmac-sha1-96`, `hmac-sha2-224`, `hmac-sha2-256`, `hmac-sha2-384`, `hmac-sha2-512` | No | `hmac-sha1-96` |
| **authorization_key** | String | Length: 8–130 chars | **Yes** | — |

### `trap_forwarders`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **ip** | IP | Valid IPv4/IPv6 | No | — |
| **port** | Integer | Range: 0–65535 | No | `162` |

### `clients`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **description** | String | Max 128 chars | No | — |
| **mgmt_epg** | Choice | `inb`, `oob` | **Yes** | — |
| **entries** | List | `[entries]` | No | — |

### `entries` (Client IPs)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **ip** | IP | Valid IPv4/IPv6 | **Yes** | — |

## Configuration Examples

### Minimal Configuration
```yaml
apic:
  fabric_policies:
    pod_policies:
      snmp_policies:
        - name: SNMP1
          communities:
            - abcABC123
          clients:
            - name: CLIENTS
              mgmt_epg: inb
              entries:
                - name: NMS1
                  ip: 1.1.1.1
```

### Comprehensive Configuration
```yaml
apic:
  fabric_policies:
    pod_policies:
      snmp_policies:
        - name: SNMP1
          admin_state: true
          location: "Building A, Room 5"
          contact: "network-ops@company.com"
          users:
            - name: USER1
              description: "Primary monitoring user"
              privacy_type: aes-128
              privacy_key: Key123456
              authorization_type: hmac-sha1-96
              authorization_key: Key123456
          communities:
            - abcABC123
          trap_forwarders:
            - ip: 192.168.1.100
              port: 162
          clients:
            - name: CLIENTS
              description: "Authorized monitoring clients"
              mgmt_epg: inb
              entries:
                - name: NMS1
                  ip: 1.1.1.1
```

## Key Configuration Notes

- **Policy Name**: Must follow alphanumeric, underscore, period, colon, and hyphen constraints (1–64 characters)
- **Management EPG**: Select `inb` (in-band) or `oob` (out-of-band) network access
- **SNMPv3 Encryption**: Privacy defaults to AES-128; authorization defaults to HMAC-SHA1-96
- **Trap Port**: Defaults to standard SNMP trap port 162 if unspecified
- **Admin State**: Defaults to enabled (`true`)
