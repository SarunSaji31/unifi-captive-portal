import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:password@db:3306/captive_portal"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UNIFI_URL      = os.getenv("UNIFI_URL", "https://192.168.1.1:8443")
    UNIFI_USERNAME = os.getenv("UNIFI_USERNAME", "admin")
    UNIFI_PASSWORD = os.getenv("UNIFI_PASSWORD", "admin")
    UNIFI_SITE     = os.getenv("UNIFI_SITE", "default")

    MOCK_UNIFI = os.getenv("MOCK_UNIFI", "true").lower() == "true"

