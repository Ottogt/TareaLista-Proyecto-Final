import { NavLink } from 'react-router-dom'
import { IconoAgenda, IconoCasa, IconoLista, IconoMas, IconoPerfil } from './Icons'

const TABS = [
  { to: '/', label: 'Inicio', end: true, icon: IconoCasa },
  { to: '/tareas', label: 'Tareas', icon: IconoLista },
  { to: '/agenda', label: 'Agenda', icon: IconoAgenda },
  { to: '/perfil', label: 'Perfil', icon: IconoPerfil },
]

export default function TabBar() {
  const izquierda = TABS.slice(0, 2)
  const derecha = TABS.slice(2)

  return (
    <nav className="tab-bar" aria-label="Secciones">
      {izquierda.map((tab) => (
        <Tab key={tab.to} {...tab} />
      ))}
      <NavLink to="/agregar" className="tab-add" aria-label="Nueva tarea">
        <IconoMas />
      </NavLink>
      {derecha.map((tab) => (
        <Tab key={tab.to} {...tab} />
      ))}
    </nav>
  )
}

function Tab({ to, label, end, icon: Icono }) {
  return (
    <NavLink to={to} end={end} className={({ isActive }) => `tab-link${isActive ? ' is-active' : ''}`}>
      <Icono />
      <span>{label}</span>
    </NavLink>
  )
}
