import { createContext, useContext, useState } from 'react'
import { cargarTareas, guardarTareas } from '../data/storage'

const TaskContext = createContext(null)

function nuevoId() {
  if (typeof crypto !== 'undefined' && crypto.randomUUID) return crypto.randomUUID()
  return `t-${Date.now()}`
}

export function TaskProvider({ children }) {
  const [tareas, setTareas] = useState(() => cargarTareas())

  function commit(producer) {
    setTareas((actual) => {
      const siguiente = producer(actual)
      guardarTareas(siguiente)
      return siguiente
    })
  }

  const api = {
    tareas,
    agregarTarea({ nombre, descripcion, tipo }) {
      const tarea = {
        id: nuevoId(),
        nombre: nombre.trim(),
        descripcion: descripcion.trim(),
        tipo,
        completada: false,
        creadaEn: new Date().toISOString(),
      }
      commit((actual) => [tarea, ...actual])
      return tarea
    },
    alternarTarea(id) {
      commit((actual) =>
        actual.map((tarea) =>
          tarea.id === id ? { ...tarea, completada: !tarea.completada } : tarea,
        ),
      )
    },
    eliminarTarea(id) {
      commit((actual) => actual.filter((tarea) => tarea.id !== id))
    },
    obtenerTarea(id) {
      return tareas.find((tarea) => tarea.id === id) ?? null
    },
  }

  return <TaskContext.Provider value={api}>{children}</TaskContext.Provider>
}

export function useTareas() {
  const contexto = useContext(TaskContext)
  if (!contexto) throw new Error('useTareas debe usarse dentro de TaskProvider')
  return contexto
}
