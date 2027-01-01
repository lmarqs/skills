-- up
UPDATE dispatch d
SET recipients_count = counts.recipients_count
FROM (
  SELECT d2.id, count(DISTINCT p.recipient_id) AS recipients_count
  FROM dispatch d2
  LEFT JOIN dispatch_item di ON di.dispatch_id = d2.id AND di.deleted_at IS NULL
  LEFT JOIN parcel p ON p.id = di.parcel_id AND p.deleted_at IS NULL
  WHERE d2.recipients_count IS NULL
  GROUP BY d2.id
) counts
WHERE d.id = counts.id;

-- down
UPDATE dispatch SET recipients_count = NULL;
