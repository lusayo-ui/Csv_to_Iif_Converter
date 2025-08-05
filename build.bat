@echo off
echo Installing required packages...
pip install -r requirements.txt

echo Creating executable...
pip install pyinstaller

set PYTHONPATH=%CD%

pyinstaller --noconfirm --onefile --windowed ^
  --name "Lusayo_CSV_to_IIF_Converter" ^
  --version-file=version_info.txt ^
  --icon=NONE ^
  --add-data "%PYTHONPATH%\sample_transactions.csv;." ^
  --add-data "%PYTHONPATH%\README.md;." ^
  --clean ^
  --distpath "%CD%\dist" ^
  --workpath "%CD%\build" ^
  --specpath "%CD%" ^
  --hidden-import="PIL" ^
  --hidden-import="customtkinter" ^
  --hidden-import="darkdetect" ^
  csv_to_iif_gui.py

echo.
echo Build complete! The executable is in the 'dist' folder.
echo.
pause
