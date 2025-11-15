"""
Script to delete all posts from the database
Run this script to clear all posts and start fresh
"""
from app import app, db, Post, Comment
import os

with app.app_context():
    try:
        # Delete all comments first (due to foreign key constraints)
        comments_deleted = Comment.query.delete()
        print(f"[SUCCESS] Deleted {comments_deleted} comment(s)")
        
        # Delete all posts
        posts_deleted = Post.query.delete()
        print(f"[SUCCESS] Deleted {posts_deleted} post(s)")
        
        # Commit the changes
        db.session.commit()
        
        # Delete associated image files
        images_folder = 'static/images'
        if os.path.exists(images_folder):
            image_files = [f for f in os.listdir(images_folder) if os.path.isfile(os.path.join(images_folder, f))]
            deleted_count = 0
            for image_file in image_files:
                try:
                    os.remove(os.path.join(images_folder, image_file))
                    deleted_count += 1
                except Exception as e:
                    print(f"Warning: Could not delete {image_file}: {e}")
            print(f"[SUCCESS] Deleted {deleted_count} image file(s)")
        
        print("\n[SUCCESS] All posts, comments, and images have been deleted successfully!")
        print("You can now start fresh with your blog.")
        
    except Exception as e:
        print(f"[ERROR] Error deleting posts: {e}")
        db.session.rollback()

