'''
Professor Lewis
Python Inheritance and Polymorphism
October 4, 2025
'''

class Student:
    def __init__(self, name: str= "", sid: str = "", major: str= " Undeclared"):
        self._name = str(name).strip()
        self._sid = str(sid).strip()
        self._major = str(major).strip()


    #getter/setters
    def get_name(self):return self._name
    def set_name(self, stu_name):self._name = str(stu_name).strip()

    def get_sid(self): return self._sid
    def set_sid(self, stu_id): self._sid = str(stu_id).strip()

    def get_major(self): return self._major
    def set_major(self, stu_major): self._major = str(stu_major).strip()


    def display_student_level(self):
        return "Student in the Student class"

    def __str__(self):
        return (f"Student(name='{self._name}', id='{self._sid}', "
                f"major='{self._major}', level='{self.display_student_level()}')")


class Freshman(Student):
    def __init__(self, name: str="", sid: str="", major: str="Undelared", first_year_seminar: str =""):
        super().__init__(name, sid,major)
        self._first_year_seminar = str(first_year_seminar).strip()

    def get_first_year_seminar(self):
        return self._first_year_seminar

    def set_first_year_seminar(self, seminar):
        self._first_year_seminar = str(seminar).strip()

    def display_student_level(self):
        return "Student in the Freshman class"

    def __str__(self):
        base = super().__str__()
        extra = f" ,first_year_seminar={self._first_year_seminar}"
        return base[:-1] + extra + ")"


class Sophomore(Student):
        def __init__(self, name: str="", sid: str="", major: str="Undeclared", credits_completed: int = 0):
            super().__init__(name,sid,major)
            self._credits_completed = credits_completed

        def get_credits_completed(self):
            return self._credits_completed

        def set_credits_completed(self, stu_credits):
            if not self._eligible_for_upper_divsion(stu_credits):
                print("********Credits Completed Under Threshold of 45 - Error Report*********")
                print(self.get_name() + " has completed " + str(stu_credits ) + " credits.")
            else:
                self._credits_completed = stu_credits

        def _eligible_for_upper_divsion(self, credits):
            THRESHOLD = 45
            return credits >= THRESHOLD

        def display_student_level(self):
            return "Student in the Sophomore class"

        def __str__(self):
            base = super().__str__()
            extra = f", credits_completed={self._credits_completed}"
            return base[:-1] + extra + ")"

class Main:
            def execute(self):
                students = []

                s = Student()
                s.set_name("Jane Doe")
                s.set_sid("S1001")
                s.set_major("Computer Science")
                students.append(s)

                f = Freshman()
                f.set_name("Tracy Smith")
                f.set_sid("S1002")
                f.set_major("Biology")
                f.set_first_year_seminar("FYS-101-3")
                students.append(f)

                so = Sophomore()
                so.set_name("Mary Jones")
                so.set_sid("S1003")
                so.set_major("Mathematics")
                so.set_credits_completed(48)
                students.append(so)

                print("\n" + "=" * 100)
                print("Using getters for each object to display state)")
                print("=" * 100)
                print(f"Student -> name: {s.get_name()}, id: {s.get_sid()}, major: {s.get_major()}")
                print(f"Freshman -> name: {f.get_name()}, id: {f.get_sid()}, major: {f.get_major()}, "
                      f"first_year_seminar: {f.get_first_year_seminar()}")
                print(f"Sophomore -> name: {so.get_name()}, id: {so.get_sid()}, major: {so.get_major()}, "f"credits_completed: {so.get_credits_completed()}")


                print("=" * 100)
                print("Student Roster (using __str__) and Object Validation with isinstance() method")
                print("=" * 100)

                for stu in students:
                    # print(stu)

                    # test number = int()

                    if isinstance(stu, Student):
                        print("\n Using isinstance() to check if object is of Student type")
                        print(stu.display_student_level())
                    else:
                        print("This is not a Student")

if __name__ == "__main__":
    Main().execute()
