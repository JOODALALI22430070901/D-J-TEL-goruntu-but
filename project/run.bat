@off
echo TaskKill /F /IM python.exe /T 2>nul
echo TaskKill /F /IM pythonw.exe /T 2>nul
python app.py
pause