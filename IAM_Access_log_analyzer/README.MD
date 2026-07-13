# IAM Access Log Analyzer

A small Python tool that reads an IAM-style access log file and produces a
security summary — built as a hands-on project to apply functions,
dictionaries, `try/except` error handling, and file I/O together.

## What it does

- **Reads a raw access log** line by line, safely handling a missing file
  (`FileNotFoundError`) and skipping malformed/blank lines without crashing.
- **Counts failed login attempts per user** and flags any user with **2 or
  more `LOGIN_FAILED`** entries — a simple brute-force/credential-stuffing
  signal.
- **Writes a summary report** (`write.txt`) listing every user and their
  failed-login count.
- **Tracks every user's total activity** in the log (`get_distinct_users`),
  which also doubles as a distinct-user list (dictionary keys are always
  unique, so no duplicates are ever stored).

## Files

| File | Purpose |
|---|---|
| `Acess_log_analyzer.py` | Main script — `log_analyzer()` and `get_distinct_users()` |
| `access.log` | Sample IAM log used for testing, including a blank line and one deliberately malformed line |
| `write.txt` | Generated report output (failed-login summary) |

## Log format

Each line follows:
```
<date> <time> <EVENT_TYPE> user=<username> [resource=<resource_name>]
```

Example:
```
2026-07-09 09:32:45 LOGIN_FAILED user=ravi
2026-07-09 09:20:11 ACCESS_GRANTED user=shravanthi resource=payroll_db
```

Event types used: `LOGIN_SUCCESS`, `LOGIN_FAILED`, `ACCESS_GRANTED`, `ACCESS_REVOKED`.

## How it works

### `log_analyzer(filename)`
1. Opens the file inside a `try/except FileNotFoundError` block, so a missing
   file returns `"File not found"` instead of crashing the program.
2. For every line with at least 4 space-separated fields, checks if the
   event type is `LOGIN_FAILED`.
3. Extracts the username from `user=<name>` using `.split("=")[1]`.
4. Builds a running count per user with `counts.get(user_name, 0) + 1`.
5. Filters that dictionary down to users with `count >= 2` → `flagged_users`.
6. Writes the full per-user breakdown to `write.txt`.
7. Returns `flagged_users`.

### `get_distinct_users(filename)`
1. Same safe line-parsing approach (`len(parts) >= 4`, `.split("=")`, and a
   `len(user) == 2` guard so the malformed test line never causes an
   `IndexError`).
2. Builds a dictionary of `{username: appearance_count}` using a manual
   `if/else` check instead of `.get()`, incrementing an existing entry or
   starting a new one at `1`.
3. Returns the dictionary as a list of `(username, count)` tuples.

## Running it

```bash
python3 Acess_log_analyzer.py
```

Expected output shape (values will match whatever is in `access.log`):
```
{'shravanthi': 2, 'ravi': 2}                 # flagged_users: 2+ failed logins
[('shravanthi', 5), ('unknown_user', 2), ...] # per-user total activity
```

## Design notes / lessons applied

- File operations always wrapped in `try/except` — one bad file shouldn't
  crash the whole script.
- `try/except` (or a length/format guard) is placed **around the risky
  operation itself**, not just nearby code, so it actually catches what it's
  meant to catch.
- Dictionary `.get(key, default)` and manual `if key in dict / else` are
  used interchangeably depending on the situation — both solve the "does
  this key already exist?" problem.
- This project is a deliberate bridge step before connecting Python to
  PostgreSQL with `psycopg2` — the same read → parse → aggregate → report
  pattern applies directly to a real ETL pipeline.

## Next steps

- Extend `log_analyzer` to also flag users granted access to multiple
  distinct resources (privilege-sprawl pattern).
- Merge `log_analyzer` and `get_distinct_users` into one pass over the file
  instead of two, for efficiency on larger logs.
- Port the same logic to pull data from a PostgreSQL `audit_log` table
  instead of a flat text file.