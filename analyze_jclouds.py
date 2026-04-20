import re
import statistics
from pydriller import Repository

REPO_PATH = r"C:\Users\Me\Desktop\jclouds"

JIRA_ISSUES = ["JCLOUDS-27", "JCLOUDS-34",
               "JCLOUDS-276", "JCLOUDS-435", "JCLOUDS-1543"]

pattern = re.compile(r"\b(" + "|".join(JIRA_ISSUES) + r")\b", re.IGNORECASE)

files_changed = []
dmm_values = []

for commit in Repository(REPO_PATH).traverse_commits():
    if not pattern.search(commit.msg or ""):
        continue

    files_changed.append(len(commit.modified_files))

    subs = [v for v in [commit.dmm_unit_size, commit.dmm_unit_complexity,
                        commit.dmm_unit_interfacing] if v is not None]
    if subs:
        dmm_values.append(statistics.mean(subs))

print(f"Total commits analyzed: {len(files_changed)}")
print(f"Average number of files changed: {statistics.mean(files_changed):.2f}")
print(
    f"Average DMM metric: {statistics.mean(dmm_values):.4f}" if dmm_values else "Average DMM metric: N/A")
