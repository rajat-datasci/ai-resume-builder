import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import {
  generateCoverLetter,
  generateLinkedInAbout,
  generateInterviewQuestions,
} from '../services/api'

function downloadTextFile(filename, content) {
  const blob = new Blob([content], { type: 'text/markdown' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  a.click()
  URL.revokeObjectURL(url)
}

const TABS = [
  { key: 'resume', label: 'Resume' },
  { key: 'ats_report', label: 'ATS Report' },
  { key: 'improvement_plan', label: 'Improvement Plan' },
]

export default function ResultsDashboard({ results }) {
  const [activeTab, setActiveTab] = useState('resume')
  const [bonusOutput, setBonusOutput] = useState(null)
  const [bonusLabel, setBonusLabel] = useState('')
  const [bonusLoading, setBonusLoading] = useState(false)

  const runBonus = async (fn, label) => {
    setBonusLoading(true)
    setBonusLabel(label)
    try {
      const output = await fn()
      setBonusOutput(output)
    } catch (err) {
      setBonusOutput(`Error generating ${label}: ${err.message}`)
    } finally {
      setBonusLoading(false)
    }
  }

  const activeContent = results[activeTab] || ''

  return (
    <div className="card results-dashboard">
      <div className="tabs">
        {TABS.map((tab) => (
          <button
            key={tab.key}
            className={activeTab === tab.key ? 'active' : ''}
            onClick={() => setActiveTab(tab.key)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="tab-content" id="printable-content">
        <ReactMarkdown remarkPlugins={[remarkGfm]}>{activeContent}</ReactMarkdown>

      </div>

      <div className="button-row">
        <button
          className="secondary-btn"
          onClick={() => downloadTextFile(`${activeTab}.md`, activeContent)}
        >
          Download .md
        </button>
        <button className="secondary-btn" onClick={() => window.print()}>
          Export as PDF
        </button>
      </div>

      <hr />

      <h3>Bonus Tools</h3>
      <div className="button-row">
        <button
          className="secondary-btn"
          disabled={bonusLoading}
          onClick={() => runBonus(generateCoverLetter, 'Cover Letter')}
        >
          Generate Cover Letter
        </button>
        <button
          className="secondary-btn"
          disabled={bonusLoading}
          onClick={() => runBonus(generateLinkedInAbout, 'LinkedIn About')}
        >
          Generate LinkedIn About
        </button>
        <button
          className="secondary-btn"
          disabled={bonusLoading}
          onClick={() => runBonus(generateInterviewQuestions, 'Interview Questions')}
        >
          Interview Questions
        </button>
      </div>

      {bonusLoading && <p>Generating {bonusLabel}...</p>}
      {bonusOutput && !bonusLoading && (
        <div className="tab-content bonus-output">
          <h4>{bonusLabel}</h4>
          <ReactMarkdown remarkPlugins={[remarkGfm]}>{bonusOutput}</ReactMarkdown>
        </div>
      )}
    </div>
  )
}
