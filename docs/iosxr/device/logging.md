# IOSXR: logging

Logging (Object)

Elements:
- archive
- buffered
- console
- console_facility
- container_all
- container_fetch_timestamp
- events
- facility_level
- files
- format
- history
- hosts
- history_size
- hostnameprefix
- ipv4_dscp
- ipv4_precedence
- ipv6_dscp
- ipv6_precedence
- localfilesize
- monitor
- source_interfaces
- suppress_duplicates
- suppress_rules
- trap
- yang

## Attributes

- **archive** (`object`) - Archive (Object)

Elements:
- device (required)
- filesize
- frequency
- length
- severity
- size
- threshold
  - **device** (`object`) **(required)** - Device (String, String)
  - **filesize** (`object`) - Filesize (Integer, String)
  - **frequency** (`object`) - Frequency (String, String)
  - **length** (`object`) - Length (Integer, String)
  - **severity** (`object`) - Severity (String, String)
  - **size** (`object`) - Size (Integer, String)
  - **threshold** (`object`) - Threshold (Integer, String)
- **buffered** (`object`) - Buffered (Object)

Elements:
- discriminator_match1
- discriminator_match2
- discriminator_match3
- discriminator_nomatc...
  - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
  - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
  - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
  - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
  - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
  - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
  - **entries_count** (`object`) - Entries Count (Integer, String)
  - **level** (`object`) - Level (String, String)
  - **size** (`object`) - Size (Integer, String)
- **console** (`object`) - Console (String, String)
- **console_facility** (`object`) - Console Facility (String, String)
- **container_all** (`boolean`) - Container All (Boolean)
- **container_fetch_timestamp** (`boolean`) - Container Fetch Timestamp (Boolean)
- **events** (`object`) - Events (Object)

Elements:
- buffer_size
- display_location
- filter_matches
- level
- precfg_suppression
- precfg_suppr...
  - **buffer_size** (`object`) - Buffer Size (Integer, String)
  - **display_location** (`boolean`) - Display Location (Boolean)
  - **filter_matches** (`array`) - Filter Matches (List - Object)

Elements:
- match (required)
    - **match** (`object`) **(required)** - Match (String, String)
  - **level** (`object`) - Level (String, String)
  - **precfg_suppression** (`object`) - Precfg Suppression (String, String)
  - **precfg_suppression_timeout** (`object`) - Precfg Suppression Timeout (Integer, String)
  - **threshold** (`object`) - Threshold (Integer, String)
- **facility_level** (`object`) - Facility Level (String, String)
- **files** (`array`) - Files (List - Object)

Elements:
- name (required)
- accounting_remote_facility
- discriminator_match1
- discriminator_m...
  - **name** (`object`) **(required)** - Name (String, String)
  - **accounting_remote_facility** (`object`) - Accounting Remote Facility (String, String)
  - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
  - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
  - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
  - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
  - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
  - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
  - **maxfilesize** (`object`) - Maxfilesize (Integer, String)
  - **path** (`object`) - Path (String, String)
  - **severity** (`object`) - Severity (String, String)
- **format** (`object`) - Format (String, String)
- **history** (`object`) - History (String, String)
- **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- vrf (required)
- severity
- port
- operator
- facility
- source_...
  - **address** (`object`) **(required)** - Address (String, String)
  - **vrf** (`object`) **(required)** - VRF (String, String)
  - **severity** (`object`) - Severity (String, String)
  - **port** (`object`) - Port (Integer, String)
  - **operator** (`object`) - Operator (String, String)
  - **facility** (`object`) - Facility (String, String)
  - **source_address** (`object`) - Source Address (String, String)
- **history_size** (`object`) - History Size (Integer, String)
- **hostnameprefix** (`object`) - Hostnameprefix (String, String)
- **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
- **ipv4_precedence** (`object`) - Ipv4 Precedence (Integer, String, String)
- **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
- **ipv6_precedence** (`object`) - IPv6 Precedence (Integer, String, String)
- **localfilesize** (`object`) - Localfilesize (Integer, String)
- **monitor** (`object`) - Monitor (Object)

Elements:
- discriminator_match1
- discriminator_match2
- discriminator_match3
- discriminator_nomatch...
  - **discriminator_match1** (`object`) - Discriminator Match1 (String, String)
  - **discriminator_match2** (`object`) - Discriminator Match2 (String, String)
  - **discriminator_match3** (`object`) - Discriminator Match3 (String, String)
  - **discriminator_nomatch1** (`object`) - Discriminator Nomatch1 (String, String)
  - **discriminator_nomatch2** (`object`) - Discriminator Nomatch2 (String, String)
  - **discriminator_nomatch3** (`object`) - Discriminator Nomatch3 (String, String)
  - **level** (`object`) - Level (String, String)
- **source_interfaces** (`array`) - Source Interfaces (List - Object)

Elements:
- name (required)
- vrf (required)
  - **name** (`object`) **(required)** - Name (String, String)
  - **vrf** (`object`) **(required)** - VRF (String, String)
- **suppress_duplicates** (`boolean`) - Suppress Duplicates (Boolean)
- **suppress_rules** (`array`) - Suppress Rules (List - Object)

Elements:
- name (required)
- alarms
- all_alarms
- apply_to
  - **name** (`object`) **(required)** - Name (String, String)
  - **alarms** (`array`) - Alarms (List - Object)

Elements:
- category (required)
- code (required)
- group (required)
    - **category** (`object`) **(required)** - Category (String, String)
    - **code** (`object`) **(required)** - Code (String, String)
    - **group** (`object`) **(required)** - Group (String, String)
  - **all_alarms** (`boolean`) - All Alarms (Boolean)
  - **apply_to** (`object`) - Apply To (Object)

Elements:
- all_of_router
- source_locations
    - **all_of_router** (`boolean`) - All Of Router (Boolean)
    - **source_locations** (`array`) - Source Locations (List - Object)

Elements:
- name (required)
      - **name** (`object`) **(required)** - Name (String, String)
- **trap** (`object`) - Trap (String, String)
- **yang** (`object`) - Yang (String, String)