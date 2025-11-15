"""
Database Migration Script
Run this script to add missing columns to your database
"""
from app import app, db
from sqlalchemy import text

with app.app_context():
    try:
        with db.engine.connect() as conn:
            # Add user_id column if it doesn't exist
            try:
                conn.execute(text('ALTER TABLE post ADD COLUMN user_id INTEGER'))
                conn.commit()
                print("✓ Successfully added user_id column to post table")
            except Exception as e:
                if 'duplicate column' in str(e).lower() or 'already exists' in str(e).lower():
                    print("✓ user_id column already exists")
                else:
                    print(f"✗ Error adding user_id: {e}")
            
            # Add image_filename column if it doesn't exist
            try:
                conn.execute(text('ALTER TABLE post ADD COLUMN image_filename VARCHAR(255)'))
                conn.commit()
                print("✓ Successfully added image_filename column to post table")
            except Exception as e:
                if 'duplicate column' in str(e).lower() or 'already exists' in str(e).lower():
                    print("✓ image_filename column already exists")
                else:
                    print(f"✗ Error adding image_filename: {e}")
        
        print("\n✓ Migration completed successfully!")
    except Exception as e:
        print(f"✗ Migration error: {e}")

