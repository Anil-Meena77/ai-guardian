import re
from app.models.models import User

def validate_parent_pin(user: User, pin: str) -> bool:
    """
    Validates that the provided PIN matches the parent's hashed PIN.
    Returns False if the user is not a parent or PIN is incorrect.
    """
    if user.role != 'parent':
        return False
    return user.check_pin(pin)

def is_safe_input(text: str) -> bool:
    """
    A lightweight, immediate keyword check to prevent egregiously inappropriate 
    inputs before they even reach the AI Safety Guardian.
    """
    if not text:
        return True
        
    # In a production app, this list would be comprehensive or use an external API.
    blocked_keywords = [
        'violence', 'hack', 'banned_word_1', 'banned_word_2'
    ]
    
    text_lower = text.lower()
    for word in blocked_keywords:
        if word in text_lower:
            return False
            
    return True
