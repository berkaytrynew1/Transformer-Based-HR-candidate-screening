import csv
from sentence_transformers import SentenceTransformer, util
from target_profiles import JUNIOR_DATA_ENGINEER_PROFILE

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_model():
    return SentenceTransformer(MODEL_NAME)


def compute_similarity(model, candidate_text, target_text):
    embeddings = model.encode([candidate_text, target_text], convert_to_tensor=True)
    candidate_embedding = embeddings[0]
    target_embedding = embeddings[1]

    similarity_score = util.cos_sim(candidate_embedding, target_embedding).item()
    return similarity_score


def test_similarity_on_csv(model, csv_path="data/synthetic_profiles.csv", limit=1):
    scores = []

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader, start=1):
            if i > limit:
                break

            candidate_id = row["candidate_id"]
            profile_text = row["profile_text"]

            score = compute_similarity(model=model, candidate_text=profile_text, target_text=JUNIOR_DATA_ENGINEER_PROFILE)

            scores.append((candidate_id, score, profile_text))

            print(f"\n--- Candidate {candidate_id} ---")
            print("Profile text:")
            print(profile_text)
            print("\nSimilarity score:")
            print(round(score, 4))

    print("\n================ SUMMARY ================")
    for candidate_id, score, _ in scores:
        print(f"Candidate {candidate_id}: {round(score, 4)}")

    if scores:
        best_candidate = max(scores, key=lambda x: x[1])
        print("\nBest matching candidate:")
        print(f"Candidate {best_candidate[0]} with score {round(best_candidate[1], 4)}")


if __name__ == "__main__":
    model = load_model()
    test_similarity_on_csv(model)