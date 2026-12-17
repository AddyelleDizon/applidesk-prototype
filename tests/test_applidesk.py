import os
import tempfile
import unittest

from JobService.job_opportunity import JobOpportunity
from JobService.job_portfolio import JobPortfolio
from LocalDataStore.local_data_store import LocalDataStore


class TestAppliDesk(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = os.path.join(self.temp_dir.name, "test_app_data.json")
        self.store = LocalDataStore(filepath=self.test_file)
        self.portfolio = JobPortfolio(portfolioId="P-TEST", data_store=self.store)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_job_entry_saves_and_persists(self):
        result = self.portfolio.enterDetails(
            "Acme Corp", "Software Engineer", "Python, SQL, Git"
        )
        self.assertEqual(result, "success")
        self.assertEqual(len(self.portfolio.jobs), 1)

        reloaded = JobPortfolio(portfolioId="P-TEST", data_store=self.store)
        self.assertEqual(len(reloaded.jobs), 1)
        self.assertEqual(reloaded.jobs[0].companyName, "Acme Corp")
        self.assertEqual(reloaded.jobs[0].jobTitle, "Software Engineer")
        self.assertEqual(
            [r.skill for r in reloaded.jobs[0].requirements],
            ["Python", "SQL", "Git"],
        )

    def test_blank_fields_rejected(self):
        result = self.portfolio.enterDetails("   ", "", "Python")
        self.assertEqual(result, "error")
        self.assertIn("companyName", self.portfolio.validation_errors)
        self.assertIn("jobTitle", self.portfolio.validation_errors)
        self.assertEqual(len(self.portfolio.jobs), 0)

    def test_invalid_characters_rejected(self):
        result = self.portfolio.enterDetails("?!?!", "Dev @ Home", "Python%")
        self.assertEqual(result, "error")
        self.assertIn("companyName", self.portfolio.validation_errors)
        self.assertIn("jobTitle", self.portfolio.validation_errors)
        self.assertIn("skills", self.portfolio.validation_errors)
        self.assertEqual(len(self.portfolio.jobs), 0)

    def test_add_requirement_parses_comma_separated_skills(self):
        job = JobOpportunity()
        job.createJob("  Beta LLC ", " QA Intern ")
        job.addRequirement(" Python, ,  Unit Testing , Git ")
        self.assertEqual(job.companyName, "Beta LLC")
        self.assertEqual(job.jobTitle, "QA Intern")
        self.assertEqual(
            [r.skill for r in job.requirements],
            ["Python", "Unit Testing", "Git"],
        )

    def test_local_data_store_handles_corrupt_json(self):
        with open(self.test_file, "w", encoding="utf-8") as f:
            f.write("{corrupt json")
        self.assertEqual(self.store.load_jobs(), [])

    def test_csv_methods_raise_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            self.portfolio.exportToCSV()
        with self.assertRaises(NotImplementedError):
            self.portfolio.importFromCSV("mock.csv")


if __name__ == "__main__":
    unittest.main(verbosity=2)