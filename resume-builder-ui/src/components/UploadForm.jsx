import { useState } from 'react'

function DropZone({ label, file, onFile, accept = '.txt' }) {
  const [dragging, setDragging] = useState(false)

  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    if (e.dataTransfer.files?.[0]) onFile(e.dataTransfer.files[0])
  }

  return (
    <div
      className={`dropzone ${dragging ? 'dragging' : ''}`}
      onDragOver={(e) => {
        e.preventDefault()
        setDragging(true)
      }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
    >
      <p className="dropzone-label">{label}</p>
      <p className="dropzone-hint">
        {file ? `Selected: ${file.name}` : 'Drag & drop a .txt file here, or click to browse'}
      </p>
      <input
        type="file"
        accept={accept}
        onChange={(e) => e.target.files?.[0] && onFile(e.target.files[0])}
      />
    </div>
  )
}

export default function UploadForm({ onSubmit, loading }) {
  const [profileFile, setProfileFile] = useState(null)
  const [jdFile, setJdFile] = useState(null)
  const [profileText, setProfileText] = useState('')
  const [jdText, setJdText] = useState('')
  const [mode, setMode] = useState('upload') // 'upload' | 'paste'
  const [error, setError] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    setError('')

    const hasProfile = mode === 'upload' ? !!profileFile : profileText.trim().length > 0
    const hasJd = mode === 'upload' ? !!jdFile : jdText.trim().length > 0

    if (!hasProfile || !hasJd) {
      setError('Please provide both a student profile and a job description.')
      return
    }

    onSubmit({
      profileFile: mode === 'upload' ? profileFile : null,
      jdFile: mode === 'upload' ? jdFile : null,
      profileText: mode === 'paste' ? profileText : null,
      jdText: mode === 'paste' ? jdText : null,
    })
  }

  return (
    <form className="card upload-form" onSubmit={handleSubmit}>
      <div className="mode-toggle">
        <button
          type="button"
          className={mode === 'upload' ? 'active' : ''}
          onClick={() => setMode('upload')}
        >
          Upload Files
        </button>
        <button
          type="button"
          className={mode === 'paste' ? 'active' : ''}
          onClick={() => setMode('paste')}
        >
          Paste Text
        </button>
      </div>

      {mode === 'upload' ? (
        <>
          <DropZone label="Student Profile (.txt)" file={profileFile} onFile={setProfileFile} />
          <DropZone label="Job Description (.txt)" file={jdFile} onFile={setJdFile} />
        </>
      ) : (
        <>
          <label className="field-label">Student Profile</label>
          <textarea
            rows={6}
            value={profileText}
            onChange={(e) => setProfileText(e.target.value)}
            placeholder="Paste your profile / existing resume text here..."
          />
          <label className="field-label">Job Description</label>
          <textarea
            rows={6}
            value={jdText}
            onChange={(e) => setJdText(e.target.value)}
            placeholder="Paste the target job description here..."
          />
        </>
      )}

      {error && <p className="error-text">{error}</p>}

      <button type="submit" className="primary-btn" disabled={loading}>
        {loading ? 'Generating...' : 'Generate Resume'}
      </button>
    </form>
  )
}
