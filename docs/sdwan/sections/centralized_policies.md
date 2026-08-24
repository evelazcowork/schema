# SDWAN: centralized_policies

Centralized Policies (Object)

Elements:
- definitions
- feature_policies
- activated_policy

## Attributes

- **definitions** (`object`) - Definitions (Object)

Elements:
- control_policy
- data_policy
  - **control_policy** (`object`) - Control Policy (Object)

Elements:
- hub_and_spoke_topology
- mesh_topology
- custom_control_topology
- vpn_membership
    - **hub_and_spoke_topology** (`array`) - Hub And Spoke Topology (List - Object)

Elements:
- name (required)
- description (required)
- vpn_list (required)
- hub...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **vpn_list** (`string`) **(required)** - VPN List (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **hub_and_spoke_sites** (`array`) **(required)** - Hub And Spoke Sites (List - Object)

Elements:
- name (required)
- equal_preference
- advertise_tloc
- tloc_list
- spoke...
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
        - **equal_preference** (`boolean`) - Equal Preference (Boolean)
        - **advertise_tloc** (`boolean`) - Advertise Tloc (Boolean)
        - **tloc_list** (`string`) - Tloc List (String)
          - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
        - **spokes** (`array`) **(required)** - Spokes (List - Object)

Elements:
- site_list (required)
- hubs (required)
          - **site_list** (`string`) **(required)** - Site List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **hubs** (`array`) **(required)** - Hubs (List - Object)

Elements:
- site_list (required)
- ipv4_prefix_lists
- ipv6_prefix_lists
            - **site_list** (`string`) **(required)** - Site List (String)
              - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
            - **ipv4_prefix_lists** (`array`) - Ipv4 Prefix Lists (List - String)
            - **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - String)
    - **mesh_topology** (`array`) - Mesh Topology (List - Object)

