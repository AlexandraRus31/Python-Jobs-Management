from domain.applicant import Applicant


class StatisticsService:
    """
    Clasa StatisticsService, ce ofera functionalitati generale pentru aplicatie, ce includ atat joburi cat si
    aplicanti. Are ca atribute _job_repository si _applicant_repository, doua obiecte de tip Repository
    folosite pentru stocarea si gestiunea unei liste de joburi respectiv pentru functionalitatile combinate.
    """

    def __init__(self, job_repository, applicant_repository):
        """
        Constructor pentru obiecte de tip StatisticsService.
        :param job_repository: (Repository) repository-ul de joburi
        :param applicant_repository: (Repository) repository-ul de aplicanti
        """
        self._job_repository = job_repository
        self._applicant_repository = applicant_repository

    def apply(self, applicant_name, applicant_link, job_code): #functie pentru adaugarea unui aplicant
        if self._job_repository.find_by_code(job_code):
            self._job_repository.update_available_position(job_code)
        if self._applicant_repository.find_by_name(applicant_name):
            self._applicant_repository.add_job(applicant_name, job_code)
        else:
            applicant = Applicant(applicant_name, applicant_link, [job_code])
            self._applicant_repository.add(applicant)

    def __job_has_applicant(self, job): #functie care decide daca jobul are cel putin un aplicant
        for applicant in self._applicant_repository.get_all():
            for code in applicant.get_list_job_codes():
                if code == job.get_code():
                    return True
        return False

    def get_applicants_for_job(self, job): #functie ce returneaza aplicantii care se afla la un anumit job
        applicant_list = []
        for applicant in self._applicant_repository.get_all():
            for code in applicant.get_list_job_codes():
                if code == job:
                    applicant_list.append(applicant)
        return applicant_list

    def __money_key(self, entity): #functie ajutatoarea pentru sortarea in functie de salar
        return entity.get_money()

    def get_jobs_with_applicant(self): #functie care returneaza lista de joburi care au aplicati sorata in funtie de salar
        job_list = []
        for job in self._job_repository.get_all():
            if self.__job_has_applicant(job):
                job_list.append(job)
        job_list.sort(key=self.__money_key, reverse=True)
        return job_list