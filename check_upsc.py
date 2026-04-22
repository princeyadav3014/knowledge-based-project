
import sqlite3

def check_db():
    try:
        conn = sqlite3.connect('backend/quiz_app.db')
        cursor = conn.cursor()
        
        print("--- UPSC Stats ---")
        cursor.execute("SELECT category_detail, subject, difficulty, COUNT(*) FROM questions WHERE category='UPSC' GROUP BY category_detail, subject, difficulty")
        rows = cursor.fetchall()
        for row in rows:
            print(f"Cat: {row[0]} | Sub: {row[1]} | Diff: {row[2]} | Count: {row[3]}")
        
        print("\n\n--- Sample Categories from Constants ---")
        cursor.execute("SELECT DISTINCT category_detail FROM questions WHERE category='UPSC'")
        cats = [c[0] for c in cursor.fetchall()]
        print(f"Categories in DB: {cats}")
        
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_db()
