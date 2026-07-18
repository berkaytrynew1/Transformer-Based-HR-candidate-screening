import csv

from extractor import extract_profile
from similarity_engine import load_model, compute_similarity
from target_profiles import JUNIOR_DATA_ENGINEER_PROFILE
from scorer import calculate_final_score
from database import insert_candidate
from database import insert_candidate, clear_candidates_table

def save_pipeline_results_to_db(csv_path="data/synthetic_profiles.csv", limit=None):
    model = load_model()

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader, start=1):
            if limit is not None and i > limit:
                break

            candidate_id = row["candidate_id"]
            profile_text = row["profile_text"]

            extracted = extract_profile(profile_text)
            similarity_score = compute_similarity(model=model, candidate_text=profile_text, target_text=JUNIOR_DATA_ENGINEER_PROFILE)

            scoring_result = calculate_final_score(extracted, similarity_score)

            skills_text = "|".join(extracted["skills_extracted"])

            insert_candidate(candidate_id=candidate_id, profile_text=profile_text, age=extracted["age_extracted"],experience=extracted["experience_extracted"], skills=skills_text, location=extracted["location_extracted"], similarity_score=round(similarity_score, 4), final_score=scoring_result["final_score"], category=scoring_result["category"])

            print(f"Candidate {candidate_id} saved to database.")


if __name__ == "__main__":
    clear_candidates_table()
    save_pipeline_results_to_db(limit=20)