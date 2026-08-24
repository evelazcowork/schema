# IOSXE: eem

Eem (Object)

Elements:
- environment_variables
- session_cli_username
- session_cli_username_privilege
- history_size_events
- history_size_traps
- directory_user_policy
- scheduler_applet_thread_class
- detector_routing_bootup_delay
- applets

## Attributes

- **environment_variables** (`array`) - Environment Variables (List - Object)

Elements:
- name (required)
- value (required)
  - **name** (`string`) **(required)** - Name (String)
  - **value** (`string`) **(required)** - Value (String)
- **session_cli_username** (`string`) - Session CLI Username (String)
- **session_cli_username_privilege** (`object`) - Session CLI Username Privilege (Integer, String)
- **history_size_events** (`object`) - History Size Events (Integer, String)
- **history_size_traps** (`object`) - History Size Traps (Integer, String)
- **directory_user_policy** (`string`) - Directory User Policy (String)
- **scheduler_applet_thread_class** (`object`) - Scheduler Applet Thread Class (Object)

Elements:
- classes (required)
- number (required)
  - **classes** (`object`) **(required)** - Classes (Array, String)
  - **number** (`object`) **(required)** - Number (Integer, String)
- **detector_routing_bootup_delay** (`object`) - Detector Routing Bootup Delay (Number, String)
- **applets** (`array`) - Applets (List - Object)

Elements:
- name (required)
- authorization
- class
- description
- event
- actions
  - **name** (`string`) **(required)** - Name (String)
  - **authorization** (`object`) - Authorization (String, String)
  - **class** (`string`) - Class (String)
  - **description** (`string`) - Description (String)
  - **event** (`object`) - Event (Object)

Elements:
- timer_watchdog
- syslog
- timer_cron
- cli
    - **timer_watchdog** (`object`) - Timer Watchdog (Object)

Elements:
- time (required)
- name
- maxrun
- ratelimit
      - **time** (`object`) **(required)** - Time (Integer, String)
      - **name** (`string`) - Name (String)
      - **maxrun** (`object`) - Maxrun (Integer, String)
      - **ratelimit** (`object`) - Ratelimit (Integer, String)
    - **syslog** (`object`) - Syslog (Object)

Elements:
- pattern (required)
- maxrun
- occurs
- ratelimit
- period
      - **pattern** (`string`) **(required)** - Pattern (String)
      - **maxrun** (`object`) - Maxrun (Integer, String)
      - **occurs** (`object`) - Occurs (Integer, String)
      - **ratelimit** (`object`) - Ratelimit (Number, String)
      - **period** (`object`) - Period (Number, String)
    - **timer_cron** (`object`) - Timer Cron (Object)

Elements:
- cron_entry (required)
- name
- maxrun
- ratelimit
      - **cron_entry** (`string`) **(required)** - Cron Entry (String)
      - **name** (`string`) - Name (String)
      - **maxrun** (`object`) - Maxrun (Integer, String)
      - **ratelimit** (`object`) - Ratelimit (Integer, String)
    - **cli** (`object`) - CLI (Object)

Elements:
- pattern (required)
- sync
- skip
      - **pattern** (`string`) **(required)** - Pattern (String)
      - **sync** (`object`) - Sync (String, String)
      - **skip** (`object`) - Skip (String, String)
  - **actions** (`array`) - Actions (List - Object)

Elements:
- sequence (required)
- cli_command
- set
- foreach
- string_trim
- string_first
- if...
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **cli_command** (`string`) - CLI Command (String)
    - **set** (`object`) - Set (Object)

Elements:
- variable_name (required)
- variable_value (required)
      - **variable_name** (`string`) **(required)** - Variable Name (String)
      - **variable_value** (`string`) **(required)** - Variable Value (String)
    - **foreach** (`object`) - Foreach (Object)

Elements:
- loop_variable (required)
- list_variable (required)
- delimiter (required)
      - **loop_variable** (`string`) **(required)** - Loop Variable (String)
      - **list_variable** (`string`) **(required)** - List Variable (String)
      - **delimiter** (`string`) **(required)** - Delimiter (String)
    - **string_trim** (`string`) - String Trim (String)
    - **string_first** (`object`) - String First (Object)

Elements:
- string (required)
- substring (required)
      - **string** (`string`) **(required)** - String (String)
      - **substring** (`string`) **(required)** - Substring (String)
    - **if_statement** (`object`) - If Statement (Object)

Elements:
- operand1 (required)
- operator (required)
- operand2 (required)
      - **operand1** (`string`) **(required)** - Operand1 (String)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **operand2** (`string`) **(required)** - Operand2 (String)
    - **else_statement** (`boolean`) - Else Statement (Boolean)
    - **end_statement** (`boolean`) - End Statement (Boolean)
    - **regexp** (`object`) - Regexp (Object)

Elements:
- pattern (required)
- input (required)
- match_variable
- submatch1
- submatch2
- submatch3
      - **pattern** (`string`) **(required)** - Pattern (String)
      - **input** (`string`) **(required)** - Input (String)
      - **match_variable** (`string`) - Match Variable (String)
      - **submatch1** (`string`) - Submatch1 (String)
      - **submatch2** (`string`) - Submatch2 (String)
      - **submatch3** (`string`) - Submatch3 (String)
    - **wait** (`object`) - Wait (Integer, String)
    - **continue_statement** (`boolean`) - Continue Statement (Boolean)
    - **exit_statement** (`object`) - Exit Statement (Integer, String)