import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import ProjectsView from './views/ProjectsView.vue'
import ExperienceView from './views/ExperienceView.vue'
import SkillsView from './views/SkillsView.vue'
import AiChatView from './views/AiChatView.vue'
import ContactView from './views/ContactView.vue'
export default createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', component: HomeView },
    { path: '/projects', component: ProjectsView },
    { path: '/experience', component: ExperienceView },
    { path: '/skills', component: SkillsView },
    { path: '/ai-chat', component: AiChatView },
    { path: '/contact', component: ContactView },
  ],
})
