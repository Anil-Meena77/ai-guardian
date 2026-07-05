from app import create_app
from app.extensions import db
from app.models.models import User

app = create_app()

def seed_users():
    with app.app_context():
        db.create_all()
        
        # Check if users already exist
        if User.query.first():
            print("Users already seeded.")
            return

        print("Seeding users...")
        
        # Create parent user
        parent = User(username='parent', role='parent')
        parent.set_password('password')
        parent.set_pin('1234')
        
        # Create child user
        child = User(username='child', role='child')
        child.set_password('password')
        child.screen_time_limit = 120
        child.screen_time_used = 0
        child.learning_stars = 10
        child.ai_score = 95.0

        db.session.add(parent)
        db.session.add(child)
        db.session.commit()
        
        print("Successfully seeded 'parent' (password: password) and 'child' (password: password) users.")

if __name__ == '__main__':
    seed_users()
