FILENAME = "diarjy.txt"

def load_diary():
    try:
        with open(FILENAME, encoding = "utf-8") as file:
            line = []
            for i in file:
                i = i.strip()
                if i != "":
                    line.append(i)
    except FileNotFoundError:
        print("Файл дневника не найден") 
        return None
    diary = {}
    grades = {}
    
    for i in line:
        if i.startswith("ФИО"):
            diary["ФИО"] = i.split(":",1)[1].strip()
        elif i.startswith("Класс"):
            diary["Класс"] = i.split(":",1)[1].strip()
        else:
            subject_and_marks = i.split(":")
            subject = subject_and_marks[0].strip()
            marks_str = subject_and_marks[1].strip().split(",")
            marks = []
            for mark in marks_str:
                marks.append(int(mark))
                grades[subject] = marks
    diary["Оценки"] = grades
    return diary
def show_grades(diary):
   print(f"\n Оценки ученика {diary["ФИО"]} {diary["Класс"]}")
   for i in diary["Оценки"]:
     marks = diary["Оценки"][i]
     total = sum(marks)
     count = len(marks)
     averge = round(total / count ,2)
     print(f"{i}: {marks} - средний балл {averge}")   
def avarege(diary):
    total = 0
    count = 0
    for i in diary["Оценки"].values():
        total += sum(i)
        count += len(i)
    if count > 0:
        avg = total / count
    else:
        avg = 0
    avg = round(avg,2)
    print(f"\nСредний балл по всем предметам: {avg}")
def best_and_worst_subjects(diary):
    best_subject = ""
    worst_subject = ""
    best_avg = 0
    worst_avg = 5
    for i in diary["Оценки"]:
        marks = diary["Оценки"][i]
        avg = sum(marks) / len(marks)
        if avg > best_avg:
            best_avg = avg
            best_subject = i
        if avg < worst_avg:
            worst_avg = avg
            worst_subject = i
        best_avg = round(best_avg,2)
        worst_avg = round(worst_avg,2)
    print(f"Лучшая средняя оценка: {best_avg} по предмету: {best_subject}")
    print(f"Худшая средняя оценка: {worst_avg} по предмету {worst_subject}")

def worst(diary):
    J = []
    best_mark = 0
    for i in diary["Оценки"]:
        Ocenki = diary["Оценки"][i]
        all = sum(Ocenki) / len(Ocenki)
        all = round(all,2)
        J.append(all)
    J = sorted(J)
    J = list(reversed(J))
    print(f"Первое место - {J[0]} Второе место - {J[1]} Третье место - {J[2]}")
def main():
    diary = load_diary()
    print(f"\n Добро пожаловать {diary["ФИО"]} из класса {diary["Класс"]}")
    while True:
        print("\n Меню")
        print("1 - показать оценки по предметам")
        print("2 - показать среднюю оценку")
        print("3 - показать самую высокую среднюю оценку и самую низкую")
        print("4 - показать топ 3 самых высоких оценок")
        print("0 - выход")
        
        choice = input("Выберите цифру: ")
        if choice == "1":
            show_grades(diary)
        elif choice == "2":
            avarege(diary)
        elif choice == "3":
            best_and_worst_subjects(diary)
        elif choice == "4":
            worst(diary)
        elif choice == "0":
            print("До свидания!")
            break
        else:
            print("Введите 1, 2, 3, 4 или 0.")
main()
