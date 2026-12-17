import os
import tempfile
import time

from JobService.job_portfolio import JobPortfolio
from LocalDataStore.local_data_store import LocalDataStore


def run_nfr1_check():
    with tempfile.TemporaryDirectory() as temp_dir:
        mock_file = os.path.join(temp_dir, "mock_1000_jobs.json")
        store = LocalDataStore(filepath=mock_file)

        mock_jobs = [
            {
                "companyName": f"Company {i}",
                "jobTitle": f"Software Engineer {i}",
                "requirements": [
                    {"skill": "Python", "qualification": "BS CS"},
                    {"skill": "SQL", "qualification": ""},
                    {"skill": "Git", "qualification": ""},
                ],
            }
            for i in range(1000)
        ]
        store.save_jobs(mock_jobs)

        runs = 50
        times = []
        for _ in range(runs):
            start = time.perf_counter()
            portfolio = JobPortfolio(data_store=LocalDataStore(filepath=mock_file))
            elapsed = time.perf_counter() - start
            assert len(portfolio.jobs) == 1000
            times.append(elapsed)

        under_1s = sum(1 for t in times if t < 1.0)
        pct_under_1s = (under_1s / runs) * 100
        avg_time = sum(times) / runs
        max_time = max(times)

        print(f"NFR-1 Check (1,000 entries x {runs} runs):")
        print(f"  Under 1.0s: {under_1s}/{runs} ({pct_under_1s:.1f}%)")
        print(f"  Average load time: {avg_time:.4f} s")
        print(f"  Max load time:     {max_time:.4f} s")
        print(f"  Result: {'PASS' if pct_under_1s >= 95.0 else 'FAIL'}")


if __name__ == "__main__":
    run_nfr1_check()