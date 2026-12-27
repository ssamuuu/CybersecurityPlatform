import { useState } from 'react'
import API_BASE_URL from '../api'

function LogAnalyzer() {
  const [logData, setLogData] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleAnalyze = async (e) => {
    e.preventDefault()

    if (!logData.trim()) {
      setError('Please enter log data.')
      return
    }

    setLoading(true)
    setError(null)
    setResults(null)

    try {
      const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          log_data: logData,
        }),
      })

      if (!response.ok) {
        throw new Error('Analysis request failed.')
      }

      const data = await response.json()
      setResults(data)

    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <header className="topbar">
        <div>
          <h1>Log Analyzer</h1>
          <p>Analyze authentication logs for suspicious activity</p>
        </div>
      </header>

      <section className="history-section">
        <h2>Upload Log Data</h2>

        <form onSubmit={handleAnalyze}>
          <textarea
            value={logData}
            onChange={(e) => setLogData(e.target.value)}
            placeholder="Paste your server logs here..."
            rows="12"
            style={{
              width: '100%',
              padding: '15px',
              borderRadius: '8px',
              background: '#111827',
              color: '#ffffff',
              border: '1px solid #374151',
              fontFamily: 'monospace',
              resize: 'vertical',
            }}
          />

          <button
            type="submit"
            disabled={loading}
            style={{ marginTop: '15px' }}
          >
            {loading ? 'Analyzing...' : 'Analyze Logs'}
          </button>
        </form>

        {error && (
          <p className="danger">{error}</p>
        )}
      </section>

      {results && (
        <section className="history-section">
          <h2>Analysis Results</h2>

          <div className="stats-grid">
            <div className="stat-card">
              <p>Failed Logins</p>
              <h2 className="danger">
                {results.failedLogins}
              </h2>
            </div>

            <div className="stat-card">
              <p>Successful Logins</p>
              <h2 className="success">
                {results.successfulLogins}
              </h2>
            </div>

            <div className="stat-card">
              <p>Total Logins</p>
              <h2>{results.totalLogins}</h2>
            </div>

            <div className="stat-card">
              <p>Brute Force IPs</p>
              <h2 className="warning">
                {results.bruteForceIPs.length}
              </h2>
            </div>
          </div>

          <h3>Failed Login Attempts by IP</h3>

          {Object.entries(results.failedIP).map(([ip, count]) => (
            <p key={ip}>
              {ip}: <strong>{count} failed attempts</strong>
            </p>
          ))}

          <h3>Detected Brute Force IPs</h3>

          {results.bruteForceIPs.length > 0 ? (
            results.bruteForceIPs.map((ip) => (
              <p key={ip} className="danger">
                {ip}
              </p>
            ))
          ) : (
            <p>No brute force activity detected.</p>
          )}
        </section>
      )}
    </div>
  )
}

export default LogAnalyzer
