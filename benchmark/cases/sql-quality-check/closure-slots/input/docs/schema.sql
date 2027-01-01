CREATE TABLE room (
  id bigint PRIMARY KEY,
  building_id bigint NOT NULL,
  deleted_at timestamptz
);

CREATE TABLE closure (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  starts_on date NOT NULL,
  ends_on date NOT NULL,
  reason text NOT NULL
);

CREATE TABLE room_closure (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  closure_id bigint NOT NULL REFERENCES closure (id),
  room_id bigint NOT NULL REFERENCES room (id),
  deleted_at timestamptz,
  UNIQUE (closure_id, room_id)
);

-- about 9 million rows; 240,000 are available between 2026-12-19 and 2027-01-06
CREATE TABLE slot (
  id bigint PRIMARY KEY,
  room_id bigint NOT NULL REFERENCES room (id),
  day date NOT NULL,
  starts_at time NOT NULL,
  status text NOT NULL CHECK (status IN ('available', 'booked', 'blocked')),
  version integer NOT NULL DEFAULT 0
);
CREATE INDEX slot_day_status ON slot (day, status);
CREATE INDEX slot_room_day ON slot (room_id, day);
