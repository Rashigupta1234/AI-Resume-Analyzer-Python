skills_list = [
    "Python",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "C++",
    "Machine Learning"
]

with open("resume.txt", "r") as file:
    resume = file.read()

print("\n===== AI Resume Analyzer =====\n")

found_skills = []

for skill in skills_list:
    if skill.lower() in resume.lower():
        found_skills.append(skill)

print("Skills Found:")

for skill in found_skills:
    print("✓", skill)

print("\nTotal Skills Found:", len(found_skills))

if len(found_skills) >= 5:
    print("Resume Rating: Excellent ⭐")
elif len(found_skills) >= 3:
    print("Resume Rating: Good 👍")
else:
    print("Resume Rating: Needs Improvement")