from database import fetch_candidates_ordered_by_score


def show_ranked_candidates():
    rows = fetch_candidates_ordered_by_score()

    print("\n===== CANDIDATES ORDERED BY FINAL SCORE =====\n")

    for row in rows:
        candidate_id, age, experience, skills, location, similarity_score, final_score, category = row

        print(f"Candidate ID: {candidate_id}")
        print(f"Age: {age}")
        print(f"Experience: {experience}")
        print(f"Skills: {skills}")
        print(f"Location: {location}")
        print(f"Similarity Score: {similarity_score}")
        print(f"Final Score: {final_score}")
        print(f"Category: {category}")
        print("-" * 40)


if __name__ == "__main__":
    show_ranked_candidates()