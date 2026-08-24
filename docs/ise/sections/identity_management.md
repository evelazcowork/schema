# ISE: identity_management

Identity Management (Object)

Elements:
- endpoints
- endpoint_custom_attributes
- endpoint_identity_groups
- user_identity_groups
- internal_users
- certificate_authentication_profiles
- active_directories
- identity_source_sequences

## Attributes

- **endpoints** (`array`) - Endpoints (List - Object)

Elements:
- mac (required)
- description
- identity_store
- identity_store_id
- endpoint_iden...
  - **mac** (`string`) **(required)** - MAC (String)
    - Pattern: `^([0-9A-Fa-f]{2}:){5}([0-9A-Fa-f]{2})$`
  - **description** (`string`) - Description (String)
  - **identity_store** (`string`) - Identity Store (String)
  - **identity_store_id** (`string`) - IDentity Store ID (String)
  - **endpoint_identity_group** (`string`) - Endpoint Identity Group (String)
  - **static_profile_assignment** (`boolean`) **(required)** - Static Profile Assignment (Boolean)
  - **static_profile_assignment_defined** (`boolean`) - Static Profile Assignment Defined (Boolean)
  - **static_group_assignment** (`boolean`) **(required)** - Static Group Assignment (Boolean)
  - **static_group_assignment_defined** (`boolean`) - Static Group Assignment Defined (Boolean)
  - **portal_user** (`string`) - Portal User (String)
  - **profile_name** (`string`) - Profile Name (String)
  - **mdm_attributes** (`object`) - Mdm Attributes (Object)

Elements:
- compliance_status
- encrypted
- enrolled
- imei
- jail_broken
- manufacturer
- mode...
    - **compliance_status** (`boolean`) - Compliance Status (Boolean)
    - **encrypted** (`boolean`) - Encrypted (Boolean)
    - **enrolled** (`boolean`) - Enrolled (Boolean)
    - **imei** (`string`) - Imei (String)
    - **jail_broken** (`boolean`) - Jail Broken (Boolean)
    - **manufacturer** (`string`) - Manufacturer (String)
    - **model** (`string`) - Model (String)
    - **os** (`string`) - Os (String)
    - **phone_number** (`string`) - Phone Number (String)
    - **pin_lock** (`boolean`) - Pin Lock (Boolean)
    - **reachable** (`boolean`) - Reachable (Boolean)
    - **serial** (`string`) - Serial (String)
    - **server_name** (`string`) - Server Name (String)
  - **custom_attributes** (`object`) - Custom Attributes (Object)
- Map (key-value pairs)
- **endpoint_custom_attributes** (`array`) - Endpoint Custom Attributes (List - Object)

Elements:
- name (required)
- type (required)
  - **name** (`string`) **(required)** - Name (String)
  - **type** (`string`) **(required)** - Type (String)
- Allowed values: Boolean, Date, Float, IP, Int, Long, String
    - Allowed: `Boolean`, `Date`, `Float`, `IP`, `Int`, `Long`, `String`
- **endpoint_identity_groups** (`array`) - Endpoint Identity Groups (List - Object)

