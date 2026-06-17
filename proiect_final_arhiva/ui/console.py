class UI:
    """
    Clasa UI se ocupa doar de interfata
    Afisare+citire
    Are ca atribute private __service (Service), un obiect de tip Service ce se ocupa de alte functionalitati decat cele
    de scriere si citire.
    """

    def __init__(self, job_service, applicant_service, statistics_service): #functia constructor care ajuta la interactionarea dintre service si ui
        self.__job_service = job_service
        self.__applicant_service = applicant_service
        self.__statistics_service = statistics_service

    def __print_all_jobs(self): #afisarea joburilor
        print("Lista de job-uri:")
        for job in self.__job_service.get_all_jobs():
            print(job)

    def __validate_number(self, number): #verificare daca variabila e de tip int
        if type(number) != int:
            raise ValueError("Valoarea introdusa trebuie sa fie un numar intreg!")

    def __add_job(self): #adaugarea unui job
        code = input("Code: ")
        title = input("Titlu: ")
        department = input("Departament: ")
        money = input("Salar: ")
        years = input("Ani de experienta: ")
        places = input("Locuri disponibile: ")
        self.__validate_number(int(money))
        self.__validate_number(int(years))
        self.__validate_number(int(places))
        self.__job_service.add_job(code, title, department, int(money), int(years), int(places))
        print("\nAnimal adaugat!")

    def __delete_job(self): #stergerea unui job
        code = input("Code-ul job-ului: ")
        self.__job_service.delete_job(code)
        print("\nJob sters!")

    def __update_job(self): #modificarea datelor unui job
        code = input("Code: ")
        title = input("Titlu: ")
        department = input("Departament: ")
        money = input("Salar: ")
        years = input("Ani de experienta: ")
        places = input("Locuri disponibile: ")
        self.__validate_number(int(money))
        self.__validate_number(int(years))
        self.__validate_number(int(places))
        self.__job_service.update_job(code, title, department, int(money), int(years), int(places))
        print("\nJob modificat!")

    def __view_from_department_job(self): #vizualizarea joburilor de la un anumit departament
        department = input("Departament: ")
        departmentList = self.__job_service.view_from_department_job(department)
        for job in departmentList:
            print(job)

    def __view_by_money_job(self): #vizuarea joburilor in funtie de salar
        moneyList = self.__job_service.view_by_money_job()
        for job in moneyList:
            print(job)

    def __view_below_years_job(self): #vizualizarea si sortarea joburilor in functie de anii de experienta
        years = int(input("Numarul de ani:"))
        self.__validate_number(years)
        yearsList = self.__job_service.view_below_years_job(years)
        for job in yearsList:
            print(job)

    def __print_all_applicants(self): #vizualizarea aplicatilor de la un anumit job
        print("Lista de aplicanti:")
        for applicant in self.__applicant_service.get_all_applicants():
            print(applicant)

    def __add_applicant(self): #aplicarea la un job
        name = input("Nume aplicant: ")
        link = input("Link CV: ")
        job_code = input("Code: ")
        self.__statistics_service.apply(name, link, job_code)
        print("\nAplicant adaugat!")

    def __get_applicants_for_job(self): #vizualizarea aplicantilor de la un anumit job
        job = input("Code: ")
        applicants_list = self.__statistics_service.get_applicants_for_job(job)
        print("Aplicantii sunt: ")
        for applicant in applicants_list:
            print(applicant)

    def __get_jobs_with_applicant(self): #vizualizarea joburilor care au aplicanti
        applicant_list = self.__statistics_service.get_jobs_with_applicant()
        print("Lista de joburi cu aplicanti: ")
        for job in applicant_list:
            print(job)

    def run(self):
        """
        Functie pentru afisarea si rularea unui meniu cu optiuni.
        """
        while True:  # meniul_1
            print("\nAplicatie Job-uri\n\n"
                  "Optiuni:\n\n"
                  "1 - Meniu angajator\n"
                  "2 - Meniu aplicant\n"
                  "0 - Exit\n")
            command1 = input(">")
            try:
                if command1 == '0':
                    return
                if command1 == "1":
                    while True:  # meniul_2
                        print("\nAplicatie Job-uri\n\n"
                              "Optiuni:\n\n"
                              "1 - Adaugare job\n"
                              "2 - Sterge job\n"
                              "3 - Modificarea datelor unui job\n\n"
                              "4 - Vizualizare job-uri\n"
                              "5 - Vizualizarea tuturor joburilor de la un anumit departament\n"
                              "6 - Vizualizarea tuturor aplicantilor de la un anumit job\n\n"
                              "7 - Vizualizarea job-urilor care au aplicanti\n\n"
                              "0 - Back\n")

                        command2 = input(">")
                        try:
                            if command2 == "0":
                                break
                            if command2 == "1":
                                self.__add_job()
                            if command2 == "2":
                                self.__delete_job()
                            if command2 == "3":
                                self.__update_job()
                            if command2 == "4":
                                self.__print_all_jobs()
                            if command2 == "5":
                                self.__view_from_department_job()
                            if command2 == "6":
                                self.__get_applicants_for_job()
                            if command2 == "7":
                                self.__get_jobs_with_applicant()
                        except Exception as ex: #exceptie in cazul in care comanda este gresita
                            print("\n", ex)
                if command1 == "2":
                    while True:  # meniul_2
                        print("\nAplicatie Job-uri\n\n"
                              "Optiuni:\n\n"
                              "1 - Vizualizarea listei de joburi\n"
                              "2 - Aplicarea la un job\n\n"
                              "3 - Vizualizarea joburilor cu experienta sub un anumit numar de ani\n"
                              "4 - Vizualizarea tuturor joburilor sortate dupa salar\n"
                              "0 - Back\n")

                        command2 = input(">")
                        try:
                            if command2 == "0":
                                break
                            if command2 == "1":
                                self.__print_all_jobs()
                            if command2 == "2":
                                self.__add_applicant()
                            if command2 == "3":
                                self.__view_below_years_job()
                            if command2 == "4":
                                self.__view_by_money_job()
                        except Exception as ex: #exceptie in cazul in care comanda este gresita
                            print("\n", ex)
            except Exception as ex: #exceptie in cazul in care comanda este gresita
                print("\n", ex)
