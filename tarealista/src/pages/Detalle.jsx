import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import ConfirmDialog from '../components/ConfirmDialog'
import PhoneShell from '../components/PhoneShell'
import { etiquetaTipo, formatearFecha } from '../data/storage'
import { useTareas } from '../context/TaskContext'

export default function Detalle() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { obtenerTarea, alternarTarea, eliminarTarea } = useTareas()
  const tarea = obtenerTarea(id)
  const [confirmar, setConfirmar] = useState(false)
  const [saliendo, setSaliendo] = useState(false)

  if (saliendo) {
    return (
      <PhoneShell title="Detalle" backTo="/tareas">
        <p className="empty-note">Volviendo a la lista…</p>
      </PhoneShell>
    )
  }

  if (!tarea) {
    return (
      <PhoneShell title="Detalle" backTo="/tareas">
        <div className="empty-state">
          <h2>Tarea no encontrada</h2>
          <p>Puede que ya se haya eliminado.</p>
          <Link className="btn btn-primary" to="/tareas">
            Volver a la lista
          </Link>
        </div>
      </PhoneShell>
    )
  }

  return (
    <PhoneShell title="Detalle" backTo={tarea.completada ? '/tareas?estado=completadas' : '/tareas'}>
      <article className="detail">
        <div className="detail-badges">
          <span className={`tipo-chip tipo-${tarea.tipo}`}>{etiquetaTipo(tarea.tipo)}</span>
          <span className={`estado-chip${tarea.completada ? ' is-done' : ''}`}>
            {tarea.completada ? 'Completada' : 'Pendiente'}
          </span>
        </div>
        <h2>{tarea.nombre}</h2>
        <p className="detail-label">Descripción</p>
        <p className="detail-text">{tarea.descripcion}</p>
        <p className="detail-label">Registrada</p>
        <p className="detail-text">{formatearFecha(tarea.creadaEn)}</p>
      </article>

      <div className="detail-actions">
        <button type="button" className="btn btn-primary btn-block" onClick={() => alternarTarea(tarea.id)}>
          {tarea.completada ? 'Marcar como pendiente' : 'Marcar como completada'}
        </button>
        <button type="button" className="btn btn-danger btn-block" onClick={() => setConfirmar(true)}>
          Eliminar tarea
        </button>
      </div>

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
    </PhoneShell>
  )
}
