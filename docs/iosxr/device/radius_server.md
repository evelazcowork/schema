# IOSXR: radius_server

Radius Server (Object)

Elements:
- hosts
- key
- key_type
- timeout
- retransmit_retries
- retransmit_disable
- load_balance_method_least_outstanding_batch_size
- load_balance_method_least_outstanding_ignore_preferred_server
- throttle
- deadtime
- dead_criteria
- source_port_extended
- ipv4_dscp
- ipv6_dscp
- vsa_attribute_ignore_unknown
- disallow_null_username
- attribute

## Attributes

- **hosts** (`array`) - Hosts (List - Object)

Elements:
- address (required)
- auth_port (required)
- acct_port (required)
- timeout
- retransm...
  - **address** (`object`) **(required)** - Address (String, String)
  - **auth_port** (`object`) **(required)** - Auth Port (Integer, String)
  - **acct_port** (`object`) **(required)** - Acct Port (Integer, String)
  - **timeout** (`object`) - Timeout (Integer, String)
  - **retransmit** (`object`) - Retransmit (Integer, String)
  - **key** (`object`) - Key (String, String)
  - **key_type** (`object`) - Key Type (Integer, String)
  - **test_username** (`object`) - Test Username (String, String)
  - **idle_time** (`object`) - Idle Time (Integer, String)
  - **ignore_auth_port** (`boolean`) - Ignore Auth Port (Boolean)
  - **ignore_acct_port** (`boolean`) - Ignore Acct Port (Boolean)
  - **dtls_server_trustpoint** (`object`) - Dtls Server Trustpoint (String, String)
  - **radsec_server_trustpoint** (`object`) - Radsec Server Trustpoint (String, String)
- **key** (`object`) - Key (String, String)
- **key_type** (`object`) - Key Type (Integer, String)
- **timeout** (`object`) - Timeout (Integer, String)
- **retransmit_retries** (`object`) - Retransmit Retries (Integer, String)
- **retransmit_disable** (`boolean`) - Retransmit Disable (Boolean)
- **load_balance_method_least_outstanding_batch_size** (`object`) - Load Balance Method Least Outstanding Batch Size (Integer, String)
- **load_balance_method_least_outstanding_ignore_preferred_server** (`boolean`) - Load Balance Method Least Outstanding Ignore Preferred Server (Boolean)
- **throttle** (`object`) - Throttle (Object)

Elements:
- access
- access_timeout
- accounting
  - **access** (`object`) - Access (Integer, String)
  - **access_timeout** (`object`) - Access Timeout (Integer, String)
  - **accounting** (`object`) - Accounting (Integer, String)
- **deadtime** (`object`) - Deadtime (Integer, String)
- **dead_criteria** (`object`) - Dead Criteria (Object)

Elements:
- time
- tries
  - **time** (`object`) - Time (Integer, String)
  - **tries** (`object`) - Tries (Integer, String)
- **source_port_extended** (`boolean`) - Source Port Extended (Boolean)
- **ipv4_dscp** (`object`) - Ipv4 DSCP (Integer, String, String)
- **ipv6_dscp** (`object`) - IPv6 DSCP (Integer, String, String)
- **vsa_attribute_ignore_unknown** (`boolean`) - Vsa Attribute Ignore Unknown (Boolean)
- **disallow_null_username** (`boolean`) - Disallow Null Username (Boolean)
- **attribute** (`object`) - Attribute (Object)

Elements:
- acct_session_id_prepend_nas_port_id
- acct_multi_session_id_include_parent_session_id
- ...
  - **acct_session_id_prepend_nas_port_id** (`boolean`) - Acct Session ID Prepend Nas Port ID (Boolean)
  - **acct_multi_session_id_include_parent_session_id** (`boolean`) - Acct Multi Session ID Include Parent Session ID (Boolean)
  - **filter_id_11_default_direction** (`object`) - Filter ID 11 Default Direction (String, String)
  - **lists** (`array`) - Lists (List - Object)

Elements:
- name (required)
- attributes
- attribute_vendor_ids
    - **name** (`object`) **(required)** - Name (String, String)
    - **attributes** (`object`) - Attributes (String, String)
    - **attribute_vendor_ids** (`array`) - Attribute Vendor Ids (List - Object)

Elements:
- id (required)
- vendor_types
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **vendor_types** (`array`) - Vendor Types (List - Object)

Elements:
- id (required)
        - **id** (`object`) **(required)** - ID (Integer, String)