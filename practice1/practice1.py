def task1():
    n = 479
    d1 = n // 100
    d2 = (n // 10) % 10
    d3 = n % 10
    digit_sum = d1 + d2 + d3
    is_valid = (digit_sum % 2 == 0) and (digit_sum > 10)
    print(f"n = {n} => сума = {digit_sum}, is_valid = {is_valid}")


def count_passed(scores):
    passed = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed += 1
    return passed


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def __str__(self):
        return f"{self.name}: {self.score}"


def task3():
    student = Student("Олена", 85)
    print(f"{student} | {student.is_passed()}")


if __name__ == "__main__":
    task1()

    assert count_passed([60, 100, 0]) == 2
    assert count_passed([-10, 150, 59]) == 0
    print(count_passed([95, 55, 105, 74, -5, 60]))

    task3()
