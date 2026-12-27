import { useEffect, useState } from 'react'
import API_BASE_URL from '../api'

function ThreatMonitoring() {
  const [threats, setThreats] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE_URL}/threats`)
      .then((response) => {
        if (!response.ok) {
          throw new Error('Failed to fetch threat data')
        }

        return response.json()
      })
      .then((data) => {
        setThreats(data.threats)
        setLoading(false)
      })
      .catch((error) => {
        setError(error.message)
        setLoading(false)
      })
  }, [])

  if (loading) {
    return <h1>Loading threat data...</h1>
  }

  if (error) {
    return <h1>Error: {error}</h1>
  }

  const totalAttempts = threats.reduce(
    (sum, threat) => sum + threat.failed_attempts,
    0
  )

  const bruteForceCount = threats.filter(
    (threat) => threat.is_brute_force
  ).length

  return (
    <>
      <header className="topbar">
        <div>
          <h1>Threat Monitoring</h1>
          <p>Monitor suspicious login activity</p>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          Monitoring Active
        </div>
      </header>

      <section className="stats-grid">

        <div className="stat-card">
          <p>Detected IP Addresses</p>
          <h2>{new Set(threats.map(t => t.ip_address)).size}</h2>
          <span>Unique IP addresses</span>
        </div>

        <div className="stat-card">
          <p>Failed Attempts</p>
          <h2 className="danger">{totalAttempts}</h2>
          <span>Total failed login attempts</span>
        </div>

        <div className="stat-card">
          <p>Brute Force Records</p>
          <h2 className="warning">{bruteForceCount}</h2>
          <span>Detected brute force records</span>
        </div>

      </section>

      <section className="history-section">
        <h2>Threat Activity</h2>

        {threats.length === 0 ? (
          <p>No threat records found.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>IP Address</th>
                <th>Failed Attempts</th>
                <th>Analysis ID</th>
                <th>Status</th>
                <th>Detected At</th>
              </tr>
            </thead>

            <tbody>
              {threats.map((threat) => (
                <tr key={threat.id}>
                  <td>{threat.ip_address}</td>
                  <td>{threat.failed_attempts}</td>
                  <td>#{threat.analysis_id}</td>
                  <td>
                    {threat.is_brute_force ? (
                      <span className="danger">Brute Force</span>
                    ) : (
                      <span className="success">Monitored</span>
                    )}
                  </td>
                  <td>
                    {threat.created_at
                      ? new Date(threat.created_at).toLocaleString()
                      : 'Unknown'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </>
  )
}

export default ThreatMonitoring
