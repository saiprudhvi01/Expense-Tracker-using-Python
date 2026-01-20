from app import app, db
from app import User, Expense

with app.app_context():
    # Drop all tables
    db.drop_all()
    print("Dropped all tables")
    
    # Create all tables
    db.create_all()
    print("Created all tables with new schema")
    
    print("Database reset successfully!")
