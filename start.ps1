# Start Backend
Start-Process -FilePath "python" -ArgumentList "main.py" -WorkingDirectory "backend" -NoNewWindow

# Start Frontend
Set-Location "frontend"
npm run dev
