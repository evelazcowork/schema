# CATALYST_CENTER: feature_templates

Feature Templates (Object)

Elements:
- wireless

## Attributes

- **wireless** (`object`) - Wireless (Object)

Elements:
- cleanair
- rrm_fra
  - **cleanair** (`array`) - Cleanair (List - Object)

Elements:
- name (required)
- description
- radio_band (required)
- enable
- device_reporting
...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **radio_band** (`string`) **(required)** - Radio Band (String)
- Allowed values: 2.4GHz, 5GHz, 6GHz
      - Allowed: `2.4GHz`, `5GHz`, `6GHz`
    - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
      - Default: `false`
    - **device_reporting** (`boolean`) - Device Reporting (Boolean)
- Default value: false
      - Default: `false`
    - **persistent_device_propagation** (`boolean`) - Persistent Device Propagation (Boolean)
- Default value: false
      - Default: `false`
    - **interferers** (`object`) - Interferers (Object)

Elements:
- ble_beacon
- bluetooth_paging_inquiry
- bluetooth_sco_acl
- continuous_transmitter
- g...
      - **ble_beacon** (`boolean`) - Ble Beacon (Boolean)
      - **bluetooth_paging_inquiry** (`boolean`) - Bluetooth Paging Inquiry (Boolean)
      - **bluetooth_sco_acl** (`boolean`) - Bluetooth Sco ACL (Boolean)
      - **continuous_transmitter** (`boolean`) - Continuous Transmitter (Boolean)
      - **generic_dect** (`boolean`) - Generic Dect (Boolean)
      - **generic_tdd** (`boolean`) - Generic Tdd (Boolean)
      - **jammer** (`boolean`) - Jammer (Boolean)
      - **microwave_oven** (`boolean`) - Microwave Oven (Boolean)
      - **motorola_canopy** (`boolean`) - Motorola Canopy (Boolean)
      - **si_fhss** (`boolean`) - Si Fhss (Boolean)
      - **spectrum_80211_fh** (`boolean`) - Spectrum 80211 Fh (Boolean)
      - **spectrum_80211_non_standard_channel** (`boolean`) - Spectrum 80211 Non Standard Channel (Boolean)
      - **spectrum_802154** (`boolean`) - Spectrum 802154 (Boolean)
      - **spectrum_inverted** (`boolean`) - Spectrum Inverted (Boolean)
      - **super_ag** (`boolean`) - Super Ag (Boolean)
      - **video_camera** (`boolean`) - Video Camera (Boolean)
      - **wimax_fixed** (`boolean`) - Wimax Fixed (Boolean)
      - **wimax_mobile** (`boolean`) - Wimax Mobile (Boolean)
      - **xbox** (`boolean`) - Xbox (Boolean)
  - **rrm_fra** (`array`) - Rrm Fra (List - Object)

Elements:
- name (required)
- radio_band (required)
- fra_freeze
- fra_status
- fra_interval
- ...
    - **name** (`string`) **(required)** - Name (String)
- Maximum length: 64
      - Length: 0 - 64
    - **radio_band** (`string`) **(required)** - Radio Band (String)
- Allowed values: 2.4GHz_5GHz, 5GHz_6GHz
      - Allowed: `2.4GHz_5GHz`, `5GHz_6GHz`
    - **fra_freeze** (`boolean`) - Fra Freeze (Boolean)
- Default value: false
      - Default: `false`
    - **fra_status** (`boolean`) - Fra Status (Boolean)
- Default value: false
      - Default: `false`
    - **fra_interval** (`integer`) - Fra Interval (Integer)
- Default value: 3
- Minimum value: 1
- Maximum value: 24
      - Default: `3` | Range: 1 - 24
    - **fra_sensitivity** (`string`) - Fra Sensitivity (String)
- Default value: MEDIUM
- Allowed values: LOW, MEDIUM, HIGH, HIGHER, EVEN_HIGHER, SUPER_HIGH
      - Allowed: `LOW`, `MEDIUM`, `HIGH`, `HIGHER`, `EVEN_HIGHER`, `SUPER_HIGH` | Default: `MEDIUM`