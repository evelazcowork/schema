# IOSXR: mpls_oam

Mpls Oam (Object)

Elements:
- dpm
- echo
- enable

## Attributes

- **dpm** (`object`) - Dpm (Object)

Elements:
- downstream_ecmp_faults
- interval
- pps
  - **downstream_ecmp_faults** (`boolean`) - Downstream Ecmp Faults (Boolean)
  - **interval** (`object`) - Interval (Integer, String)
  - **pps** (`object`) - PPS (Integer, String)
- **echo** (`object`) - Echo (Object)

Elements:
- disable_vendor_extension
- reply_mode_control_channel_allow_reverse_lsp
- revision
  - **disable_vendor_extension** (`boolean`) - Disable Vendor Extension (Boolean)
  - **reply_mode_control_channel_allow_reverse_lsp** (`boolean`) - Reply Mode Control Channel Allow Reverse Lsp (Boolean)
  - **revision** (`object`) - Revision (Integer, String)
- **enable** (`boolean`) - Enable (Boolean)