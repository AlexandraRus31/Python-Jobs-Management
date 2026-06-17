from repository.repository import Repository

class ApplicantRepository(Repository): #clasa ApplicantRepository este folosita pentru actiunile individuale pentru acplicanti, subclasa a Repository

    def __int__(self):
        super().__init__()

    def find_by_name(self, name): #functie de validare pentru existenta unui aplicant
        for applicant in self._entitiesList:
            if name == applicant.get_name():
                return True
        return False

    def add_job(self, name, job_code): #adaugarea codului unic al jobului la lista de joburi la care a aplicat aplicantul
        for applicant in self._entitiesList:
            if name == applicant.get_name():
                applicant._list_job_codes.append(job_code)