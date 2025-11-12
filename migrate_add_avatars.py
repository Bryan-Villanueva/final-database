"""
Database migration to add avatar column to Student and Professor tables
Run this once to update existing database
"""

from app import app, db, Student, Professor
from sqlalchemy import text

def migrate_add_avatars():
    """Add avatar column to Student and Professor tables if it doesn't exist"""
    with app.app_context():
        try:
            # Check if we're using PostgreSQL or SQLite
            db_url = app.config['SQLALCHEMY_DATABASE_URI']
            is_postgres = 'postgresql' in db_url
            
            # Check if avatar column exists in Student table
            inspector = db.inspect(db.engine)
            student_columns = [col['name'] for col in inspector.get_columns('student')]
            professor_columns = [col['name'] for col in inspector.get_columns('professor')]
            
            if 'avatar' not in student_columns:
                print("➕ Adding avatar column to Student table...")
                if is_postgres:
                    db.session.execute(text('ALTER TABLE student ADD COLUMN avatar TEXT'))
                else:
                    db.session.execute(text('ALTER TABLE student ADD COLUMN avatar TEXT'))
                db.session.commit()
                print("✅ Avatar column added to Student table")
            else:
                print("✓ Avatar column already exists in Student table")
            
            if 'avatar' not in professor_columns:
                print("➕ Adding avatar column to Professor table...")
                if is_postgres:
                    db.session.execute(text('ALTER TABLE professor ADD COLUMN avatar TEXT'))
                else:
                    db.session.execute(text('ALTER TABLE professor ADD COLUMN avatar TEXT'))
                db.session.commit()
                print("✅ Avatar column added to Professor table")
            else:
                print("✓ Avatar column already exists in Professor table")
            
            print("\n✅ Migration completed successfully!")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Migration failed: {e}")
            raise

if __name__ == '__main__':
    print("🔄 Starting database migration...")
    print("=" * 50)
    migrate_add_avatars()
    print("=" * 50)
    print("✅ Done!")