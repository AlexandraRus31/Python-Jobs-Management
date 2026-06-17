from repository.jobrepository import JobRepository
from service.statisticsservice import StatisticsService
from service.jobservice import JobService
from service.applicantservice import ApplicantService
from ui.console import UI
from repository.applicantrepository import ApplicantRepository

job_repository = JobRepository()

applicant_repository = ApplicantRepository()

job_service = JobService(job_repository)
applicant_service = ApplicantService(applicant_repository)
statistics_service = StatisticsService(job_repository, applicant_repository)

console = UI(job_service, applicant_service, statistics_service)
console.run()