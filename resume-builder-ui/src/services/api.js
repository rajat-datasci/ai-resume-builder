import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // CrewAI runs can take 30-90s
})

export async function generateResume({ profileFile, jdFile, profileText, jdText }) {
  const formData = new FormData()
  if (profileFile) formData.append('student_profile_file', profileFile)
  if (jdFile) formData.append('job_description_file', jdFile)
  if (profileText) formData.append('student_profile_text', profileText)
  if (jdText) formData.append('job_description_text', jdText)

  const { data } = await api.post('/generate-resume', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return data
}

export async function searchJobs({ location, experience }) {
  const { data } = await api.post('/search-jobs', { location, experience })
  return data.jobs
}

export async function generateCoverLetter() {
  const { data } = await api.post('/generate-cover-letter')
  return data.cover_letter
}

export async function generateLinkedInAbout() {
  const { data } = await api.post('/generate-linkedin-about')
  return data.linkedin_about
}

export async function generateInterviewQuestions() {
  const { data } = await api.post('/generate-interview-questions')
  return data.interview_questions
}

export default api
