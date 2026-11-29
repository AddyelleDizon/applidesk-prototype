from JobService.job_requirement import JobRequirement


class JobOpportunity:
    def __init__(self, companyName: str = "", jobTitle: str = ""):
        self.companyName = companyName
        self.jobTitle = jobTitle
        self.requirements = []

    def createJob(self, companyName: str, jobTitle: str) -> None:
        self.companyName = companyName.strip()
        self.jobTitle = jobTitle.strip()

    def addRequirement(self, skills: str) -> None:
        parsed_skills = [s.strip() for s in skills.split(",") if s.strip()]
        for item in parsed_skills:
            self.requirements.append(JobRequirement(skill=item))

    def to_dict(self):
        return {
            "companyName": self.companyName,
            "jobTitle": self.jobTitle,
            "requirements": [req.to_dict() for req in self.requirements],
        }

    @classmethod
    def from_dict(cls, data):
        job = cls(
            companyName=data.get("companyName", ""),
            jobTitle=data.get("jobTitle", ""),
        )
        for req_data in data.get("requirements", []):
            job.requirements.append(JobRequirement.from_dict(req_data))
        return job