# SDWAN: configuration_groups

Configuration Groups (List - Object)

Elements:
- name (required)
- description
- cli_profile
- device_tags
- other_profile
- policy_object_profile
- service_profile
- system_profile (required)
- transport_profile (required)

## Attributes

- **name** (`string`) **(required)** - Name (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **description** (`string`) - Description (String)
- **cli_profile** (`string`) - CLI Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **device_tags** (`array`) - Device Tags (List - Object)

Elements:
- name (required)
- features
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^&<>! "]{1,128}$`
  - **features** (`array`) - Features (List - String)
- **other_profile** (`string`) - Other Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **policy_object_profile** (`string`) - Policy Object Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **service_profile** (`string`) - Service Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **system_profile** (`string`) **(required)** - System Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`
- **transport_profile** (`string`) **(required)** - Transport Profile (String)
  - Pattern: `^[^&<>! "]{1,128}$`