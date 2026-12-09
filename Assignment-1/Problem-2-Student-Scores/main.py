
import requests
import matplotlib.pyplot as plt

PERFORMANCE_URL = "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/student_performances"
STUDENTS_URL = "https://databasesample.com/mock/curriculum-mapping-and-alignment-tool/students"


def fetch_data(url):
    response = requests.get(url, params={"_limit": 200}, timeout=15)
    response.raise_for_status()
    return response.json()


def calculate_averages(performance_data):
    student_scores = {}

    for record in performance_data:
        student_id = record["student_id"]
        score = record["score"]

        if student_id not in student_scores:
            student_scores[student_id] = []

        student_scores[student_id].append(score)

    return student_scores


def main():
    try:
        print("Fetching student performance data...")

        performance_data = fetch_data(PERFORMANCE_URL)
        students_data = fetch_data(STUDENTS_URL)

        student_scores = calculate_averages(performance_data)

        student_names = {}

        for student in students_data:
            student_names[student["id"]] = student["full_name"]

        names = []
        averages = []

        print("\nSTUDENT AVERAGE SCORES")

        for student_id, scores in student_scores.items():
            name = student_names.get(student_id, "Unknown Student")
            average = sum(scores) / len(scores)

            names.append(name)
            averages.append(average)

            print(name, ":", round(average, 2))

        if not names:
            print("No student records were found.")
            return

        plt.figure(figsize=(18, 8))
        plt.bar(names, averages)

        plt.xlabel("Student Names")
        plt.ylabel("Average Scores")
        plt.title("Average Student Performance")

        plt.xticks(rotation=90, fontsize=10)
        plt.tight_layout()

        plt.savefig("api_student_scores.png")
        print("\nChart saved successfully!")

        plt.show()

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
    except (KeyError, ValueError, TypeError) as error:
        print("Data processing error:", error)


if __name__ == "__main__":
    main()
