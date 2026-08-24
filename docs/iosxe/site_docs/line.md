<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/line/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE Line Configuration Data Model

## Overview

Line configuration manages device access control for both console (CON) and virtual terminal (VTY) connections, defining authentication methods, timeout values, transport protocols, and access restrictions.

## Structure

### Root Element: `configuration.line`

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| **consoles** | List[console] | No | Physical console port settings |
| **vtys** | List[vty] | No | Virtual terminal line settings for remote access |
| **auxes** | List[aux] | No | Auxiliary port configuration |

---

## Console Configuration

### `consoles` Element

| Attribute | Type | Range/Choices | Required | Default | Notes |
|-----------|------|---------------|----------|---------|-------|
| **number** | Integer | 0–17 | Yes | — | Console port identifier |
| **exec_timeout_minutes** | Integer | 0–35,791 | No | — | Exec mode inactivity timeout (minutes) |
| **exec_timeout_seconds** | Integer | 0–2,147,483 | No | — | Exec mode inactivity timeout (seconds) |
| **login_local** | Boolean | true/false | No | — | Use local database for authentication |
| **login_authentication** | String | — | No | — | Authentication list name |
| **privilege_level** | Integer | 0–15 | No | — | Default privilege level on login |
| **stopbits** | Choice | 1, 1.5, 2 | No | — | Serial line stop bits |
| **password_level** | Integer | 0–255 | No | — | Password privilege requirement |
| **password_type** | Choice | 0, 6, 7 | No | — | Encryption type (0=plain, 6=encrypted, 7=scrypt) |
| **password** | String | — | No | — | Line password |
| **session_timeout** | Integer | 0–2,147,483,647 | No | — | Absolute session timeout (seconds) |
| **monitor** | Boolean | true/false | No | — | Enable monitor sessions |
| **escape_character** | String | — | No | — | Character to escape session (e.g., "BREAK") |
| **logging_synchronous** | Boolean | true/false | No | — | Synchronize logging output with command input |
| **transport_output** | List[Choice] | all, acercon, lat, mop, nasi, none, pad, rlogin, ssh, telnet, udptn | No | — | Allowed outbound transport protocols |

---

## Virtual Terminal (VTY) Configuration

### `vtys` Element

| Attribute | Type | Range/Choices | Required | Default | Notes |
|-----------|------|---------------|----------|---------|-------|
| **number_from** | Integer | 0–1,869 | Yes | — | Starting VTY line number |
| **number_to** | Integer | 1–1,869 | No | — | Ending VTY line number (creates range) |
| **access_classes** | List[access_class] | — | No | — | Inbound/outbound ACL bindings |
| **exec_timeout_minutes** | Integer | 0–35,791 | No | — | Inactivity timeout (minutes) |
| **exec_timeout_seconds** | Integer | 0–2,147,483 | No | — | Inactivity timeout (seconds) |
| **password_level** | Integer | 0–255 | No | — | Password privilege requirement |
| **password_type** | Choice | 0, 6, 7 | No | — | Encryption type |
| **password** | String | — | No | — | Line password |
| **login_authentication** | String | — | No | — | AAA authentication list name |
| **transport_preferred_protocol** | Choice | acercon, lat, mop, nasi, none, pad, rlogin, ssh, telnet, udptn | No | — | Preferred outbound protocol |
| **authorization_exec** | String | — | No | — | AAA exec authorization list |
| **authorization_exec_default** | Boolean | true/false | No | — | Use default exec authorization |
| **transport_input_all** | Boolean | true/false | No | — | Accept all inbound protocols |
| **transport_input_none** | Boolean | true/false | No | — | Reject all inbound protocols |
| **transport_input** | List[String] | — | No | — | Allowed inbound protocols |
| **session_timeout** | Integer | 0–2,147,483,647 | No | — | Absolute session timeout (seconds) |
| **monitor** | Boolean | true/false | No | — | Enable monitor sessions |
| **escape_character** | String | — | No | — | Session escape character |
| **logging_synchronous** | Boolean | true/false | No | — | Synchronize logging output |
| **transport_output** | List[Choice] | (same as console) | No | — | Allowed outbound protocols |

### `access_classes` Sub-Element

| Attribute | Type | Range/Choices | Required | Default | Notes |
|-----------|------|---------------|----------|---------|-------|
| **direction** | Choice | in, out | Yes | — | Traffic direction (inbound or outbound) |
| **access_list** | String | — | No | — | ACL name/number to apply |
| **vrf_also** | Boolean | true/false | No | — | Apply ACL to all VRFs |

---

## Auxiliary Port Configuration

### `auxes` Element

| Attribute | Type | Range/Choices | Required | Default | Notes |
|-----------|------|---------------|----------|---------|-------|
| **number** | Integer | 0–17 | Yes | — | Auxiliary port identifier |
| **exec_timeout_minutes** | Integer | 0–35,791 | No | — | Inactivity timeout (minutes) |
| **exec_timeout_seconds** | Integer | 0–2,147,483 | No | — | Inactivity timeout (seconds) |
| **monitor** | Boolean | true/false | No | — | Enable monitor sessions |
| **escape_character** | String | — | No | — | Session escape character |
| **logging_synchronous** | Boolean | true/false | No | — | Synchronize logging output |
| **transport_output** | List[Choice] | none | No | — | *Typically restricted to "none"* |

---

## Configuration Example

```yaml
iosxe:
  devices:
    - name: Device1
      configuration:
        line:
          consoles:
            - number: 0
              exec_timeout_minutes: 0
              exec_timeout_seconds: 45
              login_local: true
              privilege_level: 15
              password: testpasswd
              logging_synchronous: true
          vtys:
            - number_from: 0
              number_to: 4
              access_classes:
                - direction: in
                  access_list: MGMT-ACCESS
                  vrf_also: true
              login_authentication: default
              transport_input:
                - ssh
          auxes:
            - number: 0
              transport_output:
                - none
```

---

## Key Notes

- **Timeout parameters**: Both minutes and seconds can be specified; they accumulate for total timeout duration
- **Authentication**: Configure via `login_authentication` (AAA list) or `login_local` (local database)
- **Transport protocols**: Restrict access methods using `transport_input` (inbound) and `transport_output` (outbound)
- **Access control**: VTY `access_classes` enforce source IP restrictions; `vrf_also` extends to non-default VRFs
- **Password encryption**: Type 0 = plain text, Type 6/7 = encrypted variants
