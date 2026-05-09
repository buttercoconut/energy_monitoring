# src/App.jsx
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import Home from './pages/Home'
import Energy from './pages/Energy'

export default function App() {
  return (
    <Router>
      <nav>
        <Link to="/">Home</Link> | <Link to="/energy">Energy</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/energy" element={<Energy />} />
      </Routes>
    </Router>
  )
}
