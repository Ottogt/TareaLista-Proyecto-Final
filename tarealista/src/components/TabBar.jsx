import { NavLink } from 'react-router-dom'

const TABS = [
  { to: '/', label: 'Inicio', end: true, icon: IconoInicio },
  { to: '/tareas', label: 'Lista', icon: IconoLista },
  { to: '/agregar', label: 'Agregar', icon: IconoMas },
]

export default function TabBar() {
  return (
    <nav className="tab-bar" aria-label="Secciones">
      {TABS.map((tab) => (
        <NavLink
          key={tab.to}
          to={tab.to}
          end={tab.end}
          className={({ isActive }) => `tab-link${isActive ? ' is-active' : ''}`}
        >
          <tab.icon />
          <span>{tab.label}</span>
        </NavLink>
      ))}
    </nav>
  )
}

function IconoInicio() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M4 10.5 12 4l8 6.5V20a1 1 0 0 1-1 1h-5v-6H10v6H5a1 1 0 0 1-1-1v-9.5Z" />
    </svg>
  )
}

function IconoLista() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M8 7h12M8 12h12M8 17h12" />
      <circle cx="4" cy="7" r="1.2" />
      <circle cx="4" cy="12" r="1.2" />
      <circle cx="4" cy="17" r="1.2" />
    </svg>
  )
}

function IconoMas() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <path d="M12 5v14M5 12h14" />
    </svg>
  )
}
