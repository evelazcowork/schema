# CATALYST_CENTER: authentication_templates

Authentication Templates (List - Object)

Elements:
- name (required)
- dot1x_to_mab_fallback_timeout
- wake_on_lan
- number_of_hosts
- bpdu_guard
- authentication_order
- pre_auth_acl

## Attributes

- **name** (`string`) **(required)** - Name (String)
- Default value: No Authentication
  - Default: `No Authentication`
- **dot1x_to_mab_fallback_timeout** (`integer`) - Dot1X To Mab Fallback Timeout (Integer)
- Default value: 21
- Minimum value: 3
- Maximum value: 120
  - Default: `21` | Range: 3 - 120
- **wake_on_lan** (`boolean`) - Wake On Lan (Boolean)
- Default value: false
  - Default: `false`
- **number_of_hosts** (`string`) - Number Of Hosts (String)
- Default value: Unlimited
- Allowed values: Unlimited, Single
  - Allowed: `Unlimited`, `Single` | Default: `Unlimited`
- **bpdu_guard** (`boolean`) - BPDU Guard (Boolean)
- Default value: true
  - Default: `true`
- **authentication_order** (`string`) - Authentication Order (String)
- Default value: dot1x
- Allowed values: mac, dot1x
  - Allowed: `mac`, `dot1x` | Default: `dot1x`
- **pre_auth_acl** (`object`) - Pre Auth ACL (Object)

Elements:
- enabled
- implicit_action
- description
- access_contracts
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **implicit_action** (`string`) - Implicit Action (String)
- Allowed values: DENY, PERMIT
    - Allowed: `DENY`, `PERMIT`
  - **description** (`string`) - Description (String)
  - **access_contracts** (`array`) - Access Contracts (List - Object)

Elements:
- action (required)
- port (required)
- protocol (required)
    - **action** (`string`) **(required)** - Action (String)
- Allowed values: PERMIT, DENY
      - Allowed: `PERMIT`, `DENY`
    - **port** (`string`) **(required)** - Port (String)
- Allowed values: domain, bootpc, bootps
      - Allowed: `domain`, `bootpc`, `bootps`
    - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TCP, UDP, TCP_UDP
      - Allowed: `TCP`, `UDP`, `TCP_UDP`