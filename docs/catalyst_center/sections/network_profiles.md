# CATALYST_CENTER: network_profiles

Network Profiles (Object)

Elements:
- switching
- wireless

## Attributes

- **switching** (`array`) - Switching (List - Object)

Elements:
- name (required)
- sites
- dayn_templates
- onboarding_templates
  - **name** (`string`) **(required)** - Name (String)
  - **sites** (`array`) - Sites (List - String)
  - **dayn_templates** (`array`) - Dayn Templates (List - String)
  - **onboarding_templates** (`array`) - Onboarding Templates (List - String)
- **wireless** (`array`) - Wireless (List - Object)

Elements:
- name (required)
- sites
- ssid_details
- feature_templates
- additional_interfaces...
  - **name** (`string`) **(required)** - Name (String)
  - **sites** (`array`) - Sites (List - String)
  - **ssid_details** (`array`) - Ssid Details (List - Object)

Elements:
- name
- enable_fabric
- enable_flex_connect
- local_to_vlan
- wlan_profile_name...
    - **name** (`string`) - Name (String)
    - **enable_fabric** (`boolean`) - Enable Fabric (Boolean)
    - **enable_flex_connect** (`boolean`) - Enable Flex Connect (Boolean)
    - **local_to_vlan** (`integer`) - Local To Vlan (Integer)
    - **wlan_profile_name** (`string`) - Wlan Profile Name (String)
    - **interface_name** (`string`) - Interface Name (String)
- Default value: management
      - Default: `management`
    - **dot11be_profile_name** (`string`) - Dot11Be Profile Name (String)
    - **anchor_group_name** (`string`) - Anchor Group Name (String)
    - **vlan_group_name** (`string`) - Vlan Group Name (String)
  - **feature_templates** (`array`) - Feature Templates (List - String)
  - **additional_interfaces** (`array`) - Additional Interfaces (List - String)
  - **ap_zones** (`array`) - Ap Zones (List - Object)

Elements:
- name (required)
- rf_profile_name (required)
- ssids (required)
    - **name** (`string`) **(required)** - Name (String)
    - **rf_profile_name** (`string`) **(required)** - Rf Profile Name (String)
    - **ssids** (`array`) **(required)** - Ssids (List - String)
  - **site_tags** (`array`) - Site Tags (List - Object)

Elements:
- name (required)
- ap_profile_name (required)
- flex_profile_name
- sites (require...
    - **name** (`string`) **(required)** - Name (String)
    - **ap_profile_name** (`string`) **(required)** - Ap Profile Name (String)
    - **flex_profile_name** (`string`) - Flex Profile Name (String)
- Default value: default-flex-profile
      - Default: `default-flex-profile`
    - **sites** (`array`) **(required)** - Sites (List - String)
  - **policy_tags** (`array`) - Policy Tags (List - Object)

Elements:
- name (required)
- ap_zones
- sites (required)
    - **name** (`string`) **(required)** - Name (String)
    - **ap_zones** (`array`) - Ap Zones (List - String)
    - **sites** (`array`) **(required)** - Sites (List - String)