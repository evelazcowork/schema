# ISE: system

System (Object)

Elements:
- repositories
- licenses

## Attributes

- **repositories** (`array`) - Repositories (List - Object)

Elements:
- name (required)
- protocol (required)
- path (required)
- server_name
- user_n...
  - **name** (`string`) **(required)** - Name (String)
  - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: CDROM, DISK, FTP, HTTP, HTTPS, NFS, SFTP, TFTP
    - Allowed: `CDROM`, `DISK`, `FTP`, `HTTP`, `HTTPS`, `NFS`, `SFTP`, `TFTP`
  - **path** (`string`) **(required)** - Path (String)
  - **server_name** (`string`) - Server Name (String)
  - **user_name** (`string`) - User Name (String)
  - **password** (`string`) - Password (String)
  - **enable_pki** (`boolean`) - Enable PKI (Boolean)
- **licenses** (`array`) - Licenses (List - Object)

Elements:
- name (required)
- status
  - **name** (`string`) **(required)** - Name (String)
- Allowed values: ESSENTIAL, ADVANTAGE, PREMIER, DEVICEADMIN, VM
    - Allowed: `ESSENTIAL`, `ADVANTAGE`, `PREMIER`, `DEVICEADMIN`, `VM`
  - **status** (`string`) - Status (String)
- Default value: ENABLED
- Allowed values: ENABLED, DISABLED
    - Allowed: `ENABLED`, `DISABLED` | Default: `ENABLED`