import { Link } from 'react-router-dom'
import { IconoAtras, IconoCheck } from './Icons'
import TabBar from './TabBar'

export default function Screen({ title, backTo, action, children, tabs = true, brand = false }) {
  return (
    <div className="app">
      {brand ? (
        <header className="brand-bar">
          <span className="brand-mark" aria-hidden="true">
            <IconoCheck />
          </span>
          <span className="brand-name">
            TareaLista
            <small>To-Do</small>
          </span>
        </header>
      ) : (
        <header className="top-bar">
          {backTo ? (
            <Link className="bar-btn" to={backTo} aria-label="Volver">
              <IconoAtras />
            </Link>
          ) : (
            <span className="bar-btn is-ghost" />
          )}
          <h1>{title}</h1>
          {action ?? <span className="bar-btn is-ghost" />}
        </header>
      )}
      <main className={`screen-main${tabs ? ' has-tabs' : ''}`}>{children}</main>
      {tabs ? <TabBar /> : null}
    </div>
  )
}
