# SDWAN: settings

Settings (Object)

Elements:
- cloud_provider_settings

## Attributes

- **cloud_provider_settings** (`object`) - Cloud Provider Settings (Object)

Elements:
- cisco_sse_auth_key
- cisco_sse_auth_secret
- cisco_sse_context_sharing
- c...
  - **cisco_sse_auth_key** (`string`) - Cisco Sse Auth Key (String)
  - **cisco_sse_auth_secret** (`string`) - Cisco Sse Auth Secret (String)
- Minimum length: 1
- Maximum length: 128
    - Length: 1 - 128
  - **cisco_sse_context_sharing** (`boolean`) - Cisco Sse Context Sharing (Boolean)
  - **cisco_sse_org_id** (`string`) - Cisco Sse Org ID (String)
    - Pattern: `^[0-9]+$`
  - **umbrella_auth_key_v2** (`string`) - Umbrella Auth Key V2 (String)
  - **umbrella_auth_secret_v2** (`string`) - Umbrella Auth Secret V2 (String)
- Minimum length: 1
- Maximum length: 128
    - Length: 1 - 128
  - **umbrella_dns_auth_key** (`string`) - Umbrella DNS Auth Key (String)
  - **umbrella_dns_auth_secret** (`string`) - Umbrella DNS Auth Secret (String)
  - **umbrella_org_id** (`string`) - Umbrella Org ID (String)
    - Pattern: `^[0-9]+$`
  - **umbrella_sig_auth_key** (`string`) - Umbrella Sig Auth Key (String)
  - **umbrella_sig_auth_secret** (`string`) - Umbrella Sig Auth Secret (String)
  - **zscaler_organization** (`string`) - Zscaler Organization (String)
  - **zscaler_partner_base_uri** (`string`) - Zscaler Partner Base Uri (String)
  - **zscaler_partner_key** (`string`) - Zscaler Partner Key (String)
  - **zscaler_password** (`string`) - Zscaler Password (String)
  - **zscaler_username** (`string`) - Zscaler Username (String)