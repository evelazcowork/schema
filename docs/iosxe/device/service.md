# IOSXE: service

Service (Object)

Elements:
- pad
- password_encryption
- password_recovery
- timestamps
- dhcp
- dhcp_config
- tcp_keepalives_in
- tcp_keepalives_out
- compress_config
- sequence_numbers
- call_home

## Attributes

- **pad** (`boolean`) - Pad (Boolean)
- **password_encryption** (`boolean`) - Password Encryption (Boolean)
- **password_recovery** (`boolean`) - Password Recovery (Boolean)
- **timestamps** (`object`) - Timestamps (Object)

Elements:
- enable
- debug
- debug_datetime
- debug_datetime_msec
- debug_datetime_localtime
- debu...
  - **enable** (`boolean`) - Enable (Boolean)
  - **debug** (`boolean`) - Debug (Boolean)
  - **debug_datetime** (`boolean`) - Debug Datetime (Boolean)
  - **debug_datetime_msec** (`boolean`) - Debug Datetime Msec (Boolean)
  - **debug_datetime_localtime** (`boolean`) - Debug Datetime Localtime (Boolean)
  - **debug_datetime_show_timezone** (`boolean`) - Debug Datetime Show Timezone (Boolean)
  - **debug_datetime_year** (`boolean`) - Debug Datetime Year (Boolean)
  - **debug_uptime** (`boolean`) - Debug Uptime (Boolean)
  - **log** (`boolean`) - Log (Boolean)
  - **log_datetime** (`boolean`) - Log Datetime (Boolean)
  - **log_datetime_msec** (`boolean`) - Log Datetime Msec (Boolean)
  - **log_datetime_localtime** (`boolean`) - Log Datetime Localtime (Boolean)
  - **log_datetime_show_timezone** (`boolean`) - Log Datetime Show Timezone (Boolean)
  - **log_datetime_year** (`boolean`) - Log Datetime Year (Boolean)
  - **log_uptime** (`boolean`) - Log Uptime (Boolean)
- **dhcp** (`boolean`) - DHCP (Boolean)
- **dhcp_config** (`boolean`) - DHCP Config (Boolean)
- **tcp_keepalives_in** (`boolean`) - Tcp Keepalives In (Boolean)
- **tcp_keepalives_out** (`boolean`) - Tcp Keepalives Out (Boolean)
- **compress_config** (`boolean`) - Compress Config (Boolean)
- **sequence_numbers** (`boolean`) - Sequence Numbers (Boolean)
- **call_home** (`boolean`) - Call Home (Boolean)