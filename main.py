class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @full_name.setter
    def full_name(self, name):
        parts = name.split()
        if len(parts) != 2:
            raise ValueError("To‘liq ism 'Ism Familiya' ko‘rinishida bo‘lishi kerak!")
        self.first_name, self.last_name = parts

    def __str__(self):
        return f"Ism: {self.first_name}, Familiya: {self.last_name}"


person = Person("Ali", "Karimov")
print(person.full_name)

person.full_name = "Vali Tursunov"
print(person.full_name)
print(person)
