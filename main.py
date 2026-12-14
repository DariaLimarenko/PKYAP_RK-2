from collections.abc import Sequence
from operator import itemgetter


class Student:
    """Студент учебной группы."""

    def __init__(self, id: int, surname: str, scholarship: int, group_id: int) -> None:
        self.id = id
        self.surname = surname
        self.scholarship = scholarship
        self.group_id = group_id


class Group:
    """Учебная группа."""

    def __init__(self, id: int, name: str) -> None:
        self.id = id
        self.name = name


class StudentGroup:
    """Связь студентов и групп для отношения многие-ко-многим."""

    def __init__(self, student_id: int, group_id: int) -> None:
        self.student_id = student_id
        self.group_id = group_id


groups = [
    Group(1, "Аналитика-01"),
    Group(2, "Архитектура-02"),
    Group(3, "ИУ5-34"),
    Group(4, "Программирование-04"),
]

students = [
    Student(1, "Иванов", 2500, 1),
    Student(2, "Петров", 3200, 1),
    Student(3, "Сидорова", 1800, 2),
    Student(4, "Кузнецов", 3200, 3),
    Student(5, "Смирнова", 2200, 3),
]

student_groups = [
    StudentGroup(1, 1),
    StudentGroup(1, 3),
    StudentGroup(2, 1),
    StudentGroup(2, 2),
    StudentGroup(3, 2),
    StudentGroup(3, 4),
    StudentGroup(4, 3),
    StudentGroup(5, 3),
    StudentGroup(5, 4),
]


def query_g1(students: Sequence[Student], groups: Sequence[Group]) -> dict[str, list[str]]:
    """Вернуть группы на «А» и фамилии студентов их основных групп."""
    return {
        group.name: [student.surname for student in students if student.group_id == group.id]
        for group in groups
        if group.name.startswith("А")
    }


def query_g2(students: Sequence[Student], groups: Sequence[Group]) -> list[tuple[str, int]]:
    """Вернуть максимальные стипендии непустых групп по убыванию.

    Как в РК1, при совпадении названий групп стипендии объединяются по названию.
    """
    one_to_many = [
        (group.name, student.scholarship)
        for group in groups
        for student in students
        if student.group_id == group.id
    ]
    maxima = []
    for group in groups:
        scholarships = [amount for name, amount in one_to_many if name == group.name]
        if scholarships:
            maxima.append((group.name, max(scholarships)))
    return sorted(maxima, key=itemgetter(1), reverse=True)


def query_g3(
    students: Sequence[Student],
    groups: Sequence[Group],
    student_groups: Sequence[StudentGroup],
) -> list[tuple[str, str]]:
    """Вернуть все связи студент — группа, упорядоченные по названию группы."""
    pairs = [
        (student.surname, group.name)
        for group in groups
        for link in student_groups
        if group.id == link.group_id
        for student in students
        if student.id == link.student_id
    ]
    return sorted(pairs, key=itemgetter(1))


def get_query_results() -> tuple[dict[str, list[str]], list[tuple[str, int]], list[tuple[str, str]]]:
    """Выполнить запросы на исходных данных; интерфейс совместим с РК1."""
    return (
        query_g1(students, groups),
        query_g2(students, groups),
        query_g3(students, groups, student_groups),
    )


def main() -> None:
    """Вывод результатов запросов варианта Г."""

    res_1, res_2, res_3 = get_query_results()
    print("Задание Г1")
    print(res_1)
    print("\nЗадание Г2")
    print(res_2)
    print("\nЗадание Г3")
    print(res_3)


if __name__ == "__main__":
    main()
