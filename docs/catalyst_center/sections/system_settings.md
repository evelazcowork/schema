# CATALYST_CENTER: system_settings

System Settings (Object)

Elements:
- authentication_and_policy_servers
- external_authentication

## Attributes

- **authentication_and_policy_servers** (`object`) - Authentication And Policy Servers (Object)

Elements:
- ise
- aaa
  - **ise** (`object`) - ISE (Object)

Elements:
- ip_address (required)
- shared_secret (required)
- username (required)
- password (required)
-...
    - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
    - **shared_secret** (`string`) **(required)** - Shared Secret (String)
    - **username** (`string`) **(required)** - Username (String)
    - **password** (`string`) **(required)** - Password (String)
    - **fqdn** (`string`) **(required)** - FQDN (String)
    - **pxgrid_enabled** (`boolean`) - Pxgrid Enabled (Boolean)
    - **use_catc_cert_for_pxgrid** (`boolean`) - Use Catc Cert For Pxgrid (Boolean)
    - **retries** (`integer`) **(required)** - Retries (Integer)
- Minimum value: 1
- Maximum value: 3
      - Range: 1 - 3
    - **timeout** (`integer`) **(required)** - Timeout (Integer)
- Minimum value: 2
- Maximum value: 20
      - Range: 2 - 20
    - **protocols** (`object`) - Protocols (Object)

Elements:
- tacacs
- radius
      - **tacacs** (`object`) - Tacacs (Object)

Elements:
- port
        - **port** (`integer`) - Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
      - **radius** (`object`) - Radius (Object)

Elements:
- authentication_port
- accounting_port
- enable_key_wrap
        - **authentication_port** (`integer`) - Authentication Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **accounting_port** (`integer`) - Accounting Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **enable_key_wrap** (`object`) - Enable Key Wrap (Object)

Elements:
- encryption_key
- message_key
          - **encryption_key** (`string`) - Encryption Key (String)
          - **message_key** (`string`) - Message Key (String)
  - **aaa** (`array`) - AAA (List - Object)

Elements:
- ip_address (required)
- shared_secret (required)
- retries (required)
- timeout (requir...
    - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
    - **shared_secret** (`string`) **(required)** - Shared Secret (String)
    - **retries** (`integer`) **(required)** - Retries (Integer)
- Minimum value: 1
- Maximum value: 3
      - Range: 1 - 3
    - **timeout** (`integer`) **(required)** - Timeout (Integer)
- Minimum value: 2
- Maximum value: 20
      - Range: 2 - 20
    - **protocols** (`object`) **(required)** - Protocols (Object)

Elements:
- tacacs
- radius
      - **tacacs** (`object`) - Tacacs (Object)

Elements:
- port
        - **port** (`integer`) - Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
      - **radius** (`object`) - Radius (Object)

Elements:
- authentication_port
- accounting_port
- enable_key_wrap
        - **authentication_port** (`integer`) - Authentication Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **accounting_port** (`integer`) - Accounting Port (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **enable_key_wrap** (`object`) - Enable Key Wrap (Object)

Elements:
- encryption_key
- message_key
          - **encryption_key** (`string`) - Encryption Key (String)
          - **message_key** (`string`) - Message Key (String)
- **external_authentication** (`object`) - External Authentication (Object)

Elements:
- enabled (required)
- aaa_attribute
  - **enabled** (`boolean`) **(required)** - Enabled (Boolean)
- Default value: false
    - Default: `false`
  - **aaa_attribute** (`string`) - AAA Attribute (String)