-- up
ALTER TABLE dispatch ADD COLUMN recipients_count integer;

-- down
ALTER TABLE dispatch DROP COLUMN recipients_count;
