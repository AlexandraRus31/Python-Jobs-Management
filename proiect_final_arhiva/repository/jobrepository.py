from repository.repository import Repository

class JobRepository(Repository): #clasa JobRepository este folosita pentru utilizarile individuale ale joburilor subclasa a Repository

    def __init__(self): #constructorul clasei aduce functionalitatile constructorului din clasa Repository
        super().__init__()


    def view_from_department(self, department): #functie folosita pentru a avea intr-o lista separata joburile de la un anumit deprtament
        departmentList = []
        for job in self._entitiesList:
            if job.get_department() == department:
                departmentList.append(job)
        return departmentList

    def __money_key(self, entity): #functie ajutatoare pentru sortarea in functie de salar
        return entity.get_money()

    def view_by_money(self): #functie care sorteaza joburile in functie de salar
        moneyList = []
        for job in self._entitiesList:
            moneyList.append(job)
        moneyList.sort(key=self.__money_key, reverse=True)
        return moneyList

    def __years_key(self, entity): #functie ajutatoare pentru sortarea in functie de anii de experienta
        return entity.get_years()

    def view_below_years(self, years): #functie care separa si sorteaza joburile in functie de experienta
        yearsList = []
        for job in self._entitiesList:
            if job.get_years() < years:
                yearsList.append(job)
        yearsList.sort(key=self.__years_key)
        return yearsList

    def find_by_code(self, code): #functie de validare pentru existenta unui code
        for job in self._entitiesList:
            if job.get_code() == code:
                return True
        return False

    def update_available_position(self, job_code): #functie care verifica daca mai exista locuri disponibile si scade numarul de locuri
        for job in self._entitiesList:
            if job.get_code() == job_code:
                available_positions = job.get_available_positions()
                if available_positions == 0:
                    raise Exception("Nu exista locuri disponibile!")
                else:
                    job.set_available_positions(available_positions - 1)
