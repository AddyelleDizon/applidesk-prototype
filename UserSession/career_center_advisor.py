class CareerCenterAdvisor:
    def __init__(self, advisorId: str = "", department: str = ""):
        self.advisorId = advisorId
        self.department = department

    def reviewPortfolio(self, portfolioId: str) -> None:
        raise NotImplementedError("Advisor portfolio review is not built yet.")