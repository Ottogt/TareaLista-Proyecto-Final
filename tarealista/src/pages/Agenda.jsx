import { useMemo, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import Screen from '../components/Screen'
import TaskRow from '../components/TaskRow'
import { useTareas } from '../context/TaskContext'

const DIAS = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom']

function clave(fecha) {
  const mes = String(fecha.getMonth() + 1).padStart(2, '0')
  const dia = String(fecha.getDate()).padStart(2, '0')
  return `${fecha.getFullYear()}-${mes}-${dia}`
}

function claveIso(iso) {
  const fecha = new Date(iso)
  if (Number.isNaN(fecha.getTime())) return ''
  return clave(fecha)
}

export default function Agenda() {
  const navigate = useNavigate()
  const { tareas, alternarTarea } = useTareas()
  const hoy = new Date()
  const [cursor, setCursor] = useState(() => new Date(hoy.getFullYear(), hoy.getMonth(), 1))
  const [seleccion, setSeleccion] = useState(clave(hoy))

  const marcas = useMemo(() => {
    const mapa = new Set()
    tareas.forEach((tarea) => mapa.add(claveIso(tarea.creadaEn)))
    return mapa
  }, [tareas])

  const celdas = useMemo(() => {
    const year = cursor.getFullYear()
    const month = cursor.getMonth()
    const primero = new Date(year, month, 1)
    const desplazamiento = (primero.getDay() + 6) % 7
    const total = new Date(year, month + 1, 0).getDate()
    const items = Array.from({ length: desplazamiento }, () => null)
    for (let dia = 1; dia <= total; dia += 1) items.push(new Date(year, month, dia))
    return items
  }, [cursor])

  const delDia = tareas.filter((tarea) => claveIso(tarea.creadaEn) === seleccion)
  const tituloMes = cursor.toLocaleDateString('es-GT', { month: 'long', year: 'numeric' })

  function mover(delta) {
    setCursor((actual) => new Date(actual.getFullYear(), actual.getMonth() + delta, 1))
  }

  return (
    <Screen title="Agenda">
      <div className="calendar">
        <div className="calendar-nav">
          <button type="button" onClick={() => mover(-1)} aria-label="Mes anterior">
            ‹
          </button>
          <strong>{tituloMes}</strong>
          <button type="button" onClick={() => mover(1)} aria-label="Mes siguiente">
            ›
          </button>
        </div>
        <div className="calendar-week">
          {DIAS.map((dia) => (
            <span key={dia}>{dia}</span>
          ))}
        </div>
        <div className="calendar-grid">
          {celdas.map((fecha, index) => {
            if (!fecha) return <span key={`vacio-${index}`} />
            const id = clave(fecha)
            const clases = [
              id === seleccion ? 'is-selected' : '',
              id === clave(hoy) ? 'is-today' : '',
              marcas.has(id) ? 'has-tasks' : '',
            ]
              .filter(Boolean)
              .join(' ')
            return (
              <button key={id} type="button" className={clases} onClick={() => setSeleccion(id)}>
                {fecha.getDate()}
              </button>
            )
          })}
        </div>
      </div>

      <h3 className="day-title">
        {new Date(`${seleccion}T12:00:00`).toLocaleDateString('es-GT', {
          day: 'numeric',
          month: 'long',
        })}
      </h3>
      {delDia.length === 0 ? (
        <p className="empty-copy">No hay tareas registradas este día.</p>
      ) : (
        <div className="task-stack">
          {delDia.map((tarea) => (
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
