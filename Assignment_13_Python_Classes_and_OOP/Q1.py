"""Q1. Student Result Manager - Encapsulation (Beginner)"""


class Student:
    def __init__(self, name, marks=0):
        self.name = name          # public
        self._marks = 0           # protected
        self.__grade = "F"        # private (name-mangled)
        self.set_marks(marks)

    def __calculate_grade(self):
        if self._marks >= 80:
            return "A"
        elif self._marks >= 60:
            return "B"
        elif self._marks >= 40:
            return "C"
        return "F"

    def set_marks(self, marks):
        if not isinstance(marks, (int, float)) or not 0 <= marks <= 100:
            print(f"  [Rejected] Invalid marks '{marks}' for {self.name}. Marks must be 0-100.")
            return False
        self._marks = marks
        self.__grade = self.__calculate_grade()
        print(f"  [OK] Marks for {self.name} set to {marks}.")
        return True

    def get_marks(self):
        return self._marks

    def get_grade(self):
        return self.__grade


if __name__ == "__main__":
    s1 = Student("Ali", 85)
    s2 = Student("Sara", 55)
    print(f"{s1.name}: marks={s1.get_marks()}, grade={s1.get_grade()}")
    print(f"{s2.name}: marks={s2.get_marks()}, grade={s2.get_grade()}")

    print("\nValid update:")
    s2.set_marks(72)
    print(f"{s2.name}: marks={s2.get_marks()}, grade={s2.get_grade()}")

    print("\nInvalid update:")
    s1.set_marks(150)
    print(f"{s1.name}: marks={s1.get_marks()}, grade={s1.get_grade()} (unchanged)")

    print("\nExtension - direct access to __grade:")
    try:
        print(s1.__grade)
    except AttributeError as e:
        print("  AttributeError:", e)
    print("  Name-mangled access s1._Student__grade =", s1._Student__grade)
    print("  Explanation: Python renames '__grade' to '_Student__grade' inside the class")
    print("  (name mangling), so 's1.__grade' does not exist outside the class.")
