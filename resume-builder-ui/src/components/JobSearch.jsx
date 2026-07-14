import { useState } from 'react'
import { searchJobs } from '../services/api'
import Spinner from './Spinner'

export default function JobSearch() {
  const [jobs, setJobs] = useState([])
  const [location, setLocation] = useState('')
  const [experience, setExperience] = useState('')
  const [loading, setLoading] = useState(false)
  const [searched, setSearched] = useState(false)

  const handleSearch = async () => {
    setLoading(true)
    try {
      const results = await searchJobs({ location, experience })
      setJobs(results)
      setSearched(true)
    } catch (err) {
      alert(err.response?.data?.detail || 'Job search failed. Generate a resume first.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="card job-search">
      <h3>Find Matching Jobs</h3>
      <div className="filter-row">
        <input
          type="text"
          placeholder="Filter by location (e.g. Delhi)"
          value={location}
          onChange={(e) => setLocation(e.target.value)}
        />
        <input
          type="text"
          placeholder="Filter by experience (e.g. 0-1)"
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
        />
        <button className="primary-btn" onClick={handleSearch} disabled={loading}>
          {loading ? 'Searching...' : 'Search Jobs'}
        </button>
      </div>

      {loading && <Spinner label="Searching for matching jobs..." />}

      {!loading && searched && jobs.length === 0 && <p>No jobs matched those filters.</p>}

      <div className="job-list">
        {jobs.map((job, idx) => (
          <div className="job-card" key={idx}>
            <div className="job-card-header">
              <h4>{job.title}</h4>
              <span className="match-badge">{job.match_score}% match</span>
            </div>
            <p className="job-meta">
              {job.company} &middot; {job.location} &middot; {job.experience}
            </p>
            <p className="job-desc">{job.description}</p>
            <a href={job.apply_link} target="_blank" rel="noreferrer" className="apply-link">
              Apply on LinkedIn &rarr;
            </a>
          </div>
        ))}
      </div>
    </div>
  )
}
