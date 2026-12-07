import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import ConfirmDialog from '../components/ConfirmDialog'
import { IconoCheck } from '../components/Icons'
import Screen from '../components/Screen'
import { etiquetaTipo, formatearFecha } from '../data/storage'
import { useTareas } from '../context/TaskContext'

export default function Detalle() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { obtenerTarea, alternarTarea, eliminarTarea } = useTareas()
  const tarea = obtenerTarea(id)
  const [confirmar, setConfirmar] = useState(false)
  const [saliendo, setSaliendo] = useState(false)

  if (saliendo || !tarea) {
    return (
      <Screen title="Detalle de tarea" backTo="/tareas" tabs={false}>
        <div className="empty-block">
          <h2>{saliendo ? 'Listo' : 'Tarea no encontrada'}</h2>
          <p>{saliendo ? 'La tarea se eliminó.' : 'Puede que ya no esté en la lista.'}</p>
          {!saliendo && (
            <Link className="btn-green" to="/tareas">
              Volver a la lista
            </Link>
          )}
        </div>
      </Screen>
    )
  }

  return (
    <Screen title="Detalle de tarea" backTo={tarea.completada ? '/tareas?estado=completadas' : '/tareas'} tabs={false}>
      <article className="detail-card">
        <div className="detail-title">
          <button
            type="button"
            className={`check${tarea.completada ? ' is-on' : ''}`}
            aria-pressed={tarea.completada}
            aria-label={tarea.completada ? 'Marcar como pendiente' : 'Marcar como completada'}
            onClick={() => alternarTarea(tarea.id)}
          >
            <IconoCheck />
          </button>
          <h2>{tarea.nombre}</h2>
        </div>
        <div className="detail-meta">
          <span className={`badge tipo-${tarea.tipo}`}>{etiquetaTipo(tarea.tipo)}</span>
          <span className={`badge estado${tarea.completada ? ' is-done' : ''}`}>
            {tarea.completada ? 'Completada' : 'Pendiente'}
          </span>
          <span className="meta-date">{formatearFecha(tarea.creadaEn)}</span>
        </div>
        <h3>Descripción</h3>
        <p>{tarea.descripcion}</p>
      </article>

      <button type="button" className="btn-green" onClick={() => alternarTarea(tarea.id)}>
        {tarea.completada ? 'Marcar como pendiente' : 'Marcar como completada'}
      </button>
      <button type="button" className="btn-text-danger" onClick={() => setConfirmar(true)}>
        Eliminar tarea
      </button>

      {confirmar && (
        <ConfirmDialog
          title="Eliminar tarea"
          message={`¿Eliminar «${tarea.nombre}»? Esta acción no se puede deshacer.`}
          confirmLabel="Eliminar"
          onCancel={() => setConfirmar(false)}
          onConfirm={() => {
            setSaliendo(true)
            eliminarTarea(tarea.id)
            navigate('/tareas', { replace: true })
          }}
        />
      )}
    </Screen>
  )
}
