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

Para abrirlo en Android Studio: `npx cap open android`.

Los datos viven en `localStorage` del navegador (`tarealista-08001620`). La primera visita carga cinco tareas de ejemplo.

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

[`docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf`](docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf)
