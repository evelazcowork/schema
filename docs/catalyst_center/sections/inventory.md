# CATALYST_CENTER: inventory

Inventory (Object)

Elements:
- devices
- discovery
- tags

## Attributes

- **devices** (`array`) - Devices (List - Object)

Elements:
- name (required)
- fqdn_name
- type
- rf_profile
- device_ip
- pid
- serial_number
-...
  - **name** (`string`) **(required)** - Name (String)
  - **fqdn_name** (`string`) - FQDN Name (String)
  - **type** (`string`) - Type (String)
- Allowed values: AccessPoint
    - Allowed: `AccessPoint`
  - **rf_profile** (`string`) - Rf Profile (String)
  - **device_ip** (`string`) - Device IP (String)
- IPv4 or IPv6 address
  - **pid** (`object`) - Pid (String, Null)
  - **serial_number** (`object`) - Serial Number (String, Null)
  - **state** (`string`) **(required)** - State (String)
- Allowed values: INIT, PNP, PROVISION, REPROVISION, ASSIGN, MARK_FOR_REPLACEMENT
    - Allowed: `INIT`, `PNP`, `PROVISION`, `REPROVISION`, `ASSIGN`, `MARK_FOR_REPLACEMENT`
  - **device_role** (`string`) **(required)** - Device Role (String)
- Allowed values: ACCESS, CORE, DISTRIBUTION, BORDER ROUTER
    - Allowed: `ACCESS`, `CORE`, `DISTRIBUTION`, `BORDER ROUTER`
  - **site** (`string`) **(required)** - Site (String)
  - **fabric_site** (`string`) - Fabric Site (String)
  - **fabric_zone** (`string`) - Fabric Zone (String)
  - **fabric_roles** (`array`) - Fabric Roles (List - String)
  - **enable_wireless** (`boolean`) - Enable Wireless (Boolean)
  - **clean_up_config** (`boolean`) - Clean Up Config (Boolean)
  - **enable_rolling_ap_upgrade** (`boolean`) - Enable Rolling Ap Upgrade (Boolean)
  - **image_name** (`string`) - Image Name (String)
  - **image_id** (`string`) - Image ID (String)
  - **image_skip** (`boolean`) - Image Skip (Boolean)
  - **stack** (`object`) - Stack (Object)

Elements:
- top_of_stack_serial_number (required)
- cabling_scheme (required)
    - **top_of_stack_serial_number** (`string`) **(required)** - Top Of Stack Serial Number (String)
    - **cabling_scheme** (`string`) **(required)** - Cabling Scheme (String)
- Allowed values: 1A, 1B
      - Allowed: `1A`, `1B`
  - **ap_reboot_percentage** (`integer`) - Ap Reboot Percentage (Integer)
- Allowed values: 5, 15, 25
    - Allowed: `5`, `15`, `25`
  - **onboarding_template** (`object`) - Onboarding Template (Object)

Elements:
- name (required)
- variables
    - **name** (`string`) **(required)** - Name (String)
    - **variables** (`array`) - Variables (List - Object)

Elements:
- name (required)
- value (required)
      - **name** (`string`) **(required)** - Name (String)
      - **value** (`object`) **(required)** - Value (String, Array)
  - **dayn_templates** (`object`) - Dayn Templates (Object)

Elements:
- regular
- composite
- redeploy_template
    - **regular** (`array`) - Regular (List - Object)

Elements:
- name (required)
- variables
- redeploy_template
- copying_config
- force_push_templ...
      - **name** (`string`) **(required)** - Name (String)
      - **variables** (`array`) - Variables (List - Object)

Elements:
- name (required)
- value (required)
        - **name** (`string`) **(required)** - Name (String)
        - **value** (`object`) **(required)** - Value (String, Array)
      - **redeploy_template** (`string`) - Redeploy Template (String)
- Allowed values: ALWAYS, NEVER, ON_CHANGE
        - Allowed: `ALWAYS`, `NEVER`, `ON_CHANGE`
      - **copying_config** (`boolean`) - Copying Config (Boolean)
      - **force_push_template** (`boolean`) - Force Push Template (Boolean)
    - **composite** (`array`) - Composite (List - Object)

Elements:
- name (required)
- variables
- redeploy_template
- copying_config
- force_push_tem...
      - **name** (`string`) **(required)** - Name (String)
      - **variables** (`array`) - Variables (List - Object)

Elements:
- name (required)
- value (required)
- template_name (required)
        - **name** (`string`) **(required)** - Name (String)
        - **value** (`object`) **(required)** - Value (String, Array)
        - **template_name** (`string`) **(required)** - Template Name (String)
      - **redeploy_template** (`string`) - Redeploy Template (String)
