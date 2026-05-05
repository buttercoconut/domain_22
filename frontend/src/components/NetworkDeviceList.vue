<template>
  <div>
    <h2>Network Devices</h2>
    <ul>
      <li v-for="device in devices" :key="device.id">
        {{ device.hostname || device.ip_address }} - {{ device.model }} ({{ device.vendor }})
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const devices = ref([])

onMounted(async () => {
  const res = await axios.get('/api/devices/')
  devices.value = res.data
})
</script>

<style scoped>
ul {
  list-style: none;
  padding: 0;
}
li {
  padding: 8px;
  border-bottom: 1px solid #ccc;
}
</style>
