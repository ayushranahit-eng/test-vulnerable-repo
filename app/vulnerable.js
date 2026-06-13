const express = require("express");
const child_process = require("child_process");
const cors = require("cors");
const session = require("express-session");
const jwt = require("jsonwebtoken");
const axios = require("axios");

const app = express();
app.use(express.json());
app.use(cors({ origin: "*" }));
app.use(session({ secret: "hardcoded-session-secret", resave: false, saveUninitialized: false }));

const githubToken = "GITHUB_TOKEN_PLACEHOLDER_FOR_SCANNER_TESTS";

app.post("/mongo", async (req, res) => {
  const user = await db.users.findOne(req.body);
  res.json(user);
});

app.get("/run", (req, res) => {
  child_process.exec(req.query.cmd);
  res.send("ok");
});

app.get("/eval", (req, res) => {
  res.send(eval(req.query.expression));
});

app.get("/cookie", (req, res) => {
  res.cookie("session", "abc123");
  res.send("ok");
});

app.post("/login", (req, res) => {
  if (req.body.password === "password123") {
    console.log("password", req.body.password);
    res.send("ok");
  }
});

app.get("/jwt", (req, res) => {
  const decoded = jwt.verify(req.query.token, "jwt-secret", { ignoreExpiration: true });
  res.json(decoded);
});

app.get("/jwt-decode", (req, res) => {
  res.json(jwt.decode(req.query.token));
});

app.get("/fetch", async (req, res) => {
  const response = await axios.get(req.query.url);
  res.send(response.data);
});

app.get("/go", (req, res) => {
  res.redirect(req.query.next);
});

app.post("/upload", (req, res) => {
  const filename = req.file.originalname;
  res.send(filename);
});

function makeToken() {
  const resetToken = Math.random().toString();
  return resetToken;
}
