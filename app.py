from flask import Flask, render_template, jsonify, request, make_response
from threading import Lock
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, template_folder=str(BASE_DIR / "templates"), static_folder=str(BASE_DIR / "static"))

state = {
    "vulnerable_clicks": 0,
    "protected_clicks": 0,
}
lock = Lock()


def add_protection_headers(response):
    # Modern and legacy clickjacking protections.
    response.headers["Content-Security-Policy"] = "frame-ancestors 'none'"
    response.headers["X-Frame-Options"] = "DENY"
    return response


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/victim")
def victim():
    return render_template(
        "victim.html",
        title="Victim Page (Vulnerable)",
        mode="vulnerable",
        endpoint_label="/victim",
        protection="No framing protection is enabled on this page.",
        button_text="Approve Sensitive Action",
    )


@app.get("/victim-protected")
def victim_protected():
    response = make_response(
        render_template(
            "victim.html",
            title="Victim Page (Protected)",
            mode="protected",
            endpoint_label="/victim-protected",
            protection="This page sends CSP frame-ancestors 'none' and X-Frame-Options: DENY.",
            button_text="Approve Sensitive Action",
        )
    )
    return add_protection_headers(response)


@app.get("/attacker")
def attacker():
    return render_template(
        "attacker.html",
        title="Attacker Page Against Vulnerable Target",
        iframe_target="/victim-embed",
        status_key="vulnerable_clicks",
        attack_result_label="vulnerable target",
        expected_result="Expected result: the hidden victim button can be clicked through the bait UI.",
    )


@app.get("/attacker-protected")
def attacker_protected():
    return render_template(
        "attacker.html",
        title="Attacker Page Against Protected Target",
        iframe_target="/victim-protected-embed",
        status_key="protected_clicks",
        attack_result_label="protected target",
        expected_result="Expected result: the iframe is blocked by response headers, so the clickjacking attempt fails.",
    )


@app.post("/api/action/<mode>")
def do_action(mode: str):
    if mode not in ("vulnerable", "protected"):
        return jsonify({"error": "Invalid mode"}), 400

    key = f"{mode}_clicks"
    with lock:
        state[key] += 1
        count = state[key]

    return jsonify({"ok": True, "mode": mode, "count": count})


@app.get("/api/status")
def status():
    return jsonify(state)


@app.post("/api/reset")
def reset():
    with lock:
        state["vulnerable_clicks"] = 0
        state["protected_clicks"] = 0
    return jsonify({"ok": True, **state})

@app.get("/victim-embed")
def victim_embed():
    return render_template(
        "victim_embed.html",
        mode="vulnerable",
        button_text="Approve Sensitive Action",
    )

@app.get("/victim-protected-embed")
def victim_protected_embed():
    response = make_response(
        render_template(
            "victim_embed.html",
            mode="protected",
            button_text="Approve Sensitive Action",
        )
    )
    return add_protection_headers(response)

if __name__ == "__main__":
    app.run(debug=True)
