<script setup lang="ts">
import { ref } from 'vue'
import { sendChat } from '../services/api'
const input = ref(''); const answer = ref('')
async function submit() { answer.value = (await sendChat(input.value)).answer }
</script>
<template>
  <section><h1 class="text-3xl font-bold">AI Chat</h1>
    <form class="mt-6 flex gap-2" @submit.prevent="submit">
      <input v-model="input" class="flex-1 rounded-xl border px-3 py-2" placeholder="Frage zu Projekten, Skills, Erfahrung …" />
      <button class="rounded-xl bg-blue-600 px-4 py-2 text-white">Senden</button>
    </form>
    <p v-if="answer" class="mt-4 whitespace-pre-wrap">{{ answer }}</p>
  </section>
</template>
