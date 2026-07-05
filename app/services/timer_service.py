from datetime import datetime, timezone
from app.extensions import db
from app.models.models import Session, User

class TimerService:
    """
    Manages screen time sessions, calculating remaining time, and enforcing limits.
    """
    @staticmethod
    def start_session(user_id: int):
        user = db.session.get(User, user_id)
        if not user:
            return False, "User not found"
        
        # Close any active sessions first
        active_session = Session.query.filter_by(user_id=user_id, is_active=True).first()
        if active_session:
            TimerService.end_session(user_id)
            
        new_session = Session(user_id=user_id, start_time=datetime.now(timezone.utc), is_active=True)
        db.session.add(new_session)
        db.session.commit()
        return True, "Session started"

    @staticmethod
    def end_session(user_id: int):
        session = Session.query.filter_by(user_id=user_id, is_active=True).first()
        if session:
            session.end_time = datetime.now(timezone.utc)
            session.is_active = False
            duration = (session.end_time - session.start_time).total_seconds() / 60.0
            session.duration_minutes = int(duration)
            
            # Update user's total used screen time
            user = db.session.get(User, user_id)
            if user:
                user.screen_time_used += session.duration_minutes
                
            db.session.commit()
            return True, f"Session ended. Duration: {session.duration_minutes} mins"
        return False, "No active session found"
        
    @staticmethod
    def get_remaining_time(user_id: int) -> int:
        """Returns remaining time in minutes."""
        user = db.session.get(User, user_id)
        if not user:
            return 0
            
        remaining = user.screen_time_limit - user.screen_time_used
        
        # Subtract the duration of the current active session, if any
        session = Session.query.filter_by(user_id=user_id, is_active=True).first()
        if session:
            current_duration = (datetime.now(timezone.utc) - session.start_time).total_seconds() / 60.0
            remaining -= int(current_duration)
            
        return max(0, remaining)
        
    @staticmethod
    def add_bonus_time(user_id: int, minutes: int):
        """Called when a child successfully negotiates for extra time."""
        user = db.session.get(User, user_id)
        if user:
            user.screen_time_limit += minutes
            db.session.commit()
            return True
        return False
