import { useMemo, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import ConfirmDialog from '../components/ConfirmDialog'
import PhoneShell from '../components/PhoneShell'
import TaskCard from '../components/TaskCard'
import { useTareas } from '../context/TaskContext'

const FILTROS = [
  { id: 'pendientes', label: 'Pendientes' },
  { id: 'completadas', label: 'Completadas' },
]

export default function Lista() {
  const navigate = useNavigate()
  const [params, setParams] = useSearchParams()
  const estado = params.get('estado') === 'completadas' ? 'completadas' : 'pendientes'
  const { tareas, alternarTarea, eliminarTarea } = useTareas()
  const [porBorrar, setPorBorrar] = useState(null)

  const visibles = useMemo(() => {
    return tareas.filter((tarea) => (estado === 'completadas' ? tarea.completada : !tarea.completada))
  }, [tareas, estado])

  function cambiarFiltro(id) {
    setParams(id === 'pendientes' ? {} : { estado: id })
  }

  return (
    <PhoneShell title="Lista">
      <div className="segmented" role="tablist" aria-label="Estado de las tareas">
        {FILTROS.map((filtro) => (
          <button
            key={filtro.id}
            type="button"
            role="tab"
            aria-selected={estado === filtro.id}
            className={estado === filtro.id ? 'is-selected' : ''}
            onClick={() => cambiarFiltro(filtro.id)}
          >
            {filtro.label}
          </button>
        ))}
      </div>

      {visibles.length === 0 ? (
        <div className="empty-state">
          <h2>{estado === 'pendientes' ? 'Sin pendientes' : 'Sin completadas'}</h2>
          <p>
            {estado === 'pendientes'
              ? 'Las tareas por hacer aparecen aquí. Puedes agregar una nueva o revisar las que ya completaste.'
              : 'Cuando marques una tarea como completada, se moverá a esta lista.'}
          </p>
        </div>
      ) : (
        <ul className="task-list">
          {visibles.map((tarea) => (
            <li key={tarea.id}>
              <TaskCard
                tarea={tarea}
                onToggle={() => alternarTarea(tarea.id)}
                onOpen={() => navigate(`/tareas/${tarea.id}`)}
                onDelete={() => setPorBorrar(tarea)}
              />
            </li>
          ))}
        </ul>
      )}

      {porBorrar && (
        <ConfirmDialog
          title="Eliminar tarea"
          message={`¿Eliminar «${porBorrar.nombre}»? Ya no aparecerá en el resumen ni en la lista.`}
          confirmLabel="Eliminar"
          onCancel={() => setPorBorrar(null)}
          onConfirm={() => {
            eliminarTarea(porBorrar.id)
            setPorBorrar(null)
          }}
        />
      )}
    </PhoneShell>
  )
}
