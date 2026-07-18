import re
import csv

CITIES = ["Istanbul", "Ankara", "Izmir", "Bursa", "Antalya"]

SKILLS = ["Python","SQL","Spark","Airflow","Hadoop","PostgreSQL","MySQL","Docker","Git","AWS","Azure","GCP"]


def extract_age(text):
    patterns = [r"(\d+)-year-old", r"aged\s+(\d+)", r"(\d+)\s+years old"]

    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return int(match.group(1))

    return None


def extract_experience(text):
    patterns = [r"(\d+)\s+years?\s+of\s+experience", r"with\s+(\d+)\s+years?\s+of\s+experience"]

    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return int(match.group(1))

    return None


def extract_skills(text):
    found_skills = []
    lowered_text = text.lower()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, lowered_text):
            found_skills.append(skill)

    return found_skills


def extract_location(text):
    for city in CITIES:
        pattern = r"\b" + re.escape(city) + r"\b"
        if re.search(pattern, text, flags=re.IGNORECASE):
            return city

    return None


def extract_profile(text):
    return {
        "age_extracted": extract_age(text),
        "experience_extracted": extract_experience(text),
        "skills_extracted": extract_skills(text),
        "location_extracted": extract_location(text)
    }

#-------------------------------------------------------------------------------------

def compare_skills(extracted_skills, true_skills_text):
    true_skills = true_skills_text.split("|")
    return set(extracted_skills) == set(true_skills)


def test_extractor_on_csv(csv_path="data/synthetic_profiles.csv", limit=5):
    age_correct = 0
    experience_correct = 0
    skills_correct = 0
    location_correct = 0
    total_tested = 0

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader, start=1):
            if i > limit:
                break

            total_tested += 1

            profile_text = row["profile_text"]
            extracted = extract_profile(profile_text)

            true_age = int(row["true_age"])
            true_experience = int(row["true_experience"])
            true_location = row["true_location"]
            true_skills_text = row["true_skills"]

            age_match = extracted["age_extracted"] == true_age
            experience_match = extracted["experience_extracted"] == true_experience
            location_match = extracted["location_extracted"] == true_location
            skills_match = compare_skills(extracted["skills_extracted"], true_skills_text)

            if age_match:
                age_correct += 1
            if experience_match:
                experience_correct += 1
            if skills_match:
                skills_correct += 1
            if location_match:
                location_correct += 1

            print(f"\n--- Candidate {row['candidate_id']} ---")
            print("Profile text:")
            print(profile_text)

            print("\nExtracted:")
            print(extracted)

            print("\nGround truth:")
            print({
                "age": true_age,
                "experience": true_experience,
                "skills": true_skills_text.split("|"),
                "location": true_location
            })

            print("\nMatches:")
            print({
                "age_match": age_match,
                "experience_match": experience_match,
                "skills_match": skills_match,
                "location_match": location_match
            })

    print("\n================ SUMMARY ================")
    print(f"Total tested: {total_tested}")
    print(f"Age correct: {age_correct}/{total_tested}")
    print(f"Experience correct: {experience_correct}/{total_tested}")
    print(f"Skills correct: {skills_correct}/{total_tested}")
    print(f"Location correct: {location_correct}/{total_tested}")

#asıl bu
# if __name__ == "__main__":
#     test_extractor_on_csv()


#test bu aşağısı
# if __name__ == "__main__":
#     sample_text = (
#         "I am a 23-year-old data engineer with 1 years of experience "
#         "working with Airflow, MySQL, and Python. "
#         "Currently, I live in Istanbul."
#     )

#     result = extract_profile(sample_text)

#     print("Sample text:\n")
#     print(sample_text)
#     print("\nExtracted result:\n")
#     print(result)