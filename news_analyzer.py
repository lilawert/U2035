import csv
import sys
from collections import Counter

def analyze_news(file_path):
    try:
        with open(file_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            news_list = list(reader)
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден.")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    if not news_list:
        print("Файл пуст или не содержит данных.")
        return

    # Преобразуем просмотры в числа
    for item in news_list:
        item["views"] = int(item["views"])

    # 1️⃣ Общее количество новостей
    total_news = len(news_list)

    # 2️⃣ Новость с максимальным количеством просмотров
    most_viewed = max(news_list, key=lambda x: x["views"])

    # 3️⃣ Количество новостей по категориям
    categories = [item["category"] for item in news_list]
    category_count = Counter(categories)
    sorted_categories = sorted(category_count.items(), key=lambda x: x[1], reverse=True)

    # 4️⃣ Среднее количество просмотров
    avg_views = sum(item["views"] for item in news_list) / total_news

    # Вывод отчёта
    print("=" * 50)
    print("📊 ОТЧЁТ ПО ФАЙЛУ:", file_path)
    print("=" * 50)
    print(f"Общее количество новостей: {total_news}")
    print(f"Самая популярная новость: '{most_viewed['title']}' ({most_viewed['views']} просмотров)")
    print("\nКоличество новостей по категориям:")
    for cat, count in sorted_categories:
        print(f"  - {cat}: {count}")

    print(f"\nСреднее количество просмотров: {avg_views:.2f}")
    print("=" * 50)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python news_analyzer.py <путь_к_CSV_файлу>")
    else:
        file_path = sys.argv[1]
        analyze_news(file_path)
