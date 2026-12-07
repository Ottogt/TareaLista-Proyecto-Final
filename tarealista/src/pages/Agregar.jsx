import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import PhoneShell from '../components/PhoneShell'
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
    else if (form.nombre.trim().length > 80) siguientes.nombre = 'El nombre admite hasta 80 caracteres.'
    if (!form.descripcion.trim()) siguientes.descripcion = 'Agrega una descripción.'
    else if (form.descripcion.trim().length > 400) siguientes.descripcion = 'La descripción admite hasta 400 caracteres.'
    if (!TIPOS.some((tipo) => tipo.id === form.tipo)) siguientes.tipo = 'Elige un tipo: trabajo, casa o negocios.'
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
    <PhoneShell title="Agregar">
      <p className="lead">
        Una tarea nueva necesita nombre, descripción y tipo. Queda pendiente hasta que la marques.
      </p>
      <form className="task-form" onSubmit={enviar} noValidate>
        <label htmlFor="nombre">Nombre</label>
        <input
          id="nombre"
          name="nombre"
          type="text"
          maxLength={80}
          placeholder="Ej. Preparar propuesta"
          value={form.nombre}
          onChange={(event) => cambiar('nombre', event.target.value)}
          aria-invalid={Boolean(errores.nombre)}
          aria-describedby={errores.nombre ? 'error-nombre' : undefined}
        />
        {errores.nombre && (
          <p id="error-nombre" className="field-error">
            {errores.nombre}
          </p>
        )}

        <label htmlFor="descripcion">Descripción</label>
        <textarea
          id="descripcion"
          name="descripcion"
          rows={4}
          maxLength={400}
          placeholder="Qué hay que hacer y algún detalle útil"
          value={form.descripcion}
          onChange={(event) => cambiar('descripcion', event.target.value)}
          aria-invalid={Boolean(errores.descripcion)}
          aria-describedby={errores.descripcion ? 'error-descripcion' : undefined}
        />
        {errores.descripcion && (
          <p id="error-descripcion" className="field-error">
            {errores.descripcion}
          </p>
        )}

        <fieldset>
          <legend>Tipo</legend>
          <div className="tipo-options">
            {TIPOS.map((tipo) => (
              <label key={tipo.id} className={`tipo-option tipo-${tipo.id}${form.tipo === tipo.id ? ' is-selected' : ''}`}>
                <input
                  type="radio"
                  name="tipo"
                  value={tipo.id}
                  checked={form.tipo === tipo.id}
                  onChange={() => cambiar('tipo', tipo.id)}
                />
                {tipo.label}
              </label>
            ))}
          </div>
          {errores.tipo && <p className="field-error">{errores.tipo}</p>}
        </fieldset>

        <button type="submit" className="btn btn-primary btn-block">
          Guardar tarea
        </button>
      </form>
    </PhoneShell>
  )
}
