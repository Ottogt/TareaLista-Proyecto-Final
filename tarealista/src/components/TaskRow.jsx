import { etiquetaTipo, formatearFecha } from '../data/storage'
import { IconoCheck } from './Icons'

export default function TaskRow({ tarea, onToggle, onOpen }) {
  return (
    <article className={`task-row${tarea.completada ? ' is-done' : ''}`}>
      <button
        type="button"
        className={`check${tarea.completada ? ' is-on' : ''}`}
        aria-pressed={tarea.completada}
        aria-label={tarea.completada ? 'Marcar como pendiente' : 'Marcar como completada'}
        onClick={onToggle}
      >
        <IconoCheck />
      </button>
      <button type="button" className="task-body" onClick={onOpen}>
        <strong>{tarea.nombre}</strong>
        <small>{etiquetaTipo(tarea.tipo)} · {formatearFecha(tarea.creadaEn)}</small>
      </button>
      <span className={`badge tipo-${tarea.tipo}`}>{etiquetaTipo(tarea.tipo)}</span>
    </article>
  )
}
