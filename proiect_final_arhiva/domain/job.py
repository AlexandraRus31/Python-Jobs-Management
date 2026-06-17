class Job: #Clasa Job ce retine entitaea si _code(str), _title(str), _department(str), _money(int), _years(int), _available_positions(int)

    def __init__(self, code, title, department, money, years, available_positions): #contructorul functiei
        self._code = code                                    #id ul unic al jobului
        self._title = title                                  #titlul
        self._department = department                        #departamentul
        self._money = money                                  #suma de bani pe care o va primi
        self._years = years                                  #ani de experienta necesari
        self._available_positions = available_positions      #posturi libere

    def get_code(self): #getter pentru code, returneaza code ul
        return self._code

    def get_title(self): #getter pentru titlu, returneaza titlul
        return self._title

    def get_department(self): #getter pentru departament, returneaza departamentul
        return self._department

    def get_money(self): #getter pentru salarr, returneaza salarul
        return self._money

    def get_years(self): #getter pentru anii de experienta, returneaza numarul de ani
        return self._years

    def get_available_positions(self): #getter pentru numarul de locuri disponibile, returneaza numarul de locuri disponibile
        return self._available_positions

    def set_code(self, new_code): #setter pentru code, code nou
        self._code = new_code

    def set_title(self, new_title): #setter pentru titlu, titlu nou
        self._title = new_title

    def set_department(self, new_department): #setter pentru departament, departament nou
        self._department = new_department

    def set_money(self, new_money): #setter pentru salar, salar nou
        self._money = new_money

    def set_years(self, new_years): #setter pentru ani, numar de ani nou
        self._years = new_years

    def set_available_positions(self, new_places): #setter pentru locurile diponibile, reinoirea locurilor
        self._available_positions = new_places

    def __eq__(self, job): #seuprascrierea egalului
        return job._code == self._code

    def __str__(self): #suprascrierea functiei string pentru afisare
        return "ID unic: " + str(self._code) + ", Titlu: " + self._title + ", Departament: " + self._department + ", Bani: " + str(self._money) + ", Ani: " + str(self._years) + ", Locuri: " + str(self._available_positions)
