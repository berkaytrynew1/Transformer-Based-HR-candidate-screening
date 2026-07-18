import csv
import random
from pathlib import Path

OUTPUT_PATH = Path("data/synthetic_profiles.csv")
NUM_PROFILES = 20
RANDOM_SEED = 42

CITIES = ["Istanbul","Ankara","Bursa","İzmir","Antalya"]

CORE_SKILLS = ["Python", "SQL"]
IMPORTANT_SKILLS = ["Spark", "Airflow", "Hadoop", "PostgreSQL", "MySQL"]
SUPPORTING_SKILLS = ["Docker", "Git", "AWS", "Azure", "GCP"]

TEMPLATES = [
    (
        "I am a {age}-year-old data engineer with {experience} years of experience "
        "working with {skill_sentence}. "
        "I have worked on data pipelines and processing tasks in previous projects. "
        "Currently, I live in {city}."
    ),
    (
        "As a data engineer aged {age}, I have {experience} years of experience in "
        "{skill_sentence}. "
        "My background includes data workflow and engineering tasks. "
        "I am currently based in {city}."
    ),
    (
        "I am {age} years old and work as a data engineer. "
        "I have {experience} years of experience using {skill_sentence}. "
        "At the moment, I live in {city}."
    ),
    (
        "Data engineer, {age} years old, with {experience} years of experience in "
        "{skill_sentence}. "
        "I have contributed to data infrastructure and data pipeline projects. "
        "My current location is {city}."
    ),
]


def choose_experience():
    bucket = random.choices(population=["junior", "mid"],weights=[70,30],k=1)[0]

    if bucket == "junior":
        return random.randint(0, 2)
    else:
        return random.randint(3, 5)


def choose_age():
    return random.randint(22, 30)


def choose_city():
    return random.choices(population=CITIES,weights=[40, 20, 20, 10, 10],k=1)[0]


def choose_skills():
    skill_count = random.randint(2, 5)
    selected = set()

    if random.random() < 0.75:
        selected.add(random.choice(CORE_SKILLS))
    if random.random() < 0.65:
        selected.add(random.choice(CORE_SKILLS))

    if random.random() < 0.85:
        selected.add(random.choice(IMPORTANT_SKILLS))
    if random.random() < 0.50:
        selected.add(random.choice(IMPORTANT_SKILLS))

    all_skills = CORE_SKILLS + IMPORTANT_SKILLS + SUPPORTING_SKILLS

    while len(selected) < skill_count:
        selected.add(random.choice(all_skills))

    return sorted(selected)


def format_skill_sentence(skills):
    if len(skills) == 1:
        return skills[0]
    elif len(skills) == 2:
        return f"{skills[0]} and {skills[1]}"
    else:
        return ", ".join(skills[:-1]) + f", and {skills[-1]}"


def generate_profile(candidate_id):
    age = choose_age()
    experience = choose_experience()
    city = choose_city()
    skills = choose_skills()

    template = random.choice(TEMPLATES)
    skill_sentence = format_skill_sentence(skills)

    profile_text = template.format(
        age=age,
        experience=experience,
        city=city,
        skill_sentence=skill_sentence
    )

    return {
        "candidate_id": candidate_id,
        "profile_text": profile_text,
        "true_age": age,
        "true_experience": experience,
        "true_skills": "|".join(skills),
        "true_location": city
    }


def save_profiles_to_csv(profiles, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "candidate_id",
        "profile_text",
        "true_age",
        "true_experience",
        "true_skills",
        "true_location"
    ]

    with output_path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(profiles)


def main():
    random.seed(RANDOM_SEED)

    profiles = [generate_profile(i + 1) for i in range(NUM_PROFILES)]
    save_profiles_to_csv(profiles, OUTPUT_PATH)

    print(f"{len(profiles)} profiles saved to {OUTPUT_PATH}")
    print("\nSample profile:\n")
    print(profiles[0]["profile_text"])
    print("\nGround truth:")
    print({
        "age": profiles[0]["true_age"],
        "experience": profiles[0]["true_experience"],
        "skills": profiles[0]["true_skills"],
        "location": profiles[0]["true_location"]
    })


if __name__ == "__main__":
    main()