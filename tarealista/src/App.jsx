import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import { TaskProvider } from './context/TaskContext'
import Agregar from './pages/Agregar'
import Detalle from './pages/Detalle'
import Inicio from './pages/Inicio'
import Lista from './pages/Lista'
import './styles/app.css'

export default function App() {
  return (
    <TaskProvider>
      <BrowserRouter>
        <div className="app-shell">
          <Routes>
            <Route path="/" element={<Inicio />} />
            <Route path="/tareas" element={<Lista />} />
            <Route path="/tareas/:id" element={<Detalle />} />
            <Route path="/agregar" element={<Agregar />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </div>
      </BrowserRouter>
    </TaskProvider>
  )
}
