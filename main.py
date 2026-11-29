import tkinter as tk
from UserSession.applicant import Applicant
from JobService.job_portfolio import JobPortfolio
from DashboardUI.dashboard_ui import DashboardUI


def main():
    applicant = Applicant(applicantId="A-001", email="student@university.edu")
    applicant.viewDashboard()

    portfolio = JobPortfolio(portfolioId="P-001")

    root = tk.Tk()
    DashboardUI(root, applicant, portfolio)
    root.mainloop()


if __name__ == "__main__":
    main()