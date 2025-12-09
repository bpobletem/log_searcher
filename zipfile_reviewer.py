from zipfile import ZipFile
import logging

# Strings we want to look for
matches = {
  "Deployment": "/rest/configuration-manager/1.0/deployment",
  "Snapshot": "/rest/configuration-manager/1.0/snapshots",
  "Integrity check": "/rest/integrity-check/",
  "Botronsoft": "botronsoft",
}

# Input ZIP
zip_name = "support.zip"

# Output log file
output_file = "matched_logs.log"

# Configure logging
logging.basicConfig(
    filename=output_file,
    filemode="w",
    level=logging.INFO,
    format='%(message)s'
)

# Function to read all lines and save matching logs
def iter_log_lines(zip_obj, filename):
  with zip_obj.open(filename) as f:
    for raw in f:
      yield raw.decode("utf-8", errors="ignore")

def search_for_logs(zip_obj, filename):
  for line in iter_log_lines(zip_obj, filename):
    for key, pattern in matches.items():
        if pattern in line:
          logging.info(f"[{key}]: {line.strip()}")


with ZipFile(zip_name) as zip:
  for filename in zip.namelist():
    if filename.startswith("application-logs/atlassian-jira.log"):
      search_for_logs(zip, filename)

print(f"Matches saved to: {output_file}")
