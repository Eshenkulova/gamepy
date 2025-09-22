from datetime import datetime

log_file = "game_log.txt"

def log_action(action):
    
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {action}\n")

def create_score_counter():
    total_score = 0
    def add_point(point):
        nonlocal total_score
        total_score += point
        return total_score
    return add_point

score_counter = create_score_counter()

def check_answer(user_answer, correct_answer):
    if user_answer.lower() == correct_answer.lower():
        print("✅ Правильно!")
        log_action(f"Ответ: {user_answer} — правильно")
        return 1
    else:
        print(f"❌ Неправильно! Правильный ответ: {correct_answer}")
        log_action(f"Ответ: {user_answer} — неправильно (правильный: {correct_answer})")
        return 0

questions = [
    {"question": "Столица Франции?", "answer": "Париж"},
    {"question": "Сколько дней в феврале в невисокосный год?", "answer": "28"},
    {"question": "Сколько континентов на Земле?", "answer": "7"},
    {"question": "Язык программирования для веба?", "answer": "JavaScript"},
    {"question": "Главный герой Гарри Поттера?", "answer": "Гарри"}
]

print("Добро пожаловать в викторину!")
log_action("Начало викторины")

for i, q in enumerate(questions, 1):
    print(f"\nВопрос {i}: {q['question']}")
    user_answer = input("Ваш ответ: ")
    
    point = check_answer(user_answer, q['answer'])
    

    total_score = score_counter(point)
    print(f"Текущие очки: {total_score}")
    log_action(f"Текущие очки: {total_score}")

print(f"\nИгра завершена! Ваш итоговый счет: {total_score}")
log_action(f"Итоговый счет: {total_score}")
log_action("Конец викторины")
