# V Grand - Scan, Scratch, Win

1st Anniversary reward campaign for V Grand Family Restaurant, Kandukur. 100 rewards, 25 Dec 2026.

| Page | For |
|---|---|
| `/scratch` | Customers (the poster QR opens this) |
| `/scratch/staff` | Counter staff: check codes, mark used, download contacts |

## Setup

1. Supabase: open the SQL Editor and run `schema.sql`.
2. Vercel: Add New > Project, import this repository, and add these environment variables before deploying:

| Name | Value |
|---|---|
| `SECRET_KEY` | 40 or more random characters |
| `SUPABASE_URL` | Supabase project URL |
| `SUPABASE_SERVICE_KEY` | Supabase service-role key |
| `VG_STAFF_PIN` | Staff password, 8 or more characters |

3. Test: set `VG_CAMPAIGN_DATE` to today (`YYYY-MM-DD`) and redeploy. Afterwards remove it, redeploy,
   and run the reset query at the top of `schema.sql`.

This repository is public: never commit keys or the staff PIN.
