# SDWAN: policy_groups

Policy Groups (List - Object)

Elements:
- name (required)
- description
- application_priority
- ngfw_security

## Attributes

- **name** (`string`) **(required)** - Name (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **description** (`string`) - Description (String)
- **application_priority** (`string`) - Application Priority (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **ngfw_security** (`string`) - Ngfw Security (String)
  - Pattern: `^[^&<>! "]{1,128}$`