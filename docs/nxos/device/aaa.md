# NXOS: aaa

AAA (Object)

Elements:
- tacacs
- users
- authentication
- authorization
- accounting

## Attributes

- **tacacs** (`object`) - Tacacs (Object)

Elements:
- deadtime
- key
- key_encryption
- retries
- source_interface_type
- source_interface_id
- t...
  - **deadtime** (`object`) - Deadtime (Integer, String)
  - **key** (`string`) - Key (String)
  - **key_encryption** (`object`) - Key Encryption (String, String)
  - **retries** (`object`) - Retries (Integer, String)
  - **source_interface_type** (`object`) - Source Interface Type (String, String)
  - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
  - **timeout** (`object`) - Timeout (Integer, String)
  - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- test_authentication_protocol
- key
- key_encryption
- test_idle_t...
    - **host** (`string`) **(required)** - Host (String)
    - **test_authentication_protocol** (`object`) - Test Authentication Protocol (String, String)
    - **key** (`string`) - Key (String)
    - **key_encryption** (`object`) - Key Encryption (String, String)
    - **test_idle_time** (`object`) - Test Idle Time (Integer, String)
    - **test_password** (`string`) - Test Password (String)
    - **test_password_type** (`object`) - Test Password Type (String, String)
    - **test_username** (`string`) - Test Username (String)
    - **port** (`object`) - Port (Integer, String)
    - **retries** (`object`) - Retries (Integer, String)
    - **single_connection** (`boolean`) - Single Connection (Boolean)
    - **timeout** (`object`) - Timeout (Integer, String)
  - **server_groups** (`array`) - Server Groups (List - Object)

Elements:
- name (required)
- deadtime
- source_interface_type
- source_interface_id
- vr...
    - **name** (`string`) **(required)** - Name (String)
    - **deadtime** (`object`) - Deadtime (Integer, String)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **vrf** (`string`) - VRF (String)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- order
      - **host** (`string`) **(required)** - Host (String)
      - **order** (`object`) - Order (Integer, String)
- **users** (`object`) - Users (Object)

Elements:
- password_strength_check
- service_password_recovery
- max_logins
- userpassphrase
- accounts
  - **password_strength_check** (`boolean`) - Password Strength Check (Boolean)
  - **service_password_recovery** (`boolean`) - Service Password Recovery (Boolean)
  - **max_logins** (`object`) - Max Logins (Integer, String)
  - **userpassphrase** (`object`) - Userpassphrase (Object)

Elements:
- min_length
- max_length
- default_lifetime
- default_gracetime
- default_warntime
-...
    - **min_length** (`object`) - Min Length (Integer, String)
    - **max_length** (`object`) - Max Length (Integer, String)
    - **default_lifetime** (`object`) - Default Lifetime (Integer, String)
    - **default_gracetime** (`object`) - Default Gracetime (Integer, String)
    - **default_warntime** (`object`) - Default Warntime (Integer, String)
    - **sequence_alphabet_length** (`object`) - Sequence Alphabet Length (Integer, String)
    - **sequence_keyboard_length** (`object`) - Sequence Keyboard Length (Integer, String)
    - **min_unique** (`object`) - Min Unique (Integer, String)
  - **accounts** (`array`) - Accounts (List - Object)

Elements:
- username (required)
- expiration
- expires
- password
- password_encryption_type
-...
    - **username** (`string`) **(required)** - Username (String)
    - **expiration** (`string`) - Expiration (String)
    - **expires** (`boolean`) - Expires (Boolean)
    - **password** (`string`) - Password (String)
    - **password_encryption_type** (`object`) - Password Encryption Type (String, String)
    - **shelltype** (`object`) - Shelltype (String, String)
    - **roles** (`array`) - Roles (List - Object)

Elements:
- name (required)
      - **name** (`string`) **(required)** - Name (String)
- **authentication** (`object`) - Authentication (Object)

Elements:
- default_role
- radius_directed_request
- tacacs_directed_request
- login_default_gr...
  - **default_role** (`object`) - Default Role (String, String)
  - **radius_directed_request** (`boolean`) - Radius Directed Request (Boolean)
  - **tacacs_directed_request** (`boolean`) - Tacacs Directed Request (Boolean)
  - **login_default_groups** (`object`) - Login Default Groups (Array, String)
  - **login_default_fallback** (`boolean`) - Login Default Fallback (Boolean)
  - **login_default_local** (`boolean`) - Login Default Local (Boolean)
  - **login_default_none** (`boolean`) - Login Default None (Boolean)
  - **login_default_error_enable** (`boolean`) - Login Default Error Enable (Boolean)
  - **login_default_invalid_username_log** (`boolean`) - Login Default Invalid Username Log (Boolean)
  - **login_console_groups** (`object`) - Login Console Groups (Array, String)
  - **login_console_fallback** (`boolean`) - Login Console Fallback (Boolean)
  - **login_console_local** (`boolean`) - Login Console Local (Boolean)
  - **login_console_none** (`boolean`) - Login Console None (Boolean)
  - **login_console_error_enable** (`boolean`) - Login Console Error Enable (Boolean)
  - **login_console_invalid_username_log** (`boolean`) - Login Console Invalid Username Log (Boolean)
- **authorization** (`array`) - Authorization (List - Object)

Elements:
- command_type (required)
- groups
- none
- local
  - **command_type** (`object`) **(required)** - Command Type (String, String)
  - **groups** (`object`) - Groups (Array, String)
  - **none** (`boolean`) - None (Boolean)
  - **local** (`boolean`) - Local (Boolean)
- **accounting** (`object`) - Accounting (Object)

Elements:
- groups
- none
- local
  - **groups** (`object`) - Groups (Array, String)
  - **none** (`boolean`) - None (Boolean)
  - **local** (`boolean`) - Local (Boolean)