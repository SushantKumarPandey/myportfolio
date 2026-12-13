<script setup lang="ts">
import type { Project } from '../services/api'
defineProps<{ project: Project }>()
</script>
<template>
  <article class="rounded-2xl border p-5">
    <h3 class="text-lg font-semibold">{{ project.title }}</h3>
    <p class="mt-2 text-sm opacity-80">{{ project.description }}</p>
    <ul class="mt-3 flex flex-wrap gap-2">
      <li v-for="t in project.tech_stack" :key="t" class="rounded-full border px-2 py-0.5 text-xs">{{ t }}</li>
    </ul>
  </article>
</template>
