# NX-OS AAA Configuration Data Model

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/aaa/
> Retrieved: 2026-08-18

## Overview

The AAA (Authentication, Authorization, and Accounting) module on NX-OS provides centralized device management access through TACACS+ integration, local user management with role-based controls, and AAA method configuration.

## Core Structure

### Root Configuration
- **aaa** (optional): Main AAA configuration container

### Primary Components

---

## 1. TACACS Configuration

**tacacs** object containing:

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| **deadtime** | Integer | 0-1440 minutes | No | Server deadtime |
| **key** | String | — | No | Shared secret |
| **key_encryption** | Choice | 0, 6, 7 | No | Encryption type |
| **retries** | Integer | 0-5 attempts | No | Retry count |
| **timeout** | Integer | 1-60 seconds | No | Server timeout |
| **source_interface_type** | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | No | Source interface category |
| **source_interface_id** | String/Integer | ≥0 | No | Interface identifier |
| **servers** | List | — | No | Individual TACACS servers |
| **server_groups** | List | — | No | Named server group collections |

---

## 2. User Management

**users** object containing:

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| **password_strength_check** | Boolean | true/false | No | Enforce password complexity |
| **service_password_recovery** | Boolean | true/false | No | Enable recovery mechanism |
| **max_logins** | Integer | 0-7 | No | Max concurrent sessions |
| **userpassphrase** | Object | — | No | Password policy constraints |
| **accounts** | List | — | No | Individual user account list |

---

## 3. Authentication

**authentication** object with:

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| **default_role** | Choice | no-login, assign-default-role | No | Default role assignment |
| **login_default_groups** | List | — | No | Method group list with fallback/local/none |
| **login_console_groups** | List | — | No | Console-specific auth methods |
| **radius_directed_request** | Boolean | true/false | No | — |
| **tacacs_directed_request** | Boolean | true/false | No | — |

---

## 4. Authorization & Accounting

- **authorization**: Per-command-type (config-commands/commands) method lists
- **accounting**: Server group references for tracking

## Key Constraints

- TACACS timeout: minimum 1 second
- Deadtime/idle-time maximum: 1440 minutes
- Max login sessions: 0-7
- Port range: 1-65535
- Password encryption types: 0, 5, pbkdf2, scrypt
