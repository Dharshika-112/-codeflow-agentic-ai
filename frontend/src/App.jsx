import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Playground from './pages/Playground';
import History from './pages/History';

export default function App() {
  return (
    <BrowserRouter>
      <nav className="navbar">
        <span className="brand">CodeFlow AI</span>
        <div className="nav-links">
          <NavLink to="/" end>Dashboard</NavLink>
          <NavLink to="/playground">Playground</NavLink>
          <NavLink to="/history">History</NavLink>
        </div>
      </nav>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/playground" element={<Playground />} />
        <Route path="/history" element={<History />} />
      </Routes>
    </BrowserRouter>
  );
}
