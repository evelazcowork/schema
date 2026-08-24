# FMC: system

System (Object)

Elements:
- smart_license
- policy_assignment
- deployment

## Attributes

- **smart_license** (`object`) - Smart License (Object)

Elements:
- registration_type (required)
- force
- retain
- token
  - **registration_type** (`string`) **(required)** - Registration Type (String)
- Allowed values: REGISTER, EVALUATION
    - Allowed: `REGISTER`, `EVALUATION`
  - **force** (`boolean`) - Force (Boolean)
  - **retain** (`boolean`) - Retain (Boolean)
  - **token** (`string`) - Token (String)
- **policy_assignment** (`object`) - Policy Assignment (Object)

Elements:
- after_destroy_access_control_policy
- after_destroy_health_policy
  - **after_destroy_access_control_policy** (`string`) - After Destroy Access Control Policy (String)
  - **after_destroy_health_policy** (`string`) - After Destroy Health Policy (String)
- **deployment** (`object`) - Deployment (Object)

Elements:
- ignore_warning
- deployment_note
  - **ignore_warning** (`boolean`) - Ignore Warning (Boolean)
  - **deployment_note** (`string`) - Deployment Note (String)