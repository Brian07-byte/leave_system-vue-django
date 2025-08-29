<script setup>
import Flash from './components/Flash.vue' // optional, ensure this exists
</script>

<template>
  <!-- Global flash messages (optional) -->
  <Flash />

  <!-- Router outlet: displays the current page -->
  <router-view />
</template>

<style>
/* Global styles */
body {
  font-family: Arial, sans-serif;
  background-color: #f9f9f9;
  margin: 0;
  padding: 0;
}
</style>
