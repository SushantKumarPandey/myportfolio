<script setup lang="ts">
import { onMounted } from 'vue'
import { usePortfolioStore } from '../stores/portfolio'
import ProjectCard from '../components/ProjectCard.vue'
const store = usePortfolioStore()
onMounted(() => store.loadProjects())
</script>
<template>
  <section><h1 class="text-3xl font-bold">Projekte</h1>
    <div class="mt-6 grid gap-4 md:grid-cols-2">
      <ProjectCard v-for="p in store.projects" :key="p.id" :project="p" />
    </div>
  </section>
</template>
