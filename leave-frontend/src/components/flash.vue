<template>
<div v-if="visible" class="flash" :class="type">{{ message }}</div>
</template>


<script setup>
import { ref } from 'vue'


const visible = ref(false)
const message = ref('')
const type = ref('success') // 'success' | 'error' | 'info'


function flash(msg, t = 'success', ms = 2500) {
message.value = msg
type.value = t
visible.value = true
setTimeout(() => (visible.value = false), ms)
}


// provide a global event listener
window.$flash = flash
</script>


<style>
.flash { position: fixed; top: 16px; right: 16px; padding: 10px 14px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,.15); background:#e8fff0; }
.flash.success{ background:#e8fff0; border:1px solid #00c853; }
.flash.error{ background:#ffecec; border:1px solid #d50000; }
.flash.info{ background:#eef3ff; border:1px solid #3366ff; }
</style>