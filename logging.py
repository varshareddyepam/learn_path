#logging


import logging

logging.basicConfig(
    filename="login.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

users = {
    "admin": "admin123",
    "varsha": "python123"
}


def login(username, password):

    logging.info("Login attempt for user: %s", username)

    try:
        if username not in users:
            logging.warning("Unknown username: %s", username)
            return False

        if users[username] != password:
            logging.warning("Invalid password for user: %s", username)
            return False

        logging.info("User %s logged in successfully", username)
        return True

    except Exception:
        logging.exception("Unexpected error during login")
        return False


login("varsha", "python123")
login("admin", "wrongpassword")
login("unknown", "12345")
