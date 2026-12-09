import requests
import matplotlib.pyplot as plt

url = "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/student_performances"

print("Connecting to API...")

response = requests.get(url, params={"_limit": 200}, timeout=15)

print("Status code:", response.status_code)

response.raise_for_status()

data = response.json()

print("API connection successful!")
print("First record:", data[0])
print("\nAll student performance records:")

for record in data:
    print(
        "Student ID:", record["student_id"],
        "| Assessment ID:", record["assessment_id"],
        "| Score:", record["score"]
    )

student_scores = {}
for record in data:
    student_id = record["student_id"]
    score = record["score"]

    if student_id not in student_scores:
        student_scores[student_id] = []

    student_scores[student_id].append(score)

print("\nStudent Average Scores:")

for student_id, scores in student_scores.items():
    average = sum(scores) / len(scores)

    print("Student ID:", student_id)
    print("Average Score:", round(average, 2))

students_url = "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/students"

students_response = requests.get(students_url, timeout=15)
students_response.raise_for_status()

students_data = students_response.json()

student_names = {}

for student in students_data:
    student_names[student["id"]] = student["full_name"]

print("\nFINAL STUDENT RESULTS")

for student_id, scores in student_scores.items():
    average = sum(scores) / len(scores)
    name = student_names.get(student_id, "Unknown Student")

    print(name, ":", round(average, 2))


names = []
averages = []

for student_id, scores in student_scores.items():
    name = student_names.get(student_id, "Unknown Student")
    average = sum(scores) / len(scores)

    names.append(name)
    averages.append(average)

plt.figure(figsize=(16, 8))
plt.bar(names, averages)

plt.xlabel("Student Names")
plt.ylabel("Average Scores")
plt.title("Average Student Performance")

plt.xticks(rotation=90, fontsize = 10)
plt.tight_layout()

plt.savefig("api_student_scores.png")
plt.show()

print("Chart saved successfully!")