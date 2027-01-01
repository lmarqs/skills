# Database

PostgreSQL 16, one primary and one read replica.

| Table | Rows | Note |
| --- | --- | --- |
| `dispatch` | 1.9 million | Depots close about 4,000 a day, around the clock |
| `dispatch_item` | 46 million | Index on `dispatch_id` |
| `parcel` | 51 million | Primary key only |

`statement_timeout` is 30 seconds for every connection, migrations included.

The monthly recipients report runs the same count of distinct recipients over all dispatches. It takes about 6 minutes
on the replica, where its session raises the timeout.
