from domain.applicant import Applicant


class ApplicantService:#Clasa ApplicantService unde am adaugat implicit aplicanti

    def __init__(self, applicant_repository):
        self._applicant_repository = applicant_repository
        self._applicant_repository.add(Applicant("Gicu", "www.link.com", ["1", "2"]))
        self._applicant_repository.add(Applicant("Nela", "www.link2.com", ["2", "3"]))