Elements:
- name (required)
- description (required)
- vpn_list (required)
- mesh_groups ...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **vpn_list** (`string`) **(required)** - VPN List (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **mesh_groups** (`array`) **(required)** - Mesh Groups (List - Object)

Elements:
- name (required)
- site_lists
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
        - **site_lists** (`array`) - Site Lists (List - String)
    - **custom_control_topology** (`array`) - Custom Control Topology (List - Object)

Elements:
- name (required)
- description (required)
- default_action_type (req...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **default_action_type** (`string`) **(required)** - Default Action Type (String)
- Allowed values: accept, reject
        - Allowed: `accept`, `reject`
      - **sequences** (`array`) **(required)** - Sequences (List - Object)

Elements:
- base_action (required)
- id (required)
- name (required)
- ip_type
- type (requir...
        - **base_action** (`string`) **(required)** - Base Action (String)
- Allowed values: accept, reject
          - Allowed: `accept`, `reject`
        - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 65534
          - Range: 1 - 65534
        - **name** (`string`) **(required)** - Name (String)
        - **ip_type** (`string`) - IP Type (String)
- Default value: ipv4
- Allowed values: ipv4, ipv6, all
          - Allowed: `ipv4`, `ipv6`, `all` | Default: `ipv4`
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: tloc, route
          - Allowed: `tloc`, `route`
        - **match_criterias** (`object`) - Match Criterias (Object)

Elements:
- carrier
- color_list
- domain_id
- group_id
- omp_tag
- originator
- preference
- ...
          - **carrier** (`string`) - Carrier (String)
- Allowed values: default, carrier1, carrier2, carrier3, carrier4, carrier5, carrier6, carrier7, carrie...
            - Allowed: `default`, `carrier1`, `carrier2`, `carrier3`, `carrier4`, `carrier5`, `carrier6`, `carrier7`, `carrier8`
          - **color_list** (`string`) - Color List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **domain_id** (`integer`) - Domain ID (Integer)
- Minimum value: 1
- Maximum value: 4294967295
            - Range: 1 - 4294967295
          - **group_id** (`integer`) - Group ID (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **omp_tag** (`integer`) - Omp Tag (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **originator** (`string`) - Originator (String)
- IPv4 or IPv6 address
          - **preference** (`integer`) - Preference (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **site_list** (`string`) - Site List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **site_id** (`integer`) - Site ID (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **region_list** (`string`) - Region List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **region_id** (`integer`) - Region ID (Integer)
- Maximum value: 63
            - Range: .. - 63
          - **role** (`string`) - Role (String)
- Allowed values: border-router, edge-router
            - Allowed: `border-router`, `edge-router`
          - **tloc_list** (`string`) - Tloc List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **tloc** (`object`) - Tloc (Object)

Elements:
- ip (required)
- color (required)
- encap (required)
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
            - **color** (`string`) **(required)** - Color (String)
- Allowed values: default, mpls, metro-ethernet, biz-internet, public-internet, lte, 3g, red, green, blue...
              - Allowed: `default`, `mpls`, `metro-ethernet`, `biz-internet`, `public-internet`, `lte`, `3g`, `red`, `green`, `blue`, `gold`, `silver`, `bronze`, `custom1`, `custom2`, `... +7 more`
            - **encap** (`string`) **(required)** - Encap (String)
- Allowed values: ipsec, gre
              - Allowed: `ipsec`, `gre`
          - **community_list** (`string`) - Community List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **expanded_community_list** (`string`) - Expanded Community List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **origin** (`string`) - Origin (String)
- Allowed values: aggregrate, bgp, bgp-external, bgp-internal, connected, eigrp, ospf, ospf-inter-area, ...
            - Allowed: `aggregrate`, `bgp`, `bgp-external`, `bgp-internal`, `connected`, `eigrp`, `ospf`, `ospf-inter-area`, `ospf-intra-area`, `ospf-external1`, `ospf-external2`, `rip`, `static`, `eigrp-summary`, `eigrp-internal`, `... +7 more`
          - **path_type** (`string`) - Path Type (String)
- Allowed values: hierarchical-path, direct-path, transport-gateway-path
            - Allowed: `hierarchical-path`, `direct-path`, `transport-gateway-path`
          - **vpn_list** (`string`) - VPN List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **vpn** (`integer`) - VPN (Integer)
- Maximum value: 65536
            - Range: .. - 65536
          - **ipv4_prefix_list** (`string`) - Ipv4 Prefix List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
        - **actions** (`object`) - Actions (Object)

Elements:
- omp_tag
- preference
- affinity
- community
- community_additive
- tloc
- tloc_list
- tloc...
          - **omp_tag** (`integer`) - Omp Tag (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **preference** (`integer`) - Preference (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
          - **affinity** (`integer`) - Affinity (Integer)
- Maximum value: 63
            - Range: .. - 63
          - **community** (`object`) - Community (String, String)
          - **community_additive** (`boolean`) - Community Additive (Boolean)
          - **tloc** (`object`) - Tloc (Object)

Elements:
- ip (required)
- color (required)
- encap (required)
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
            - **color** (`string`) **(required)** - Color (String)
- Allowed values: default, mpls, metro-ethernet, biz-internet, public-internet, lte, 3g, red, green, blue...
              - Allowed: `default`, `mpls`, `metro-ethernet`, `biz-internet`, `public-internet`, `lte`, `3g`, `red`, `green`, `blue`, `gold`, `silver`, `bronze`, `custom1`, `custom2`, `... +7 more`
            - **encap** (`string`) **(required)** - Encap (String)
- Allowed values: ipsec, gre
              - Allowed: `ipsec`, `gre`
          - **tloc_list** (`string`) - Tloc List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **tloc_action** (`string`) - Tloc Action (String)
- Allowed values: strict, primary, backup, ecmp
            - Allowed: `strict`, `primary`, `backup`, `ecmp`
          - **service** (`object`) - Service (Object)

Elements:
- type (required)
- vpn (required)
- tloc
- tloc_list
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: IDP, IDS, FW, netsvc1, netsvc2, netsvc3, netsvc4, netsvc5, appqoe
              - Allowed: `IDP`, `IDS`, `FW`, `netsvc1`, `netsvc2`, `netsvc3`, `netsvc4`, `netsvc5`, `appqoe`
            - **vpn** (`integer`) **(required)** - VPN (Integer)
- Maximum value: 65530
              - Range: .. - 65530
            - **tloc** (`object`) - Tloc (Object)

Elements:
- ip (required)
- color (required)
- encap (required)
            - **tloc_list** (`string`) - Tloc List (String)
              - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **export_to_vpn_list** (`string`) - Export To VPN List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
    - **vpn_membership** (`array`) - VPN Membership (List - Object)

Elements:
- name (required)
- description (required)
- groups (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **groups** (`array`) **(required)** - Groups (List - Object)

Elements:
- site_list (required)
- vpn_lists (required)
        - **site_list** (`string`) **(required)** - Site List (String)
          - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
        - **vpn_lists** (`array`) **(required)** - VPN Lists (List - String)
  - **data_policy** (`object`) - Data Policy (Object)

Elements:
- application_aware_routing
- traffic_data
- cflowd
    - **application_aware_routing** (`array`) - Application Aware Routing (List - Object)

Elements:
- name (required)
- description (required)
- default_action_sla_cla...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **default_action_sla_class_list** (`string`) - Default Action Sla Class List (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **sequences** (`array`) **(required)** - Sequences (List - Object)

Elements:
- id (required)
- name (required)
- ip_type
- type
- match_criterias
- actions
        - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 65534
          - Range: 1 - 65534
        - **name** (`string`) **(required)** - Name (String)
        - **ip_type** (`string`) - IP Type (String)
- Default value: ipv4
- Allowed values: ipv4, ipv6, all
          - Allowed: `ipv4`, `ipv6`, `all` | Default: `ipv4`
        - **type** (`string`) - Type (String)
- Default value: app_route
          - Default: `app_route`
        - **match_criterias** (`object`) - Match Criterias (Object)

Elements:
- application_list
- cloud_saas_application_list
- dns_application_list
- dns
- dscp...
          - **application_list** (`string`) - Application List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **cloud_saas_application_list** (`string`) - Cloud Saas Application List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **dns_application_list** (`string`) - DNS Application List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **dns** (`string`) - DNS (String)
- Allowed values: request, response
            - Allowed: `request`, `response`
          - **dscp** (`object`) - DSCP (Integer, String)
          - **plp** (`string`) - Plp (String)
- Allowed values: low, high
            - Allowed: `low`, `high`
          - **protocols** (`array`) - Protocols (List - Integer)
          - **source_data_prefix_list** (`string`) - Source Data Prefix List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **source_data_prefix** (`string`) - Source Data Prefix (String)
          - **source_ports** (`array`) - Source Ports (List - Integer)
          - **source_port_ranges** (`array`) - Source Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **destination_data_prefix_list** (`string`) - Destination Data Prefix List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **destination_data_prefix** (`string`) - Destination Data Prefix (String)
          - **destination_ports** (`array`) - Destination Ports (List - Integer)
          - **destination_port_ranges** (`array`) - Destination Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **traffic_to** (`string`) - Traffic To (String)
- Allowed values: access, core, service
            - Allowed: `access`, `core`, `service`
          - **destination_region** (`string`) - Destination Region (String)
- Allowed values: primary-region, secondary-region, other-region
            - Allowed: `primary-region`, `secondary-region`, `other-region`
        - **actions** (`object`) - Actions (Object)

Elements:
- counter_name
- log
- backup_sla_preferred_colors
- cloud_sla
- sla_class_list
          - **counter_name** (`string`) - Counter Name (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,20}$`
          - **log** (`boolean`) - Log (Boolean)
          - **backup_sla_preferred_colors** (`array`) - Backup Sla Preferred Colors (List - String)
          - **cloud_sla** (`boolean`) - Cloud Sla (Boolean)
          - **sla_class_list** (`object`) - Sla Class List (Object)

Elements:
- sla_class_list (required)
- preferred_colors
- preferred_color_group
- when_sla_not...
            - **sla_class_list** (`string`) **(required)** - Sla Class List (String)
              - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
            - **preferred_colors** (`array`) - Preferred Colors (List - String)
            - **preferred_color_group** (`string`) - Preferred Color Group (String)
              - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
            - **when_sla_not_met** (`string`) - When Sla Not Met (String)
- Allowed values: strict_drop, fallback_to_best_path, load_balance
              - Allowed: `strict_drop`, `fallback_to_best_path`, `load_balance`
    - **traffic_data** (`array`) - Traffic Data (List - Object)

Elements:
- name (required)
- description (required)
- default_action_type (required)
- se...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **default_action_type** (`string`) **(required)** - Default Action Type (String)
- Allowed values: accept, drop
        - Allowed: `accept`, `drop`
      - **sequences** (`array`) - Sequences (List - Object)

Elements:
- base_action (required)
- id (required)
- name (required)
- ip_type
- type
- match...
        - **base_action** (`string`) **(required)** - Base Action (String)
- Allowed values: accept, drop
          - Allowed: `accept`, `drop`
        - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 65534
          - Range: 1 - 65534
        - **name** (`string`) **(required)** - Name (String)
        - **ip_type** (`string`) - IP Type (String)
- Default value: ipv4
- Allowed values: ipv4, ipv6, all
          - Allowed: `ipv4`, `ipv6`, `all` | Default: `ipv4`
        - **type** (`string`) - Type (String)
- Default value: custom
- Allowed values: custom, service_chaining, qos, application_firewall, traffic_eng...
          - Allowed: `custom`, `service_chaining`, `qos`, `application_firewall`, `traffic_engineering` | Default: `custom`
        - **match_criterias** (`object`) - Match Criterias (Object)

Elements:
- application_list
- dns_application_list
- dns
- dscp
- packet_length
- plp
- proto...
          - **application_list** (`string`) - Application List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **dns_application_list** (`string`) - DNS Application List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **dns** (`string`) - DNS (String)
- Allowed values: request, response
            - Allowed: `request`, `response`
          - **dscp** (`object`) - DSCP (Integer, String)
          - **packet_length** (`integer`) - Packet Length (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **plp** (`string`) - Plp (String)
- Allowed values: low, high
            - Allowed: `low`, `high`
          - **protocols** (`array`) - Protocols (List - Integer)
          - **source_data_prefix_list** (`string`) - Source Data Prefix List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **source_data_prefix** (`string`) - Source Data Prefix (String)
          - **source_ports** (`array`) - Source Ports (List - Integer)
          - **source_port_ranges** (`array`) - Source Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **destination_data_prefix_list** (`string`) - Destination Data Prefix List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **destination_data_prefix** (`string`) - Destination Data Prefix (String)
          - **destination_ports** (`array`) - Destination Ports (List - Integer)
          - **destination_port_ranges** (`array`) - Destination Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **tcp** (`string`) - Tcp (String)
- Allowed values: syn
            - Allowed: `syn`
          - **traffic_to** (`string`) - Traffic To (String)
- Allowed values: access, core, service
            - Allowed: `access`, `core`, `service`
          - **destination_region** (`string`) - Destination Region (String)
- Allowed values: primary-region, secondary-region, other-region
            - Allowed: `primary-region`, `secondary-region`, `other-region`
        - **actions** (`object`) - Actions (Object)

Elements:
- counter_name
- log
- cflowd
- sig
- redirect_dns
- loss_correction
- nat_pool
- nat_vpn
- ...
          - **counter_name** (`string`) - Counter Name (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,20}$`
          - **log** (`boolean`) - Log (Boolean)
          - **cflowd** (`integer`) - Cflowd (Integer)
- Allowed values: True
            - Allowed: `True`
          - **sig** (`object`) - Sig (Object)

Elements:
- enabled (required)
- fallback_to_routing
            - **enabled** (`integer`) **(required)** - Enabled (Integer)
- Allowed values: True
              - Allowed: `True`
            - **fallback_to_routing** (`boolean`) - Fallback To Routing (Boolean)
          - **redirect_dns** (`object`) - Redirect DNS (Object)

Elements:
- type (required)
- ip_address
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: host, umbrella, ipAddress
              - Allowed: `host`, `umbrella`, `ipAddress`
            - **ip_address** (`string`) - IP Address (String)
- IPv4 or IPv6 address
          - **loss_correction** (`object`) - Loss Correction (Object)

Elements:
- type (required)
- loss_threshold_percentage
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: fecAdaptive, fecAlways, packetDuplication
              - Allowed: `fecAdaptive`, `fecAlways`, `packetDuplication`
            - **loss_threshold_percentage** (`integer`) - Loss Threshold Percentage (Integer)
- Minimum value: 1
- Maximum value: 5
              - Range: 1 - 5
          - **nat_pool** (`integer`) - Nat Pool (Integer)
- Minimum value: 1
- Maximum value: 31
            - Range: 1 - 31
          - **nat_vpn** (`object`) - Nat VPN (Object)

Elements:
- vpn_id
- nat_vpn_fallback
            - **vpn_id** (`integer`) - VPN ID (Integer)
- Maximum value: 65530
              - Range: .. - 65530
            - **nat_vpn_fallback** (`boolean`) - Nat VPN Fallback (Boolean)
          - **appqoe_optimization** (`object`) - Appqoe Optimization (Object)

Elements:
- tcp
- dre
- service_node_group
            - **tcp** (`boolean`) - Tcp (Boolean)
            - **dre** (`boolean`) - Dre (Boolean)
            - **service_node_group** (`string`) - Service Node Group (String)
          - **dscp** (`integer`) - DSCP (Integer)
- Maximum value: 63
            - Range: .. - 63
          - **forwarding_class** (`string`) - Forwarding Class (String)
- Minimum length: 1
- Maximum length: 32
            - Length: 1 - 32
          - **local_tloc_list** (`object`) - Local Tloc List (Object)

Elements:
- colors (required)
- encaps
- restrict
            - **colors** (`array`) **(required)** - Colors (List - String)
            - **encaps** (`array`) - Encaps (List - String)
            - **restrict** (`boolean`) - Restrict (Boolean)
          - **next_hop** (`object`) - Next Hop (Object)

Elements:
- ip_address (required)
- when_next_hop_is_not_available
            - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
            - **when_next_hop_is_not_available** (`string`) - When Next Hop Is Not Available (String)
- Allowed values: route_table_entry
              - Allowed: `route_table_entry`
          - **preferred_color_group** (`string`) - Preferred Color Group (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **policer_list** (`string`) - Policer List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **service** (`object`) - Service (Object)

Elements:
- type (required)
- vpn
- tloc
- tloc_list
- local
- restrict
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: appqoe, FW, IDP, IDS, netsvc1, netsvc2, netsvc3, netsvc4, netsvc5
              - Allowed: `appqoe`, `FW`, `IDP`, `IDS`, `netsvc1`, `netsvc2`, `netsvc3`, `netsvc4`, `netsvc5`
            - **vpn** (`integer`) - VPN (Integer)
- Maximum value: 65530
              - Range: .. - 65530
            - **tloc** (`object`) - Tloc (Object)

Elements:
- ip (required)
- color (required)
- encap (required)
            - **tloc_list** (`string`) - Tloc List (String)
              - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
            - **local** (`boolean`) - Local (Boolean)
            - **restrict** (`boolean`) - Restrict (Boolean)
          - **tloc** (`object`) - Tloc (Object)

Elements:
- ip (required)
- color (required)
- encap (required)
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
            - **color** (`string`) **(required)** - Color (String)
- Allowed values: default, mpls, metro-ethernet, biz-internet, public-internet, lte, 3g, red, green, blue...
              - Allowed: `default`, `mpls`, `metro-ethernet`, `biz-internet`, `public-internet`, `lte`, `3g`, `red`, `green`, `blue`, `gold`, `silver`, `bronze`, `custom1`, `custom2`, `... +7 more`
            - **encap** (`string`) **(required)** - Encap (String)
- Allowed values: ipsec, gre
              - Allowed: `ipsec`, `gre`
          - **tloc_list** (`string`) - Tloc List (String)
            - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
          - **vpn** (`integer`) - VPN (Integer)
- Maximum value: 65530
            - Range: .. - 65530
    - **cflowd** (`array`) - Cflowd (List - Object)

Elements:
- name (required)
- description (required)
- active_flow_timeout
- inactive_flow_timeo...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
      - **description** (`string`) **(required)** - Description (String)
      - **active_flow_timeout** (`integer`) - Active Flow Timeout (Integer)
- Minimum value: 30
- Maximum value: 3600
        - Range: 30 - 3600
      - **inactive_flow_timeout** (`integer`) - Inactive Flow Timeout (Integer)
- Minimum value: 1
- Maximum value: 3600
        - Range: 1 - 3600
      - **sampling_interval** (`integer`) - Sampling Interval (Integer)
- Minimum value: 1
- Maximum value: 65536
        - Range: 1 - 65536
      - **flow_refresh** (`integer`) - Flow Refresh (Integer)
- Minimum value: 60
- Maximum value: 86400
        - Range: 60 - 86400
      - **protocol** (`string`) - Protocol (String)
- Default value: ipv4
- Allowed values: ipv4, ipv6, both
        - Allowed: `ipv4`, `ipv6`, `both` | Default: `ipv4`
      - **tos** (`boolean`) - Tos (Boolean)
- Default value: false
        - Default: `false`
      - **remarked_dscp** (`boolean`) - Remarked DSCP (Boolean)
- Default value: false
        - Default: `false`
      - **collectors** (`array`) - Collectors (List - Object)

Elements:
- vpn (required)
- ip_address (required)
- port (required)
- transport (required)
...
        - **vpn** (`object`) **(required)** - VPN (Integer, String)
        - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
        - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1024
- Maximum value: 65535
          - Range: 1024 - 65535
        - **transport** (`string`) **(required)** - Transport (String)
- Allowed values: transport_tcp, transport_udp
          - Allowed: `transport_tcp`, `transport_udp`
        - **source_interface** (`string`) **(required)** - Source Interface (String)
        - **export_spreading** (`string`) - Export Spreading (String)
- Allowed values: enable, disable
          - Allowed: `enable`, `disable`
- **feature_policies** (`array`) - Feature Policies (List - Object)

Elements:
- name (required)
- description (required)
- hub_and_spoke_topology
- mesh_t...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,127}$`
  - **description** (`string`) **(required)** - Description (String)
  - **hub_and_spoke_topology** (`array`) - Hub And Spoke Topology (List - Object)

Elements:
- policy_definition (required)
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
  - **mesh_topology** (`array`) - Mesh Topology (List - Object)

Elements:
- policy_definition (required)
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
  - **custom_control_topology** (`array`) - Custom Control Topology (List - Object)

Elements:
- policy_definition (required)
- site_region (required)
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
    - **site_region** (`object`) **(required)** - Site Region (Object)

Elements:
- site_lists_in
- site_lists_out
- region_lists_in
- region_lists_out
- region_in
- regi...
      - **site_lists_in** (`array`) - Site Lists In (List - String)
      - **site_lists_out** (`array`) - Site Lists Out (List - String)
      - **region_lists_in** (`array`) - Region Lists In (List - String)
      - **region_lists_out** (`array`) - Region Lists Out (List - String)
      - **region_in** (`integer`) - Region In (Integer)
- Maximum value: 63
        - Range: .. - 63
      - **region_out** (`integer`) - Region Out (Integer)
- Maximum value: 63
        - Range: .. - 63
  - **vpn_membership** (`array`) - VPN Membership (List - Object)

Elements:
- policy_definition (required)
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
  - **application_aware_routing** (`array`) - Application Aware Routing (List - Object)

Elements:
- policy_definition (required)
- site_region_vpn
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
    - **site_region_vpn** (`object`) - Site Region VPN (Object)

Elements:
- site_lists
- region_list
- region
- vpn_lists (required)
      - **site_lists** (`array`) - Site Lists (List - String)
      - **region_list** (`string`) - Region List (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **region** (`integer`) - Region (Integer)
- Maximum value: 63
        - Range: .. - 63
      - **vpn_lists** (`array`) **(required)** - VPN Lists (List - String)
  - **traffic_data** (`array`) - Traffic Data (List - Object)

Elements:
- policy_definition (required)
- site_region_vpn
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
    - **site_region_vpn** (`array`) - Site Region VPN (List - Object)

Elements:
- direction (required)
- site_lists
- region_list
- region
- vpn_lists (requi...
      - **direction** (`string`) **(required)** - Direction (String)
- Allowed values: service, tunnel, all
        - Allowed: `service`, `tunnel`, `all`
      - **site_lists** (`array`) - Site Lists (List - String)
      - **region_list** (`string`) - Region List (String)
        - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **region** (`integer`) - Region (Integer)
- Maximum value: 63
        - Range: .. - 63
      - **vpn_lists** (`array`) **(required)** - VPN Lists (List - String)
  - **cflowd** (`array`) - Cflowd (List - Object)

Elements:
- policy_definition (required)
- site_lists (required)
    - **policy_definition** (`string`) **(required)** - Policy Definition (String)
    - **site_lists** (`array`) **(required)** - Site Lists (List - String)
- **activated_policy** (`string`) - Activated Policy (String)