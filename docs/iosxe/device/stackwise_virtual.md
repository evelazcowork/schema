# IOSXE: stackwise_virtual

Stackwise Virtual (Object)

Elements:
- domain (required)
- dual_active_detection_pagp
- dual_active_detection_pagp_trust_channel_group
- interfaces

## Attributes

- **domain** (`object`) **(required)** - Domain (Integer, String)
- **dual_active_detection_pagp** (`boolean`) - Dual Active Detection Pagp (Boolean)
- **dual_active_detection_pagp_trust_channel_group** (`object`) - Dual Active Detection Pagp Trust Channel Group (Integer, String)
- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- type (required)
- id (required)
- link
- dual_active_detection
  - **type** (`object`) **(required)** - Type (String, String)
  - **id** (`string`) **(required)** - ID (String)
  - **link** (`object`) - Link (Integer, String)
  - **dual_active_detection** (`boolean`) - Dual Active Detection (Boolean)