from flask import Flask, render_template, request

from extractor import extract_profile
from similarity_engine import load_model, compute_similarity
from target_profiles import JUNIOR_DATA_ENGINEER_PROFILE
from scorer import calculate_final_score
from database import insert_candidate, get_next_manual_candidate_id, fetch_candidates_ordered_by_score

app = Flask(__name__)

model = load_model()


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    input_text = ""
    save_message = None

    if request.method == "POST":
        input_text = request.form.get("profile_text", "").strip()

        if input_text:
            extracted = extract_profile(input_text)

            similarity_score = compute_similarity(model=model, candidate_text=input_text, target_text=JUNIOR_DATA_ENGINEER_PROFILE)

            scoring_result = calculate_final_score(extracted, similarity_score)

            manual_candidate_id = get_next_manual_candidate_id()
            skills_text = "|".join(extracted["skills_extracted"])

            insert_candidate(candidate_id=manual_candidate_id, profile_text=input_text, age=extracted["age_extracted"], experience=extracted["experience_extracted"], skills=skills_text, location=extracted["location_extracted"], similarity_score=round(similarity_score, 4), final_score=scoring_result["final_score"], category=scoring_result["category"])

            save_message = f"Candidate saved to database with candidate_id {manual_candidate_id}."

            result = {"extracted": extracted, "similarity_score": round(similarity_score, 4), "scoring_result": scoring_result}

    return render_template("index.html", result=result, input_text=input_text, save_message=save_message)


@app.route("/rankings", methods=["GET"])
def rankings():
    rows = fetch_candidates_ordered_by_score()
    candidates = []

    for row in rows:
        candidate_id, age, experience, skills, location, similarity_score, final_score, category = row

        candidates.append({"candidate_id": candidate_id, "age": age, "experience": experience, "skills": skills, "location": location, "similarity_score": similarity_score, "final_score": final_score, "category": category})

    return render_template("rankings.html", candidates=candidates)



if __name__ == "__main__":
    app.run(debug=True)