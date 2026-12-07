# TareaLista — Proyecto final

**Alumno:** Otto Rafael Hernandez Mendia  
**Carnet:** 08001620  
**Curso:** Aplicaciones Móviles  
**Universidad:** Galileo  

**Repositorio:** https://github.com/Ottogt/TareaLista-Proyecto-Final  

Aplicación web móvil para gestionar tareas pendientes. Permite ver un resumen, agregar tareas (nombre, descripción y tipo), listarlas, marcarlas como completadas, eliminarlas y abrir el detalle.

## Stack

React + Vite, el mismo enfoque de aplicación web móvil de la Unidad 5.

## Cómo probarla

```bash
cd tarealista
npm install
npm run dev
```

Abrir la URL que muestra Vite (por defecto `http://127.0.0.1:5173/`). En una computadora, la app se presenta dentro de un marco de teléfono. En un celular ocupa toda la pantalla.

Build de producción:

```bash
npm run build
npm run preview
```

Los datos viven en `localStorage` del navegador (`tarealista-08001620`). La primera visita carga cinco tareas de ejemplo.

## Pantallas

| Ruta | Pantalla |
|------|----------|
| `/` | Inicio: resumen de pendientes y completadas |
| `/agregar` | Alta de tarea: nombre, descripción y tipo |
| `/tareas` | Lista de pendientes, con filtro de completadas |
| `/tareas/:id` | Detalle: título, descripción, tipo y estado |

## Documento de entrega

[`docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf`](docs/Evidencia_ProyectoFinal_TareaLista_OttoHernandez_08001620.pdf)
