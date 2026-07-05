def calculate_ai_score(screen_time_used: int, limit: int, learning_stars: int) -> float:
    """
    Calculates a daily AI score (0-100) based on screen time usage 
    and educational engagement (learning stars).
    """
    base_score = 100.0
    
    # Penalty for going over limit (if they somehow bypass the lock)
    if screen_time_used > limit:
        overage = screen_time_used - limit
        base_score -= (overage * 0.5)  # lose 0.5 points per minute over limit
        
    # Bonus for learning stars (e.g., completing math problems negotiated with AI)
    base_score += (learning_stars * 5.0)
    
    # Cap the score between 0 and 100
    return round(min(100.0, max(0.0, base_score)), 1)

def format_duration(minutes: int) -> str:
    """
    Formats an integer representing minutes into a readable string.
    Example: 90 -> '1h 30m'
    """
    if minutes < 0:
        return "0m"
        
    if minutes < 60:
        return f"{minutes}m"
        
    hours = minutes // 60
    mins = minutes % 60
    
    if mins > 0:
        return f"{hours}h {mins}m"
    return f"{hours}h"
