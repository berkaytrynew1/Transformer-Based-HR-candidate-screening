import csv

from extractor import extract_profile
from similarity_engine import load_model, compute_similarity
from target_profiles import JUNIOR_DATA_ENGINEER_PROFILE
from scorer import calculate_final_score


def test_full_pipeline(csv_path="data/synthetic_profiles.csv", limit=1):
    model = load_model()
    results = []

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader, start=1):
            if i > limit:
                break

            candidate_id = row["candidate_id"]
            profile_text = row["profile_text"]

            extracted = extract_profile(profile_text)
            similarity_score = compute_similarity(
                model=model,
                candidate_text=profile_text,
                target_text=JUNIOR_DATA_ENGINEER_PROFILE
            )

            scoring_result = calculate_final_score(extracted, similarity_score)

            results.append((candidate_id, scoring_result["final_score"], scoring_result["category"], profile_text))

            print(f"\n--- Candidate {candidate_id} ---")
            print("Profile text:")
            print(profile_text)

            print("\nExtracted profile:")
            print(extracted)

            print("\nSimilarity score:")
            print(round(similarity_score, 4))

            print("\nScore breakdown:")
            print(scoring_result)

    print("\n================ FINAL SUMMARY ================")
    for candidate_id, final_score, category, _ in results:
        print(f"Candidate {candidate_id}: {final_score} -> {category}")

    if results:
        best_candidate = max(results, key=lambda x: x[1])
        print("\nBest overall candidate:")
        print(f"Candidate {best_candidate[0]} with final score {best_candidate[1]} ({best_candidate[2]})")


if __name__ == "__main__":
    test_full_pipeline()