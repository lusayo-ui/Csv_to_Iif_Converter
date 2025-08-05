@echo off
echo Initializing Git repository...
git init

echo Adding files to Git...
git add .

echo Committing changes...
git commit -m "Initial commit"

echo Adding remote repository...
git remote add origin https://github.com/lusayo-ui/Csv_to_Iif_Converter.git

echo Pushing to main branch...
git branch -M main
git push -u origin main

echo.
echo Repository has been pushed to GitHub!
pause
