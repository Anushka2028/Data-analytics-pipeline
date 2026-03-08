import time
import subprocess

print("Starting automated data pipeline scheduler...")

while True:

    print("Running data pipeline...")

    subprocess.run(["python", "run_pipeline.py"])

    print("Pipeline completed. Waiting for next run...")

    # run every 24 hours
    time.sleep(86400)