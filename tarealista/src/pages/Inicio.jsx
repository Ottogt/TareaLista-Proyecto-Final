import { useMemo } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import Screen from '../components/Screen'
import TaskRow from '../components/TaskRow'
import { useTareas } from '../context/TaskContext'

export default function Inicio() {
  const navigate = useNavigate()
  const { tareas, alternarTarea } = useTareas()
  const resumen = useMemo(() => {
    const pendientes = tareas.filter((tarea) => !tarea.completada)
    const completadas = tareas.filter((tarea) => tarea.completada)
    const total = tareas.length
    const progreso = total === 0 ? 0 : Math.round((completadas.length / total) * 100)
    return { pendientes, completadas, total, progreso }
  }, [tareas])

  return (
    <Screen brand tabs>
      <section className="hello">
        <h2>¡Hola, Otto!</h2>
        <p>Aquí tienes tu resumen de hoy.</p>
      </section>

      <section className="progress-card" aria-label="Progreso de hoy">
        <Ring value={resumen.progreso} />
        <div>
          <strong>Progreso de hoy</strong>
          <p>
            {resumen.completadas.length} de {resumen.total} tareas completadas
          </p>
        </div>
      </section>

      <section className="stat-grid" aria-label="Resumen de tareas">
        <Link className="stat-card" to="/tareas?estado=completadas">
          <span className="stat-icon done" aria-hidden="true">
            ✓
          </span>
          <strong>{resumen.completadas.length}</strong>
          <span>Completadas</span>
        </Link>
        <Link className="stat-card" to="/tareas?estado=pendientes">
          <span className="stat-icon pending" aria-hidden="true" />
          <strong>{resumen.pendientes.length}</strong>
          <span>Pendientes</span>
        </Link>
        <Link className="stat-card" to="/tareas?estado=todas">
          <span className="stat-icon total" aria-hidden="true">
            #
          </span>
          <strong>{resumen.total}</strong>
          <span>En total</span>
        </Link>
      </section>

      <section className="block">
        <div className="block-head">
          <h3>Mis tareas de hoy</h3>
          <Link to="/tareas?estado=pendientes">Ver todas</Link>
        </div>
        {resumen.pendientes.length === 0 ? (
          <p className="empty-copy">No tienes tareas pendientes.</p>
        ) : (
          <div className="task-stack">
            {resumen.pendientes.slice(0, 4).map((tarea) => (
              <TaskRow
                key={tarea.id}
                tarea={tarea}
                onToggle={() => alternarTarea(tarea.id)}
                onOpen={() => navigate(`/tareas/${tarea.id}`)}
              />
            ))}
          </div>
        )}
      </section>
    </Screen>
  )
}

function Ring({ value }) {
  const radio = 34
  const circunferencia = 2 * Math.PI * radio
  const avance = circunferencia - (value / 100) * circunferencia
  return (
    <svg className="ring" viewBox="0 0 84 84" aria-hidden="true">
      <circle cx="42" cy="42" r={radio} className="ring-track" />
      <circle
        cx="42"
        cy="42"
        r={radio}
        className="ring-value"
        strokeDasharray={circunferencia}
        strokeDashoffset={avance}
      />
      <text x="42" y="47" textAnchor="middle">
        {value}%
      </text>
    </svg>
  )
}
