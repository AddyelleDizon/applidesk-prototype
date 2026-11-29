# AppliDesk — Job Application Dashboard (Prototype)

A local desktop prototype for tracking job opportunities and their required skills. Built with Python's standard library (`tkinter` and `json`) with zero external dependencies.

## Prerequisites
- Python 3.10 or newer (includes `tkinter` by default on Windows and macOS)

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/AddyelleDizon/applidesk-prototype.git](https://github.com/AddyelleDizon/applidesk-prototype.git)
   ```
2. Navigate into the project folder:
   ```bash
   cd applidesk-prototype
   ```
3. Run the application:
   ```bash
   python main.py
   ```
   *(On macOS/Linux, use `python3 main.py` if `python` is not mapped to Python 3.)*

## Implemented Use Case
- **Track new job opportunity:** Click **Add New Job**, enter a Company Name, Job Title, and comma-separated [Required Skills / Qualification], and click **Save Job?**. Valid entries are saved safely to `AppData.json` using a temporary file before replacing the main file.
- **Exception Flow:** Submitting blank fields or invalid characters (e.g., `@#$%`) highlights the invalid field(s) in red and displays an error message without crashing or saving bad data.