import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import Screen from '../components/Screen'
import { TIPOS } from '../data/storage'
import { useTareas } from '../context/TaskContext'

const VACIO = { nombre: '', descripcion: '', tipo: 'trabajo' }

export default function Agregar() {
  const navigate = useNavigate()
  const { agregarTarea } = useTareas()
  const [form, setForm] = useState(VACIO)
  const [errores, setErrores] = useState({})

  function cambiar(campo, valor) {
    setForm((actual) => ({ ...actual, [campo]: valor }))
    setErrores((actual) => ({ ...actual, [campo]: undefined }))
  }

  function validar() {
    const siguientes = {}
    if (!form.nombre.trim()) siguientes.nombre = 'Escribe el nombre de la tarea.'
    if (!form.descripcion.trim()) siguientes.descripcion = 'Agrega una descripción.'
    if (!TIPOS.some((tipo) => tipo.id === form.tipo)) siguientes.tipo = 'Elige trabajo, casa o negocios.'
    return siguientes
  }

  function enviar(event) {
    event.preventDefault()
    const siguientes = validar()
    setErrores(siguientes)
    if (Object.keys(siguientes).length > 0) return
    const creada = agregarTarea(form)
    navigate(`/tareas/${creada.id}`)
  }

  return (
    <Screen title="Nueva tarea" backTo="/tareas" tabs={false}>
      <form className="form-card" onSubmit={enviar} noValidate>
        <label htmlFor="nombre">
          Nombre <span>*</span>
        </label>
        <input
          id="nombre"
          value={form.nombre}
          maxLength={80}
          placeholder="Definir alcances del proyecto"
          onChange={(event) => cambiar('nombre', event.target.value)}
          aria-invalid={Boolean(errores.nombre)}
        />
        {errores.nombre && <p className="field-error">{errores.nombre}</p>}

        <label htmlFor="descripcion">Descripción</label>
        <textarea
          id="descripcion"
          rows={4}
          maxLength={400}
          placeholder="Qué hay que hacer y algún detalle útil"
          value={form.descripcion}
          onChange={(event) => cambiar('descripcion', event.target.value)}
          aria-invalid={Boolean(errores.descripcion)}
        />
        {errores.descripcion && <p className="field-error">{errores.descripcion}</p>}

        <p className="form-label">Tipo</p>
        <div className="tipo-list">
          {TIPOS.map((tipo) => (
            <label key={tipo.id} className={`tipo-row tipo-${tipo.id}${form.tipo === tipo.id ? ' is-selected' : ''}`}>
              <input
                type="radio"
                name="tipo"
                value={tipo.id}
                checked={form.tipo === tipo.id}
                onChange={() => cambiar('tipo', tipo.id)}
              />
              <span>{tipo.label}</span>
              <em>{form.tipo === tipo.id ? 'Elegido' : 'Elegir'}</em>
            </label>
          ))}
        </div>
        {errores.tipo && <p className="field-error">{errores.tipo}</p>}

        <button type="submit" className="btn-green">
          Crear tarea
        </button>
      </form>
    </Screen>
  )
}
