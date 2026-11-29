import os
import sys
from dotenv import load_dotenv

# Locate the deployment configuration before changing directories.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.environ.get("GUIDANCE_ENV_FILE") or os.path.join(BASE_DIR, ".env")
load_dotenv(ENV_FILE)
os.environ["GUIDANCE_ENV_FILE"] = ENV_FILE

APP_ROOT = os.environ["APP_ROOT"]
sys.path.insert(0, APP_ROOT)
sys.path.insert(1, os.environ["SHARED_MODULES_DIR"])

# Force utils.py to treat the project root as the base
sys.argv[0] = os.path.join(APP_ROOT, "wsgi.py")
os.chdir(APP_ROOT)

from app import app as application
