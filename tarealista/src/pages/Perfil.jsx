import Screen from '../components/Screen'

export default function Perfil() {
  return (
    <Screen title="Perfil">
      <section className="profile">
        <div className="avatar" aria-hidden="true">
          OH
        </div>
        <h2>Otto Rafael Hernandez Mendia</h2>
        <p>08001620</p>
      </section>
      <ul className="info-list">
        <li>
          <span>Curso</span>
          <strong>Aplicaciones Móviles</strong>
        </li>
        <li>
          <span>Proyecto</span>
          <strong>TareaLista</strong>
        </li>
        <li>
          <span>Plataforma</span>
          <strong>Android · Capacitor</strong>
        </li>
        <li>
          <span>Datos</span>
          <strong>En este dispositivo</strong>
        </li>
      </ul>
    </Screen>
  )
}
