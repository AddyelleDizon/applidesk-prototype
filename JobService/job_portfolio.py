import re
from JobService.job_opportunity import JobOpportunity
from LocalDataStore.local_data_store import LocalDataStore

ALLOWED_PATTERN = re.compile(r"^[A-Za-z0-9\s\.,\-\+\#\/&()']+$")


class JobPortfolio:
    def __init__(self, portfolioId: str = "P-001", data_store=None):
        self.portfolioId = portfolioId
        self.data_store = data_store or LocalDataStore()
        self.jobs = [
            JobOpportunity.from_dict(item) for item in self.data_store.load_jobs()
        ]
        self.validation_errors = {}

    def validateInputs(self, companyName: str, jobTitle: str, skills: str) -> bool:
        self.validation_errors = {}

        fields = {
            "companyName": ("Company Name", companyName),
            "jobTitle": ("Job Title", jobTitle),
            "skills": ("Required Skills", skills),
        }

        for key, (label, value) in fields.items():
            cleaned = value.strip() if isinstance(value, str) else ""
            if not cleaned:
                self.validation_errors[key] = f"{label} cannot be blank."
            elif not ALLOWED_PATTERN.match(cleaned):
                self.validation_errors[key] = (
                    f"{label} contains invalid characters."
                )

        return len(self.validation_errors) == 0

    def enterDetails(self, companyName: str, jobTitle: str, skills: str) -> str:
        if not self.validateInputs(companyName, jobTitle, skills):
            return "error"

        job = JobOpportunity()
        job.createJob(companyName, jobTitle)
        job.addRequirement(skills)
        self.jobs.append(job)

        self.data_store.save_jobs([j.to_dict() for j in self.jobs])
        return "success"

    def exportToCSV(self):
        raise NotImplementedError("CSV export is not built yet (FR-5).")

    def importFromCSV(self, file):
        raise NotImplementedError("CSV import is not built yet (FR-5).")