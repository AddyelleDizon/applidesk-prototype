import tkinter as tk
from tkinter import ttk


class DashboardUI:
    def __init__(self, root, applicant, portfolio):
        self.root = root
        self.applicant = applicant
        self.portfolio = portfolio

        self.root.title("AppliDesk — Job Application Dashboard")
        self.root.geometry("760x500")
        self.root.minsize(320, 420)

        self._build_dashboard()
        self.refresh_job_list()

    def _build_dashboard(self):
        header = tk.Frame(self.root, bg="#1f2937", padx=16, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="AppliDesk Job Application Dashboard",
            fg="white",
            bg="#1f2937",
            font=("Arial", 14, "bold"),
        ).pack(side="left")

        tk.Label(
            header,
            text=f"Signed in: {self.applicant.email}",
            fg="#d1d5db",
            bg="#1f2937",
            font=("Arial", 9),
        ).pack(side="right")

        toolbar = tk.Frame(self.root, padx=16, pady=10)
        toolbar.pack(fill="x")

        tk.Label(
            toolbar,
            text="Tracked Job Opportunities",
            font=("Arial", 12, "bold"),
        ).pack(side="left")

        tk.Button(
            toolbar,
            text="Add New Job",
            command=self.open_add_job_form,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=4,
        ).pack(side="right")

        table_frame = tk.Frame(self.root, padx=16, pady=4)
        table_frame.pack(fill="both", expand=True)

        columns = ("company", "title", "skills")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("company", text="Company Name")
        self.tree.heading("title", text="Job Title")
        self.tree.heading("skills", text="Required Skills / Qualifications")

        self.tree.column("company", width=180)
        self.tree.column("title", width=200)
        self.tree.column("skills", width=320)

        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.status_bar = tk.Label(
            self.root,
            text="Ready. Click 'Add New Job' to track a new opportunity.",
            anchor="w",
            padx=16,
            pady=8,
            fg="#374151",
            font=("Arial", 9),
        )
        self.status_bar.pack(fill="x")

    def refresh_job_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for job in self.portfolio.jobs:
            skills_text = ", ".join(req.skill for req in job.requirements)
            self.tree.insert("", "end", values=(job.companyName, job.jobTitle, skills_text))

    def open_add_job_form(self):
        form = tk.Toplevel(self.root)
        form.title("Add New Job Opportunity")
        form.geometry("420x340")
        form.minsize(320, 320)
        form.grab_set()

        container = tk.Frame(form, padx=18, pady=14)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Track New Job Opportunity",
            font=("Arial", 12, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(container, text="Company Name:", font=("Arial", 10)).pack(anchor="w")
        company_entry = tk.Entry(container, font=("Arial", 10))
        company_entry.pack(fill="x", pady=(2, 8))

        tk.Label(container, text="Job Title:", font=("Arial", 10)).pack(anchor="w")
        title_entry = tk.Entry(container, font=("Arial", 10))
        title_entry.pack(fill="x", pady=(2, 8))

        tk.Label(
            container,
            text="Required Skills / Qualifications (comma-separated):",
            font=("Arial", 10),
        ).pack(anchor="w")
        skills_entry = tk.Entry(container, font=("Arial", 10))
        skills_entry.pack(fill="x", pady=(2, 8))

        error_label = tk.Label(
            container,
            text="",
            fg="#b91c1c",
            justify="left",
            wraplength=370,
            font=("Arial", 9, "bold"),
        )
        error_label.pack(anchor="w", pady=(4, 8))

        entries = {
            "companyName": company_entry,
            "jobTitle": title_entry,
            "skills": skills_entry,
        }

        def submit_job():
            for widget in entries.values():
                widget.config(bg="white", highlightbackground="#d1d5db", highlightthickness=1)

            result = self.portfolio.enterDetails(
                company_entry.get(),
                title_entry.get(),
                skills_entry.get(),
            )

            if result == "success":
                self.refresh_job_list()
                self.status_bar.config(
                    text=f"Saved '{title_entry.get().strip()}' at {company_entry.get().strip()} to AppData.json.",
                    fg="#047857",
                )
                form.destroy()
            else:
                # Exception Flow A1: highlight invalid fields and show clear message
                for field_key in self.portfolio.validation_errors:
                    entries[field_key].config(
                        bg="#fee2e2",
                        highlightbackground="#dc2626",
                        highlightthickness=2,
                    )
                messages = "\n".join(self.portfolio.validation_errors.values())
                error_label.config(
                    text=f"Please correct the highlighted field(s):\n{messages}"
                )

        btn_row = tk.Frame(container)
        btn_row.pack(fill="x", pady=(6, 0))

        tk.Button(
            btn_row,
            text="Cancel",
            command=form.destroy,
            padx=10,
            pady=4,
        ).pack(side="right", padx=(8, 0))

        tk.Button(
            btn_row,
            text="Save Job?",
            command=submit_job,
            bg="#16a34a",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=4,
        ).pack(side="right")