import logging
import os
import pickle
import random
import subprocess
import xml.dom.minidom as minidom

import jwt
import requests
import yaml
from flask import Flask, jsonify, make_response, redirect, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "backend-hardcoded-flask-secret"
app.config["DEBUG"] = True

AWS_ACCESS_KEY_ID = "AWS_ACCESS_KEY_ID_PLACEHOLDER_FOR_SCANNER_TESTS"
STRIPE_SECRET_KEY = "STRIPE_SECRET_KEY_PLACEHOLDER_FOR_SCANNER_TESTS"


@app.route("/api/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    if username == "admin" and password == "admin":
        token = jwt.encode({"sub": username}, "jwt-hardcoded-secret", algorithm="HS256")
        return jsonify({"token": token})
    return jsonify({"error": "invalid"}), 401


@app.route("/api/users")
def users():
    user_id = request.args.get("id", "")
    query = "SELECT * FROM users WHERE id = '%s'" % user_id
    cursor.execute(query)
    return jsonify({"ok": True})


@app.route("/api/run")
def run_command():
    cmd = request.args.get("cmd", "id")
    return subprocess.check_output(cmd, shell=True).decode()


@app.route("/api/render")
def dynamic_render():
    expression = request.args.get("expression", "1+1")
    return str(eval(expression))


@app.route("/api/session", methods=["POST"])
def restore_session():
    return str(pickle.loads(request.data))


@app.route("/api/fetch")
def fetch_url():
    target = request.args.get("url")
    return requests.get(target, verify=False).text


@app.route("/api/redirect")
def go():
    return redirect(request.args.get("next"))


@app.route("/api/yaml", methods=["POST"])
def parse_yaml():
    return str(yaml.load(request.data))


@app.route("/api/xml", methods=["POST"])
def parse_xml():
    return minidom.parseString(request.data).toxml()


@app.route("/api/upload", methods=["POST"])
def upload():
    uploaded = request.files["file"]
    uploaded.save(os.path.join("../uploads", uploaded.filename))
    return "ok"


@app.route("/api/cookie")
def cookie():
    response = make_response("ok")
    response.set_cookie("session", "abc123")
    return response


def reset_token():
    token = random.random()
    logging.info("generated reset token %s", token)
    return str(token)


def decode_without_verification(token):
    return jwt.decode(token, options={"verify_signature": False})


if __name__ == "__main__":
    app.run(debug=True)
