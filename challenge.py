"""
Round 1 Python challenge (variant: lead-stages, week 2026-W53)

Our CRM sends an update event whenever a sales lead moves to a new
stage.

Each event looks like this:

    {"update_id": "u1", "lead_id": "L-501", "stage": "new", "updated_at": "2026-06-08T09:00:00"}

Write latest_stage(events) that returns a dict of {lead_id: stage}
with each lead's most recent stage.

Note: the sender sometimes delivers the same event more than once.

For EVENTS below, the expected result is:

    {"L-501": "quoted", "L-502": "new"}
"""

EVENTS = [
    {"update_id": "u1", "lead_id": "L-501", "stage": "new", "updated_at": "2026-06-08T09:00:00"},
    {"update_id": "u2", "lead_id": "L-502", "stage": "new", "updated_at": "2026-06-08T09:20:00"},
    {"update_id": "u3", "lead_id": "L-501", "stage": "contacted", "updated_at": "2026-06-08T11:00:00"},
    {"update_id": "u3", "lead_id": "L-501", "stage": "contacted", "updated_at": "2026-06-08T11:00:00"},
    {"update_id": "u4", "lead_id": "L-501", "stage": "quoted", "updated_at": "2026-06-08T16:45:00"},
]


def latest_stage(events):
    raise NotImplementedError("Your code goes here")


if __name__ == "__main__":
    print(latest_stage(EVENTS))
