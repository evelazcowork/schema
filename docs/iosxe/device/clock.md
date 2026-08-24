# IOSXE: clock

Clock (Object)

Elements:
- calendar_valid
- summer_time
- timezone
- timezone_offset_hours
- timezone_offset_minutes

## Attributes

- **calendar_valid** (`boolean`) - Calendar Valid (Boolean)
- **summer_time** (`object`) - Summer Time (Object)

Elements:
- zone
- date
- recurring
  - **zone** (`string`) - Zone (String)
  - **date** (`object`) - Date (Object)

Elements:
- enable
- start_day
- start_month
- start_year
- start_time
- end_day
- end_month
- end_year
-...
    - **enable** (`boolean`) - Enable (Boolean)
    - **start_day** (`object`) - Start Day (Integer, String)
    - **start_month** (`object`) - Start Month (String, String)
    - **start_year** (`object`) - Start Year (Integer, String)
    - **start_time** (`string`) - Start Time (String)
    - **end_day** (`object`) - End Day (Integer, String)
    - **end_month** (`object`) - End Month (String, String)
    - **end_year** (`object`) - End Year (Integer, String)
    - **end_time** (`string`) - End Time (String)
    - **offset** (`object`) - Offset (Integer, String)
  - **recurring** (`object`) - Recurring (Object)

Elements:
- enable
- start_week
- start_weekday
- start_month
- start_time
- end_week
- end_weekday
...
    - **enable** (`boolean`) - Enable (Boolean)
    - **start_week** (`object`) - Start Week (Integer, String, String)
    - **start_weekday** (`object`) - Start Weekday (String, String)
    - **start_month** (`object`) - Start Month (String, String)
    - **start_time** (`string`) - Start Time (String)
    - **end_week** (`object`) - End Week (Integer, String, String)
    - **end_weekday** (`object`) - End Weekday (String, String)
    - **end_month** (`object`) - End Month (String, String)
    - **end_time** (`string`) - End Time (String)
    - **offset** (`object`) - Offset (Integer, String)
- **timezone** (`string`) - Timezone (String)
- **timezone_offset_hours** (`object`) - Timezone Offset Hours (Integer, String)
- **timezone_offset_minutes** (`object`) - Timezone Offset Minutes (Integer, String)