import schedule
import time
import os
import datetime

def job():
    """
    This function updates NASA NEO data and re-runs the prediction model.
    It also logs the time the update happened.
    """
    print(f"[{datetime.datetime.now()}] Running daily data update...")

    try:
        # Fetch new asteroid/meteor data from NASA API
        os.system("python fetch_data.py")

        # Re-run your prediction pipeline to update the chart and score
        os.system("python predict_activity.py")

        print(f"[{datetime.datetime.now()}] ✅ Update completed successfully.\n")

    except Exception as e:
        print(f"[{datetime.datetime.now()}] ❌ Error during update: {e}\n")

# Schedule the job once every day at 11 PM
schedule.every().day.at("23:00").do(job)

print("🛰️ Stellar Whisper auto-update scheduler started.")
print("This will run the job daily at 23:00. Keep this terminal open.")

# Infinite loop to keep the scheduler running
while True:
    schedule.run_pending()
    time.sleep(60)
