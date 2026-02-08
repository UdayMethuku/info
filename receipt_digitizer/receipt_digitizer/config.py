import os

class Config:
    SECRET_KEY = "super-secret-key"
    JWT_SECRET_KEY = "jwt-secret-key"

    MONGO_URI = "mongodb://localhost:27017/receipt_digitizer"

    UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")