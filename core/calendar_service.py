"""
Calendar Service - Manage calendar and schedule meetings
"""

from datetime import datetime, timedelta
import json
import os
from pathlib import Path

class CalendarService:
    """Calendar and scheduling management"""
    
    def __init__(self):
        """Initialize calendar service"""
        self.calendar_dir = Path("data/calendar")
        self.calendar_dir.mkdir(parents=True, exist_ok=True)
        self.events_file = self.calendar_dir / "events.json"
        
        # Load events
        self.events = self._load_events()
    
    def _load_events(self):
        """Load events from file"""
        try:
            if self.events_file.exists():
                with open(self.events_file, 'r') as f:
                    return json.load(f)
        except:
            pass
        return []
    
    def _save_events(self):
        """Save events to file"""
        try:
            with open(self.events_file, 'w') as f:
                json.dump(self.events, f, indent=2)
        except Exception as e:
            print(f"Error saving events: {e}")
    
    def schedule_meeting(self, title, date_time, duration_minutes=60, participants=None, location=None):
        """
        Schedule a new meeting
        
        Args:
            title: Meeting title
            date_time: Meeting date/time (string or datetime)
            duration_minutes: Meeting duration in minutes
            participants: List of participants
            location: Meeting location
        
        Returns:
            dict: Scheduled meeting details
        """
        event = {
            'id': len(self.events) + 1,
            'type': 'meeting',
            'title': title,
            'date_time': str(date_time),
            'duration_minutes': duration_minutes,
            'participants': participants or [],
            'location': location or 'TBD',
            'created': datetime.now().isoformat(),
            'status': 'scheduled'
        }
        
        self.events.append(event)
        self._save_events()
        
        return {
            'success': True,
            'message': f'Meeting scheduled: {title}',
            'event': event
        }
    
    def add_event(self, title, date_time, event_type='task', description=None):
        """
        Add a calendar event
        
        Args:
            title: Event title
            date_time: Event date/time
            event_type: Type of event (meeting, task, reminder, etc.)
            description: Event description
        
        Returns:
            dict: Created event
        """
        event = {
            'id': len(self.events) + 1,
            'type': event_type,
            'title': title,
            'date_time': str(date_time),
            'description': description,
            'created': datetime.now().isoformat(),
            'status': 'active'
        }
        
        self.events.append(event)
        self._save_events()
        
        return event
    
    def get_today_schedule(self):
        """
        Get today's schedule
        
        Returns:
            list: Today's events
        """
        today = datetime.now().date()
        
        today_events = []
        for event in self.events:
            try:
                event_date = datetime.fromisoformat(event['date_time']).date()
                if event_date == today and event.get('status') != 'cancelled':
                    today_events.append(event)
            except:
                continue
        
        # Sort by time
        today_events.sort(key=lambda x: x['date_time'])
        
        return today_events
    
    def get_upcoming_events(self, days=7):
        """
        Get upcoming events
        
        Args:
            days: Number of days to look ahead
        
        Returns:
            list: Upcoming events
        """
        now = datetime.now()
        future = now + timedelta(days=days)
        
        upcoming = []
        for event in self.events:
            try:
                event_date = datetime.fromisoformat(event['date_time'])
                if now <= event_date <= future and event.get('status') != 'cancelled':
                    upcoming.append(event)
            except:
                continue
        
        upcoming.sort(key=lambda x: x['date_time'])
        
        return upcoming
    
    def find_free_slots(self, date, duration_minutes=60):
        """
        Find free time slots on a given date
        
        Args:
            date: Target date
            duration_minutes: Required duration
        
        Returns:
            list: Available time slots
        """
        # Get events for that day
        target_date = datetime.strptime(date, '%Y-%m-%d').date() if isinstance(date, str) else date
        
        day_events = []
        for event in self.events:
            try:
                event_date = datetime.fromisoformat(event['date_time']).date()
                if event_date == target_date and event.get('status') != 'cancelled':
                    day_events.append(event)
            except:
                continue
        
        # Define business hours
        business_start = datetime.combine(target_date, datetime.min.time().replace(hour=9))
        business_end = datetime.combine(target_date, datetime.min.time().replace(hour=17))
        
        # Find gaps (simplified)
        free_slots = []
        if not day_events:
            free_slots.append({
                'start': business_start.strftime('%H:%M'),
                'end': business_end.strftime('%H:%M'),
                'duration': 480  # 8 hours
            })
        else:
            # This is simplified - in production, would calculate actual gaps
            free_slots.append({
                'start': '14:00',
                'end': '15:00',
                'duration': 60
            })
        
        return free_slots
    
    def cancel_event(self, event_id):
        """
        Cancel an event
        
        Args:
            event_id: Event ID to cancel
        
        Returns:
            dict: Cancellation status
        """
        for event in self.events:
            if event.get('id') == event_id:
                event['status'] = 'cancelled'
                event['cancelled_at'] = datetime.now().isoformat()
                self._save_events()
                
                return {
                    'success': True,
                    'message': f"Event cancelled: {event['title']}"
                }
        
        return {
            'success': False,
            'message': f"Event {event_id} not found"
        }
    
    def reschedule_event(self, event_id, new_date_time):
        """
        Reschedule an event
        
        Args:
            event_id: Event ID
            new_date_time: New date/time
        
        Returns:
            dict: Reschedule status
        """
        for event in self.events:
            if event.get('id') == event_id:
                old_time = event['date_time']
                event['date_time'] = str(new_date_time)
                event['rescheduled'] = True
                event['original_time'] = old_time
                self._save_events()
                
                return {
                    'success': True,
                    'message': f"Event rescheduled from {old_time} to {new_date_time}"
                }
        
        return {
            'success': False,
            'message': f"Event {event_id} not found"
        }
    
    def get_calendar_summary(self):
        """
        Get calendar summary
        
        Returns:
            dict: Calendar statistics
        """
        now = datetime.now()
        
        active_events = [e for e in self.events if e.get('status') != 'cancelled']
        today_events = self.get_today_schedule()
        upcoming = self.get_upcoming_events(7)
        
        summary = {
            'total_events': len(active_events),
            'today': len(today_events),
            'upcoming_week': len(upcoming),
            'next_event': upcoming[0] if upcoming else None,
            'busy_level': 'High' if len(upcoming) > 10 else 'Moderate' if len(upcoming) > 5 else 'Light'
        }
        
        return summary
    
    def send_reminders(self):
        """
        Check for events that need reminders
        
        Returns:
            list: Events requiring reminders
        """
        now = datetime.now()
        reminder_threshold = timedelta(hours=1)
        
        reminders = []
        for event in self.events:
            try:
                event_time = datetime.fromisoformat(event['date_time'])
                time_until = event_time - now
                
                if timedelta(0) < time_until <= reminder_threshold and event.get('status') != 'cancelled':
                    reminders.append({
                        'event': event['title'],
                        'time': event['date_time'],
                        'minutes_until': int(time_until.total_seconds() / 60)
                    })
            except:
                continue
        
        return reminders
