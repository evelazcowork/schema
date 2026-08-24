# SDWAN: edge_device_templates

Edge Device Templates (List - Object)

Elements:
- name (required)
- description (required)
- device_model (required)
- system_template (required)
- logging_template (required)
- ntp_template
- aaa_template
- bfd_template (required)
- omp_template (required)
- security_template (required)
- vpn_0_template (required)
- vpn_512_template (required)
- vpn_service_templates
- cellular_controller_templates
- global_settings_template (required)
- banner_template
- snmp_template
- cli_template
- localized_policy
- security_policy
- switchport_templates
- thousandeyes_template

## Attributes

- **name** (`string`) **(required)** - Name (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **description** (`string`) **(required)** - Description (String)
- **device_model** (`string`) **(required)** - Device Model (String)
- Allowed values: ASR-1001-HX, ASR-1001-X, ASR-1002-HX, ASR-1002-X, ASR-1006-X, C1101-4P, C1101-4P...
  - Allowed: `ASR-1001-HX`, `ASR-1001-X`, `ASR-1002-HX`, `ASR-1002-X`, `ASR-1006-X`, `C1101-4P`, `C1101-4PLTEP`, `C1101-4PLTEPW`, `C1109-2PLTEGB`, `C1109-2PLTEUS`, `C1109-2PLTEVZ`, `C1109-4PLTE2P`, `C1109-4PLTE2PW`, `C1111-4P`, `C1111-4PLTEEA`, `... +94 more`
- **system_template** (`string`) **(required)** - System Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **logging_template** (`string`) **(required)** - Logging Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **ntp_template** (`string`) - NTP Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **aaa_template** (`string`) - AAA Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **bfd_template** (`string`) **(required)** - BFD Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **omp_template** (`string`) **(required)** - Omp Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **security_template** (`string`) **(required)** - Security Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **vpn_0_template** (`object`) **(required)** - VPN 0 Template (Object)

Elements:
- name (required)
- bgp_template
- ethernet_interface_templates
- ipsec_interface_tem...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **bgp_template** (`string`) - BGP Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **ethernet_interface_templates** (`array`) - Ethernet Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **ipsec_interface_templates** (`array`) - Ipsec Interface Templates (List - Object)

Elements:
- name (required)
- dhcp_server_template
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
    - **dhcp_server_template** (`string`) - DHCP Server Template (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **svi_interface_templates** (`array`) - SVI Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **gre_interface_templates** (`array`) - Gre Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **cellular_interface_templates** (`array`) - Cellular Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **ospf_template** (`string`) - OSPF Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **secure_internet_gateway_template** (`string`) - Secure Internet Gateway Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **sig_credentials_template** (`string`) - Sig Credentials Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
- **vpn_512_template** (`object`) **(required)** - VPN 512 Template (Object)

Elements:
- name (required)
- ethernet_interface_templates
- svi_interface_templates
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **ethernet_interface_templates** (`array`) - Ethernet Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **svi_interface_templates** (`array`) - SVI Interface Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
- **vpn_service_templates** (`array`) - VPN Service Templates (List - Object)

Elements:
- name (required)
- bgp_template
- ethernet_interface_templates
- igmp_...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **bgp_template** (`string`) - BGP Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **ethernet_interface_templates** (`array`) - Ethernet Interface Templates (List - Object)

Elements:
- name (required)
- dhcp_server_template
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
    - **dhcp_server_template** (`string`) - DHCP Server Template (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **igmp_template** (`string`) - IGMP Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **ipsec_interface_templates** (`array`) - Ipsec Interface Templates (List - Object)

Elements:
- name (required)
- dhcp_server_template
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
    - **dhcp_server_template** (`string`) - DHCP Server Template (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
  - **multicast_template** (`string`) - Multicast Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **ospf_template** (`string`) - OSPF Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **pim_template** (`string`) - Pim Template (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **svi_interface_templates** (`array`) - SVI Interface Templates (List - Object)

Elements:
- name (required)
- dhcp_server_template
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
    - **dhcp_server_template** (`string`) - DHCP Server Template (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
- **cellular_controller_templates** (`array`) - Cellular Controller Templates (List - Object)

Elements:
- name (required)
- cellular_profile_templates
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **cellular_profile_templates** (`array`) - Cellular Profile Templates (List - Object)

Elements:
- name (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^<>!&" ]{1,128}$`
- **global_settings_template** (`string`) **(required)** - Global Settings Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **banner_template** (`string`) - Banner Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **snmp_template** (`string`) - SNMP Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **cli_template** (`string`) - CLI Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **localized_policy** (`string`) - Localized Policy (String)
  - Pattern: `^[^<>!&" ]{1,128}$`
- **security_policy** (`object`) - Security Policy (Object)

Elements:
- name (required)
- container_profile
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
  - **container_profile** (`string`) - Container Profile (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
- **switchport_templates** (`array`) - Switchport Templates (List - Object)

Elements:
- name (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[^<>!&" ]{1,128}$`
- **thousandeyes_template** (`string`) - Thousandeyes Template (String)
  - Pattern: `^[^<>!&" ]{1,128}$`