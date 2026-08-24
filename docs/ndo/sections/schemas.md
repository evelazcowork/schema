# NDO: schemas

Schemas (List - Object)

Elements:
- name (required)
- templates

## Attributes

- **name** (`string`) **(required)** - Name (String)
  - Pattern: `^[a-zA-Z0-9\s+_.:-]{1,64}$`
- **templates** (`array`) - Templates (List - Object)

Elements:
- name (required)
- description
- type
- tenant (required)
- application_profiles
-...
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **type** (`string`) - Type (String)
- Default value: multi_site
- Allowed values: multi_site, autonomous
    - Allowed: `multi_site`, `autonomous` | Default: `multi_site`
  - **tenant** (`string`) **(required)** - Tenant (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **application_profiles** (`array`) - Application Profiles (List - Object)

Elements:
- name (required)
- endpoint_groups
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **endpoint_groups** (`array`) - Endpoint Groups (List - Object)

Elements:
- name (required)
- description
- useg
- intra_epg_isolation
- proxy_arp
- pr...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **useg** (`boolean`) - uSeg (Boolean)
- Default value: false
        - Default: `false`
      - **intra_epg_isolation** (`boolean`) - Intra EPG Isolation (Boolean)
- Default value: false
        - Default: `false`
      - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
- Default value: false
        - Default: `false`
      - **preferred_group** (`boolean`) - Preferred Group (Boolean)
- Default value: false
        - Default: `false`
      - **bridge_domain** (`object`) - Bridge Domain (Object)
Required for On-Premises

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
Required for On-Premises
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
      - **vrf** (`object`) - VRF (Object)
Required for Cloud

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
Required for Cloud
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
      - **subnets** (`array`) - Subnets (List - Object)

Elements:
- ip (required)
- scope
- shared
- no_default_gateway
- primary
        - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **scope** (`string`) - Scope (String)
- Default value: private
- Allowed values: private, public
          - Allowed: `private`, `public` | Default: `private`
        - **shared** (`boolean`) - Shared (Boolean)
- Default value: false
          - Default: `false`
        - **no_default_gateway** (`boolean`) - No Default Gateway (Boolean)
- Default value: false
          - Default: `false`
        - **primary** (`boolean`) - Primary (Boolean)
- Default value: false
          - Default: `false`
      - **contracts** (`object`) - Contracts (Object)

Elements:
- consumers
- providers
        - **consumers** (`array`) - Consumers (List - Object)

Elements:
- name (required)
- schema
- template
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **schema** (`string`) - Schema (String)
          - **template** (`string`) - Template (String)
        - **providers** (`array`) - Providers (List - Object)

Elements:
- name (required)
- schema
- template
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **schema** (`string`) - Schema (String)
          - **template** (`string`) - Template (String)
      - **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- physical_domains
- vmware_vmm_domains
- static_ports
- static_leafs...
        - **name** (`string`) **(required)** - Name (String)
        - **physical_domains** (`array`) - Physical Domains (List - Object)

Elements:
- name (required)
- deployment_immediacy
- resolution_immediacy
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **deployment_immediacy** (`string`) - Deployment Immediacy (String)
- Default value: lazy
- Allowed values: immediate, lazy
            - Allowed: `immediate`, `lazy` | Default: `lazy`
          - **resolution_immediacy** (`string`) - Resolution Immediacy (String)
- Default value: immediate
- Allowed values: immediate, lazy, pre-provision
            - Allowed: `immediate`, `lazy`, `pre-provision` | Default: `immediate`
        - **vmware_vmm_domains** (`array`) - Vmware VMM Domains (List - Object)

Elements:
- name (required)
- deployment_immediacy
- resolution_immediacy
- custom_e...
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **deployment_immediacy** (`string`) - Deployment Immediacy (String)
- Default value: lazy
- Allowed values: immediate, lazy
            - Allowed: `immediate`, `lazy` | Default: `lazy`
          - **resolution_immediacy** (`string`) - Resolution Immediacy (String)
- Default value: pre-provision
- Allowed values: immediate, lazy, pre-provision
            - Allowed: `immediate`, `lazy`, `pre-provision` | Default: `pre-provision`
          - **custom_epg_name** (`string`) - Custom EPG Name (String)
            - Pattern: `^.{1,80}$`
          - **vlan_mode** (`string`) - Vlan Mode (String)
- Default value: dynamic
- Allowed values: static, dynamic
            - Allowed: `static`, `dynamic` | Default: `dynamic`
          - **vlan** (`integer`) - Vlan (Integer)
- Minimum value: 1
- Maximum value: 4096
            - Range: 1 - 4096
          - **u_segmentation** (`boolean`) - U Segmentation (Boolean)
- Default value: false
            - Default: `false`
          - **useg_vlan** (`integer`) - uSeg Vlan (Integer)
- Minimum value: 1
- Maximum value: 4096
            - Range: 1 - 4096
          - **enhanced_lag_policy_name** (`string`) - Enhanced Lag Policy Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **static_ports** (`array`) - Static Ports (List - Object)

Elements:
- type
- pod
- node
- fex
- fex_2
- node_1
- node_2
- port
- sub_port
- module
-...
          - **type** (`string`) - Type (String)
- Default value: port
- Allowed values: port, vpc, pc
            - Allowed: `port`, `vpc`, `pc` | Default: `port`
          - **pod** (`integer`) - Pod (Integer)
- Minimum value: 1
- Maximum value: 255
            - Range: 1 - 255
          - **node** (`integer`) - Node (Integer)
- Minimum value: 1
- Maximum value: 4000
            - Range: 1 - 4000
          - **fex** (`integer`) - FEX (Integer)
- Minimum value: 101
- Maximum value: 199
            - Range: 101 - 199
          - **fex_2** (`integer`) - FEX 2 (Integer)
- Minimum value: 101
- Maximum value: 199
            - Range: 101 - 199
          - **node_1** (`integer`) - Node 1 (Integer)
- Minimum value: 1
- Maximum value: 4000
            - Range: 1 - 4000
          - **node_2** (`integer`) - Node 2 (Integer)
- Minimum value: 1
- Maximum value: 4000
            - Range: 1 - 4000
          - **port** (`integer`) - Port (Integer)
- Minimum value: 1
- Maximum value: 127
            - Range: 1 - 127
          - **sub_port** (`integer`) - Sub Port (Integer)
- Minimum value: 1
- Maximum value: 16
            - Range: 1 - 16
          - **module** (`integer`) - Module (Integer)
- Minimum value: 1
- Maximum value: 9
            - Range: 1 - 9
          - **channel** (`string`) - Channel (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **vlan** (`integer`) **(required)** - Vlan (Integer)
- Minimum value: 1
- Maximum value: 4096
            - Range: 1 - 4096
          - **useg_vlan** (`integer`) - uSeg Vlan (Integer)
- Minimum value: 1
- Maximum value: 4096
            - Range: 1 - 4096
          - **deployment_immediacy** (`string`) - Deployment Immediacy (String)
- Default value: lazy
- Allowed values: immediate, lazy
            - Allowed: `immediate`, `lazy` | Default: `lazy`
          - **mode** (`string`) - Mode (String)
- Default value: regular
- Allowed values: regular, native, untagged
            - Allowed: `regular`, `native`, `untagged` | Default: `regular`
        - **static_leafs** (`array`) - Static Leafs (List - Object)

Elements:
- pod
- node (required)
- vlan (required)
          - **pod** (`integer`) - Pod (Integer)
- Minimum value: 1
- Maximum value: 255
            - Range: 1 - 255
          - **node** (`integer`) **(required)** - Node (Integer)
- Minimum value: 1
- Maximum value: 4000
            - Range: 1 - 4000
          - **vlan** (`integer`) **(required)** - Vlan (Integer)
- Minimum value: 1
- Maximum value: 4096
            - Range: 1 - 4096
        - **subnets** (`array`) - Subnets (List - Object)

Elements:
- ip (required)
- description
- scope
- shared
- no_default_gateway
- primary
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **description** (`string`) - Description (String)
            - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
          - **scope** (`string`) - Scope (String)
- Default value: private
- Allowed values: private, public
            - Allowed: `private`, `public` | Default: `private`
          - **shared** (`boolean`) - Shared (Boolean)
- Default value: false
            - Default: `false`
          - **no_default_gateway** (`boolean`) - No Default Gateway (Boolean)
- Default value: false
            - Default: `false`
          - **primary** (`boolean`) - Primary (Boolean)
- Default value: false
            - Default: `false`
        - **selectors** (`array`) - Selectors (List - Object)
Cloud only

Elements:
- name (required)
- expressions
          - **name** (`string`) **(required)** - Name (String)
          - **expressions** (`array`) - Expressions (List - Object)

Elements:
- key (required)
- operator (required)
- value (required)
            - **key** (`string`) **(required)** - Key (String)
- Allowed values: ipAddress, region
              - Allowed: `ipAddress`, `region`
            - **operator** (`string`) **(required)** - Operator (String)
- Allowed values: equals, notEquals
              - Allowed: `equals`, `notEquals`
            - **value** (`string`) **(required)** - Value (String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- data_plane_learning
- preferred_group
- l3_multicast
- vzany
- sites...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **data_plane_learning** (`boolean`) - Data Plane Learning (Boolean)
- Default value: true
      - Default: `true`
    - **preferred_group** (`boolean`) - Preferred Group (Boolean)
- Default value: false
      - Default: `false`
    - **l3_multicast** (`boolean`) - L3 Multicast (Boolean)
- Default value: false
      - Default: `false`
    - **vzany** (`boolean`) - Vzany (Boolean)
- Default value: false
      - Default: `false`
    - **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- regions
      - **name** (`string`) **(required)** - Name (String)
      - **regions** (`array`) - Regions (List - Object)

Elements:
- name (required)
- hub_network
- hub_network_name
- hub_network_tenant
- vpn_gateway...
        - **name** (`string`) **(required)** - Name (String)
        - **hub_network** (`boolean`) - Hub Network (Boolean)
- Default value: false
          - Default: `false`
        - **hub_network_name** (`string`) - Hub Network Name (String)
        - **hub_network_tenant** (`string`) - Hub Network Tenant (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **vpn_gateway** (`boolean`) - VPN Gateway (Boolean)
- Default value: false
          - Default: `false`
        - **cidrs** (`array`) - CIDRs (List - Object)

Elements:
- ip (required)
- subnets
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **subnets** (`array`) - Subnets (List - Object)

Elements:
- ip (required)
- zone
- name
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
            - **zone** (`string`) - Zone (String)
            - **name** (`string`) - Name (String)
    - **contracts** (`object`) - Contracts (Object)

Elements:
- consumers
- providers
      - **consumers** (`array`) - Consumers (List - Object)

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
      - **providers** (`array`) - Providers (List - Object)

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
    - **site_aware_policy_enforcement** (`boolean`) - Site Aware Policy Enforcement (Boolean)
- Default value: false
      - Default: `false`
  - **bridge_domains** (`array`) - Bridge Domains (List - Object)

Elements:
- name (required)
- description
- l2_unknown_unicast
- intersite_bum_traffic
-...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **l2_unknown_unicast** (`string`) - L2 Unknown Unicast (String)
- Default value: proxy
- Allowed values: proxy, flood
      - Allowed: `proxy`, `flood` | Default: `proxy`
    - **intersite_bum_traffic** (`boolean`) - Intersite BUM Traffic (Boolean)
- Default value: false
      - Default: `false`
    - **optimize_wan_bandwidth** (`boolean`) - Optimize WAN Bandwidth (Boolean)
- Default value: false
      - Default: `false`
    - **l2_stretch** (`boolean`) - L2 Stretch (Boolean)
- Default value: true
      - Default: `true`
    - **unicast_routing** (`boolean`) - Unicast Routing (Boolean)
- Default value: true
      - Default: `true`
    - **arp_flooding** (`boolean`) - ARP Flooding (Boolean)
- Default value: false
      - Default: `false`
    - **l3_multicast** (`boolean`) - L3 Multicast (Boolean)
- Default value: false
      - Default: `false`
    - **virtual_mac** (`string`) - Virtual MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
      - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
    - **multi_destination_flooding** (`string`) - Multi Destination Flooding (String)
- Default value: bd-flood
- Allowed values: bd-flood, encap-flood, drop
      - Allowed: `bd-flood`, `encap-flood`, `drop` | Default: `bd-flood`
    - **unknown_ipv4_multicast** (`string`) - Unknown Ipv4 Multicast (String)
- Default value: flood
- Allowed values: flood, opt-flood
      - Allowed: `flood`, `opt-flood` | Default: `flood`
    - **unknown_ipv6_multicast** (`string`) - Unknown IPv6 Multicast (String)
- Default value: flood
- Allowed values: flood, opt-flood
      - Allowed: `flood`, `opt-flood` | Default: `flood`
    - **ep_move_detection_mode** (`string`) - EP Move Detection Mode (String)
- Default value: none
- Allowed values: garp, none
      - Allowed: `garp`, `none` | Default: `none`
    - **vrf** (`object`) **(required)** - VRF (Object)

Elements:
- name (required)
- schema
- template
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
    - **subnets** (`array`) - Subnets (List - Object)

Elements:
- ip (required)
- scope
- shared
- no_default_gateway
- querier
- primary
      - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
      - **scope** (`string`) - Scope (String)
- Default value: private
- Allowed values: private, public
        - Allowed: `private`, `public` | Default: `private`
      - **shared** (`boolean`) - Shared (Boolean)
- Default value: false
        - Default: `false`
      - **no_default_gateway** (`boolean`) - No Default Gateway (Boolean)
- Default value: false
        - Default: `false`
      - **querier** (`boolean`) - Querier (Boolean)
- Default value: false
        - Default: `false`
      - **primary** (`boolean`) - Primary (Boolean)
- Default value: false
        - Default: `false`
    - **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- advertise_host_routes
- subnets
- l3outs
- mac
      - **name** (`string`) **(required)** - Name (String)
      - **advertise_host_routes** (`boolean`) - Advertise Host Routes (Boolean)
- Default value: false
        - Default: `false`
      - **subnets** (`array`) - Subnets (List - Object)

Elements:
- ip (required)
- scope
- shared
- no_default_gateway
- querier
- primary
        - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **scope** (`string`) - Scope (String)
- Default value: private
- Allowed values: private, public
          - Allowed: `private`, `public` | Default: `private`
        - **shared** (`boolean`) - Shared (Boolean)
- Default value: false
          - Default: `false`
        - **no_default_gateway** (`boolean`) - No Default Gateway (Boolean)
- Default value: false
          - Default: `false`
        - **querier** (`boolean`) - Querier (Boolean)
- Default value: false
          - Default: `false`
        - **primary** (`boolean`) - Primary (Boolean)
- Default value: false
          - Default: `false`
      - **l3outs** (`array`) - L3Outs (List - String)
      - **mac** (`string`) - MAC (String)
- Default value: 00:22:BD:F8:19:FF
- MAC address (XX:XX:XX:XX:XX:XX)
        - Default: `00:22:BD:F8:19:FF` | Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
  - **filters** (`array`) - Filters (List - Object)

Elements:
- name (required)
- entries
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **entries** (`array`) - Entries (List - Object)

Elements:
- name (required)
- description
- ethertype
- protocol
- source_from_port
- source_to...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **ethertype** (`string`) - Ethertype (String)
- Default value: ip
- Allowed values: unspecified, ipv4, trill, arp, ipv6, mpls_ucast, mac_security, ...
        - Allowed: `unspecified`, `ipv4`, `trill`, `arp`, `ipv6`, `mpls_ucast`, `mac_security`, `fcoe`, `ip` | Default: `ip`
      - **protocol** (`object`) - Protocol (Integer, String)
- Default value: tcp
        - Default: `tcp`
      - **source_from_port** (`object`) - Source From Port (Integer, String)
- Default value: unspecified
        - Default: `unspecified`
      - **source_to_port** (`object`) - Source To Port (Integer, String)
      - **destination_from_port** (`object`) - Destination From Port (Integer, String)
- Default value: unspecified
        - Default: `unspecified`
      - **destination_to_port** (`object`) - Destination To Port (Integer, String)
      - **stateful** (`boolean`) - Stateful (Boolean)
- Default value: false
        - Default: `false`
  - **contracts** (`array`) - Contracts (List - Object)

Elements:
- name (required)
- scope
- type
- filters
- provider_to_consumer_filters
- consume...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **scope** (`string`) - Scope (String)
- Default value: context
- Allowed values: application-profile, tenant, context, global
      - Allowed: `application-profile`, `tenant`, `context`, `global` | Default: `context`
    - **type** (`string`) - Type (String)
- Default value: bothWay
- Allowed values: bothWay, oneWay
      - Allowed: `bothWay`, `oneWay` | Default: `bothWay`
    - **filters** (`array`) - Filters (List - Object)

Elements:
- name (required)
- schema
- template
- log
- policy_compression
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
      - **log** (`boolean`) - Log (Boolean)
- Default value: false
        - Default: `false`
      - **policy_compression** (`boolean`) - Policy Compression (Boolean)
- Default value: false
        - Default: `false`
    - **provider_to_consumer_filters** (`array`) - Provider To Consumer Filters (List - Object)

Elements:
- name (required)
- schema
- template
- log
- policy_compression
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
      - **log** (`boolean`) - Log (Boolean)
      - **policy_compression** (`boolean`) - Policy Compression (Boolean)
    - **consumer_to_provider_filters** (`array`) - Consumer To Provider Filters (List - Object)

Elements:
- name (required)
- schema
- template
- log
- policy_compression
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
      - **log** (`boolean`) - Log (Boolean)
      - **policy_compression** (`boolean`) - Policy Compression (Boolean)
    - **service_graph** (`object`) - Service Graph (Object)

Elements:
- name (required)
- schema
- template
- nodes (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
      - **nodes** (`array`) **(required)** - Nodes (List - Object)

Elements:
- name (required)
- index
- provider (required)
- consumer (required)
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **index** (`integer`) - Index (Integer)
Terraform only
- Minimum value: 1
- Maximum value: 3
          - Range: 1 - 3
        - **provider** (`object`) **(required)** - Provider (Object)

Elements:
- bridge_domain (required)
- schema
- template
- sites (required)
          - **bridge_domain** (`string`) **(required)** - Bridge Domain (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **schema** (`string`) - Schema (String)
          - **template** (`string`) - Template (String)
          - **sites** (`array`) **(required)** - Sites (List - Object)

Elements:
- name (required)
- tenant
- device (required)
- logical_interface (required)
- redirec...
            - **name** (`string`) **(required)** - Name (String)
            - **tenant** (`string`) - Tenant (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **device** (`string`) **(required)** - Device (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **logical_interface** (`string`) **(required)** - Logical Interface (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **redirect_policy** (`string`) - Redirect Policy (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **consumer** (`object`) **(required)** - Consumer (Object)

Elements:
- bridge_domain (required)
- schema
- template
- sites (required)
          - **bridge_domain** (`string`) **(required)** - Bridge Domain (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **schema** (`string`) - Schema (String)
          - **template** (`string`) - Template (String)
          - **sites** (`array`) **(required)** - Sites (List - Object)

Elements:
- name (required)
- tenant
- device (required)
- logical_interface (required)
- redirec...
            - **name** (`string`) **(required)** - Name (String)
            - **tenant** (`string`) - Tenant (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **device** (`string`) **(required)** - Device (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **logical_interface** (`string`) **(required)** - Logical Interface (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **redirect_policy** (`string`) - Redirect Policy (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **l3outs** (`array`) - L3Outs (List - Object)

Elements:
- name (required)
- vrf (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **vrf** (`object`) **(required)** - VRF (Object)

Elements:
- name (required)
- schema
- template
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
  - **external_endpoint_groups** (`array`) - External Endpoint Groups (List - Object)

Elements:
- name (required)
- type
- preferred_group
- vrf (required)
- l3out
...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **type** (`string`) - Type (String)
- Default value: on-premise
- Allowed values: on-premise, cloud
      - Allowed: `on-premise`, `cloud` | Default: `on-premise`
    - **preferred_group** (`boolean`) - Preferred Group (Boolean)
- Default value: false
      - Default: `false`
    - **vrf** (`object`) **(required)** - VRF (Object)

Elements:
- name (required)
- schema
- template
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
    - **l3out** (`object`) - L3Out (Object)

Elements:
- name (required)
- schema
- template
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
    - **application_profile** (`object`) - Application Profile (Object)

Elements:
- name (required)
- schema
- template
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **schema** (`string`) - Schema (String)
      - **template** (`string`) - Template (String)
    - **subnets** (`array`) - Subnets (List - Object)

Elements:
- prefix (required)
- import_route_control
- export_route_control
- shared_route_cont...
      - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
      - **import_route_control** (`boolean`) - Import Route Control (Boolean)
- Default value: false
        - Default: `false`
      - **export_route_control** (`boolean`) - Export Route Control (Boolean)
- Default value: false
        - Default: `false`
      - **shared_route_control** (`boolean`) - Shared Route Control (Boolean)
- Default value: false
        - Default: `false`
      - **import_security** (`boolean`) - Import Security (Boolean)
- Default value: true
        - Default: `true`
      - **shared_security** (`boolean`) - Shared Security (Boolean)
- Default value: false
        - Default: `false`
      - **aggregate_import** (`boolean`) - Aggregate Import (Boolean)
- Default value: false
        - Default: `false`
      - **aggregate_export** (`boolean`) - Aggregate Export (Boolean)
- Default value: false
        - Default: `false`
      - **aggregate_shared** (`boolean`) - Aggregate Shared (Boolean)
- Default value: false
        - Default: `false`
    - **contracts** (`object`) - Contracts (Object)

Elements:
- consumers
- providers
      - **consumers** (`array`) - Consumers (List - Object)

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
      - **providers** (`array`) - Providers (List - Object)

Elements:
- name (required)
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
    - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- ips (required)
      - **name** (`string`) **(required)** - Name (String)
      - **ips** (`array`) **(required)** - IPs (List - String)
    - **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- tenant
- l3out
- route_reachability
- selectors
      - **name** (`string`) **(required)** - Name (String)
      - **tenant** (`string`) - Tenant (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **l3out** (`object`) - L3Out (Object)

Elements:
- name (required)
- tenant
- schema
- template
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **tenant** (`string`) - Tenant (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **schema** (`string`) - Schema (String)
        - **template** (`string`) - Template (String)
      - **route_reachability** (`string`) - Route Reachability (String)
- Default value: internet
- Allowed values: internet, site-ext
        - Allowed: `internet`, `site-ext` | Default: `internet`
      - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- ips (required)
        - **name** (`string`) **(required)** - Name (String)
        - **ips** (`array`) **(required)** - IPs (List - String)
  - **service_graphs** (`array`) - Service Graphs (List - Object)

Elements:
- name (required)
- description
- nodes (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **nodes** (`array`) **(required)** - Nodes (List - Object)

Elements:
- name (required)
- type
- index
- sites (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **type** (`string`) - Type (String)
- Allowed values: firewall, load-balancer, other
        - Allowed: `firewall`, `load-balancer`, `other`
      - **index** (`integer`) - Index (Integer)
- Minimum value: 1
- Maximum value: 3
        - Range: 1 - 3
      - **sites** (`array`) **(required)** - Sites (List - Object)

Elements:
- name (required)
- tenant
- device (required)
        - **name** (`string`) **(required)** - Name (String)
        - **tenant** (`string`) - Tenant (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **device** (`string`) **(required)** - Device (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **sites** (`array`) - Sites (List - String)
  - **deploy_order** (`integer`) - Deploy Order (Integer)
Terraform only
- Minimum value: 1
- Maximum value: 3
    - Range: 1 - 3