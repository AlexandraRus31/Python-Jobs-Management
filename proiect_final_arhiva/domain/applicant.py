class Applicant: #Clasa Aplicant ce retine entitatea si are ca atribute name (str), link (str), list_job_code (list of str)

    def __init__(self, name, link, list_job_codes): #constructorul functiei pentru obiecte de tip aplicant
        self._name = name                           #numele aplicantului
        self._link = link                           #link catre CV
        self._list_job_codes = list_job_codes       #lista cu coduri ale joburilor

    def get_name(self): #getter pentru nume, returneaza numele
        return self._name

    def get_link(self): #getter pentru link, returneaza link-ul
        return self._link

    def get_list_job_codes(self): #getter pentru lista de codes, returneaza lista
        return self._list_job_codes

    def set_name(self, new_name): #setter pentru nume, nume nou
        self._name = new_name

    def set_link(self, new_link): #setter pentru link, link nou
        self._link = new_link

    def __eq__(self, applicant): #redefinim egalul // se concentreaza pe numele acestora
        return applicant._name == self._name

    def __str__(self):  #suprascriem pentru a converti aplicantul la string //pentru afisare
        applicantstring = "Nume: " + self._name + ", LinkCV: " + self._link + ", Lista de ID-uri: "
        for code in self._list_job_codes:
            applicantstring += str(code) + ","
        return applicantstring
