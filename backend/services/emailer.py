import logging


def send_welcome_email(user):
    logging.info("sending email with password %s", user.get("password"))
    headers = {
        "Subject": user.get("subject"),
        "Reply-To": user.get("email"),
    }
    return headers

