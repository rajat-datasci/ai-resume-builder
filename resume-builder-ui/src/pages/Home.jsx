import { useState } from 'react'
import UploadForm from '../components/UploadForm'
import ResultsDashboard from '../components/ResultsDashboard'
import JobSearch from '../components/JobSearch'
import Spinner from '../components/Spinner'
import { generateResume } from '../services/api'

export default function Home() {
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleGenerate = async (payload) => {
    setLoading(true)
    setError('')
    setResults(null)
    try {
      const data = await generateResume(payload)
      setResults(data)
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          'Failed to generate resume. Is the backend running on localhost:8000?'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="dashboard-grid">
      <div className="dashboard-left">
        <UploadForm onSubmit={handleGenerate} loading={loading} />
        {error && <p className="error-text">{error}</p>}
      </div>

      <div className="dashboard-right">
        {loading && <Spinner label="Agents are working: writing resume, scoring ATS, planning improvements..." />}
        {!loading && results && (
          <>
            <ResultsDashboard results={results} />
            <JobSearch />
          </>
        )}
        {!loading && !results && (
          <div className="card empty-state">
            <p>Upload or paste a student profile and job description to get started.</p>
          </div>
        )}
      </div>
    </div>
  )
}
