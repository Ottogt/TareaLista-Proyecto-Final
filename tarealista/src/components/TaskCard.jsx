import { etiquetaTipo } from '../data/storage'

export default function TaskCard({ tarea, onToggle, onOpen, onDelete }) {
  return (
    <article className={`task-card tipo-${tarea.tipo}${tarea.completada ? ' is-done' : ''}`}>
      <button
        type="button"
        className={`check-btn${tarea.completada ? ' is-on' : ''}`}
        aria-pressed={tarea.completada}
        aria-label={tarea.completada ? 'Marcar como pendiente' : 'Marcar como completada'}
        onClick={onToggle}
      >
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <path d="M5 12.5 9.5 17 19 7.5" />
        </svg>
      </button>
      <button type="button" className="task-open" onClick={onOpen}>
        <span className={`tipo-chip tipo-${tarea.tipo}`}>{etiquetaTipo(tarea.tipo)}</span>
        <h3>{tarea.nombre}</h3>
        <p>{tarea.descripcion}</p>
      </button>
      <button type="button" className="icon-btn danger" aria-label="Eliminar tarea" onClick={onDelete}>
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <path d="M5 7h14M9 7V5h6v2M8 7l1 12h6l1-12" />
        </svg>
      </button>
    </article>
  )
}
