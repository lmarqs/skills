def close_dispatch(db, depot_id, parcel_ids):
    """Create the dispatch and its items. Items never change after this."""
    with db.transaction() as tx:
        dispatch_id = tx.fetch_value("INSERT INTO dispatch (depot_id) VALUES (%s) RETURNING id", [depot_id])
        tx.execute_many(
            "INSERT INTO dispatch_item (dispatch_id, parcel_id) VALUES (%s, %s)",
            [(dispatch_id, parcel_id) for parcel_id in parcel_ids],
        )
        tx.execute(
            """
            UPDATE dispatch SET recipients_count = (
              SELECT count(DISTINCT recipient_id) FROM parcel WHERE id = ANY(%s) AND deleted_at IS NULL
            ) WHERE id = %s
            """,
            [parcel_ids, dispatch_id],
        )
    return dispatch_id


def list_dispatches(db, depot_id, page):
    return db.fetch_all(
        """
        SELECT id, closed_at, recipients_count
        FROM dispatch
        WHERE depot_id = %s AND deleted_at IS NULL
        ORDER BY closed_at DESC, id DESC
        LIMIT 50 OFFSET %s
        """,
        [depot_id, page * 50],
    )
