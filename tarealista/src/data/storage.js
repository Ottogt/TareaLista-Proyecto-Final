export const STORAGE_KEY = 'tarealista-08001620'

export const TIPOS = [
  { id: 'trabajo', label: 'Trabajo' },
  { id: 'casa', label: 'Casa' },
  { id: 'negocios', label: 'Negocios' },
]

export function etiquetaTipo(tipo) {
  return TIPOS.find((item) => item.id === tipo)?.label ?? 'Tarea'
}

const SEMILLA = [
  {
    id: 't-informe',
    nombre: 'Entregar informe semanal',
    descripcion: 'Redactar el avance del proyecto y enviarlo al correo del equipo antes del viernes.',
    tipo: 'trabajo',
    completada: false,
    creadaEn: '2026-12-04T18:00:00.000Z',
  },
  {
    id: 't-viveres',
    nombre: 'Comprar víveres',
    descripcion: 'Leche, pan, frutas y detergente para la semana.',
    tipo: 'casa',
    completada: false,
    creadaEn: '2026-12-05T15:30:00.000Z',
  },
  {
    id: 't-cliente',
    nombre: 'Llamar al cliente norte',
    descripcion: 'Confirmar la cotización enviada el lunes y agendar la visita.',
    tipo: 'negocios',
    completada: false,
    creadaEn: '2026-12-05T20:10:00.000Z',
  },
  {
    id: 't-presentacion',
    nombre: 'Revisar presentación',
    descripcion: 'Diapositivas de la unidad listas y exportadas a PDF.',
    tipo: 'trabajo',
    completada: true,
    creadaEn: '2026-12-02T16:00:00.000Z',
  },
  {
    id: 't-internet',
    nombre: 'Pagar servicio de internet',
    descripcion: 'Recibo de noviembre cancelado en línea.',
    tipo: 'casa',
    completada: true,
    creadaEn: '2026-12-01T14:20:00.000Z',
  },
]

export function cargarTareas() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (!raw) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(SEMILLA))
      return SEMILLA
    }
    const parsed = JSON.parse(raw)
    if (!Array.isArray(parsed)) return []
    return parsed.filter((tarea) => tarea && typeof tarea.nombre === 'string' && tarea.id)
  } catch {
    return []
  }
}

export function guardarTareas(tareas) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(tareas))
}

export function formatearFecha(iso) {
  const fecha = new Date(iso)
  if (Number.isNaN(fecha.getTime())) return 'Sin fecha'
  return fecha.toLocaleDateString('es-GT', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  })
}
