# EXISTING: fmc

Fmc (Object)

Elements:
- domains
- smart_license
- name

## Attributes

- **domains** (`array`) - Domains (List - Object)

Elements:
- name (required)
- devices
- objects
- policies
- integrations
  - **name** (`string`) **(required)** - Name (String)
  - **devices** (`object`) - Devices (Object)

Elements:
- devices
- clusters
- ha_pairs
- chassis
- ftd_platform_settings
    - **devices** (`array`) - Devices (List - Object)

Elements:
- name (required)
- vrfs
- bgp_general_settings
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
      - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- ipv4_static_routes
- physical_interfaces
- etherchannel_interfaces
-...
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
        - **ipv4_static_routes** (`array`) - Ipv4 Static Routes (List - Object)

Elements:
- name
          - **name** (`string`) - Name (String)
            - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
        - **physical_interfaces** (`array`) - Physical Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
        - **etherchannel_interfaces** (`array`) - Etherchannel Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
        - **sub_interfaces** (`array`) - Sub Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
        - **loopback_interfaces** (`array`) - Loopback Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
        - **virtual_tunnel_interfaces** (`array`) - Virtual Tunnel Interfaces (List - Object)

Elements:
- name (required)
          - **name** (`string`) **(required)** - Name (String)
      - **bgp_general_settings** (`array`) - BGP General Settings (List - Object)

Elements:
- as_number (required)
        - **as_number** (`string`) **(required)** - AS Number (String)
          - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
    - **clusters** (`array`) - Clusters (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
    - **ha_pairs** (`array`) - Ha Pairs (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
    - **chassis** (`array`) - Chassis (List - Object)

Elements:
- name (required)
- physical_interfaces
- sub_interfaces
- etherchannel_interfaces
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
      - **physical_interfaces** (`array`) - Physical Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **sub_interfaces** (`array`) - Sub Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **etherchannel_interfaces** (`array`) - Etherchannel Interfaces (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
    - **ftd_platform_settings** (`array`) - Ftd Platform Settings (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
  - **objects** (`object`) - Objects (Object)

Elements:
- applications
- application_filters
- application_filter_conditions
- hosts
- networks
- ra...
    - **applications** (`array`) - Applications (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **application_filters** (`array`) - Application Filters (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **application_filter_conditions** (`object`) - Application Filter Conditions (Object)

Elements:
- types
- tags
- risks
- categories
- business_relevances
      - **types** (`array`) - Types (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **tags** (`array`) - Tags (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **risks** (`array`) - Risks (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **categories** (`array`) - Categories (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
      - **business_relevances** (`array`) - Business Relevances (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **networks** (`array`) - Networks (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **network_groups** (`array`) - Network Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **urls** (`array`) - URLs (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **url_groups** (`array`) - Url Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **ports** (`array`) - Ports (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **icmpv4s** (`array`) - Icmpv4S (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,128}$`
    - **icmpv6s** (`array`) - Icmpv6S (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,128}$`
    - **port_groups** (`array`) - Port Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **fqdns** (`array`) - Fqdns (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **fqdn_groups** (`array`) - FQDN Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **dynamic_objects** (`array`) - Dynamic Objects (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **sgts** (`array`) - SGTs (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **security_zones** (`array`) - Security Zones (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **standard_access_lists** (`array`) - Standard Access Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **extended_access_lists** (`array`) - Extended Access Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **variable_sets** (`array`) - Variable Sets (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **bfd_templates** (`array`) - BFD Templates (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **file_types** (`array`) - File Types (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **file_categories** (`array`) - File Categories (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ipv4_address_pools** (`array`) - Ipv4 Address Pools (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ipv6_address_pools** (`array`) - IPv6 Address Pools (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ise_sgts** (`array`) - ISE SGTs (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **endpoint_device_types** (`array`) - Endpoint Device Types (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **tunnel_zones** (`array`) - Tunnel Zones (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **interface_groups** (`array`) - Interface Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+-]{1,64}$`
    - **resource_profiles** (`array`) - Resource Profiles (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **as_paths** (`array`) - AS Paths (List - Object)

Elements:
- name (required)
      - **name** (`integer`) **(required)** - Name (Integer)
- Minimum value: 1
- Maximum value: 500
        - Range: 1 - 500
    - **ipv4_prefix_lists** (`array`) - Ipv4 Prefix Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **standard_community_lists** (`array`) - Standard Community Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **expanded_community_lists** (`array`) - Expanded Community Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **extended_community_lists** (`array`) - Extended Community Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **policy_lists** (`array`) - Policy Lists (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **countries** (`array`) - Countries (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **continents** (`array`) - Continents (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **geolocations** (`array`) - Geolocations (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **service_accesses** (`array`) - Service Accesses (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ikev1_ipsec_proposals** (`array`) - Ikev1 Ipsec Proposals (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ikev1_policies** (`array`) - Ikev1 Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ikev2_ipsec_proposals** (`array`) - Ikev2 Ipsec Proposals (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **ikev2_policies** (`array`) - Ikev2 Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **trusted_certificate_authorities** (`array`) - Trusted Certificate Authorities (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **internal_certificate_authorities** (`array`) - Internal Certificate Authorities (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **internal_certificates** (`array`) - Internal Certificates (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **external_certificates** (`array`) - External Certificates (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **certificate_maps** (`array`) - Certificate Maps (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **dns_server_groups** (`array`) - DNS Server Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **radius_server_groups** (`array`) - Radius Server Groups (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **single_sign_on_servers** (`array`) - Single Sign On Servers (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_images** (`array`) - Secure Client Images (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_profiles** (`array`) - Secure Client Profiles (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_posture_packages** (`array`) - Secure Client Posture Packages (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_external_browser_packages** (`array`) - Secure Client External Browser Packages (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_customizations** (`array`) - Secure Client Customizations (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **secure_client_custom_attributes** (`array`) - Secure Client Custom Attributes (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **group_policies** (`array`) - Group Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
  - **policies** (`object`) - Policies (Object)

Elements:
- alerts
- access_control_policies
- ftd_nat_policies
- intrusion_policies
- file_policies
...
    - **alerts** (`object`) - Alerts (Object)

Elements:
- syslogs
- snmps
      - **syslogs** (`array`) - Syslogs (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
      - **snmps** (`array`) - Snmps (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
    - **access_control_policies** (`array`) - Access Control Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_ -]{1,64}$`
    - **ftd_nat_policies** (`array`) - Ftd Nat Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_ -]{1,64}$`
    - **intrusion_policies** (`array`) - Intrusion Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 50
        - Length: 1 - 50
    - **file_policies** (`array`) - File Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
    - **prefilter_policies** (`array`) - Prefilter Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 50
        - Length: 1 - 50
    - **network_analysis_policies** (`array`) - Network Analysis Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 50
        - Length: 1 - 50
    - **health_policies** (`array`) - Health Policies (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.+ -]{1,64}$`
  - **integrations** (`object`) - Integrations (Object)

Elements:
- ad_ldap_realms
- local_realms
    - **ad_ldap_realms** (`array`) - Ad Ldap Realms (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
    - **local_realms** (`array`) - Local Realms (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
- **smart_license** (`string`) - Smart License (String)
- Maximum length: 255
  - Length: 0 - 255
- **name** (`string`) - Name (String)