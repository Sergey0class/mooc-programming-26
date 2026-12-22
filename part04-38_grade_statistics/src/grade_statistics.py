# Write your solution here

# глобальная переменные для статистики и подсчета
exercise_and_exam_grade_list = []
exercise_and_exam_point_list = []
win = 0
loss = 0


# длина листа с финальными баллами
def len_list() -> int:
    return win + loss


# обновляет счетчик побед и поражений
def add_win_loss(grade: int):
    global loss
    global win

    if grade == 0:
        loss += 1
    else:
        win += 1


# добавляет в лист оценки за экзамены
def add_grade_list(grade: int):
    exercise_and_exam_grade_list.append(grade)


def add_point_list(point1: int, point2: int):
    exercise_and_exam_point_list.append(point1)
    exercise_and_exam_point_list.append(point2)


# возвращает среднее значение всех оценок после подсчета
def average_grade_result() -> str:

    result = sum(exercise_and_exam_point_list) / len_list()
    return f"{result:.1f}"


# возвращает процент успешных экзаменов
def pass_percentage() -> str:
    if len_list() == 0:
        return "0.0"
    return f"{(100 - (loss / len_list()) * 100):.1f}"


# выводит визуальное распределение оценок
def grade_distribution():

    for i in range(5, -1, -1):
        result = exercise_and_exam_grade_list.count(i)
        if result == 0:
            print(f" {i}:")
            continue
        print(f" {i}: {result * '*'}")


# вывод финальной статистики
def statistics():

    print("Statistics:")
    print(f"Points average: {average_grade_result()}")
    print(f"Pass percentage: {pass_percentage()}")
    print("Grade distribution:")
    grade_distribution()


# подсчет финальных баллов
def grade_for_the_course(exercise_points: int, exam_points: int) -> int:

    result = exercise_points + exam_points

    if result < 15 or exam_points < 10:
        return 0

    elif result < 18:
        return 1
    elif result < 21:
        return 2
    elif result < 24:
        return 3
    elif result < 28:
        return 4

    return 5


# Баллы за экзамен — это целые числа от 0 до 20.
def exam_points(points: int) -> int:
    return points


# Количество выполненных упражнений — это целое число от 0 до 100.
# За выполнение хотя бы 10% упражнений начисляется один балл,
# За 20% — два балла и так далее.
# Количество начисленных баллов за упражнения — это целое число, округленное в меньшую сторону.
def exercise_points(points: int) -> int:

    if points < 10:
        return 0

    if points == 100:
        return 10

    return int(str(points)[0])


# Баллы за экзамен — это целые числа от 0 до 20.
# Количество выполненных упражнений — это целое число от 0 до 100.
def start():

    while True:
        points = input("Exam points and exercises completed: ")

        if points == "":
            # вызываем метод выводящий статистику
            statistics()
            break

        result = points.split()
        result_exam = exam_points(int(result[0]))
        result_exer = exercise_points(int(result[1]))
        grade = grade_for_the_course(result_exer, result_exam)

        add_point_list(result_exam, result_exer)
        add_grade_list(grade)
        add_win_loss(grade)


start()
