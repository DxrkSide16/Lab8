import os

base_path = os.path.dirname(os.path.abspath(__file__))
input_path = os.path.join(base_path, 'input.txt')
output_path = os.path.join(base_path, 'output.txt')

max_score = -1
winners = []

try:
    with open(input_path, 'r', encoding='utf-8') as f_in:
        for line in f_in:
            parts = line.split()
            if len(parts) < 3:
                continue
            
            score = int(parts[-1])
            full_name = f"{parts[1]} {parts[0]}"
            
            if score > max_score:
                max_score = score
                winners = [full_name]
            elif score == max_score:
                winners.append(full_name)

    if len(winners) == 1:
        result = winners[0]
    else:
        result = str(len(winners))

    with open(output_path, 'w', encoding='utf-8') as f_out:
        f_out.write(result)
        
    print(f"Програма завершена. Результат: {result}")

except FileNotFoundError:
    print(f"Помилка: Файл не знайдено за шляхом {input_path}")