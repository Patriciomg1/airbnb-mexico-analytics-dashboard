# Cómo actualizar tu repositorio de Airbnb

Repositorio: https://github.com/Patriciomg1/airbnb-mexico-analytics-dashboard

1. Descarga el ZIP de mejora y **descomprímelo**.
2. En el repositorio de GitHub, selecciona **Add file → Upload files**.
3. Arrastra **los archivos y carpetas dentro del ZIP** a la raíz del repositorio. Mantén `src/`, `scripts/`, `data/`, `tests/` y `.streamlit/` como carpetas, sin meterlo todo dentro de una nueva carpeta contenedora.
4. Si GitHub pregunta por `README.md`, reemplaza el anterior: el nuevo describe esta versión. **No borres** el notebook `Dashboard_mexico.ipynb`.
5. Guarda con **Commit changes**.
6. Comprueba que se vean `app.py`, `requirements.txt`, `src/`, `data/`, `tests/` y `README.md`.
7. En tu Mac, sigue la sección **Quick start** del README para ejecutar `streamlit run app.py`.
8. Solo después de probarlo, considera desplegar en Streamlit Community Cloud con `main` y `app.py`.

**Importante sobre el ZIP original**: `mexico_limp.csv.zip` sigue publicado en tu repositorio actual. No se incluye en este paquete, ni se revisaron todavía su licencia ni sus posibles datos identificables. Revisa si tienes derecho a redistribuirlo; si no, deberá retirarse de GitHub, teniendo en cuenta que también puede permanecer en el historial de commits.

**Al subir no reemplaces por error el repositorio completo ni borres sus archivos originales.**

## Qué está probado
9 tests automatizados y sintaxis Python. La interfaz de Streamlit todavía debe probarse en tu Mac.
