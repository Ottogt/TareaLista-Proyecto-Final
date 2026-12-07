import { HashRouter, Navigate, Route, Routes } from 'react-router-dom'
import { TaskProvider } from './context/TaskContext'
import Agenda from './pages/Agenda'
import Agregar from './pages/Agregar'
import Detalle from './pages/Detalle'
import Inicio from './pages/Inicio'
import Lista from './pages/Lista'
import Perfil from './pages/Perfil'
import './styles/app.css'

export default function App() {
  return (
    <TaskProvider>
      <HashRouter>
        <div className="app-shell">
          <Routes>
            <Route path="/" element={<Inicio />} />
            <Route path="/tareas" element={<Lista />} />
            <Route path="/tareas/:id" element={<Detalle />} />
            <Route path="/agregar" element={<Agregar />} />
            <Route path="/agenda" element={<Agenda />} />
            <Route path="/perfil" element={<Perfil />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </div>
      </HashRouter>
    </TaskProvider>
  )
}
