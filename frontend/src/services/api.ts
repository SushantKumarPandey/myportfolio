const base = import.meta.env.VITE_API_BASE_URL ?? '/api'
export interface Project { id: number; slug: string; title: string; description: string; tech_stack: string[] }

// Local fallback so the static GitHub Pages deployment works without a backend.
// When VITE_API_BASE_URL points to the deployed FastAPI service, live data wins.
const fallbackProjects: Project[] = [
  { id: 1, slug: 'echodash', title: 'EchoDash', description: 'Backend API for an AI-powered ultrasound dashboard at EchoScout GmbH: studies, recordings and file uploads.', tech_stack: ['FastAPI', 'Python', 'PostgreSQL', 'MinIO', 'Docker Compose', 'Alembic', 'Vue.js', 'Vite', 'Pinia'] },
  { id: 2, slug: 'wikipedia-paraphraser', title: 'Wikipedia Paraphraser', description: 'TH Lübeck Web Technology project: fetches Wikipedia summaries via the REST API (DE/EN) and paraphrases them with an LLM endpoint.', tech_stack: ['Python', 'Streamlit', 'FastAPI', 'Uvicorn', 'Pandas', 'NumPy', 'LLM integration'] },
  { id: 3, slug: 'fin-learn', title: 'Fin Learn', description: 'Desktop application designed to teach cryptocurrency-related concepts.', tech_stack: ['Python', 'PyQt6', 'Qt Designer'] },
]

function localChat(message: string): { answer: string; sources: string[] } {
  const q = message.toLowerCase()
  if (q.includes('echodash') || q.includes('ultraschall') || q.includes('ultrasound'))
    return { answer: 'EchoDash is the backend API for an AI-powered ultrasound dashboard at EchoScout GmbH (Praktikum, Feb–Aug 2026). Sushant worked in the backend/DB team: FastAPI CRUD endpoints, PostgreSQL/SQLAlchemy modelling and migrations, MinIO storage with presigned URLs and ZIP export, pytest unit tests and GitLab CI/CD.', sources: ['EchoDash'] }
  if (q.includes('skill') || q.includes('stack') || q.includes('technolog'))
    return { answer: 'Core stack: Python, Java, C, JavaScript, TypeScript, SQL; FastAPI, Django, Streamlit; Vue.js, React, Vite, Tailwind CSS; PostgreSQL, MySQL, MinIO; Docker, GitLab CI/CD, Kubernetes, Git, Linux; pytest.', sources: ['Skills'] }
  if (q.includes('erfahrung') || q.includes('experience') || q.includes('lime') || q.includes('meyer'))
    return { answer: 'Experience: EchoScout GmbH (EchoDash Praktikum, 2026), Studentenjob at Lime, Hamburg via Job&Talent / Franz & Wach (Jun 2025–Jul 2026), Werkstudent IT-Produktmanagement at H. F. Meyer Maschinenbau, Neustadt (Sep 2024–May 2025), Usability Engineering at TH Lübeck, and Studentische Hilfskraft.', sources: ['Experience'] }
  if (q.includes('kontakt') || q.includes('contact') || q.includes('email') || q.includes('e-mail'))
    return { answer: 'Contact: sushantkumarpandey07@gmail.com · GitHub https://github.com/SushantKumarPandey · LinkedIn https://www.linkedin.com/in/sushant-kumar-pandey-62ba1a307', sources: ['Contact'] }
  if (q.includes('fin learn') || q.includes('crypto'))
    return { answer: 'Fin Learn is a Python/PyQt6 desktop application designed to teach cryptocurrency-related concepts.', sources: ['Fin Learn'] }
  if (q.includes('paraphras') || q.includes('rephrase'))
    return { answer: 'Wikipedia Paraphraser is a TH Lübeck Web Technology project that paraphrases Wikipedia summaries with an LLM endpoint (Python, Streamlit, FastAPI, Uvicorn, Pandas, NumPy, LLM integration).', sources: ['Wikipedia Paraphraser'] }
  return { answer: 'I can answer questions about Sushant Kumar Pandey, Informatik/Softwaretechnik student at TH Lübeck — his projects (EchoDash, Wikipedia Paraphraser, Fin Learn), skills and experience. Try asking about EchoDash.', sources: ['Profile'] }
}

export async function fetchProjects(): Promise<Project[]> {
  try {
    const r = await fetch(`${base}/projects`)
    if (!r.ok) throw new Error('projects failed')
    return await r.json()
  } catch {
    return fallbackProjects
  }
}
export async function sendChat(message: string): Promise<{ answer: string; sources: string[] }> {
  try {
    const r = await fetch(`${base}/chat`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message }) })
    if (!r.ok) throw new Error('chat failed')
    return await r.json()
  } catch {
    return localChat(message)
  }
}
