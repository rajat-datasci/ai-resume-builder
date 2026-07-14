import { useState, useEffect } from 'react'
import Home from './pages/Home'

export default function App() {
  const [darkMode, setDarkMode] = useState(false)

  useEffect(() => {
    document.body.classList.toggle('dark', darkMode)
  }, [darkMode])

  return (
    <div className="app-shell">
      <header className="app-header">
        <h1>AI Resume Builder</h1>
        <button className="dark-toggle" onClick={() => setDarkMode((d) => !d)}>
          {darkMode ? '☀️ Light Mode' : '🌙 Dark Mode'}
        </button>
      </header>

      <main>
        <Home />
      </main>

      <footer className="app-footer">
        <p>Built with CrewAI, FastAPI &amp; React</p>
      </footer>
    </div>
  )
}
