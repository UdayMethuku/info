from extensions import mongo
from werkzeug.security import generate_password_hash, check_password_hash

def create_user(name, email, password, language):
    hashed_pw = generate_password_hash(password)
    mongo.db.users.insert_one({
        "name": name,
        "email": email,
        "password": hashed_pw,
        "language": language
    })

def find_user_by_email(email):
    return mongo.db.users.find_one({"email": email})