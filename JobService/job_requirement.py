class JobRequirement:
    def __init__(self, skill: str, qualification: str = ""):
        self.skill = skill
        self.qualification = qualification

    def to_dict(self):
        return {
            "skill": self.skill,
            "qualification": self.qualification,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            skill=data.get("skill", ""),
            qualification=data.get("qualification", ""),
        )