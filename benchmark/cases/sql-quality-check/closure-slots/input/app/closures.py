import logging

log = logging.getLogger(__name__)


def create_closure(db, events, starts_on, ends_on, reason):
    with db.transaction() as tx:
        closure = tx.fetch_one(
            "INSERT INTO closure (starts_on, ends_on, reason) VALUES (%s, %s, %s) RETURNING *",
            [starts_on, ends_on, reason],
        )
        tx.execute(
            "INSERT INTO room_closure (closure_id, room_id) SELECT %s, id FROM room WHERE deleted_at IS NULL",
            [closure["id"]],
        )
        events.publish("closure.created", closure)
    return closure


def on_closure_created(db, closure):
    """Runs in a worker, on a connection of its own, as soon as the event is published."""
    try:
        block_slots(db, closure)
    except Exception:
        log.exception("could not block the slots of closure %s", closure["id"])


def block_slots(db, closure):
    with db.transaction() as tx:
        return tx.execute(
            """
            UPDATE slot
            SET status = 'blocked', version = version + 1
            WHERE day BETWEEN %s AND %s
              AND status = 'available'
            """,
            [closure["starts_on"], closure["ends_on"]],
        ).rowcount
