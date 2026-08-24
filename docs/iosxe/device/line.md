# IOSXE: line

Line (Object)

Elements:
- consoles
- vtys
- auxes

## Attributes

- **consoles** (`array`) - Consoles (List - Object)

Elements:
- number (required)
- exec_timeout_minutes
- exec_timeout_seconds
- login_local
- lo...
  - **number** (`object`) **(required)** - Number (Integer, String)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **login_local** (`boolean`) - Login Local (Boolean)
  - **login_authentication** (`string`) - Login Authentication (String)
  - **privilege_level** (`object`) - Privilege Level (Integer, String)
  - **stopbits** (`object`) - Stopbits (String, String)
  - **password_level** (`object`) - Password Level (Integer, String)
  - **password_type** (`object`) - Password Type (String, String)
  - **password** (`string`) - Password (String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **monitor** (`boolean`) - Monitor (Boolean)
  - **escape_character** (`string`) - Escape Character (String)
  - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
  - **transport_output** (`object`) - Transport Output (Array, String)
- **vtys** (`array`) - Vtys (List - Object)

Elements:
- number_from (required)
- number_to
- access_classes
- exec_timeout_minutes
- exec_time...
  - **number_from** (`object`) **(required)** - Number From (Integer, String)
  - **number_to** (`object`) - Number To (Integer, String)
  - **access_classes** (`array`) - Access Classes (List - Object)

Elements:
- direction (required)
- access_list
- vrf_also
    - **direction** (`object`) **(required)** - Direction (String, String)
    - **access_list** (`string`) - Access List (String)
    - **vrf_also** (`boolean`) - VRF Also (Boolean)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **password_level** (`object`) - Password Level (Integer, String)
  - **password_type** (`object`) - Password Type (String, String)
  - **password** (`string`) - Password (String)
  - **login_authentication** (`string`) - Login Authentication (String)
  - **transport_preferred_protocol** (`object`) - Transport Preferred Protocol (String, String)
  - **authorization_exec** (`string`) - Authorization Exec (String)
  - **authorization_exec_default** (`boolean`) - Authorization Exec Default (Boolean)
  - **transport_input_all** (`boolean`) - Transport Input All (Boolean)
  - **transport_input_none** (`boolean`) - Transport Input None (Boolean)
  - **transport_input** (`object`) - Transport Input (Array, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **monitor** (`boolean`) - Monitor (Boolean)
  - **escape_character** (`string`) - Escape Character (String)
  - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
  - **transport_output** (`object`) - Transport Output (Array, String)
- **auxes** (`array`) - Auxes (List - Object)

Elements:
- number (required)
- exec_timeout_minutes
- exec_timeout_seconds
- monitor
- stopbits
...
  - **number** (`object`) **(required)** - Number (Integer, String)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **monitor** (`boolean`) - Monitor (Boolean)
  - **stopbits** (`object`) - Stopbits (String, String)
  - **password_level** (`object`) - Password Level (Integer, String)
  - **password_type** (`object`) - Password Type (String, String)
  - **password** (`string`) - Password (String)
  - **escape_character** (`string`) - Escape Character (String)
  - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
  - **transport_output** (`object`) - Transport Output (Array, String)