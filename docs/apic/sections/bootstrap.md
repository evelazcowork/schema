# APIC: bootstrap

Bootstrap (Object)

Elements:
- admin_username
- admin_password (required)
- snapshot_policy
- objects_to_delete

## Attributes

- **admin_username** (`string`) - Admin Username (String)
- **admin_password** (`string`) **(required)** - Admin Password (String)
- **snapshot_policy** (`string`) - Snapshot Policy (String)
  - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **objects_to_delete** (`array`) - Objects To Delete (List - Object)

Elements:
- name (required)
- dn (required)
  - **name** (`string`) **(required)** - Name (String)
  - **dn** (`string`) **(required)** - Dn (String)
    - Pattern: `^[a-zA-Z0-9_.:\-\/]{1,256}$`