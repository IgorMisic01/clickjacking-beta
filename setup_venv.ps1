python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Write-Host "`nVirtual environment ready. Start the app with:`n.\.venv\Scripts\Activate.ps1`nflask --app app run"
