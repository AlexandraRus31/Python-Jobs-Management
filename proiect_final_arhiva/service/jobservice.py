from domain.job import Job


class JobService: #Clasa JobService care are functionalitati ce depind doar de job

    def __init__(self, job_repository):#constructorul + joburile adaugate implicit
        self._job_repository = job_repository
        self._job_repository.add(Job("1", "Constructor", "Muncitor", 2300, 1, 13))
        self._job_repository.add(Job("2", "Programator", "Frontend", 4500, 2, 10))
        self._job_repository.add(Job("3", "Artist", "Sculptura", 3600, 1, 3))
        self._job_repository.add(Job("4", "Debugger", "Frontend", 5500, 2, 10))

    def add_job(self, code, title, department, money, years, places): #functia de adaugare a unui job
        self._job_repository.add(Job(code, title, department, money, years, places))

    def delete_job(self, code): #functia de stergere a unui job
        self._job_repository.delete(Job(code, 0, 0, 0, 0, 0))

    def update_job(self, code, title, department, money, years, places): #functia de update a unui job
        self._job_repository.update(Job(code, title, department, money, years, places))

    def view_from_department_job(self, department): #functia care permite vizualizarea jobuerilor de la un anumit departament
        return self._job_repository.view_from_department(department)

    def view_by_money_job(self): #lista de joburi soratata in functie de salar
        return self._job_repository.view_by_money()

    def view_below_years_job(self, years): #vizualizarea joburilor sortate dupa numarul de ani si sub un numar de ani dat de angajator
        return self._job_repository.view_below_years(years)

    def get_all_jobs(self): #functie care returneaza toate joburile
        return self._job_repository.get_all()
