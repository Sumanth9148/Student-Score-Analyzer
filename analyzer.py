import csv
import sys
import statistics
import os

INPUT_FILE = "students.csv"
OUTPUT_FILE = "output.txt"


def read_students_csv(filename):
    """Read students and scores from CSV file."""
    if not os.path.exists(filename):
        print(f"Error: {filename} not found!")
        sys.exit(1)

    students = []

    with open(filename, "r", newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row_num, row in enumerate(reader, start=2):
            name = row.get("Name")
            score = row.get("Score")

            if not name or not score:
                print(f"Skipping row {row_num}: missing name or score")
                continue

            try:
                score = int(score)
            except ValueError:
                print(f"Invalid score at row {row_num}: {score}")
                continue

            students.append((name, score))

    return students


def analyze(students):
    """Calculate statistics."""
    if not students:
        return None

    scores = [s for _, s in students]
    count = len(scores)
    avg = statistics.mean(scores)
    max_score = max(scores)
    min_score = min(scores)

    highest_names = [n for n, s in students if s == max_score]
    lowest_names = [n for n, s in students if s == min_score]

    return {
        "count": count,
        "average": avg,
        "highest_score": max_score,
        "highest_names": highest_names,
        "lowest_score": min_score,
        "lowest_names": lowest_names
    }


def write_summary(analysis):
    """Write result summary to output.txt."""
    if not analysis:
        summary = "No valid student records found.\n"
    else:
        summary = (
            f"Number of students: {analysis['count']}\n"
            f"Average score: {analysis['average']:.2f}\n"
            f"Highest score: {', '.join(analysis['highest_names'])} ({analysis['highest_score']})\n"
            f"Lowest score: {', '.join(analysis['lowest_names'])} ({analysis['lowest_score']})\n"
        )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(summary)

    print("\n=== Student Score Summary ===")
    print(summary)
    print(f"Summary saved to '{OUTPUT_FILE}'")


def main():
    students = read_students_csv(INPUT_FILE)
    analysis = analyze(students)
    write_summary(analysis)


if __name__ == "__main__":
    main()