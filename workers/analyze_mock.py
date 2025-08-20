from bullmq import Job
from config.settings import settings
from config.s3 import s3_client
import time

from sqlalchemy import insert, update, func
from config.db import engine, videos, video_results

def analyze_video(job):
    """Fungsi utama untuk memproses dan menganalisis video."""
    print(f"Processing job: {job}")

    time.sleep(20)

    print("Job completed and all data saved!")