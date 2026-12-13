import { defineStore } from 'pinia'
import { fetchProjects, type Project } from '../services/api'
export const usePortfolioStore = defineStore('portfolio', {
  state: () => ({ projects: [] as Project[] }),
  actions: { async loadProjects() { this.projects = await fetchProjects() } },
})
