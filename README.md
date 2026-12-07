# TareaLista — Proyecto final

**Alumno:** Otto Rafael Hernandez Mendia  
**Carnet:** 08001620  
**Curso:** Aplicaciones Móviles  
**Universidad:** Galileo  

**Repositorio:** https://github.com/Ottogt/TareaLista-Proyecto-Final  

Aplicación web móvil para gestionar tareas pendientes. Permite ver un resumen, agregar tareas (nombre, descripción y tipo), listarlas, marcarlas como completadas, eliminarlas y abrir el detalle.

## Stack

React + Vite, empaquetada para Android con Capacitor.

## Cómo probarla en el navegador

```bash
cd tarealista
npm install
npm run dev
```

Abrir la URL que muestra Vite (por defecto `http://127.0.0.1:5173/`).

## Cómo generar el APK

Hace falta JDK 21 (el JDK 25 de Android Studio no compila este Gradle) y el Android SDK.

```bash
cd tarealista
export JAVA_HOME="$HOME/.local/jdks/jdk-21.0.13.1+2/Contents/Home"
export ANDROID_HOME="$HOME/Library/Android/sdk"
npm run android:apk
```

El APK queda en `tarealista/android/app/build/outputs/apk/debug/app-debug.apk`.
También está copiado en `entregables/TareaLista_08001620.apk`.

Para instalarlo en un emulador o teléfono conectado:

```bash
adb install -r entregables/TareaLista_08001620.apk
adb shell am start -n gt.edu.galileo.tarealista08001620/.MainActivity
```

Se probó el 6 de diciembre de 2026 en el emulador Medium Phone, API 37. Las capturas están en `docs/android`.

Para abrirlo en Android Studio: `npx cap open android`.

Los datos viven en el almacenamiento local del dispositivo (`tarealista-08001620`). La primera visita carga cinco tareas de ejemplo.

## Pantallas

| Ruta | Pantalla |
|------|----------|
| `/` | Inicio: saludo, progreso y resumen de pendientes y completadas |
| `/tareas` | Lista con filtros, completar y abrir el detalle |
| `/agregar` | Alta: nombre, descripción y tipo (trabajo, casa, negocios) |
| `/tareas/:id` | Detalle: título, descripción, tipo y estado |
| `/agenda` | Calendario con las tareas por día |
| `/perfil` | Datos del estudiante |

## Documento de entrega

- Evidencia (repositorio, wireframes, prueba en Android y procedimiento): [`docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf`](docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf)
- Wireframes exportados desde Figma: [`docs/Wireframes_TareaLista_08001620.pdf`](docs/Wireframes_TareaLista_08001620.pdf)
- Archivo de Figma: https://www.figma.com/design/BKd7mJz5UCq2Vg1o2gwYQg/Untitled
- APK: [`entregables/TareaLista_08001620.apk`](entregables/TareaLista_08001620.apk)
