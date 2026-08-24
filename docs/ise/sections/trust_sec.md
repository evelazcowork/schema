# ISE: trust_sec

Trust Sec (Object)

Elements:
- push_mode
- matrix_mode
- work_process_settings
- security_groups
- security_group_acls
- ip_sgt_mapping_groups
- ip_sgt_mappings
- matrix_entries
- matrices

## Attributes

- **push_mode** (`string`) - Push Mode (String)
- Default value: DISABLED
- Allowed values: AUTO, DISABLED
  - Allowed: `AUTO`, `DISABLED` | Default: `DISABLED`
- **matrix_mode** (`string`) - Matrix Mode (String)
- Default value: SINGLE_MATRIX
- Allowed values: SINGLE_MATRIX, MULTIPLE_MATRICES
  - Allowed: `SINGLE_MATRIX`, `MULTIPLE_MATRICES` | Default: `SINGLE_MATRIX`
- **work_process_settings** (`object`) - Work Process Settings (Object)

Elements:
- use_defcons
- enable_approval_workflow
  - **use_defcons** (`boolean`) - Use Defcons (Boolean)
- Default value: false
    - Default: `false`
  - **enable_approval_workflow** (`boolean`) - Enable Approval Workflow (Boolean)
- Default value: false
    - Default: `false`
- **security_groups** (`array`) - Security Groups (List - Object)

Elements:
- name (required)
- description
- propagate_to_apic
- value (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **propagate_to_apic** (`boolean`) - Propagate To APIC (Boolean)
- Default value: false
    - Default: `false`
  - **value** (`integer`) **(required)** - Value (Integer)
- Minimum value: -1
- Maximum value: 65519
    - Range: -1 - 65519
- **security_group_acls** (`array`) - Security Group ACLs (List - Object)

Elements:
- name (required)
- description
- ip_version
- acl_content (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **ip_version** (`string`) - IP Version (String)
- Default value: IPV4
- Allowed values: IPV4, IPV6, IP_AGNOSTIC
    - Allowed: `IPV4`, `IPV6`, `IP_AGNOSTIC` | Default: `IPV4`
  - **acl_content** (`string`) **(required)** - ACL Content (String)
- **ip_sgt_mapping_groups** (`array`) - IP SGT Mapping Groups (List - Object)

Elements:
- name (required)
- sgt (required)
- deploy_type
- deploy_to
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\. ]+$`
  - **sgt** (`string`) **(required)** - SGT (String)
  - **deploy_type** (`string`) - Deploy Type (String)
- Default value: ALL
- Allowed values: ALL, ND, NDG
    - Allowed: `ALL`, `ND`, `NDG` | Default: `ALL`
  - **deploy_to** (`string`) - Deploy To (String)
- **ip_sgt_mappings** (`array`) - IP SGT Mappings (List - Object)

Elements:
- name
- host_ip
- host_name
- sgt
- mapping_group
- deploy_type
- deploy_to
  - **name** (`string`) - Name (String)
  - **host_ip** (`string`) - Host IP (String)
- IPv4 or IPv6 address
  - **host_name** (`string`) - Host Name (String)
  - **sgt** (`string`) - SGT (String)
  - **mapping_group** (`string`) - Mapping Group (String)
  - **deploy_type** (`string`) - Deploy Type (String)
- Default value: ALL
- Allowed values: ALL, ND, NDG
    - Allowed: `ALL`, `ND`, `NDG` | Default: `ALL`
  - **deploy_to** (`string`) - Deploy To (String)
- **matrix_entries** (`array`) - Matrix Entries (List - Object)

Elements:
- source_sgt (required)
- destination_sgt (required)
- rule_status
- sgacl_nam...
  - **source_sgt** (`string`) **(required)** - Source SGT (String)
  - **destination_sgt** (`string`) **(required)** - Destination SGT (String)
  - **rule_status** (`string`) - Rule Status (String)
- Default value: ENABLED
- Allowed values: DISABLED, ENABLED, MONITOR
    - Allowed: `DISABLED`, `ENABLED`, `MONITOR` | Default: `ENABLED`
  - **sgacl_name** (`string`) **(required)** - Sgacl Name (String)
- **matrices** (`array`) - Matrices (List - Object)

Elements:
- name (required)
- description
- matrix_policy_type
- copy_policy_from
- matrix_ent...
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **matrix_policy_type** (`string`) - Matrix Policy Type (String)
- Default value: TRUSTSEC_POLICY
- Allowed values: TRUSTSEC_POLICY, TRAFFIC_STEERING_POLICY
    - Allowed: `TRUSTSEC_POLICY`, `TRAFFIC_STEERING_POLICY` | Default: `TRUSTSEC_POLICY`
  - **copy_policy_from** (`string`) - Copy Policy From (String)
  - **matrix_entries** (`array`) - Matrix Entries (List - Object)

Elements:
- source_sgt (required)
- destination_sgt (required)
- rule_status
- sgacl_nam...
    - **source_sgt** (`string`) **(required)** - Source SGT (String)
    - **destination_sgt** (`string`) **(required)** - Destination SGT (String)
    - **rule_status** (`string`) - Rule Status (String)
- Allowed values: DISABLED, ENABLED, MONITOR
      - Allowed: `DISABLED`, `ENABLED`, `MONITOR`
    - **sgacl_name** (`string`) **(required)** - Sgacl Name (String)