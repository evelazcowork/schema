# IOSXR: ptp

PTP (Object)

Elements:
- apts
- clock
- detect_ptsf_unusable
- double_failure_clock_class
- freerun_clock_class
- frequency_priority
- holdover_spec_clock_class
- holdover_spec_duration
- holdover_spec_traceable_override
- ipv6_verify_checksum
- log_best_primary_clock_changes
- log_servo_events
- min_clock_class
- network_type_high_pdv
- performance_monitoring
- phase_difference_threshold_breach
- physical_layer_frequency
- profiles
- servo_slow_tracking
- startup_clock_class
- time_of_day_priority
- transparent_clock_domain_all
- uncalibrated_clock_class
- uncalibrated_traceable_override
- uncalibrated_unless_from_holdover
- utc_offset_baseline
- utc_offsets
- virtual_port

## Attributes

- **apts** (`boolean`) - Apts (Boolean)
- **clock** (`object`) - Clock (Object)

Elements:
- clock_class
- domain
- identity_eui_64
- identity_mac
- priority1
- priority2
- profile
- pr...
  - **clock_class** (`object`) - Clock Class (Integer, String)
  - **domain** (`object`) - Domain (Integer, String)
  - **identity_eui_64** (`object`) - Identity Eui 64 (String, String)
  - **identity_mac** (`object`) - Identity MAC (String, String, String)
  - **priority1** (`object`) - Priority1 (Integer, String)
  - **priority2** (`object`) - Priority2 (Integer, String)
  - **profile** (`object`) - Profile (String, String)
  - **profile_clock_type** (`object`) **(required)** - Profile Clock Type (String, String)
  - **time_source** (`object`) - Time Source (String, String)
  - **timescale** (`object`) - Timescale (String, String)
- **detect_ptsf_unusable** (`boolean`) - Detect Ptsf Unusable (Boolean)
- **double_failure_clock_class** (`object`) - Double Failure Clock Class (Integer, String)
- **freerun_clock_class** (`object`) - Freerun Clock Class (Integer, String)
- **frequency_priority** (`object`) - Frequency Priority (Integer, String)
- **holdover_spec_clock_class** (`object`) - Holdover Spec Clock Class (Integer, String)
- **holdover_spec_duration** (`object`) - Holdover Spec Duration (Integer, String)
- **holdover_spec_traceable_override** (`boolean`) - Holdover Spec Traceable Override (Boolean)
- **ipv6_verify_checksum** (`boolean`) - IPv6 Verify Checksum (Boolean)
- **log_best_primary_clock_changes** (`boolean`) - Log Best Primary Clock Changes (Boolean)
- **log_servo_events** (`boolean`) - Log Servo Events (Boolean)
- **min_clock_class** (`object`) - Min Clock Class (Integer, String)
- **network_type_high_pdv** (`boolean`) - Network Type High Pdv (Boolean)
- **performance_monitoring** (`boolean`) - Performance Monitoring (Boolean)
- **phase_difference_threshold_breach** (`object`) - Phase Difference Threshold Breach (Integer, String)
- **physical_layer_frequency** (`boolean`) - Physical Layer Frequency (Boolean)
- **profiles** (`array`) - Profiles (List - Object)

Elements:
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeou...
  - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
  - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
  - **announce_interval** (`object`) - Announce Interval (Integer, String)
  - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
  - **clock_operation** (`object`) - Clock Operation (String, String)
  - **cos** (`object`) - CoS (Integer, String)
  - **cos_event** (`object`) - CoS Event (Integer, String)
  - **cos_general** (`object`) - CoS General (Integer, String)
  - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
  - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
  - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
  - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
  - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
  - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
  - **dscp** (`object`) - DSCP (Integer, String)
  - **dscp_event** (`object`) - DSCP Event (Integer, String)
  - **dscp_general** (`object`) - DSCP General (Integer, String)
  - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
    - **domain** (`object`) - Domain (Integer, String)
    - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
      - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
      - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
      - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
        - **class_from** (`object`) **(required)** - Class From (Integer, String)
        - **class_to** (`object`) **(required)** - Class To (Integer, String)
      - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
    - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
      - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
      - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
      - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
        - **class_from** (`object`) **(required)** - Class From (Integer, String)
        - **class_to** (`object`) **(required)** - Class To (Integer, String)
      - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
    - **profile** (`object`) - Profile (String, String)
  - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
  - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
  - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
    - **address** (`object`) **(required)** - Address (String, String)
    - **clock_class** (`object`) - Clock Class (Integer, String)
    - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
    - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
    - **multicast** (`object`) - Multicast (String, String)
    - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
    - **priority** (`object`) - Priority (Integer, String)
  - **multicast** (`object`) - Multicast (String, String)
  - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
  - **name** (`object`) **(required)** - Name (String, String)
  - **port_state** (`object`) - Port State (String, String)
  - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
  - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String)
  - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String)
  - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
  - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
  - **sync_interval** (`object`) - Sync Interval (Integer, String)
  - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
  - **transport** (`object`) - Transport (String, String)
  - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
- **servo_slow_tracking** (`object`) - Servo Slow Tracking (Integer, String)
- **startup_clock_class** (`object`) - Startup Clock Class (Integer, String)
- **time_of_day_priority** (`object`) - Time Of Day Priority (Integer, String)
- **transparent_clock_domain_all** (`boolean`) - Transparent Clock Domain All (Boolean)
- **uncalibrated_clock_class** (`object`) - Uncalibrated Clock Class (Integer, String)
- **uncalibrated_traceable_override** (`boolean`) - Uncalibrated Traceable Override (Boolean)
- **uncalibrated_unless_from_holdover** (`boolean`) - Uncalibrated Unless From Holdover (Boolean)
- **utc_offset_baseline** (`object`) - Utc Offset Baseline (Integer, String)
- **utc_offsets** (`array`) - Utc Offsets (List - Object)

Elements:
- date (required)
- offset_value (required)
  - **date** (`object`) **(required)** - Date (String, String)
  - **offset_value** (`object`) **(required)** - Offset Value (Integer, String)
- **virtual_port** (`object`) - Virtual Port (Object)

Elements:
- clock_accuracy
- clock_class
- enable
- gm_threshold_breach
- local_priority
- offset...
  - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
  - **clock_class** (`object`) - Clock Class (Integer, String)
  - **enable** (`boolean`) - Enable (Boolean)
  - **gm_threshold_breach** (`object`) - Gm Threshold Breach (Integer, String)
  - **local_priority** (`object`) - Local Priority (Integer, String)
  - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
  - **priority1** (`object`) - Priority1 (Integer, String)
  - **priority2** (`object`) - Priority2 (Integer, String)