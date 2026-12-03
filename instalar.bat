@echo off
cd /d "%~dp0"
echo === 1. Creando entorno virtual ===
python -m venv venv || goto error
call venv\Scripts\activate.bat
echo === 2. Instalando librerias ===
python -m pip install --upgrade pip
pip install -r requirements.txt || goto error
echo === 3. Guardando versiones exactas ===
pip freeze > requirements.txt
for /f "tokens=2" %%v in ('python --version') do (echo %%v)> .python-version
echo === 4. Entrenando el modelo (cierra la ventana de la grafica) ===
python entrenar.py || goto error
echo.
echo LISTO. Para iniciar la API escribe:
echo    venv\Scripts\activate
echo    uvicorn main:app --reload
goto :eof
:error
echo.
echo Hubo un error. Copia lo que sale arriba y pegalo en el chat.
exit /b 1
