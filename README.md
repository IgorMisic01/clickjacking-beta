# Clickjacking Beta Working Example

This repository is a small, local demo for an ISTE.442 self-guided study on clickjacking. It shows:

- a **vulnerable victim page** that can be framed and clicked through
- a **protected victim page** that blocks framing with security headers
- an **attacker page** that overlays a nearly invisible iframe on top of a bait button
- a minimal **Python virtual environment** workflow so dependencies stay isolated

## Repo structure

```text
clickjacking-beta/
├── app.py
├── requirements.txt
├── .gitignore
├── setup_venv.sh
├── setup_venv.ps1
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── victim.html
│   └── attacker.html
└── static/
    └── style.css
```

## 1) Create and activate a virtual environment

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or run:

```bash
./setup_venv.sh
```

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Or run:

```powershell
.\setup_venv.ps1
```

## 2) Run the beta demo

```bash
flask --app app run
```

Then open the local address shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

## 3) Demo flow

1. Open **Attacker**.
2. Click the big green **Continue** button.
3. Return to **Home** and confirm the **vulnerable victim clicks** counter increased.
4. Open **Protected Attack**.
5. Click the green button again.
6. Return to **Home** and confirm the **protected victim clicks** counter stays at `0`.

## Security behavior shown in this demo

### Vulnerable route

- `/victim`
- allows framing
- can be targeted by the attacker iframe

### Protected route

- `/victim-protected`
- sends:

```http
Content-Security-Policy: frame-ancestors 'none'
X-Frame-Options: DENY
```

This blocks classic iframe-based clickjacking.

## Git setup

Initialize the repo and make your first commit:

```bash
git init
git add .
git commit -m "Initial beta clickjacking working example"
```

If you want to push it to GitHub later:

```bash
git remote add origin <your-repo-url>
git branch -M main
git push -u origin main
```

## Notes for your report

This is intentionally a **safe local proof-of-concept**:

- no real user accounts
- no real payments
- no third-party targets
- only demonstrates the security concept and the mitigation

Good report terms to reference:

- UI redress attack
- iframe embedding
- `Content-Security-Policy: frame-ancestors`
- `X-Frame-Options`
- defense in depth
