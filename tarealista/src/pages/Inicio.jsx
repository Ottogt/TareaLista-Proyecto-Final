import { useMemo } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import PhoneShell from '../components/PhoneShell'
import { etiquetaTipo, TIPOS } from '../data/storage'
import { useTareas } from '../context/TaskContext'

export default function Inicio() {
  const navigate = useNavigate()
  const { tareas } = useTareas()

  const resumen = useMemo(() => {
    const pendientes = tareas.filter((tarea) => !tarea.completada)
    const completadas = tareas.filter((tarea) => tarea.completada)
    const porTipo = TIPOS.map((tipo) => ({
      ...tipo,
      total: pendientes.filter((tarea) => tarea.tipo === tipo.id).length,
    }))
    return { pendientes, completadas, porTipo }
  }, [tareas])

  const recientes = resumen.pendientes.slice(0, 3)

  return (
    <PhoneShell title="Inicio">
      <section className="hero">
        <p className="eyebrow">Lista de tareas</p>
        <h2>Tu día, en un vistazo</h2>
        <p className="hero-copy">Pendientes, completadas y el detalle de cada tarea.</p>
        <p className="student-line student-line-top">Otto Rafael Hernandez Mendia · 08001620</p>
      </section>

      <section className="summary-grid" aria-label="Resumen de tareas">
        <Link className="summary-card pending" to="/tareas?estado=pendientes">
          <span>Pendientes</span>
          <strong>{resumen.pendientes.length}</strong>
          <em>Por hacer</em>
        </Link>
        <Link className="summary-card done" to="/tareas?estado=completadas">
          <span>Completadas</span>
          <strong>{resumen.completadas.length}</strong>
          <em>Listas</em>
        </Link>
      </section>

      <section className="type-row" aria-label="Pendientes por tipo">
        {resumen.porTipo.map((tipo) => (
          <div key={tipo.id} className={`type-pill tipo-${tipo.id}`}>
            <span>{tipo.label}</span>
            <strong>{tipo.total}</strong>
          </div>
        ))}
      </section>

      <Link className="btn btn-primary btn-block" to="/agregar">
        Agregar tarea
      </Link>

      <section className="recent">
        <div className="section-head">
          <h3>Pendientes recientes</h3>
          <Link to="/tareas?estado=pendientes">Ver todas</Link>
        </div>
        {recientes.length === 0 ? (
          <p className="empty-note">No tienes tareas pendientes. Buen momento para agregar una.</p>
        ) : (
          <ul className="recent-list">
            {recientes.map((tarea) => (
              <li key={tarea.id}>
                <button type="button" className="recent-item" onClick={() => navigate(`/tareas/${tarea.id}`)}>
                  <span className={`tipo-dot tipo-${tarea.tipo}`} aria-hidden="true" />
                  <span>
                    <strong>{tarea.nombre}</strong>
                    <small>{etiquetaTipo(tarea.tipo)}</small>
                  </span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>

    </PhoneShell>
  )
}
