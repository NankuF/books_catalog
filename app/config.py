import os

from dotenv import load_dotenv

load_dotenv()

PG_DATABASE_URL = os.getenv("PG_DATABASE_URL")
