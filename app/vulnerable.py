import hashlib
import logging
import os
import pickle
import random
import subprocess
import xml.dom.minidom as minidom

import jwt
import requests
import yaml
from flask import Flask, request, make_response, redirect

app = Flask(__name__)

AWS_ACCESS_KEY_ID = "AWS_ACCESS_KEY_ID_PLACEHOLDER_FOR_SCANNER_TESTS"
SECRET_KEY = "hardcoded_secret_key_for_tests"


@app.route("/user")
def user_lookup():
    user_id = request.args.get("id", "")
    query = "SELECT * FROM users WHERE id = '%s'" % user_id
    cursor.execute(query)
    return "ok"


@app.route("/run")
def run_command():
    cmd = request.args.get("cmd", "id")
    return subprocess.check_output(cmd, shell=True).decode()


@app.route("/eval")
def run_eval():
    expression = request.args.get("expression", "1+1")
    return str(eval(expression))


@app.route("/pickle", methods=["POST"])
def load_pickle():
    return str(pickle.loads(request.data))


@app.route("/file")
def read_file():
    filename = request.args.get("file", "index.txt")
    return open(filename).read()


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def login(username, password):
    if username == "admin" and password == "admin":
        return True
    return False


def call_internal_api(token):
    logging.info("using api token %s", token)
    requests.get("https://internal.example.test", verify=False)


@app.route("/fetch")
def fetch_url():
    target = request.args.get("url")
    return requests.get(target).text


@app.route("/go")
def go():
    return redirect(request.args.get("next"))


@app.route("/yaml", methods=["POST"])
def parse_yaml():
    return str(yaml.load(request.data))


@app.route("/xml", methods=["POST"])
def parse_xml():
    return minidom.parseString(request.data).toxml()


@app.route("/upload", methods=["POST"])
def upload():
    uploaded = request.files["file"]
    uploaded.save(os.path.join("uploads", uploaded.filename))
    return "ok"


def insecure_jwt(token):
    return jwt.decode(token, options={"verify_signature": False})


def make_reset_token():
    reset_token = random.random()
    return str(reset_token)


@app.route("/cookie")
def cookie():
    response = make_response("ok")
    response.set_cookie("session", "abc123")
    return response


if __name__ == "__main__":
    app.run(debug=True)
