from main import Group, Student, StudentGroup
import main


def test_query_g1():
    groups = [Group(1, "Альфа"), Group(2, "Бета"), Group(3, "Астра")]
    students = [Student(1, "Иванова", 100, 1), Student(2, "Петров", 300, 1),
                Student(3, "Сидоров", 200, 2)]
    assert main.query_g1(students, groups) == {
        "Альфа": ["Иванова", "Петров"], "Астра": []
    }


def test_query_g2():
    groups = [Group(2, "Бета"), Group(1, "Альфа"), Group(3, "Астра")]
    students = [Student(1, "Иванова", 100, 1), Student(2, "Петров", 300, 1),
                Student(3, "Сидоров", 200, 2)]
    assert main.query_g2(students, groups) == [("Альфа", 300), ("Бета", 200)]


def test_query_g3():
    groups = [Group(1, "Бета"), Group(2, "Альфа"), Group(3, "Пустая")]
    students = [Student(1, "Иванова", 100, 1), Student(2, "Петров", 300, 1)]
    links = [StudentGroup(1, 1), StudentGroup(1, 2), StudentGroup(2, 2)]
    assert main.query_g3(students, groups, links) == [
        ("Иванова", "Альфа"), ("Петров", "Альфа"), ("Иванова", "Бета")
    ]
