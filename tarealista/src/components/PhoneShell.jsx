import { Link } from 'react-router-dom'
import TabBar from './TabBar'

export default function PhoneShell({ title, backTo, children }) {
  return (
    <div className="phone-frame">
      <header className="screen-header">
        {backTo ? (
          <Link className="back-link" to={backTo} aria-label="Volver">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path d="M15 5 8 12l7 7" />
            </svg>
          </Link>
        ) : (
          <span className="header-spacer" />
        )}
        <h1>{title}</h1>
        <span className="header-spacer" />
      </header>
      <main className="screen-body">{children}</main>
      <TabBar />
    </div>
  )
}
