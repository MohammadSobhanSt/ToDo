<script setup>
import { ref } from 'vue'
  
const count = ref(0)
  
function increment() {
  count.value++
}
</script>

<template>
  <button class="btn btn-primary" @click="increment">Count is: {{ count }}</button>
</template>