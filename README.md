# AveDescargas

<p align="left">
  <img src="assets/mediagrabber-icon.png" alt="Icono de AveDescargas" width="88" />
</p>

**Descargador de vídeo/audio (`yt-dlp`) y editor multipista visual para Windows**, construido con Python, Tkinter y FFmpeg.

---

## Descarga directa para Windows (pinchar y descargar)

Elige la opción que prefieras; la **versión portable** es la recomendada porque incluye FFmpeg listo para usar sin instalar nada:

| Opción | Descarga directa (1 clic) | Qué incluye |
|---|---|---|
| **Portable v1.0.4 (Recomendado)** | ⬇️ **[Descargar siempre la última versión](https://github.com/Avesthyle/AveDescargas/releases/latest/download/AveDescargasEditor-portable.zip)** | Carpeta y ejecutable con versión visible + `ffmpeg` + guía `LEEME` |
| **Solo ejecutable** | ⬇️ **[Descargar AveDescargasEditor.exe](https://github.com/Avesthyle/AveDescargas/releases/latest/download/AveDescargasEditor.exe)** | Solo el `.exe` (requiere tener FFmpeg en el equipo) |
| **Todas las versiones** | 📦 **[Ver todas las Releases en GitHub](https://github.com/Avesthyle/AveDescargas/releases)** | Historial de versiones y notas de cada publicación |

### Cómo usar la versión portable
1. Haz clic en **[Descargar AveDescargasEditor-portable.zip](https://github.com/Avesthyle/AveDescargas/releases/latest/download/AveDescargasEditor-portable.zip)**.
2. Descomprime la carpeta ZIP donde quieras (por ejemplo, en el Escritorio o en `Documentos`).
3. Abre **`AveDescargasEditor-v1.0.4.exe`** (no lo separes de la carpeta `ffmpeg` que viene dentro). La versión también aparece en la cabecera y en el título de la ventana.
4. Si Windows SmartScreen muestra *"Windows protegió su PC"*, pulsa **"Más información" → "Ejecutar de todas formas"** (el ejecutable no está firmado digitalmente).

> **Nota sobre el `.exe` suelto:** es un ejecutable único de PyInstaller y no necesita Python, pero sí requiere tener `ffmpeg`, `ffprobe` y `ffplay` en el `PATH` del sistema, en `C:\ffmpeg\bin` o dentro de una carpeta `ffmpeg\bin` junto al `.exe`.

---

## Cómo funciona todo

La aplicación se organiza en dos pestañas principales: **Descargar** y **Editor**.

### 1. Pestaña «Descargar»

Pensada para descargar audio o vídeo de YouTube, Instagram, Facebook, TikTok y cientos de sitios compatibles con `yt-dlp`.

1. **Enlace (URL):**
   - Pega una URL válida (`http://` o `https://`) en el campo superior.
   - Al detectar el enlace, AveDescargas obtiene automáticamente el título del vídeo para mostrarlo como referencia.
   - Los enlaces incompatibles por DRM (por ejemplo, Spotify) se detectan y se avisa sin bloquear la interfaz.
2. **Formato (MP3 marcado por defecto):**
   - Al abrir el programa, el interruptor deslizante aparece marcado por defecto en **`🎵 MP3`** (color verde).
   - En modo **`🎵 MP3`**, extrae directamente el audio y lo convierte a `.mp3` con FFmpeg.
   - Al pulsar en **`🎬 Vídeo`** (color azul), se despliegan las opciones de vídeo:
     - **Audio del vídeo:** elegir entre `🔊 Con sonido` o `🔇 Sin sonido`.
     - **Calidad de vídeo:** selector de resolución (desde `Mejor disponible` / `4K` / `1080p (Full HD)` hasta `360p`).
3. **Nombre personalizado y carpeta de destino:**
   - Puedes escribir un **nombre personalizado** opcional para el archivo (se sanitizan caracteres inválidos y nombres reservados de Windows).
   - Selecciona la **carpeta de descarga** con el botón de examinar; la ruta elegida se guarda automáticamente en `settings.json` para próximas sesiones.
4. **Descarga por fragmentos (clip temporal):**
   - Activa la casilla de recorte temporal e indica **`Inicio`** y **`Fin`** (`HH:MM:SS` o segundos) para descargar únicamente ese tramo del vídeo o audio.
5. **Listas de reproducción (Playlists):**
   - Si pegas un enlace de playlist o un vídeo dentro de una playlist, la aplicación pregunta si quieres descargar **solo ese vídeo**, **toda la playlist** o **seleccionar elementos concretos** desde una lista interactiva.
6. **Reintentos autenticados y cancelación:**
   - Si YouTube o Instagram piden sesión o verificación, AveDescargas reintenta automáticamente usando cookies del navegador o te permite iniciar sesión en Chrome de forma asistida.
   - Puedes pulsar **Cancelar** en cualquier momento para detener la descarga en curso y limpiar archivos temporales (`.part`, `.ytdl`).
7. **Progreso y consola:**
   - Barra de progreso en porcentaje, velocidad/ETA y consola de registro en tiempo real con botones para copiar o limpiar el registro.

---

### 2. Pestaña «Editor» (Editor multipista visual)

![Editor](docs/img/02_iman_guia.png)

Editor no destructivo integrado con previsualización en vivo y exportación con FFmpeg. Puedes consultar la guía detallada con capturas y todos los atajos en **[docs/EDITOR.md](docs/EDITOR.md)**.

#### Biblioteca de medios y pistas
- **Importar medios:** añade vídeos o audios desde el botón de importar o arrastrando archivos directamente desde el Explorador de Windows a la biblioteca o a las pistas.
- **Pistas múltiples:** crea y elimina pistas de **Vídeo** y **Audio**.
- **Altura ajustable:** arrastra el separador azul entre pistas, usa `Ctrl + rueda` o los botones **S / M / L** (también desde clic derecho sobre una pista).
- **Formas de onda:** se calculan en segundo plano para los clips con audio sin congelar la interfaz.

#### Línea de tiempo magnética e imán
- **🧲 Imán (`ON/OFF`):** al mover, recortar bordes o dividir, los clips se enganchan automáticamente a otros clips (de cualquier pista), al cabezal de reproducción y a `00:00`, mostrando una línea guía amarilla. Mantén **`Alt`** mientras arrastras para mover libremente sin imán.
- **Pista principal magnética (opcional):** activa la casilla sobre la línea de tiempo para que `Vídeo 1` mantenga los clips pegados desde `00:00` sin huecos, reordenándolos al arrastrar y cerrando el espacio al borrar.
- **Huecos:** haz clic derecho en un hueco → **Cerrar hueco**, o pulsa **`Shift + Supr`** sobre un clip para eliminarlo y juntar los siguientes.

#### Edición de clips y audio/vídeo vinculado
- **Recortar bordes:** arrastra el extremo izquierdo o derecho de un clip para ajustar su inicio/fin de forma no destructiva.
- **Dividir:** pulsa **`S`** o **`Ctrl + K`** para cortar en el cabezal (o usa la cuchilla **`C`**).
- **Separar y unir audio y vídeo:** haz **clic derecho** sobre un vídeo con audio unido → **Separar audio y vídeo** (crea una pista/clip de audio vinculado `🔗`). Con clic derecho sobre cualquiera de los dos puedes volver a elegir **Unir audio y vídeo**.
- **Deshacer / Rehacer:** historial completo con **`Ctrl + Z`** y **`Ctrl + Y`** (incluye pistas, clips, alturas y biblioteca de medios).

#### Inspector de clip y visor
- **Inspector lateral:** ajusta **Volumen (%)**, **Fundido de entrada / salida (`Fade in` / `Fade out` en s)**, **Tono (`±12` semitonos)** y botón **Audio original ON/OFF** por clip.
- **Visor y reproducción:** previsualización de fotogramas y reproducción en tiempo real desde el cabezal (`Espacio`) con `ffmpeg`/`ffplay`, además de captura de fotograma actual.

#### Proyectos `.avep` y exportación
- **Guardar / Abrir proyecto (`.avep`):** guarda toda la línea de tiempo, pistas, efectos e historial de medios en formato JSON atómico para continuar editando más tarde.
- **Exportar:** elige exportar **todo el montaje multipista** o **solo la pista seleccionada** en vídeo (`.mp4`, `.mov`, `.mkv`, `.webm`, `.avi`) o audio (`.mp3`, `.wav`, `.m4a`, `.aac`, `.flac`, `.ogg`).

> La disponibilidad de formatos de descarga depende del sitio y de sus condiciones. Utiliza la aplicación únicamente con contenido que tengas derecho a descargar.

---

## Requisitos (si ejecutas desde código fuente)

- Windows 10/11 de 64 bits.
- Python 3.12 o posterior.
- FFmpeg, FFprobe y FFplay accesibles en el `PATH`, en `C:\ffmpeg\bin` o en una carpeta `ffmpeg\bin` junto al ejecutable.
- Conexión a Internet para las funciones de descarga.

## Puesta en marcha desde código

```powershell
git clone https://github.com/Avesthyle/AveDescargas.git
cd AveDescargas
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -3 media_grabber_editor.py
```

## Pruebas

```powershell
py -3 -m unittest test_magnetic_timeline test_media_editor test_media_grabber test_editor_panel_gui
```

## Compilar el editor manualmente

Instala PyInstaller con `py -m pip install pyinstaller` y ejecuta:

```powershell
py -m PyInstaller --noconfirm AveDescargasEditor.spec
```

El resultado se genera en `dist/AveDescargasEditor.exe` (GitHub Actions también lo compila automáticamente en cada push y publica el `.exe` y el `.zip` portable en cada tag `v*`; ver [`.github/workflows/build-windows.yml`](.github/workflows/build-windows.yml)).

## Estructura del repositorio

| Archivo | Propósito |
|---|---|
| `media_grabber_editor.py` | Punto de entrada de la aplicación (`AveDescargasEditor.exe`) |
| `media_grabber.py` | Interfaz y lógica principal de descargas (`yt-dlp`) |
| `media_editor.py` | Motor multipista: modelos de clips, línea de tiempo, FFmpeg y exportación |
| `simple_editor_panel.py` | Editor visual multipista completo |
| `editor_panel.py` | Panel de edición multipista alternativo |
| `AveDescargasEditor.spec` | Especificación de PyInstaller |
| `assets/` | Iconos de la aplicación (`mediagrabber.ico` y `mediagrabber-icon.png`) |
| `docs/` | Guía del editor (`EDITOR.md`), notas de versión (`RELEASE_NOTES.md`) y `LEEME.txt` |
| `AGENTS.md` / `TAREAS.md` | Guía técnica del proyecto y registro de rondas |
| `test_*.py` | Suites de pruebas automatizadas |

## Informar de un problema

Abre un [issue](https://github.com/Avesthyle/AveDescargas/issues) e indica Windows, versión de AveDescargas, pasos para reproducir y el mensaje de error. No adjuntes cookies, tokens, contraseñas ni archivos multimedia privados.

## Licencia

No se ha añadido una licencia todavía. Hasta que el autor elija una, no asumas que el código puede redistribuirse o reutilizarse.
