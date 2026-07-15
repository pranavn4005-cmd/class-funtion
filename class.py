class student :

    def __init__ (self, name, roll_no, school = 'ABC Academy'):
        self.name = name
        self.roll_no = roll_no
        self.school = school
    def display(self):
        print(f"Name is : {self.name}")
        print(f"roll_no : {self.roll_no}")
        print(f"school is :{self.school}")
        print()
obj1 = student('Harsh',101)
obj1.display()
obj2 = student('Pranav', 102,)
obj2.display()
obj3 = student('Tom',21,'Convent')
obj3.display()