# IOSXE: pim

Pim (Object)

Elements:
- autorp
- autorp_listener
- bsr_candidate_interface_type
- bsr_candidate_interface_id
- bsr_candidate_mask
- bsr_candidate_priority
- bsr_candidate_accept_rp_candidate
- register_source_interface_type
- register_source_interface_id
- ssm_range
- ssm_default
- rp_address
- rp_address_override
- rp_address_bidir
- rp_addresses
- rp_candidates
- vrfs

## Attributes

- **autorp** (`boolean`) - Autorp (Boolean)
- **autorp_listener** (`boolean`) - Autorp Listener (Boolean)
- **bsr_candidate_interface_type** (`object`) - Bsr Candidate Interface Type (String, String)
- **bsr_candidate_interface_id** (`object`) - Bsr Candidate Interface ID (String, Integer)
- **bsr_candidate_mask** (`object`) - Bsr Candidate Mask (Integer, String)
- **bsr_candidate_priority** (`object`) - Bsr Candidate Priority (Integer, String)
- **bsr_candidate_accept_rp_candidate** (`string`) - Bsr Candidate Accept Rp Candidate (String)
- **register_source_interface_type** (`object`) - Register Source Interface Type (String, String)
- **register_source_interface_id** (`object`) - Register Source Interface ID (String, Integer)
- **ssm_range** (`string`) - Ssm Range (String)
- **ssm_default** (`boolean`) - Ssm Default (Boolean)
- **rp_address** (`object`) - Rp Address (String, String)
- **rp_address_override** (`boolean`) - Rp Address Override (Boolean)
- **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
- **rp_addresses** (`array`) - Rp Addresses (List - Object)

Elements:
- access_list (required)
- rp_address
- override
- bidir
  - **access_list** (`string`) **(required)** - Access List (String)
  - **rp_address** (`object`) - Rp Address (String, String)
  - **override** (`boolean`) - Override (Boolean)
  - **bidir** (`boolean`) - Bidir (Boolean)
- **rp_candidates** (`array`) - Rp Candidates (List - Object)

Elements:
- interface (required)
- group_list
- interval
- priority
- bidir
  - **interface** (`string`) **(required)** - Interface (String)
  - **group_list** (`string`) - Group List (String)
  - **interval** (`object`) - Interval (Integer, String)
  - **priority** (`object`) - Priority (Integer, String)
  - **bidir** (`boolean`) - Bidir (Boolean)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- autorp
- autorp_listener
- bsr_candidate_interface_type
- bsr_candida...
  - **vrf** (`string`) **(required)** - VRF (String)
  - **autorp** (`boolean`) - Autorp (Boolean)
  - **autorp_listener** (`boolean`) - Autorp Listener (Boolean)
  - **bsr_candidate_interface_type** (`object`) - Bsr Candidate Interface Type (String, String)
  - **bsr_candidate_interface_id** (`object`) - Bsr Candidate Interface ID (String, Integer)
  - **bsr_candidate_mask** (`object`) - Bsr Candidate Mask (Integer, String)
  - **bsr_candidate_priority** (`object`) - Bsr Candidate Priority (Integer, String)
  - **bsr_candidate_accept_rp_candidate** (`string`) - Bsr Candidate Accept Rp Candidate (String)
  - **register_source_interface_type** (`object`) - Register Source Interface Type (String, String)
  - **register_source_interface_id** (`object`) - Register Source Interface ID (String, Integer)
  - **cache_rpf_oif** (`boolean`) - Cache Rpf Oif (Boolean)
  - **ssm_range** (`string`) - Ssm Range (String)
  - **ssm_default** (`boolean`) - Ssm Default (Boolean)
  - **rp_address** (`object`) - Rp Address (String, String)
  - **rp_address_override** (`boolean`) - Rp Address Override (Boolean)
  - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
  - **rp_addresses** (`array`) - Rp Addresses (List - Object)

Elements:
- access_list (required)
- rp_address
- override
- bidir
    - **access_list** (`string`) **(required)** - Access List (String)
    - **rp_address** (`object`) - Rp Address (String, String)
    - **override** (`boolean`) - Override (Boolean)
    - **bidir** (`boolean`) - Bidir (Boolean)
  - **rp_candidates** (`array`) - Rp Candidates (List - Object)

Elements:
- interface (required)
- group_list
- interval
- priority
- bidir
    - **interface** (`string`) **(required)** - Interface (String)
    - **group_list** (`string`) - Group List (String)
    - **interval** (`object`) - Interval (Integer, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **bidir** (`boolean`) - Bidir (Boolean)