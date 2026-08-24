# IOSXR: bfd

BFD (Object)

Elements:
- echo_disable
- echo_latency_detect
- echo_latency_detect_percentage
- echo_latency_detect_count
- echo_startup_validate_force
- echo_ipv4_source
- echo_ipv4_bundle_per_member_minimum_interval
- trap_singlehop_pre_mapped
- multipath_locations
- multipath_destinations
- multihop_ttl_drop_threshold
- dampening_initial_wait
- dampening_secondary_wait
- dampening_maximum_wait
- dampening_threshold
- dampening_extensions_down_monitoring
- dampening_disable
- dampening_bundle_member_l3_only_mode
- dampening_bundle_member_initial_wait
- dampening_bundle_member_secondary_wait
- dampening_bundle_member_maximum_wait
- bundle_coexistence_bob_blb
- ipv6_checksum_disable
- interfaces

## Attributes

- **echo_disable** (`boolean`) - Echo Disable (Boolean)
- **echo_latency_detect** (`boolean`) - Echo Latency Detect (Boolean)
- **echo_latency_detect_percentage** (`object`) - Echo Latency Detect Percentage (Integer, String)
- **echo_latency_detect_count** (`object`) - Echo Latency Detect Count (Integer, String)
- **echo_startup_validate_force** (`boolean`) - Echo Startup Validate Force (Boolean)
- **echo_ipv4_source** (`object`) - Echo Ipv4 Source (String, String)
- **echo_ipv4_bundle_per_member_minimum_interval** (`object`) - Echo Ipv4 Bundle Per Member Minimum Interval (Integer, String)
- **trap_singlehop_pre_mapped** (`boolean`) - Trap Singlehop Pre Mapped (Boolean)
- **multipath_locations** (`array`) - Multipath Locations (List - Object)

Elements:
- location (required)
  - **location** (`object`) **(required)** - Location (String, String)
- **multipath_destinations** (`array`) - Multipath Destinations (List - Object)

Elements:
- address (required)
- location (required)
  - **address** (`object`) **(required)** - Address (String, String)
  - **location** (`object`) **(required)** - Location (String, String)
- **multihop_ttl_drop_threshold** (`object`) - Multihop TTL Drop Threshold (Integer, String)
- **dampening_initial_wait** (`object`) - Dampening Initial Wait (Integer, String)
- **dampening_secondary_wait** (`object`) - Dampening Secondary Wait (Integer, String)
- **dampening_maximum_wait** (`object`) - Dampening Maximum Wait (Integer, String)
- **dampening_threshold** (`object`) - Dampening Threshold (Integer, String)
- **dampening_extensions_down_monitoring** (`boolean`) - Dampening Extensions Down Monitoring (Boolean)
- **dampening_disable** (`boolean`) - Dampening Disable (Boolean)
- **dampening_bundle_member_l3_only_mode** (`boolean`) - Dampening Bundle Member L3 Only Mode (Boolean)
- **dampening_bundle_member_initial_wait** (`object`) - Dampening Bundle Member Initial Wait (Integer, String)
- **dampening_bundle_member_secondary_wait** (`object`) - Dampening Bundle Member Secondary Wait (Integer, String)
- **dampening_bundle_member_maximum_wait** (`object`) - Dampening Bundle Member Maximum Wait (Integer, String)
- **bundle_coexistence_bob_blb** (`object`) - Bundle Coexistence Bob Blb (String, String)
- **ipv6_checksum_disable** (`boolean`) - IPv6 Checksum Disable (Boolean)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- echo_disable
- echo_ipv4_source
- ipv6_checksum_disable
- disa...
  - **name** (`object`) **(required)** - Name (String, String)
  - **echo_disable** (`boolean`) - Echo Disable (Boolean)
  - **echo_ipv4_source** (`object`) - Echo Ipv4 Source (String, String)
  - **ipv6_checksum_disable** (`boolean`) - IPv6 Checksum Disable (Boolean)
  - **disable** (`boolean`) - Disable (Boolean)
  - **local_address** (`object`) - Local Address (String, String)
  - **tx_interval** (`object`) - TX Interval (Integer, String)
  - **rx_interval** (`object`) - RX Interval (Integer, String)
  - **multiplier** (`object`) - Multiplier (Integer, String)