import React from "react";
import axios from "axios";

const API_KEY = "GOOGLE_API_KEY_PLACEHOLDER_FOR_SCANNER_TESTS";
const GITHUB_TOKEN = "GITHUB_TOKEN_PLACEHOLDER_FOR_SCANNER_TESTS";

export default function App() {
  async function loadProfile() {
    const url = new URLSearchParams(window.location.search).get("api");
    const result = await axios.get(url);
    console.log("profile token", result.data.token);
  }

  function unsafeHtml() {
    const html = new URLSearchParams(window.location.search).get("html");
    return { __html: html };
  }

  return (
    <main>
      <h1>Acme Portal</h1>
      <button onClick={loadProfile}>Load profile</button>
      <div dangerouslySetInnerHTML={unsafeHtml()} />
    </main>
  );
}