Elements:
- name (required)
- description
- parent_group
- children
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **parent_group** (`string`) - Parent Group (String)
  - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_\-\. ]+$`
    - **description** (`string`) - Description (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[\w\d_\-\. ]+$`
      - **description** (`string`) - Description (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[\w\d_\-\. ]+$`
        - **description** (`string`) - Description (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[\w\d_\-\. ]+$`
          - **description** (`string`) - Description (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
            - **name** (`string`) **(required)** - Name (String)
              - Pattern: `^[\w\d_\-\. ]+$`
            - **description** (`string`) - Description (String)
- **user_identity_groups** (`array`) - User Identity Groups (List - Object)

Elements:
- name (required)
- description
- parent_group
- children
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\. \(\)]+$`
  - **description** (`string`) - Description (String)
  - **parent_group** (`string`) - Parent Group (String)
- Default value: NAC Group:NAC:IdentityGroups:User Identity Groups
    - Default: `NAC Group:NAC:IdentityGroups:User Identity Groups`
  - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_\-\. \(\)]+$`
    - **description** (`string`) - Description (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[\w\d_\-\. \(\)]+$`
      - **description** (`string`) - Description (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[\w\d_\-\. \(\)]+$`
        - **description** (`string`) - Description (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[\w\d_\-\. \(\)]+$`
          - **description** (`string`) - Description (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
            - **name** (`string`) **(required)** - Name (String)
              - Pattern: `^[\w\d_\-\. \(\)]+$`
            - **description** (`string`) - Description (String)
- **internal_users** (`array`) - Internal Users (List - Object)

Elements:
- name (required)
- description
- enabled
- email
- account_name_alias
- passw...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\. ]+$`
  - **description** (`string`) - Description (String)
  - **enabled** (`boolean`) - Enabled (Boolean)
- Default value: true
    - Default: `true`
  - **email** (`string`) - Email (String)
  - **account_name_alias** (`string`) - Account Name Alias (String)
  - **password** (`string`) - Password (String)
  - **enable_password** (`string`) - Enable Password (String)
  - **first_name** (`string`) - First Name (String)
  - **last_name** (`string`) - Last Name (String)
  - **change_password** (`boolean`) - Change Password (Boolean)
- Default value: true
    - Default: `true`
  - **user_identity_groups** (`array`) - User Identity Groups (List - String)
  - **password_never_expires** (`boolean`) - Password Never Expires (Boolean)
  - **password_id_store** (`string`) - Password ID Store (String)
- Default value: Internal Users
    - Default: `Internal Users`
  - **custom_attributes** (`object`) - Custom Attributes (Object)
- Map (key-value pairs)
- **certificate_authentication_profiles** (`array`) - Certificate Authentication Profiles (List - Object)

Elements:
- name (required)
- description
- allowed_as_user_name
- ...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **allowed_as_user_name** (`boolean`) - Allowed AS User Name (Boolean)
- Default value: false
    - Default: `false`
  - **match_mode** (`string`) - Match Mode (String)
- Default value: NEVER
- Allowed values: NEVER, RESOLVE_IDENTITY_AMBIGUITY, BINARY_COMPARISON
    - Allowed: `NEVER`, `RESOLVE_IDENTITY_AMBIGUITY`, `BINARY_COMPARISON` | Default: `NEVER`
  - **username_from** (`string`) - Username From (String)
- Default value: CERTIFICATE
- Allowed values: CERTIFICATE, UPN
    - Allowed: `CERTIFICATE`, `UPN` | Default: `CERTIFICATE`
  - **certificate_attribute_name** (`string`) - Certificate Attribute Name (String)
- Default value: SUBJECT_COMMON_NAME
- Allowed values: ALL_SUBJECT_AND_ALTERNATIVE_N...
    - Allowed: `ALL_SUBJECT_AND_ALTERNATIVE_NAMES`, `SUBJECT_COMMON_NAME`, `SUBJECT_ALTERNATIVE_NAME`, `SUBJECT_SERIAL_NUMBER`, `SUBJECT`, `SUBJECT_ALTERNATIVE_NAME_OTHER_NAME`, `SUBJECT_ALTERNATIVE_NAME_EMAIL`, `SUBJECT_ALTERNATIVE_NAME_DNS` | Default: `SUBJECT_COMMON_NAME`
  - **external_identity_store_name** (`string`) - External Identity Store Name (String)
- Default value: [not applicable]
    - Default: `[not applicable]`
- **active_directories** (`array`) - Active Directories (List - Object)

Elements:
- name (required)
- description
- domain (required)
- join_domain
- ad_sco...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **domain** (`string`) **(required)** - Domain (String)
  - **join_domain** (`boolean`) - Join Domain (Boolean)
- Default value: true
    - Default: `true`
  - **ad_scopes_names** (`string`) - Ad Scopes Names (String)
- Default value: Default_Scope
    - Default: `Default_Scope`
  - **ad_username** (`string`) - Ad Username (String)
  - **ad_password** (`string`) - Ad Password (String)
  - **enable_domain_allowed_list** (`boolean`) - Enable Domain Allowed List (Boolean)
- Default value: true
    - Default: `true`
  - **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- sid
- type
    - **name** (`string`) **(required)** - Name (String)
    - **sid** (`string`) - Sid (String)
    - **type** (`string`) - Type (String)
- Allowed values: BUILTIN, DOMAIN LOCAL, GLOBAL, UNIVERSAL
      - Allowed: `BUILTIN`, `DOMAIN LOCAL`, `GLOBAL`, `UNIVERSAL`
  - **attributes** (`array`) - Attributes (List - Object)

Elements:
- name (required)
- type (required)
- internal_name (required)
- default_value
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_\-\. ]+$`
    - **type** (`string`) **(required)** - Type (String)
- Allowed values: STRING, IP, BOOLEAN, INT, OCTET_STRING
      - Allowed: `STRING`, `IP`, `BOOLEAN`, `INT`, `OCTET_STRING`
    - **internal_name** (`string`) **(required)** - Internal Name (String)
    - **default_value** (`string`) - Default Value (String)
  - **rewrite_rules** (`array`) - Rewrite Rules (List - Object)

Elements:
- row_id (required)
- rewrite_match (required)
- rewrite_result (required)
    - **row_id** (`integer`) **(required)** - Row ID (Integer)
    - **rewrite_match** (`string`) **(required)** - Rewrite Match (String)
    - **rewrite_result** (`string`) **(required)** - Rewrite Result (String)
  - **enable_rewrites** (`boolean`) - Enable Rewrites (Boolean)
- Default value: false
    - Default: `false`
  - **enable_pass_change** (`boolean`) - Enable Pass Change (Boolean)
- Default value: true
    - Default: `true`
  - **enable_machine_auth** (`boolean`) - Enable Machine Auth (Boolean)
- Default value: true
    - Default: `true`
  - **enable_machine_access** (`boolean`) - Enable Machine Access (Boolean)
- Default value: true
    - Default: `true`
  - **enable_dialin_permission_check** (`boolean`) - Enable Dialin Permission Check (Boolean)
- Default value: false
    - Default: `false`
  - **plaintext_auth** (`boolean`) - Plaintext Auth (Boolean)
- Default value: false
    - Default: `false`
  - **aging_time** (`integer`) - Aging Time (Integer)
- Maximum value: 8760
    - Range: .. - 8760
  - **enable_callback_for_dialin_client** (`boolean`) - Enable Callback For Dialin Client (Boolean)
- Default value: false
    - Default: `false`
  - **identity_not_in_ad_behaviour** (`string`) - Identity Not In Ad Behaviour (String)
- Allowed values: REJECT, SEARCH_JOINED_FOREST, SEARCH_ALL
    - Allowed: `REJECT`, `SEARCH_JOINED_FOREST`, `SEARCH_ALL`
  - **unreachable_domains_behaviour** (`string`) - Unreachable Domains Behaviour (String)
- Allowed values: PROCEED, DROP
    - Allowed: `PROCEED`, `DROP`
  - **schema** (`string`) - Schema (String)
- Allowed values: ACTIVE_DIRECTORY, CUSTOM
    - Allowed: `ACTIVE_DIRECTORY`, `CUSTOM`
  - **first_name** (`string`) - First Name (String)
  - **department** (`string`) - Department (String)
  - **last_name** (`string`) - Last Name (String)
  - **organizational_unit** (`string`) - Organizational Unit (String)
  - **job_title** (`string`) - Job Title (String)
  - **locality** (`string`) - Locality (String)
  - **email** (`string`) - Email (String)
  - **state_or_province** (`string`) - State Or Province (String)
  - **telephone** (`string`) - Telephone (String)
  - **country** (`string`) - Country (String)
  - **street_address** (`string`) - Street Address (String)
  - **enable_failed_auth_protection** (`boolean`) - Enable Failed Auth Protection (Boolean)
- Default value: false
    - Default: `false`
  - **failed_auth_threshold** (`integer`) - Failed Auth Threshold (Integer)
- Default value: 5
- Minimum value: 1
    - Default: `5` | Range: 1 - ..
  - **auth_protection_type** (`string`) - Auth Protection Type (String)
- Allowed values: WIRELESS, WIRED, BOTH
    - Allowed: `WIRELESS`, `WIRED`, `BOTH`
- **identity_source_sequences** (`array`) - Identity Source Sequences (List - Object)

Elements:
- name (required)
- description
- certificate_authentication_profil...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\.]+$`
  - **description** (`string`) - Description (String)
  - **certificate_authentication_profile** (`string`) - Certificate Authentication Profile (String)
  - **break_on_store_fail** (`boolean`) **(required)** - Break On Store Fail (Boolean)
  - **identity_sources** (`array`) **(required)** - Identity Sources (List - String)