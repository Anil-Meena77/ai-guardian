from datetime import datetime, timezone
from app.extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    role = db.Column(db.String(20), default='child', nullable=False) # 'parent' or 'child'
    pin_hash = db.Column(db.String(256)) # 4-digit PIN for parent, hashed
    password_hash = db.Column(db.String(256))
    
    # Child specific fields
    learning_stars = db.Column(db.Integer, default=0)
    screen_time_used = db.Column(db.Integer, default=0) # in minutes for today
    screen_time_limit = db.Column(db.Integer, default=120) # in minutes per day
    ai_score = db.Column(db.Float, default=100.0) # Daily/Weekly AI Score
    
    sessions = db.relationship('Session', backref='user', lazy='dynamic', cascade="all, delete-orphan")
    activities = db.relationship('Activity', backref='user', lazy='dynamic', cascade="all, delete-orphan")

    def set_pin(self, pin):
        self.pin_hash = generate_password_hash(pin)

    def check_pin(self, pin):
        if not self.pin_hash:
            return False
        return check_password_hash(self.pin_hash, pin)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)

class Session(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    start_time = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    end_time = db.Column(db.DateTime)
    duration_minutes = db.Column(db.Integer)
    is_active = db.Column(db.Boolean, default=True)

class Activity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    activity_type = db.Column(db.String(50), nullable=False) # 'negotiation', 'educational', 'warning'
    description = db.Column(db.String(500))
    agent_involved = db.Column(db.String(50)) # Which AI agent was involved
    score_change = db.Column(db.Float, default=0.0)
    
class AgentLog(db.Model):
    """To track the reasoning and actions of the agents for transparency/visualization"""
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    agent_name = db.Column(db.String(50), nullable=False)
    action = db.Column(db.String(255))
    reasoning = db.Column(db.Text)
    target_user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
