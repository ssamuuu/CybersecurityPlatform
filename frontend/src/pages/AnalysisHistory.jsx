import { useEffect, useState } from 'react'
import API_BASE_URL from '../api'

function AnalysisHistory() {
  const [analyses, setAnalyses] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch(`${API_BASE_URL}/analyses`)
      .then((response) => {
        if (!response.ok) {
          throw new Error('Failed to fetch analysis history')
        }

        return response.json()
      })
      .then((data) => {
        setAnalyses(data.analyses)
        setLoading(false)
      })
      .catch((error) => {
        setError(error.message)
        setLoading(false)
      })
  }, [])

  if (loading) {
    return <h1>Loading analysis history...</h1>
  }

  if (error) {
    return <h1>Error: {error}</h1>
  }

  return (
    <div>
      <header className="topbar">
        <div>
          <h1>Analysis History</h1>
          <p>Previously executed security analyses</p>
        </div>
      </header>

      <section className="stats-grid">
        <div className="stat-card">
          <p>Total Analyses</p>
          <h2>{analyses.length}</h2>
          <span>Stored analyses</span>
        </div>
      </section>

      <section className="history-section">
        <div className="section-header">
          <div>
            <h2>All Analyses</h2>
            <p>Data retrieved from SQLite database</p>
          </div>
        </div>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Failed Logins</th>
                <th>Successful Logins</th>
                <th>Total Logins</th>
                <th>Created At (UTC)</th>
              </tr>
            </thead>

            <tbody>
              {analyses.map((analysis) => (
                <tr key={analysis.id}>
                  <td>#{analysis.id}</td>
                  <td className="danger">
                    {analysis.failed_logins}
                  </td>
                  <td className="success">
                    {analysis.successful_logins}
                  </td>
                  <td>{analysis.total_logins}</td>
                  <td>
                    {analysis.created_at
                      ? new Date(analysis.created_at).toLocaleString()
                      : 'Unknown'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  )
}

export default AnalysisHistory