- Allowed values: ALWAYS, NEVER, ON_CHANGE
        - Allowed: `ALWAYS`, `NEVER`, `ON_CHANGE`
      - **copying_config** (`boolean`) - Copying Config (Boolean)
      - **force_push_template** (`boolean`) - Force Push Template (Boolean)
    - **redeploy_template** (`string`) - Redeploy Template (String)
- Allowed values: ALWAYS, NEVER, ON_CHANGE
      - Allowed: `ALWAYS`, `NEVER`, `ON_CHANGE`
  - **primary_managed_ap_locations** (`array`) - Primary Managed Ap Locations (List - String)
  - **secondary_managed_ap_locations** (`array`) - Secondary Managed Ap Locations (List - String)
  - **port_assignments** (`array`) - Port Assignments (List - Object)

Elements:
- interface_name
- interfaces_range
- interface_description
- connected_devi...
    - **interface_name** (`string`) - Interface Name (String)
    - **interfaces_range** (`string`) - Interfaces Range (String)
      - Pattern: `^[A-Za-z]+\d+(/\d+)+-\d+(/\d+)+$`
    - **interface_description** (`string`) - Interface Description (String)
    - **connected_device_type** (`string`) **(required)** - Connected Device Type (String)
- Allowed values: USER_DEVICE, ACCESS_POINT, TRUNKING_DEVICE, AUTHENTICATOR_SWITCH, SUPPL...
      - Allowed: `USER_DEVICE`, `ACCESS_POINT`, `TRUNKING_DEVICE`, `AUTHENTICATOR_SWITCH`, `SUPPLICANT_BASED_EXTENDED_NODE`
    - **data_vlan_name** (`string`) - Data Vlan Name (String)
    - **voice_vlan_name** (`string`) - Voice Vlan Name (String)
    - **security_group_name** (`string`) - Security Group Name (String)
    - **authenticate_template_name** (`string`) - Authenticate Template Name (String)
- Allowed values: No Authentication, Open Authentication, Closed Authentication, Low...
      - Allowed: `No Authentication`, `Open Authentication`, `Closed Authentication`, `Low Impact`
  - **port_channels** (`array`) - Port Channels (List - Object)

Elements:
- id (required)
- connected_device_type (required)
- protocol
- description
- i...
    - **id** (`integer`) **(required)** - ID (Integer)
    - **connected_device_type** (`string`) **(required)** - Connected Device Type (String)
- Allowed values: TRUNK, EXTENDED_NODE
      - Allowed: `TRUNK`, `EXTENDED_NODE`
    - **protocol** (`string`) - Protocol (String)
- Allowed values: ON, LACP, PAGP
      - Allowed: `ON`, `LACP`, `PAGP`
    - **description** (`string`) - Description (String)
    - **interface_names** (`array`) **(required)** - Interface Names (List - String)
    - **native_vlan_id** (`integer`) - Native Vlan ID (Integer)
- Minimum value: 1
- Maximum value: 4094
      - Range: 1 - 4094
    - **allowed_vlan_ranges** (`string`) - Allowed Vlan Ranges (String)
  - **tags** (`array`) - Tags (List - String)
- **discovery** (`array`) - Discovery (List - Object)

Elements:
- name (required)
- type
- global_credential_list
- ip_address_list
- preferred_mgm...
  - **name** (`string`) **(required)** - Name (String)
  - **type** (`string`) - Type (String)
- Allowed values: Single, Range, Multi Range, CDP, LLDP, CIDR
    - Allowed: `Single`, `Range`, `Multi Range`, `CDP`, `LLDP`, `CIDR`
  - **global_credential_list** (`array`) - Global Credential List (List - String)
  - **ip_address_list** (`string`) - IP Address List (String)
  - **preferred_mgmt_ip_method** (`string`) - Preferred MGMT IP Method (String)
- Allowed values: UseLoopBack, None
    - Allowed: `UseLoopBack`, `None`
  - **protocol_order** (`string`) - Protocol Order (String)
  - **time_out** (`integer`) - Time Out (Integer)
  - **cdp_level** (`integer`) - CDP Level (Integer)
  - **lldp_level** (`integer`) - LLDP Level (Integer)
  - **enable_password_list** (`array`) - Enable Password List (List - String)
  - **ip_filter_list** (`array`) - IP Filter List (List - String)
  - **netconf_port** (`string`) - Netconf Port (String)
  - **retry** (`integer`) - Retry (Integer)
  - **user_name_list** (`array`) - User Name List (List - String)
- **tags** (`array`) - Tags (List - Object)

Elements:
- name (required)
- description
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)