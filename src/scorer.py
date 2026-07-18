def score_skills(skills):
    skill_weights = {"Python": 15, "SQL": 15, "Spark": 6, "Airflow": 6, "Hadoop": 5, "PostgreSQL": 4, "MySQL": 4, "AWS": 3, "Azure": 3, "GCP": 3, "Docker": 2, "Git": 2}

    total = 0
    for skill in skills:
        total += skill_weights.get(skill, 0)

    return min(total, 45)


def score_experience(experience):
    if experience == 0:
        return 4
    elif experience == 1:
        return 8
    elif experience == 2:
        return 12
    elif experience == 3:
        return 16
    elif experience == 4:
        return 18
    else:
        return 20

def score_location(location):
    if location == "Istanbul":
        return 10
    else:
        return 5

def score_age(age):
    if 22 <= age <= 25:
        return 5
    elif 26 <= age <= 28:
        return 4
    elif 29 <= age <= 30:
        return 3
    else:
        return 2


def score_similarity(similarity_score):
    # similarity score'u 0-1 aralığında kabul edip 20 üzerinden bonus veriyoruz
    similarity_score = max(0.0, min(1.0, similarity_score))
    return round(similarity_score * 20, 2)


def classify_candidate(final_score):
    if final_score >= 80:
        return "Strong Candidate"
    elif final_score >= 60:
        return "Potential Candidate"
    else:
        return "Weak Candidate"


def calculate_final_score(extracted_profile, similarity_score):
    age_score = score_age(extracted_profile["age_extracted"])
    experience_score = score_experience(extracted_profile["experience_extracted"])
    skills_score = score_skills(extracted_profile["skills_extracted"])
    location_score = score_location(extracted_profile["location_extracted"])
    similarity_bonus = score_similarity(similarity_score)

    rule_based_score = age_score + experience_score + skills_score + location_score
    final_score = round(rule_based_score + similarity_bonus, 2)
    category = classify_candidate(final_score)

    return {"age_score": age_score, "experience_score": experience_score, "skills_score": skills_score, "location_score": location_score, "rule_based_score": rule_based_score, "similarity_bonus": similarity_bonus, "final_score": final_score, "category": category}