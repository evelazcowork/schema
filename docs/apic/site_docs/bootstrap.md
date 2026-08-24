# Bootstrap Configuration for ACI (APIC)

_Source: https://netascode.cisco.com/docs/data_models/apic/bootstrap/bootstrap/_
_Fetched: 2026-08-18_

## Overview

The Bootstrap feature is exclusively available for Ansible automation and facilitates initial provisioning of local users on the APIC controller. It leverages initial administrative credentials and can optionally remove specified objects from the fabric.

## Configuration Structure

### Root Level: `apic`

| Attribute | Type | Requirements |
|-----------|------|--------------|
| **bootstrap** | Object | Optional container for bootstrap configuration |

### Bootstrap Object

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **admin_username** | String | Text value | No | — |
| **admin_password** | String | Text value | Yes | — |
| **snapshot_policy** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **objects_to_delete** | Array | Contains objects_to_delete items | No | — |

### Objects to Delete (Array Items)

Each entry in the `objects_to_delete` list requires:

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Text value | Yes |
| **dn** | String | Pattern: `^[a-zA-Z0-9_.:\-\/]{1,256}$` | Yes |

The `dn` (Distinguished Name) field follows APIC's hierarchical naming convention and accepts alphanumeric characters, underscores, periods, colons, hyphens, and forward slashes.

## Example Configuration

```yaml
apic:
  bootstrap:
    admin_username: admin
    admin_password: cisco
```

## Key Notes

- Bootstrap functionality is **Ansible-only**
- Password field is mandatory
- Snapshot policy naming follows strict alphanumeric constraints
- Object deletion requires both identifier and distinguished name specification
