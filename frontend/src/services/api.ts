const base = import.meta.env.VITE_API_BASE_URL ?? '/api'
export interface Project { id: number; slug: string; title: string; description: string; tech_stack: string[] }
export async function fetchProjects(): Promise<Project[]> {
  const r = await fetch(`${base}/projects`); if (!r.ok) throw new Error('projects failed'); return r.json()
}
export async function sendChat(message: string): Promise<{ answer: string; sources: string[] }> {
  const r = await fetch(`${base}/chat`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message }) })
  if (!r.ok) throw new Error('chat failed'); return r.json()
}
