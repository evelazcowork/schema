# CATALYST_CENTER: templates

Templates (Object)

Elements:
- projects
- tags

## Attributes

- **projects** (`array`) - Projects (List - Object)

Elements:
- name (required)
- description
- onboarding_templates
- dayn_templates
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)
  - **onboarding_templates** (`array`) - Onboarding Templates (List - Object)

Elements:
- name (required)
- description
- language
- device_types
- software_typ...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **language** (`string`) - Language (String)
- Allowed values: JINJA, VELOCITY
      - Allowed: `JINJA`, `VELOCITY`
    - **device_types** (`array`) - Device Types (List - Object)

Elements:
- product_family (required)
- product_series
- product_type
      - **product_family** (`string`) **(required)** - Product Family (String)
      - **product_series** (`string`) - Product Series (String)
      - **product_type** (`string`) - Product Type (String)
    - **software_type** (`string`) - Software Type (String)
    - **software_version** (`string`) - Software Version (String)
    - **variables** (`array`) - Variables (List - Object)

Elements:
- name (required)
- field_name
- required
- data_type (required)
- hint_text
- defa...
      - **name** (`string`) **(required)** - Name (String)
      - **field_name** (`string`) - Field Name (String)
      - **required** (`boolean`) - Required (Boolean)
      - **data_type** (`string`) **(required)** - Data Type (String)
- Allowed values: STRING, INTEGER, IPADDRESS, MACADDRESS, SECTIONDIVIDER
        - Allowed: `STRING`, `INTEGER`, `IPADDRESS`, `MACADDRESS`, `SECTIONDIVIDER`
      - **hint_text** (`string`) - Hint Text (String)
      - **default_value** (`string`) - Default Value (String)
      - **additional_info** (`string`) - Additional Info (String)
    - **tags** (`array`) - Tags (List - String)
    - **containing_templates** (`array`) - Containing Templates (List - String)
    - **composite** (`boolean`) - Composite (Boolean)
    - **redeploy_template** (`string`) - Redeploy Template (String)
- Allowed values: ALWAYS, NEVER, ON_CHANGE
      - Allowed: `ALWAYS`, `NEVER`, `ON_CHANGE`
  - **dayn_templates** (`array`) - Dayn Templates (List - Object)

Elements:
- name (required)
- description
- language
- device_types
- software_type
- so...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **language** (`string`) - Language (String)
- Allowed values: JINJA, VELOCITY
      - Allowed: `JINJA`, `VELOCITY`
    - **device_types** (`array`) - Device Types (List - Object)

Elements:
- product_family (required)
- product_series
- product_type
      - **product_family** (`string`) **(required)** - Product Family (String)
      - **product_series** (`string`) - Product Series (String)
      - **product_type** (`string`) - Product Type (String)
    - **software_type** (`string`) - Software Type (String)
    - **software_version** (`string`) - Software Version (String)
    - **variables** (`array`) - Variables (List - Object)

Elements:
- name (required)
- field_name
- required
- data_type (required)
- hint_text
- defa...
      - **name** (`string`) **(required)** - Name (String)
      - **field_name** (`string`) - Field Name (String)
      - **required** (`boolean`) - Required (Boolean)
      - **data_type** (`string`) **(required)** - Data Type (String)
- Allowed values: STRING, INTEGER, IPADDRESS, MACADDRESS, SECTIONDIVIDER
        - Allowed: `STRING`, `INTEGER`, `IPADDRESS`, `MACADDRESS`, `SECTIONDIVIDER`
      - **hint_text** (`string`) - Hint Text (String)
      - **default_value** (`string`) - Default Value (String)
      - **additional_info** (`string`) - Additional Info (String)
    - **tags** (`array`) - Tags (List - String)
    - **containing_templates** (`array`) - Containing Templates (List - String)
    - **composite** (`boolean`) - Composite (Boolean)
    - **redeploy_template** (`string`) - Redeploy Template (String)
- Allowed values: ALWAYS, NEVER, ON_CHANGE
      - Allowed: `ALWAYS`, `NEVER`, `ON_CHANGE`
- **tags** (`array`) - Tags (List - Object)

Elements:
- name (required)
- description
  - **name** (`string`) **(required)** - Name (String)
  - **description** (`string`) - Description (String)