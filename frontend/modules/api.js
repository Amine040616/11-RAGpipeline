const API_URL = "http://localhost:8000";

export async function post(endpoint, body) {
    return fetch(`${API_URL}${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    }).then(r => r.json());
}

export async function get(endpoint) {
    return fetch(`${API_URL}${endpoint}`)
        .then(r => r.json());
}