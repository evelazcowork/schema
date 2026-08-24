# SDWAN: policy_objects

Policy Objects (Object)

Elements:
- app_probe_classes
- application_lists
- as_path_lists
- class_maps
- color_lists
- expanded_community_lists
- extended_community_lists
- ipv4_data_prefix_lists
- ipv4_prefix_lists
- ipv6_data_prefix_lists
- ipv6_prefix_lists
- mirror_lists
- policers
- port_lists
- preferred_color_groups
- region_lists
- site_lists
- sla_classes
- standard_community_lists
- tloc_lists
- vpn_lists
- zones
- fqdn_lists
- local_application_lists

## Attributes

- **app_probe_classes** (`array`) - App Probe Classes (List - Object)

Elements:
- name (required)
- forwarding_class (required)
- mappings (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **forwarding_class** (`string`) **(required)** - Forwarding Class (String)
    - Pattern: `^[^<>!&$@\\/"() ]{1,128}$`
  - **mappings** (`array`) **(required)** - Mappings (List - Object)

Elements:
- color (required)
- dscp
    - **color** (`string`) **(required)** - Color (String)
- Allowed values: default, mpls, metro-ethernet, biz-internet, public-internet, lte, 3g, red, green, blue...
      - Allowed: `default`, `mpls`, `metro-ethernet`, `biz-internet`, `public-internet`, `lte`, `3g`, `red`, `green`, `blue`, `gold`, `silver`, `bronze`, `custom1`, `custom2`, `... +7 more`
    - **dscp** (`integer`) - DSCP (Integer)
- Maximum value: 63
      - Range: .. - 63
- **application_lists** (`array`) - Application Lists (List - Object)

Elements:
- name (required)
- applications
- application_families
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **applications** (`array`) - Applications (List - String)
  - **application_families** (`array`) - Application Families (List - String)
- **as_path_lists** (`array`) - AS Path Lists (List - Object)

Elements:
- name (required)
- as_paths (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^(?:[1-9]|[1-9][0-9]|[1-4][0-9][0-9]|500)$`
  - **as_paths** (`array`) **(required)** - AS Paths (List - String)
- **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- queue (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **queue** (`integer`) **(required)** - Queue (Integer)
- Maximum value: 7
    - Range: .. - 7
- **color_lists** (`array`) - Color Lists (List - Object)

Elements:
- name (required)
- colors (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **colors** (`array`) **(required)** - Colors (List - String)
- **expanded_community_lists** (`array`) - Expanded Community Lists (List - Object)

Elements:
- name (required)
- expanded_communities (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **expanded_communities** (`array`) **(required)** - Expanded Communities (List - String)
- **extended_community_lists** (`array`) - Extended Community Lists (List - Object)

Elements:
- name (required)
- extended_communities (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **extended_communities** (`array`) **(required)** - Extended Communities (List - String)
- **ipv4_data_prefix_lists** (`array`) - Ipv4 Data Prefix Lists (List - Object)

Elements:
- name (required)
- prefixes (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **prefixes** (`array`) **(required)** - Prefixes (List - String)
- **ipv4_prefix_lists** (`array`) - Ipv4 Prefix Lists (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- prefix (required)
- le
- ge
    - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
    - **le** (`integer`) - Le (Integer)
- Maximum value: 32
      - Range: .. - 32
    - **ge** (`integer`) - Ge (Integer)
- Maximum value: 32
      - Range: .. - 32
- **ipv6_data_prefix_lists** (`array`) - IPv6 Data Prefix Lists (List - Object)

Elements:
- name (required)
- prefixes (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **prefixes** (`array`) **(required)** - Prefixes (List - String)
- **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
- entries (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **entries** (`array`) **(required)** - Entries (List - Object)

Elements:
- prefix (required)
- le
- ge
    - **prefix** (`string`) **(required)** - Prefix (String)
- IPv4 or IPv6 address
    - **le** (`integer`) - Le (Integer)
- Maximum value: 128
      - Range: .. - 128
    - **ge** (`integer`) - Ge (Integer)
- Maximum value: 128
      - Range: .. - 128
- **mirror_lists** (`array`) - Mirror Lists (List - Object)

Elements:
- name (required)
- remote_destination_ip (required)
- source_ip (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **remote_destination_ip** (`string`) **(required)** - Remote Destination IP (String)
- IPv4 or IPv6 address
  - **source_ip** (`string`) **(required)** - Source IP (String)
- IPv4 or IPv6 address
- **policers** (`array`) - Policers (List - Object)

Elements:
- name (required)
- burst_bytes (required)
- exceed_action (required)
- rate_bps (re...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **burst_bytes** (`integer`) **(required)** - Burst Bytes (Integer)
- Minimum value: 15000
- Maximum value: 10000000
    - Range: 15000 - 10000000
  - **exceed_action** (`string`) **(required)** - Exceed Action (String)
- Allowed values: drop, remark
    - Allowed: `drop`, `remark`
  - **rate_bps** (`integer`) **(required)** - Rate Bps (Integer)
- Minimum value: 8
- Maximum value: 100000000000
    - Range: 8 - 100000000000
- **port_lists** (`array`) - Port Lists (List - Object)

Elements:
- name (required)
- ports (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **ports** (`array`) **(required)** - Ports (List - String)
- **preferred_color_groups** (`array`) - Preferred Color Groups (List - Object)

Elements:
- name (required)
- primary_colors (required)
- primary_path
- seconda...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **primary_colors** (`array`) **(required)** - Primary Colors (List - String)
  - **primary_path** (`string`) - Primary Path (String)
- Allowed values: direct-path, multi-hop-path, all-paths
    - Allowed: `direct-path`, `multi-hop-path`, `all-paths`
  - **secondary_colors** (`array`) - Secondary Colors (List - String)
  - **secondary_path** (`string`) - Secondary Path (String)
- Allowed values: direct-path, multi-hop-path, all-paths
    - Allowed: `direct-path`, `multi-hop-path`, `all-paths`
  - **tertiary_colors** (`array`) - Tertiary Colors (List - String)
  - **tertiary_path** (`string`) - Tertiary Path (String)
- Allowed values: direct-path, multi-hop-path, all-paths
    - Allowed: `direct-path`, `multi-hop-path`, `all-paths`
- **region_lists** (`array`) - Region Lists (List - Object)

Elements:
- name (required)
- region_ids
- region_id_ranges
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **region_ids** (`array`) - Region Ids (List - Integer)
  - **region_id_ranges** (`array`) - Region ID Ranges (List - Object)

Elements:
- from (required)
- to (required)
    - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 63
      - Range: .. - 63
    - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 63
      - Range: .. - 63
- **site_lists** (`array`) - Site Lists (List - Object)

Elements:
- name (required)
- site_ids
- site_id_ranges
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **site_ids** (`array`) - Site Ids (List - String)
  - **site_id_ranges** (`array`) - Site ID Ranges (List - Object)

Elements:
- from (required)
- to (required)
    - **from** (`object`) **(required)** - From (Integer, String)
    - **to** (`object`) **(required)** - To (Integer, String)
- **sla_classes** (`array`) - Sla Classes (List - Object)

Elements:
- name (required)
- jitter_ms
- latency_ms
- loss_percentage
- app_probe_class
- ...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **jitter_ms** (`integer`) - Jitter MS (Integer)
- Minimum value: 1
- Maximum value: 1000
    - Range: 1 - 1000
  - **latency_ms** (`integer`) - Latency MS (Integer)
- Minimum value: 1
- Maximum value: 1000
    - Range: 1 - 1000
  - **loss_percentage** (`integer`) - Loss Percentage (Integer)
- Minimum value: 1
- Maximum value: 100
    - Range: 1 - 100
  - **app_probe_class** (`string`) - App Probe Class (String)
    - Pattern: `^[^<>!&$@\\/"() ]{1,128}$`
  - **fallback_best_tunnel_criteria** (`string`) - Fallback Best Tunnel Criteria (String)
- Allowed values: loss, latency, jitter, loss-latency, loss-jitter, latency-loss,...
    - Allowed: `loss`, `latency`, `jitter`, `loss-latency`, `loss-jitter`, `latency-loss`, `latency-jitter`, `jitter-latency`, `jitter-loss`, `loss-latency-jitter`, `loss-jitter-latency`, `latency-loss-jitter`, `latency-jitter-loss`, `jitter-latency-loss`, `jitter-loss-latency`
  - **fallback_best_tunnel_jitter** (`integer`) - Fallback Best Tunnel Jitter (Integer)
- Minimum value: 1
- Maximum value: 1000
    - Range: 1 - 1000
  - **fallback_best_tunnel_latency** (`integer`) - Fallback Best Tunnel Latency (Integer)
- Minimum value: 1
- Maximum value: 1000
    - Range: 1 - 1000
  - **fallback_best_tunnel_loss** (`integer`) - Fallback Best Tunnel Loss (Integer)
- Minimum value: 1
- Maximum value: 100
    - Range: 1 - 100
- **standard_community_lists** (`array`) - Standard Community Lists (List - Object)

Elements:
- name (required)
- standard_communities (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **standard_communities** (`array`) **(required)** - Standard Communities (List - String)
- **tloc_lists** (`array`) - Tloc Lists (List - Object)

Elements:
- name (required)
- tlocs (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **tlocs** (`array`) **(required)** - Tlocs (List - Object)

Elements:
- color (required)
- encapsulation (required)
- tloc_ip (required)
- preference
    - **color** (`string`) **(required)** - Color (String)
- Allowed values: default, mpls, metro-ethernet, biz-internet, public-internet, lte, 3g, red, green, blue...
      - Allowed: `default`, `mpls`, `metro-ethernet`, `biz-internet`, `public-internet`, `lte`, `3g`, `red`, `green`, `blue`, `gold`, `silver`, `bronze`, `custom1`, `custom2`, `... +7 more`
    - **encapsulation** (`string`) **(required)** - Encapsulation (String)
- Allowed values: ipsec, gre
      - Allowed: `ipsec`, `gre`
    - **tloc_ip** (`string`) **(required)** - Tloc IP (String)
- IPv4 or IPv6 address
    - **preference** (`integer`) - Preference (Integer)
- Maximum value: 4294967295
      - Range: .. - 4294967295
- **vpn_lists** (`array`) - VPN Lists (List - Object)

Elements:
- name (required)
- vpn_ids
- vpn_id_ranges
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9-_]{1,128}$`
  - **vpn_ids** (`array`) - VPN Ids (List - String)
  - **vpn_id_ranges** (`array`) - VPN ID Ranges (List - Object)

Elements:
- from (required)
- to (required)
    - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65530
      - Range: .. - 65530
    - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65530
      - Range: .. - 65530
- **zones** (`array`) - Zones (List - Object)

Elements:
- name (required)
- vpn_ids
- interfaces
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **vpn_ids** (`array`) - VPN Ids (List - Integer)
  - **interfaces** (`array`) - Interfaces (List - String)
- **fqdn_lists** (`array`) - FQDN Lists (List - Object)

Elements:
- name (required)
- fqdns (required)
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **fqdns** (`array`) **(required)** - Fqdns (List - String)
- **local_application_lists** (`array`) - Local Application Lists (List - Object)

Elements:
- name (required)
- applications
- application_families
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **applications** (`array`) - Applications (List - String)
  - **application_families** (`array`) - Application Families (List - String)