"""
Round 1 Python challenge (variant: equipment-scans, week 2026-W52)

Every time a piece of equipment is checked out or returned, the yard
scanner sends a scan event.

Each event looks like this:

    {"scan_id": "s1", "equipment_id": "CHIPPER-1", "holder": "Crew A", "scanned_at": "2026-05-11T06:50:00"}

Write current_holder(events) that returns a dict of {equipment_id: holder}
with who holds each piece of equipment right now, based on its most recent scan.

Note: the sender sometimes delivers the same event more than once.

For EVENTS below, the expected result is:

    {"CHIPPER-1": "Crew C", "MOWER-3": "Crew B"}
"""

EVENTS = [
    {"scan_id": "s1", "equipment_id": "CHIPPER-1", "holder": "Crew A", "scanned_at": "2026-05-11T06:50:00"},
    {"scan_id": "s2", "equipment_id": "MOWER-3", "holder": "Crew B", "scanned_at": "2026-05-11T07:00:00"},
    {"scan_id": "s3", "equipment_id": "CHIPPER-1", "holder": "Yard", "scanned_at": "2026-05-11T12:00:00"},
    {"scan_id": "s3", "equipment_id": "CHIPPER-1", "holder": "Yard", "scanned_at": "2026-05-11T12:00:00"},
    {"scan_id": "s4", "equipment_id": "CHIPPER-1", "holder": "Crew C", "scanned_at": "2026-05-11T13:10:00"},
]


def current_holder(events):
    raise NotImplementedError("Your code goes here")


if __name__ == "__main__":
    print(current_holder(EVENTS))
