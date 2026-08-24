# CATALYST_CENTER: sites

Sites (Object)

Elements:
- areas
- buildings
- floors

## Attributes

- **areas** (`array`) - Areas (List - Object)

Elements:
- name (required)
- parent_name
- cli_credentials
- snmpv3_credentials
- snmpv2_read_cr...
  - **name** (`string`) **(required)** - Name (String)
  - **parent_name** (`string`) - Parent Name (String)
- Default value: Global
    - Default: `Global`
  - **cli_credentials** (`string`) - CLI Credentials (String)
  - **snmpv3_credentials** (`string`) - Snmpv3 Credentials (String)
  - **snmpv2_read_credentials** (`string`) - Snmpv2 Read Credentials (String)
  - **snmpv2_write_credentials** (`string`) - Snmpv2 Write Credentials (String)
  - **https_read_credentials** (`string`) - Https Read Credentials (String)
  - **https_write_credentials** (`string`) - Https Write Credentials (String)
  - **network_settings** (`object`) - Network Settings (Object)

Elements:
- aaa_servers
- network
- telemetry
    - **aaa_servers** (`string`) - AAA Servers (String)
    - **network** (`string`) - Network (String)
    - **telemetry** (`string`) - Telemetry (String)
  - **ip_pools_reservations** (`array`) - IP Pools Reservations (List - String)
- **buildings** (`array`) - Buildings (List - Object)

Elements:
- name (required)
- parent_name
- cli_credentials
- snmpv3_credentials
- snmpv2_rea...
  - **name** (`string`) **(required)** - Name (String)
  - **parent_name** (`string`) - Parent Name (String)
  - **cli_credentials** (`string`) - CLI Credentials (String)
  - **snmpv3_credentials** (`string`) - Snmpv3 Credentials (String)
  - **snmpv2_read_credentials** (`string`) - Snmpv2 Read Credentials (String)
  - **snmpv2_write_credentials** (`string`) - Snmpv2 Write Credentials (String)
  - **https_read_credentials** (`string`) - Https Read Credentials (String)
  - **https_write_credentials** (`string`) - Https Write Credentials (String)
  - **network_settings** (`object`) - Network Settings (Object)

Elements:
- aaa_servers
- network
- telemetry
    - **aaa_servers** (`string`) - AAA Servers (String)
    - **network** (`string`) - Network (String)
    - **telemetry** (`string`) - Telemetry (String)
  - **latitude** (`number`) - Latitude (Number)
  - **longitude** (`number`) - Longitude (Number)
  - **address** (`string`) - Address (String)
  - **country** (`string`) - Country (String)
  - **ip_pools_reservations** (`array`) - IP Pools Reservations (List - String)
- **floors** (`array`) - Floors (List - Object)

Elements:
- name (required)
- floor_number
- height
- length
- rf_model
- width
- units_of_measu...
  - **name** (`string`) **(required)** - Name (String)
  - **floor_number** (`integer`) - Floor Number (Integer)
  - **height** (`number`) - Height (Number)
- Default value: 3
    - Default: `3`
  - **length** (`number`) - Length (Number)
- Default value: 30
    - Default: `30`
  - **rf_model** (`string`) - Rf Model (String)
- Default value: Cubes And Walled Offices
- Allowed values: Cubes And Walled Offices, Drywall Office O...
    - Allowed: `Cubes And Walled Offices`, `Drywall Office Only`, `Indoor High Ceiling`, `Outdoor Open Space`, `Free Space` | Default: `Cubes And Walled Offices`
  - **width** (`number`) - Width (Number)
- Default value: 30
    - Default: `30`
  - **units_of_measure** (`string`) - Units Of Measure (String)
- Default value: feet
- Allowed values: feet, meters
    - Allowed: `feet`, `meters` | Default: `feet`
  - **image_path** (`string`) - Image Path (String)
  - **planned_access_points** (`array`) - Planned Access Points (List - Object)

Elements:
- name (required)
- ap_type (required)
- position_x (required)
- positi...
    - **name** (`string`) **(required)** - Name (String)
    - **ap_type** (`string`) **(required)** - Ap Type (String)
    - **position_x** (`number`) **(required)** - Position X (Number)
    - **position_y** (`number`) **(required)** - Position Y (Number)
    - **position_z** (`number`) - Position Z (Number)
    - **mac_address** (`string`) - MAC Address (String)
    - **radios** (`array`) **(required)** - Radios (List - Object)

Elements:
- band (required)
- channel
- tx_power
- antenna_name
- antenna_azimuth
- antenna_elev...
      - **band** (`string`) **(required)** - Band (String)
- Allowed values: 2.4, 5, 6
        - Allowed: `2.4`, `5`, `6`
      - **channel** (`integer`) - Channel (Integer)
      - **tx_power** (`integer`) - TX Power (Integer)
      - **antenna_name** (`string`) - Antenna Name (String)
      - **antenna_azimuth** (`integer`) - Antenna Azimuth (Integer)
      - **antenna_elevation** (`integer`) - Antenna Elevation (Integer)
  - **parent_name** (`string`) - Parent Name (String)
  - **cli_credentials** (`string`) - CLI Credentials (String)
  - **snmpv3_credentials** (`string`) - Snmpv3 Credentials (String)
  - **snmpv2_read_credentials** (`string`) - Snmpv2 Read Credentials (String)
  - **snmpv2_write_credentials** (`string`) - Snmpv2 Write Credentials (String)
  - **https_read_credentials** (`string`) - Https Read Credentials (String)
  - **https_write_credentials** (`string`) - Https Write Credentials (String)
  - **network_settings** (`object`) - Network Settings (Object)

Elements:
- aaa_servers
- network
- telemetry
    - **aaa_servers** (`string`) - AAA Servers (String)
    - **network** (`string`) - Network (String)
    - **telemetry** (`string`) - Telemetry (String)
  - **ip_pools_reservations** (`array`) - IP Pools Reservations (List - String)