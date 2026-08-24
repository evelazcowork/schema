# ISE: network_resources

Network Resources (Object)

Elements:
- network_device_groups
- network_devices

## Attributes

- **network_device_groups** (`array`) - Network Device Groups (List - Object)

Elements:
- name (required)
- description
- path
- children
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **path** (`string`) - Path (String)
  - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
        - **name** (`string`) **(required)** - Name (String)
        - **description** (`string`) - Description (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
- children
          - **name** (`string`) **(required)** - Name (String)
          - **description** (`string`) - Description (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- name (required)
- description
            - **name** (`string`) **(required)** - Name (String)
            - **description** (`string`) - Description (String)
- **network_devices** (`array`) - Network Devices (List - Object)

Elements:
- name (required)
- description
- ips
- profile_name
- model_name
- software_...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d_\-\.]+$`
  - **description** (`string`) - Description (String)
  - **ips** (`array`) - IPs (List - Object)

Elements:
- ip (required)
- ip_exclude
- mask
    - **ip** (`string`) **(required)** - IP (String)
    - **ip_exclude** (`string`) - IP Exclude (String)
    - **mask** (`integer`) - Mask (Integer)
- Default value: 32
- Maximum value: 128
      - Default: `32` | Range: .. - 128
  - **profile_name** (`string`) - Profile Name (String)
- Default value: Cisco
    - Default: `Cisco`
  - **model_name** (`string`) - Model Name (String)
  - **software_version** (`string`) - Software Version (String)
  - **network_device_groups** (`array`) - Network Device Groups (List - String)
  - **authentication_network_protocol** (`string`) - Authentication Network Protocol (String)
- Allowed values: RADIUS, TACACS_PLUS
    - Allowed: `RADIUS`, `TACACS_PLUS`
  - **radius** (`object`) - Radius (Object)

Elements:
- shared_secret
- second_shared_secret
- coa_port
- dtls_required
- dtls_dns_name
- enable_ke...
    - **shared_secret** (`string`) - Shared Secret (String)
    - **second_shared_secret** (`string`) - Second Shared Secret (String)
    - **coa_port** (`integer`) - Coa Port (Integer)
- Default value: 1700
- Minimum value: 1
- Maximum value: 65535
      - Default: `1700` | Range: 1 - 65535
    - **dtls_required** (`boolean`) - Dtls Required (Boolean)
- Default value: false
      - Default: `false`
    - **dtls_dns_name** (`string`) - Dtls DNS Name (String)
    - **enable_key_wrap** (`boolean`) - Enable Key Wrap (Boolean)
- Default value: false
      - Default: `false`
    - **encryption_key** (`string`) - Encryption Key (String)
    - **encryption_key_format** (`string`) - Encryption Key Format (String)
- Default value: ASCII
- Allowed values: ASCII, HEXADECIMAL
      - Allowed: `ASCII`, `HEXADECIMAL` | Default: `ASCII`
    - **message_authenticator_code_key** (`string`) - Message Authenticator Code Key (String)
  - **tacacs** (`object`) - Tacacs (Object)

Elements:
- connect_mode_options
- shared_secret
    - **connect_mode_options** (`string`) - Connect Mode Options (String)
- Default value: OFF
- Allowed values: OFF, ON_LEGACY, ON_DRAFT_COMPLIANT
      - Allowed: `OFF`, `ON_LEGACY`, `ON_DRAFT_COMPLIANT` | Default: `OFF`
    - **shared_secret** (`string`) - Shared Secret (String)
  - **snmp** (`object`) - SNMP (Object)

Elements:
- link_trap_query
- mac_trap_query
- originating_policy_services_node
- polling_interval
- ro_c...
    - **link_trap_query** (`boolean`) - Link Trap Query (Boolean)
- Default value: true
      - Default: `true`
    - **mac_trap_query** (`boolean`) - MAC Trap Query (Boolean)
- Default value: true
      - Default: `true`
    - **originating_policy_services_node** (`string`) - Originating Policy Services Node (String)
    - **polling_interval** (`object`) - Polling Interval (Integer, Integer)
- Default value: 28800
      - Default: `28800`
    - **ro_community** (`string`) - Ro Community (String)
    - **version** (`string`) - Version (String)
- Allowed values: ONE, TWO_C, THREE
      - Allowed: `ONE`, `TWO_C`, `THREE`
    - **username** (`string`) - Username (String)
    - **security_level** (`string`) - Security Level (String)
- Allowed values: NO_AUTH, AUTH, PRIV
      - Allowed: `NO_AUTH`, `AUTH`, `PRIV`
    - **auth_protocol** (`string`) - Auth Protocol (String)
- Allowed values: MD5, SHA, SHA2
      - Allowed: `MD5`, `SHA`, `SHA2`
    - **auth_password** (`string`) - Auth Password (String)
    - **privacy_protocol** (`string`) - Privacy Protocol (String)
- Allowed values: DES, AES128, AES192, AES256, 3DES
      - Allowed: `DES`, `AES128`, `AES192`, `AES256`, `3DES`
    - **privacy_password** (`string`) - Privacy Password (String)
  - **trust_sec** (`object`) - Trust Sec (Object)

Elements:
- device_id
- device_password
- rest_api_username
- rest_api_password
- download_environme...
    - **device_id** (`string`) - Device ID (String)
    - **device_password** (`string`) - Device Password (String)
    - **rest_api_username** (`string`) - Rest Api Username (String)
    - **rest_api_password** (`string`) - Rest Api Password (String)
    - **download_environment_data_every_x_seconds** (`integer`) - Download Environment Data Every X Seconds (Integer)
- Default value: 86400
      - Default: `86400`
    - **download_peer_authorization_policy_every_x_seconds** (`integer`) - Download Peer Authorization Policy Every X Seconds (Integer)
- Default value: 86400
      - Default: `86400`
    - **re_authentication_every_x_seconds** (`integer`) - Re Authentication Every X Seconds (Integer)
- Default value: 86400
      - Default: `86400`
    - **download_sgacl_lists_every_x_seconds** (`integer`) - Download Sgacl Lists Every X Seconds (Integer)
- Default value: 86400
      - Default: `86400`
    - **other_sga_devices_to_trust_this_device** (`boolean`) - Other Sga Devices To Trust This Device (Boolean)
- Default value: true
      - Default: `true`
    - **send_configuration_to_device** (`boolean`) - Send Configuration To Device (Boolean)
- Default value: false
      - Default: `false`
    - **send_configuration_to_device_using** (`string`) - Send Configuration To Device Using (String)
- Default value: DISABLE_ALL
- Allowed values: ENABLE_USING_COA, ENABLE_USIN...
      - Allowed: `ENABLE_USING_COA`, `ENABLE_USING_CLI`, `DISABLE_ALL` | Default: `DISABLE_ALL`
    - **coa_source_host** (`string`) - Coa Source Host (String)
    - **include_when_deploying_sgt_updates** (`boolean`) - Include When Deploying SGT Updates (Boolean)
- Default value: false
      - Default: `false`
    - **exec_mode_username** (`string`) - Exec Mode Username (String)
    - **exec_mode_password** (`string`) - Exec Mode Password (String)
    - **enable_mode_password** (`string`) - Enable Mode Password (String)