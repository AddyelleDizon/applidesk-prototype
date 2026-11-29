class Application:
    def __init__(self, applicationDate=None, initialStatus: str = "Saved"):
        self.applicationDate = applicationDate
        self.initialStatus = initialStatus
        self.currentStatus = initialStatus
        self.notes = []

    def logApplication(self, date, status: str) -> None:
        raise NotImplementedError("Logging applications is not built yet (FR-3).")

    def updateStatus(self, newStatus: str) -> None:
        raise NotImplementedError("Updating application status is not built yet (FR-4).")

    def attachNote(self, text: str, time) -> None:
        raise NotImplementedError("Attaching status notes is not built yet (FR-4).")