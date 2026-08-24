# ISE: device_administration

Device Administration (Object)

Elements:
- policy_elements
- policy_sets
- authorization_global_exception_rules

## Attributes

- **policy_elements** (`object`) - Policy Elements (Object)

Elements:
- conditions
- allowed_protocols
- tacacs_profiles
- tacacs_command_sets
- time_date...
  - **conditions** (`array`) - Conditions (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator...
    - **name** (`string`) - Name (String)
      - Pattern: `^[\w\d_\-\. ]+$`
    - **type** (`string`) **(required)** - Type (String)
- Allowed values: LibraryConditionAttributes, LibraryConditionAndBlock, LibraryConditionOrBlock
      - Allowed: `LibraryConditionAttributes`, `LibraryConditionAndBlock`, `LibraryConditionOrBlock`
    - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
      - Default: `false`
    - **dictionary_name** (`string`) - Dictionary Name (String)
    - **attribute_name** (`string`) - Attribute Name (String)
    - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
      - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
    - **attribute_value** (`string`) - Attribute Value (String)
    - **dictionary_value** (`string`) - Dictionary Value (String)
    - **description** (`string`) - Description (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
-...
      - **name** (`string`) - Name (String)
        - Pattern: `^[\w\d_\-\. ]+$`
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **description** (`string`) - Description (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
-...
        - **name** (`string`) - Name (String)
          - Pattern: `^[\w\d_\-\. ]+$`
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **description** (`string`) - Description (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
-...
          - **name** (`string`) - Name (String)
            - Pattern: `^[\w\d_\-\. ]+$`
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **description** (`string`) - Description (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
-...
            - **name** (`string`) - Name (String)
              - Pattern: `^[\w\d_\-\. ]+$`
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **description** (`string`) - Description (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- name
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
-...
  - **allowed_protocols** (`array`) - Allowed Protocols (List - Object)

Elements:
- name (required)
- description
- allow_pap_ascii
- allow_chap
- allow_ms_c...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_ ]+$`
    - **description** (`string`) - Description (String)
    - **allow_pap_ascii** (`boolean`) - Allow PAP ASCII (Boolean)
- Default value: true
      - Default: `true`
    - **allow_chap** (`boolean`) - Allow CHAP (Boolean)
- Default value: false
      - Default: `false`
    - **allow_ms_chap_v1** (`boolean`) - Allow MS CHAP V1 (Boolean)
- Default value: false
      - Default: `false`
  - **tacacs_profiles** (`array`) - Tacacs Profiles (List - Object)

Elements:
- name (required)
- description
- session_attributes
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_ ]+$`
    - **description** (`string`) - Description (String)
    - **session_attributes** (`array`) - Session Attributes (List - Object)

Elements:
- type
- name (required)
- value (required)
      - **type** (`string`) - Type (String)
- Default value: MANDATORY
- Allowed values: MANDATORY, OPTIONAL
        - Allowed: `MANDATORY`, `OPTIONAL` | Default: `MANDATORY`
      - **name** (`string`) **(required)** - Name (String)
      - **value** (`string`) **(required)** - Value (String)
  - **tacacs_command_sets** (`array`) - Tacacs Command Sets (List - Object)

Elements:
- name (required)
- description
- permit_unmatched
- commands
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **permit_unmatched** (`boolean`) - Permit Unmatched (Boolean)
- Default value: false
      - Default: `false`
    - **commands** (`array`) - Commands (List - Object)

Elements:
- grant
- command (required)
- arguments
      - **grant** (`string`) - Grant (String)
- Default value: PERMIT
- Allowed values: PERMIT, DENY, DENY_ALWAYS
        - Allowed: `PERMIT`, `DENY`, `DENY_ALWAYS` | Default: `PERMIT`
      - **command** (`string`) **(required)** - Command (String)
        - Pattern: `^[\w\d_]+$`
      - **arguments** (`string`) - Arguments (String)
  - **time_date_conditions** (`array`) - Time Date Conditions (List - Object)

Elements:
- name (required)
- description
- is_negate
- week_days
- week_days_exce...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d_\-\. ]+$`
    - **description** (`string`) - Description (String)
    - **is_negate** (`boolean`) - Is Negate (Boolean)
    - **week_days** (`array`) - Week Days (List - String)
    - **week_days_exception** (`array`) - Week Days Exception (List - String)
    - **start_date** (`string`) - Start Date (String)
    - **end_date** (`string`) - End Date (String)
    - **exception_start_date** (`string`) - Exception Start Date (String)
    - **exception_end_date** (`string`) - Exception End Date (String)
    - **start_time** (`string`) - Start Time (String)
    - **end_time** (`string`) - End Time (String)
    - **exception_start_time** (`string`) - Exception Start Time (String)
    - **exception_end_time** (`string`) - Exception End Time (String)
- **policy_sets** (`array`) - Policy Sets (List - Object)

Elements:
- name
- description
- state
- condition
- is_proxy
- service_name (required)
- a...
  - **name** (`string`) - Name (String)
    - Pattern: `^[\w\d_\-\. ]+$`
  - **description** (`string`) - Description (String)
  - **state** (`string`) - State (String)
- Default value: enabled
- Allowed values: enabled, disabled, monitor
    - Allowed: `enabled`, `disabled`, `monitor` | Default: `enabled`
  - **condition** (`object`) - Condition (Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attribute_va...
    - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
      - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
    - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
      - Default: `false`
    - **dictionary_name** (`string`) - Dictionary Name (String)
    - **attribute_name** (`string`) - Attribute Name (String)
    - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
      - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
    - **attribute_value** (`string`) - Attribute Value (String)
    - **dictionary_value** (`string`) - Dictionary Value (String)
    - **name** (`string`) - Name (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **name** (`string`) - Name (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **name** (`string`) - Name (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **name** (`string`) - Name (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **name** (`string`) - Name (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
  - **is_proxy** (`boolean`) - Is Proxy (Boolean)
- Default value: false
    - Default: `false`
  - **service_name** (`string`) **(required)** - Service Name (String)
  - **authentication_rules** (`array`) - Authentication Rules (List - Object)

Elements:
- name (required)
- state
- condition
- identity_source_name
- if_auth_f...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d\_\-\. \(\)]+$`
    - **state** (`string`) - State (String)
- Default value: enabled
- Allowed values: enabled, disabled, monitor
      - Allowed: `enabled`, `disabled`, `monitor` | Default: `enabled`
    - **condition** (`object`) - Condition (Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attribute_va...
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
        - Default: `false`
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **name** (`string`) - Name (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **name** (`string`) - Name (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **name** (`string`) - Name (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **name** (`string`) - Name (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
    - **identity_source_name** (`string`) - Identity Source Name (String)
    - **if_auth_fail** (`string`) - If Auth Fail (String)
- Default value: REJECT
- Allowed values: REJECT, CONTINUE, DROP
      - Allowed: `REJECT`, `CONTINUE`, `DROP` | Default: `REJECT`
    - **if_user_not_found** (`string`) - If User Not Found (String)
- Default value: REJECT
- Allowed values: REJECT, CONTINUE, DROP
      - Allowed: `REJECT`, `CONTINUE`, `DROP` | Default: `REJECT`
    - **if_process_fail** (`string`) - If Process Fail (String)
- Default value: DROP
- Allowed values: REJECT, CONTINUE, DROP
      - Allowed: `REJECT`, `CONTINUE`, `DROP` | Default: `DROP`
  - **authorization_rules** (`array`) - Authorization Rules (List - Object)

Elements:
- name (required)
- state
- condition
- profile
- command_sets
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d\_\-\. \(\)]+$`
    - **state** (`string`) - State (String)
- Default value: enabled
- Allowed values: enabled, disabled, monitor
      - Allowed: `enabled`, `disabled`, `monitor` | Default: `enabled`
    - **condition** (`object`) - Condition (Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attribute_va...
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
        - Default: `false`
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **name** (`string`) - Name (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **name** (`string`) - Name (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **name** (`string`) - Name (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **name** (`string`) - Name (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
    - **profile** (`string`) - Profile (String)
    - **command_sets** (`array`) - Command Sets (List - String)
  - **authorization_exception_rules** (`array`) - Authorization Exception Rules (List - Object)

Elements:
- name (required)
- state
- condition
- profile
- command_sets
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[\w\d\_\-\. \(\)]+$`
    - **state** (`string`) - State (String)
- Default value: enabled
- Allowed values: enabled, disabled, monitor
      - Allowed: `enabled`, `disabled`, `monitor` | Default: `enabled`
    - **condition** (`object`) - Condition (Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attribute_va...
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
        - Default: `false`
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **name** (`string`) - Name (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **name** (`string`) - Name (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **name** (`string`) - Name (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **name** (`string`) - Name (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
    - **profile** (`string`) - Profile (String)
    - **command_sets** (`array`) - Command Sets (List - String)
- **authorization_global_exception_rules** (`array`) - Authorization Global Exception Rules (List - Object)

Elements:
- name (required)
- state
- condition
- profile
- comman...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[\w\d\_\-\. \(\)]+$`
  - **state** (`string`) - State (String)
- Default value: enabled
- Allowed values: enabled, disabled, monitor
    - Allowed: `enabled`, `disabled`, `monitor` | Default: `enabled`
  - **condition** (`object`) - Condition (Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attribute_va...
    - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
      - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
    - **is_negate** (`boolean`) - Is Negate (Boolean)
- Default value: false
      - Default: `false`
    - **dictionary_name** (`string`) - Dictionary Name (String)
    - **attribute_name** (`string`) - Attribute Name (String)
    - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
      - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
    - **attribute_value** (`string`) - Attribute Value (String)
    - **dictionary_value** (`string`) - Dictionary Value (String)
    - **name** (`string`) - Name (String)
    - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
      - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
        - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
      - **is_negate** (`boolean`) - Is Negate (Boolean)
      - **dictionary_name** (`string`) - Dictionary Name (String)
      - **attribute_name** (`string`) - Attribute Name (String)
      - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
        - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
      - **attribute_value** (`string`) - Attribute Value (String)
      - **dictionary_value** (`string`) - Dictionary Value (String)
      - **name** (`string`) - Name (String)
      - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
        - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
          - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
        - **is_negate** (`boolean`) - Is Negate (Boolean)
        - **dictionary_name** (`string`) - Dictionary Name (String)
        - **attribute_name** (`string`) - Attribute Name (String)
        - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
          - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
        - **attribute_value** (`string`) - Attribute Value (String)
        - **dictionary_value** (`string`) - Dictionary Value (String)
        - **name** (`string`) - Name (String)
        - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
            - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
          - **is_negate** (`boolean`) - Is Negate (Boolean)
          - **dictionary_name** (`string`) - Dictionary Name (String)
          - **attribute_name** (`string`) - Attribute Name (String)
          - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
            - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
          - **attribute_value** (`string`) - Attribute Value (String)
          - **dictionary_value** (`string`) - Dictionary Value (String)
          - **name** (`string`) - Name (String)
          - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: ConditionReference, ConditionAttributes, ConditionAndBlock, ConditionOrBlock
              - Allowed: `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock`
            - **is_negate** (`boolean`) - Is Negate (Boolean)
            - **dictionary_name** (`string`) - Dictionary Name (String)
            - **attribute_name** (`string`) - Attribute Name (String)
            - **operator** (`string`) - Operator (String)
- Allowed values: contains, endsWith, equals, greaterOrEquals, greaterThan, in, ipEquals, ipGreaterTha...
              - Allowed: `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `... +14 more`
            - **attribute_value** (`string`) - Attribute Value (String)
            - **dictionary_value** (`string`) - Dictionary Value (String)
            - **name** (`string`) - Name (String)
            - **children** (`array`) - Children (List - Object)

Elements:
- type (required)
- is_negate
- dictionary_name
- attribute_name
- operator
- attrib...
  - **profile** (`string`) - Profile (String)
  - **command_sets** (`array`) - Command Sets (List - String)