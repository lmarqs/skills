# Closures

A closure covers every room between two dates. Creating one adds a `room_closure` row for each room and blocks the slots
that are still available on those days. Booked slots stay booked.

A building manager can keep a room open during a closure. The admin page then sets `deleted_at` on that room's
`room_closure` row and makes its slots available again.

Every database connection has a statement timeout of 30 seconds.
