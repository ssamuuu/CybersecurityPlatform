import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import './App.css'
import { useEffect, useState } from 'react'

import AnalysisHistory from './pages/AnalysisHistory'
import LogAnalyzer from './pages/LogAnalyzer'
import ThreatMonitoring from './pages/ThreatMonitoring'
import API_BASE_URL from './api'

function Dashboard() {
  const [stats, setStats] = useState({
    total_analyses: 0,
    failed_logins: 0,
    successful_logins: 0,
    total_logins: 0
  })

  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE_URL}/dashboard`)
      .then((response) => {
        if (!response.ok) {
          throw new Error('Failed to fetch dashboard data')
        }

        return response.json()
      })
      .then((data) => {
        setStats(data)
        setLoading(false)
      })
      .catch((error) => {
        setError(error.message)
        setLoading(false)
      })
  }, [])

  if (loading) {
    return <h1>Loading dashboard...</h1>
  }

  if (error) {
    return <h1>Error: {error}</h1>
  }

  return (
    <>
      <header className="topbar">
        <div>
          <h1>Security Dashboard</h1>
          <p>Monitor and analyze security events</p>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          System Online
        </div>
      </header>

      <section className="stats-grid">

        <div className="stat-card">
          <p>Total Analyses</p>
          <h2>{stats.total_analyses}</h2>
          <span>Stored analyses</span>
        </div>

        <div className="stat-card">
          <p>Failed Logins</p>
          <h2 className="danger">{stats.failed_logins}</h2>
          <span>Failed authentication attempts</span>
        </div>

        <div className="stat-card">
          <p>Successful Logins</p>
          <h2 className="success">{stats.successful_logins}</h2>
          <span>Successful authentication attempts</span>
        </div>

        <div className="stat-card">
          <p>Total Logins</p>
          <h2 className="warning">{stats.total_logins}</h2>
          <span>All authentication attempts</span>
        </div>

      </section>
    </>
  )
}

function App() {
  return (
    <BrowserRouter>
      <div className="dashboard">

        <aside className="sidebar">
          <h2>🛡️ SecureWatch</h2>

          <nav>
            <Link to="/" className="active">Dashboard</Link>
            <Link to="/history">Analysis History</Link>
            <Link to="/analyzer">Log Analyzer</Link>
            <Link to="/threats">Threat Monitoring</Link>
          </nav>

          <div className="sidebar-footer">
            Security Platform v1.0
          </div>
        </aside>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/history" element={<AnalysisHistory />} />
            <Route path="/analyzer" element={<LogAnalyzer />} />
            <Route path="/threats" element={<ThreatMonitoring />} />
          </Routes>
        </main>

      </div>
    </BrowserRouter>
  )
}

export default App