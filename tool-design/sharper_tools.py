from langchain_core.tools import tool
from pydantic import BaseModel, Field

# Bad: Three separate tools the agent must choreograph
@tool
def list_available_users() -> list:
    """List all users and their availability."""
    pass

@tool
def find_open_time_slots(user_ids: list) -> list:
    """Find time slots where all specified users are free."""
    pass

@tool
def create_calendar_event(title: str, time: str, attendees: list) -> dict:
    """Create a calendar event."""
    pass

# Good: One tool that handles the full workflow
class ScheduleEventInput(BaseModel):
    title: str = Field(description="Title of the meeting")
    attendees: list[str] = Field(description="Names or emails of attendees")
    duration_minutes: int = Field(default=30)
    preferred_day: str = Field(description="Preferred day")

@tool(args_schema=ScheduleEventInput)
def schedule_meeting(title: str, attendees: list[str], 
                     duration_minutes: int, preferred_day: str) -> dict:
    """Schedule a meeting by finding mutual availability and creating the event.
    
    Handles the full workflow: finds attendees, checks availability,
    picks the best slot, and creates the event.
    
    Returns:
        Confirmation with meeting time, attendees, and calendar link.
    """
    users = resolve_users(attendees)
    slots = find_mutual_availability(users, preferred_day, duration_minutes)
    best_slot = slots[0]
    event = create_event(title, best_slot, users)
    return {
        "status": "scheduled",
        "time": best_slot,
        "attendees": [u["name"] for u in users],
        "link": event["link"]
    }