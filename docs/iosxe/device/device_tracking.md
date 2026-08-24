# IOSXE: device_tracking

Device Tracking (Object)

Elements:
- logging_theft
- tracking_auto_source_fallback_ipv4
- tracking_auto_source_fallback_mask
- tracking_auto_source_fallback_override
- tracking_retry_interval
- binding_reachable_lifetime
- policies

## Attributes

- **logging_theft** (`boolean`) - Logging Theft (Boolean)
- **tracking_auto_source_fallback_ipv4** (`object`) - Tracking Auto Source Fallback Ipv4 (String, String)
- **tracking_auto_source_fallback_mask** (`object`) - Tracking Auto Source Fallback Mask (String, String)
- **tracking_auto_source_fallback_override** (`boolean`) - Tracking Auto Source Fallback Override (Boolean)
- **tracking_retry_interval** (`object`) - Tracking Retry Interval (Integer, String)
- **binding_reachable_lifetime** (`object`) - Binding Reachable Lifetime (Integer, String)
- **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- trusted_port
- device_role
- device_role_node_legacy
- device_ro...
  - **name** (`string`) **(required)** - Name (String)
  - **trusted_port** (`boolean`) - Trusted Port (Boolean)
  - **device_role** (`object`) - Device Role (String, String)
  - **device_role_node_legacy** (`boolean`) - Device Role Node Legacy (Boolean)
  - **device_role_switch_legacy** (`boolean`) - Device Role Switch Legacy (Boolean)
  - **device_role_router_legacy** (`boolean`) - Device Role Router Legacy (Boolean)
  - **data_glean_log_only** (`boolean`) - Data Glean Log Only (Boolean)
  - **data_glean_recovery_dhcp** (`boolean`) - Data Glean Recovery DHCP (Boolean)
  - **data_glean_recovery_ndp** (`boolean`) - Data Glean Recovery Ndp (Boolean)
  - **prefix_glean** (`boolean`) - Prefix Glean (Boolean)
  - **prefix_glean_only** (`boolean`) - Prefix Glean Only (Boolean)
  - **destination_glean_log_only** (`boolean`) - Destination Glean Log Only (Boolean)
  - **destination_glean_recovery_dhcp** (`boolean`) - Destination Glean Recovery DHCP (Boolean)
  - **protocol_arp** (`boolean`) - Protocol ARP (Boolean)
  - **protocol_arp_prefix_list** (`object`) - Protocol ARP Prefix List (String, String)
  - **protocol_dhcp4** (`boolean`) - Protocol Dhcp4 (Boolean)
  - **protocol_dhcp4_prefix_list** (`object`) - Protocol Dhcp4 Prefix List (String, String)
  - **protocol_dhcp6** (`boolean`) - Protocol Dhcp6 (Boolean)
  - **protocol_dhcp6_prefix_list** (`object`) - Protocol Dhcp6 Prefix List (String, String)
  - **protocol_ndp** (`boolean`) - Protocol Ndp (Boolean)
  - **protocol_ndp_prefix_list** (`object`) - Protocol Ndp Prefix List (String, String)
  - **tracking_enable** (`boolean`) - Tracking Enable (Boolean)
  - **tracking_enable_reachable_lifetime_seconds** (`object`) - Tracking Enable Reachable Lifetime Seconds (Integer, String)
  - **tracking_enable_reachable_lifetime_infinite** (`boolean`) - Tracking Enable Reachable Lifetime Infinite (Boolean)
  - **tracking_disable** (`boolean`) - Tracking Disable (Boolean)
  - **tracking_disable_stale_lifetime** (`object`) - Tracking Disable Stale Lifetime (String, String)
  - **limit_address_count** (`object`) - Limit Address Count (Integer, String)
  - **security_level_glean** (`boolean`) - Security Level Glean (Boolean)
  - **security_level_guard** (`boolean`) - Security Level Guard (Boolean)
  - **security_level_inspect** (`boolean`) - Security Level Inspect (Boolean)
  - **medium_type_wireless** (`boolean`) - Medium Type Wireless (Boolean)