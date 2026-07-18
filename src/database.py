import sqlite3

DB_PATH = "data/candidates.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id TEXT,
            profile_text TEXT,
            age INTEGER,
            experience INTEGER,
            skills TEXT,
            location TEXT,
            similarity_score REAL,
            final_score REAL,
            category TEXT
        )
    """)

    conn.commit()
    conn.close()
    print("Table 'candidates' is ready.")

def insert_candidate(candidate_id, profile_text, age, experience, skills, location, similarity_score, final_score, category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO candidates (
            candidate_id,
            profile_text,
            age,
            experience,
            skills,
            location,
            similarity_score,
            final_score,
            category
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (candidate_id,profile_text,age,experience,skills,location,similarity_score,final_score,category)
)

    conn.commit()
    conn.close()

def clear_candidates_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM candidates")
    conn.commit()
    conn.close()

    print("Table 'candidates' has been cleared.")

def fetch_all_candidates():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM candidates")
    rows = cursor.fetchall()

    conn.close()
    return rows

def fetch_candidates_ordered_by_score():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT candidate_id, age, experience, skills, location, similarity_score, final_score, category
        FROM candidates
        ORDER BY final_score DESC
    """)
    rows = cursor.fetchall()

    conn.close()
    return rows

def get_next_manual_candidate_id():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MAX(CAST(candidate_id AS INTEGER))
        FROM candidates
        WHERE candidate_id IS NOT NULL
    """)
    row = cursor.fetchone()
    conn.close()

    if row[0] is None:
        return 1
    return row[0] + 1

if __name__ == "__main__":
    create_table()