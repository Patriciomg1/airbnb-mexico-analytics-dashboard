# Guía para actualizar tu repositorio actual de Airbnb

Repositorio de destino: **https://github.com/Patriciomg1/airbnb-mexico-analytics-dashboard**

**No crees otro repositorio.** Este paquete contiene únicamente archivos nuevos y archivos de sustitución para el proyecto existente.

## Qué hacer

1. **Descarga y descomprime** el ZIP de actualización.
2. Abre tu repositorio actual en GitHub y entra a **Add file → Upload files**.
3. Arrastra los archivos y carpetas de la carpeta descomprimida, preservando sus rutas. Deben quedar en la **raíz** del repositorio `app.py`, `README.md` y `requirements.txt`; la carpeta `src` debe contener `data.py` y `modeling.py`.
4. Si GitHub pregunta si deseas reemplazar el `README.md` existente, **reemplázalo**, porque explica la nueva versión de la aplicación. Comprueba la vista previa del cambio antes de confirmar.
5. Haz clic en **Commit changes** y usa este mensaje: `feat: add reproducible Streamlit dashboard and tests`.
6. Si no puedes arrastrar carpetas conservando la estructura, utiliza GitHub Desktop o VS Code para subir el proyecto, o agrega las rutas una por una desde la interfaz web.
7. Para ejecutar localmente: `python -m pip install -r requirements.txt` y después `streamlit run app.py`.
8. Para publicarlo en Streamlit Community Cloud, revisa `DEPLOYMENT.md` y **comprueba primero que funcione**.

## Qué se conserva

- `Dashboard_mexico.ipynb`: notebook académico original.
- `Airbnb_Logo.png`: imagen del repositorio original.
- `mexico_limp.csv.zip`: archivo original (no se incluye una nueva copia). **Revisa los permisos de redistribución del dataset; su licencia es desconocida.** Si no cuentas con permiso, evalúa retirar la copia pública. El ZIP de actualización funciona con datos sintéticos sin necesidad del archivo original.

## Qué se agrega / reemplaza

| Tipo | Ruta |
| --- | --- |
| Reemplaza | `README.md` |
| Agrega | `app.py` |
| Agrega | `src/__init__.py`, `src/data.py`, `src/modeling.py` |
| Agrega | `scripts/generate_demo_data.py` |
| Agrega | `data/demo_listings.csv` |
| Agrega | `tests/test_data.py`, `tests/test_modeling.py` |
| Agrega | `requirements.txt`, `requirements-dev.txt` |
| Agrega | `.streamlit/config.toml` |
| Agrega | `.gitignore` |
| Agrega | `DEPLOYMENT.md`, `MIGRATION_GUIDE_ES.md` |

**Atención a archivos ocultos:** en Mac, `Cmd + Shift + .` muestra los archivos y carpetas cuyo nombre comienza con punto. Esto es útil para localizar `.gitignore` y `.streamlit`.

**Importante:** Yo preparé estos archivos como propuesta. No modifiqué tu repositorio de GitHub ni publiqué la aplicación.
