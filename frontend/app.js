// ─────────────────────────────────────────────────────────────────────────────
// app.js
//
// Responsibilities:
//   • UI logic orchestration
//   • Call backend API
// ─────────────────────────────────────────────────────────────────────────────


// ── 1. Base API URL ──────────────────────────────────────────────────────────
const API_URL = "http://localhost:8000";


// ── 2. INGEST FILE / URL ────────────────────────────────────────────────────
async function ingest() {

    let fileInput = document.getElementById("fileInput").files[0];
    let url = document.getElementById("urlInput").value;

    let formData = new FormData();

    if (fileInput) {
        formData.append("file", fileInput);
    }

    if (url) {
        formData.append("url", url);
    }

    let response = await fetch(`${API_URL}/ingest/`, {
        method: "POST",
        body: formData
    });

    let data = await response.json();
    alert(JSON.stringify(data));
}


// ── 3. QUERY RAG SYSTEM ──────────────────────────────────────────────────────
async function ask() {

    let query = document.getElementById("queryInput").value;

    let response = await fetch(`${API_URL}/query/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ query })
    });

    let data = await response.json();

    document.getElementById("answerBox").innerHTML = `
        <div class="alert alert-info">
            <b>Answer:</b><br>${data.answer}
            <hr>
            <b>Citations:</b> ${data.citations.join(", ")}
        </div>
    `;
}


// ── 4. RUN EVALUATION ────────────────────────────────────────────────────────
async function runEvaluation() {

    let response = await fetch(`${API_URL}/evaluation/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            queries: ["test query 1", "test query 2"]
        })
    });

    let data = await response.json();

    document.getElementById("evalBox").innerText =
        JSON.stringify(data, null, 2);
}


// ── 5. HEALTH CHECK ─────────────────────────────────────────────────────────
async function checkHealth() {

    let response = await fetch(`${API_URL}/health/`);

    let data = await response.json();

    document.getElementById("healthBox").innerText =
        JSON.stringify(data, null, 2);
}