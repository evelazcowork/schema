# IOSXR: line

Line (Object)

Elements:
- console
- default
- templates

## Attributes

- **console** (`object`) - Console (Object)

Elements:
- absolute_timeout
- access_class_egress
- access_class_ingress
- accounting_commands
- acco...
  - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
  - **access_class_egress** (`object`) - Access Class Egress (String, String)
  - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
  - **accounting_commands** (`object`) - Accounting Commands (String, String)
  - **accounting_exec** (`object`) - Accounting Exec (String, String)
  - **authorization_commands** (`object`) - Authorization Commands (String, String)
  - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
  - **authorization_exec** (`object`) - Authorization Exec (String, String)
  - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
  - **disconnect_character** (`object`) - Disconnect Character (String, String)
  - **escape_character** (`object`) - Escape Character (String, String)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **length** (`object`) - Length (Integer, String)
  - **login_authentication** (`object`) - Login Authentication (String, String)
  - **pager** (`object`) - Pager (String, String)
  - **password** (`object`) - Password (String, String)
  - **password_type** (`object`) - Password Type (Integer, String)
  - **secret** (`object`) - Secret (String, String)
  - **secret_type** (`object`) - Secret Type (Integer, String)
  - **session_limit** (`object`) - Session Limit (Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
  - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
  - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
  - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
  - **transport_input** (`object`) - Transport Input (Array)
  - **transport_output** (`object`) - Transport Output (Array)
  - **transport_preferred** (`object`) - Transport Preferred (String, String)
  - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **width** (`object`) - Width (Integer, String)
- **default** (`object`) - Default (Object)

Elements:
- absolute_timeout
- access_class_egress
- access_class_ingress
- accounting_commands
- acco...
  - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
  - **access_class_egress** (`object`) - Access Class Egress (String, String)
  - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
  - **accounting_commands** (`object`) - Accounting Commands (String, String)
  - **accounting_exec** (`object`) - Accounting Exec (String, String)
  - **authorization_commands** (`object`) - Authorization Commands (String, String)
  - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
  - **authorization_exec** (`object`) - Authorization Exec (String, String)
  - **autocommand** (`object`) - Autocommand (String, String)
  - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
  - **disconnect_character** (`object`) - Disconnect Character (String, String)
  - **escape_character** (`object`) - Escape Character (String, String)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **length** (`object`) - Length (Integer, String)
  - **login_authentication** (`object`) - Login Authentication (String, String)
  - **pager** (`object`) - Pager (String, String)
  - **password** (`object`) - Password (String, String)
  - **password_type** (`object`) - Password Type (Integer, String)
  - **secret** (`object`) - Secret (String, String)
  - **secret_type** (`object`) - Secret Type (Integer, String)
  - **session_limit** (`object`) - Session Limit (Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
  - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
  - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
  - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
  - **transport_input** (`object`) - Transport Input (Array)
  - **transport_output** (`object`) - Transport Output (Array)
  - **transport_preferred** (`object`) - Transport Preferred (String, String)
  - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **width** (`object`) - Width (Integer, String)
- **templates** (`array`) - Templates (List - Object)

Elements:
- name (required)
- absolute_timeout
- access_class_egress
- access_class_ingress
-...
  - **name** (`object`) **(required)** - Name (String, String)
  - **absolute_timeout** (`object`) - Absolute Timeout (Integer, String)
  - **access_class_egress** (`object`) - Access Class Egress (String, String)
  - **access_class_ingress** (`object`) - Access Class Ingress (String, String)
  - **accounting_commands** (`object`) - Accounting Commands (String, String)
  - **accounting_exec** (`object`) - Accounting Exec (String, String)
  - **authorization_commands** (`object`) - Authorization Commands (String, String)
  - **authorization_eventmanager** (`object`) - Authorization Eventmanager (String, String)
  - **authorization_exec** (`object`) - Authorization Exec (String, String)
  - **autocommand** (`object`) - Autocommand (String, String)
  - **cli_whitespace_completion** (`boolean`) - CLI Whitespace Completion (Boolean)
  - **disconnect_character** (`object`) - Disconnect Character (String, String)
  - **escape_character** (`object`) - Escape Character (String, String)
  - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
  - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
  - **length** (`object`) - Length (Integer, String)
  - **login_authentication** (`object`) - Login Authentication (String, String)
  - **pager** (`object`) - Pager (String, String)
  - **password** (`object`) - Password (String, String)
  - **password_type** (`object`) - Password Type (Integer, String)
  - **secret** (`object`) - Secret (String, String)
  - **secret_type** (`object`) - Secret Type (Integer, String)
  - **session_limit** (`object`) - Session Limit (Integer, String)
  - **session_timeout** (`object`) - Session Timeout (Integer, String)
  - **session_timeout_output** (`boolean`) - Session Timeout Output (Boolean)
  - **telnet_transparent** (`boolean`) - Telnet Transparent (Boolean)
  - **timeout_login_response** (`object`) - Timeout Login Response (Integer, String)
  - **timestamp_disable** (`boolean`) - Timestamp Disable (Boolean)
  - **transport_input** (`object`) - Transport Input (Array)
  - **transport_output** (`object`) - Transport Output (Array)
  - **transport_preferred** (`object`) - Transport Preferred (String, String)
  - **user_groups** (`array`) - User Groups (List - Object)

Elements:
- name (required)
    - **name** (`object`) **(required)** - Name (String, String)
  - **width** (`object`) - Width (Integer, String)