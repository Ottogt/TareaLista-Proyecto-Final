import { useMemo, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { IconoBuscar } from '../components/Icons'
import Screen from '../components/Screen'
import TaskRow from '../components/TaskRow'
import { useTareas } from '../context/TaskContext'

const FILTROS = [
  { id: 'todas', label: 'Todas' },
  { id: 'pendientes', label: 'Pendientes' },
  { id: 'completadas', label: 'Completadas' },
]

export default function Lista() {
  const navigate = useNavigate()
  const [params, setParams] = useSearchParams()
  const pedido = params.get('estado')
  const estado = FILTROS.some((filtro) => filtro.id === pedido) ? pedido : 'pendientes'
  const [buscar, setBuscar] = useState(false)
  const [texto, setTexto] = useState('')
  const { tareas, alternarTarea } = useTareas()

  const visibles = useMemo(() => {
    const consulta = texto.trim().toLowerCase()
    return tareas.filter((tarea) => {
      const pasaEstado =
        estado === 'todas' || (estado === 'completadas' ? tarea.completada : !tarea.completada)
      const pasaTexto =
        !consulta ||
        tarea.nombre.toLowerCase().includes(consulta) ||
        tarea.descripcion.toLowerCase().includes(consulta)
      return pasaEstado && pasaTexto
    })
  }, [tareas, estado, texto])

  return (
    <Screen
      title="Mis tareas"
      backTo="/"
      action={
        <button
          type="button"
          className="bar-btn"
          aria-label="Buscar"
          aria-pressed={buscar}
          onClick={() => setBuscar((actual) => !actual)}
        >
          <IconoBuscar />
        </button>
      }
    >
      {buscar && (
        <label className="search">
          <span className="sr-only">Buscar tarea</span>
          <input
            type="search"
            placeholder="Buscar por nombre o descripción"
            value={texto}
            onChange={(event) => setTexto(event.target.value)}
            autoFocus
          />
        </label>
      )}

      <div className="chips" role="tablist" aria-label="Filtrar tareas">
        {FILTROS.map((filtro) => (
          <button
            key={filtro.id}
            type="button"
            role="tab"
            aria-selected={estado === filtro.id}
            className={estado === filtro.id ? 'is-selected' : ''}
            onClick={() => setParams(filtro.id === 'pendientes' ? {} : { estado: filtro.id })}
          >
            {filtro.label}
          </button>
        ))}
      </div>

      {visibles.length === 0 ? (
        <p className="empty-copy">No hay tareas en este filtro.</p>
      ) : (
        <div className="task-stack">
          {visibles.map((tarea) => (
            <TaskRow
              key={tarea.id}
              tarea={tarea}
              onToggle={() => alternarTarea(tarea.id)}
              onOpen={() => navigate(`/tareas/${tarea.id}`)}
            />
          ))}
        </div>
      )}
    </Screen>
  )
}
