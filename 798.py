import os

base_path = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(base_path, 'input.txt')
output_path = os.path.join(base_path, 'output.txt')

scores_by_grade = {9: [], 10: [], 11: []}

print(f"Шукаю файл тут: {input_path}")

try:
    with open(input_path, 'r', encoding='utf-8') as f_in:
        for line in f_in:
            parts = line.split()
            if len(parts) < 2:
                continue
            try:
                grade = int(parts[-2])
                score = int(parts[-1])
                if grade in scores_by_grade:
                    scores_by_grade[grade].append(score)
            except ValueError:
                continue

    results = []
    for grade in [9, 10, 11]:
        grade_scores = scores_by_grade[grade]
        if grade_scores:
            max_score = max(grade_scores)
            winners_count = grade_scores.count(max_score)
            results.append(str(winners_count))
        else:
            results.append("0")

    output_string = " ".join(results)
    
    with open(output_path, 'w', encoding='utf-8') as f_out:
        f_out.write(output_string)

    print("--- Робота завершена успішно ---")
    print(f"Результат у терміналі: {output_string}")
    print(f"Результат записано у: {output_path}")

except FileNotFoundError:
    print("ПОМИЛКА: Файл input.txt не знайдено! Створіть його в папці зі скриптом.")