# IOSXE: bfd

BFD (Object)

Elements:
- multi_hop_templates
- single_hop_templates
- ipv4_maps
- ipv6_maps
- slow_timers

## Attributes

- **multi_hop_templates** (`array`) - Multi Hop Templates (List - Object)

Elements:
- name (required)
- echo
- interval_milliseconds_both
- interval_millisec...
  - **name** (`string`) **(required)** - Name (String)
  - **echo** (`boolean`) - Echo (Boolean)
  - **interval_milliseconds_both** (`object`) - Interval Milliseconds Both (Integer, String)
  - **interval_milliseconds_min_tx** (`object`) - Interval Milliseconds Min TX (Integer, String)
  - **interval_milliseconds_min_rx** (`object`) - Interval Milliseconds Min RX (Integer, String)
  - **interval_milliseconds_multiplier** (`object`) - Interval Milliseconds Multiplier (Integer, String)
  - **interval_microseconds** (`boolean`) - Interval Microseconds (Boolean)
  - **interval_microseconds_both** (`object`) - Interval Microseconds Both (Integer, String)
  - **interval_microseconds_min_tx** (`object`) - Interval Microseconds Min TX (Integer, String)
  - **interval_microseconds_min_rx** (`object`) - Interval Microseconds Min RX (Integer, String)
  - **interval_microseconds_multiplier** (`object`) - Interval Microseconds Multiplier (Integer, String)
  - **authentication_md5_keychain** (`string`) - Authentication MD5 Keychain (String)
  - **authentication_meticulous_md5_keychain** (`string`) - Authentication Meticulous MD5 Keychain (String)
  - **authentication_meticulous_sha1_keychain** (`string`) - Authentication Meticulous Sha1 Keychain (String)
  - **authentication_sha1_keychain** (`string`) - Authentication Sha1 Keychain (String)
  - **dampening_half_time** (`object`) - Dampening Half Time (Integer, String)
  - **dampening_unsuppress_time** (`object`) - Dampening Unsuppress Time (Integer, String)
  - **dampening_suppress_time** (`object`) - Dampening Suppress Time (Integer, String)
  - **dampening_max_suppressing_time** (`object`) - Dampening Max Suppressing Time (Integer, String)
  - **dampening_threshold** (`object`) - Dampening Threshold (Integer, String)
  - **dampening_down_monitoring** (`boolean`) - Dampening Down Monitoring (Boolean)
- **single_hop_templates** (`array`) - Single Hop Templates (List - Object)

Elements:
- name (required)
- echo
- interval_milliseconds_both
- interval_millise...
  - **name** (`string`) **(required)** - Name (String)
  - **echo** (`boolean`) - Echo (Boolean)
  - **interval_milliseconds_both** (`object`) - Interval Milliseconds Both (Integer, String)
  - **interval_milliseconds_min_tx** (`object`) - Interval Milliseconds Min TX (Integer, String)
  - **interval_milliseconds_min_rx** (`object`) - Interval Milliseconds Min RX (Integer, String)
  - **interval_milliseconds_multiplier** (`object`) - Interval Milliseconds Multiplier (Integer, String)
  - **interval_microseconds_min_tx** (`object`) - Interval Microseconds Min TX (Integer, String)
  - **interval_microseconds_min_rx** (`object`) - Interval Microseconds Min RX (Integer, String)
  - **authentication_md5_keychain** (`string`) - Authentication MD5 Keychain (String)
  - **authentication_meticulous_md5_keychain** (`string`) - Authentication Meticulous MD5 Keychain (String)
  - **authentication_meticulous_sha1_keychain** (`string`) - Authentication Meticulous Sha1 Keychain (String)
  - **authentication_sha1_keychain** (`string`) - Authentication Sha1 Keychain (String)
  - **dampening_half_time** (`object`) - Dampening Half Time (Integer, String)
  - **dampening_unsuppress_time** (`object`) - Dampening Unsuppress Time (Integer, String)
  - **dampening_suppress_time** (`object`) - Dampening Suppress Time (Integer, String)
  - **dampening_max_suppressing_time** (`object`) - Dampening Max Suppressing Time (Integer, String)
- **ipv4_maps** (`array`) - Ipv4 Maps (List - Object)

Elements:
- destination_vrf
- destination_prefix (required)
- source_vrf
- source_prefix (req...
  - **destination_vrf** (`string`) - Destination VRF (String)
  - **destination_prefix** (`object`) **(required)** - Destination Prefix (String, String)
  - **source_vrf** (`string`) - Source VRF (String)
  - **source_prefix** (`object`) **(required)** - Source Prefix (String, String)
  - **template** (`string`) **(required)** - Template (String)
- **ipv6_maps** (`array`) - IPv6 Maps (List - Object)

Elements:
- destination_vrf
- destination_prefix (required)
- source_vrf
- source_prefix (req...
  - **destination_vrf** (`string`) - Destination VRF (String)
  - **destination_prefix** (`object`) **(required)** - Destination Prefix (String, String)
  - **source_vrf** (`string`) - Source VRF (String)
  - **source_prefix** (`object`) **(required)** - Source Prefix (String, String)
  - **template** (`string`) **(required)** - Template (String)
- **slow_timers** (`object`) - Slow Timers (Integer, String)