<template>
  <div class="dashboard-container">
    <!-- Header -->
    <header class="dashboard-header">
      <h1>Welcome, {{ user }}</h1>
      <button class="logout-btn" @click="logout">
        <i class="fas fa-sign-out-alt"></i> Logout
      </button>
    </header>

    <!-- Leave Request Form -->
    <section class="leave-form-section">
      <h2>Request Leave</h2>
      <form @submit.prevent="createLeave" class="leave-form">
        <select v-model="newLeave.leave_type" required>
          <option value="">Select type</option>
          <option value="SICK">Sick</option>
          <option value="ANNUAL">Annual</option>
          <option value="CASUAL">Casual</option>
        </select>

        <input type="date" v-model="newLeave.start_date" required />
        <input type="date" v-model="newLeave.end_date" required />
        <textarea v-model="newLeave.reason" placeholder="Reason"></textarea>

        <button type="submit" class="submit-btn">
          <i class="fas fa-paper-plane"></i> Submit Leave
        </button>
      </form>
    </section>

    <!-- Leave Requests List -->
    <section class="leave-list-section">
      <h2>My Leave Requests</h2>
      <ul class="leave-list">
        <li v-for="leave in leaves" :key="leave.id" :class="statusClass(leave.status)">
          <div class="leave-info">
            <strong>{{ leave.leave_type }}</strong>: {{ leave.start_date }} → {{ leave.end_date }}
          </div>
          <div class="leave-status">
            Status: <span>{{ leave.status }}</span>
          </div>
          <div class="leave-reason" v-if="leave.reason">
            Reason: {{ leave.reason }}
          </div>
        </li>
      </ul>
    </section>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import api from '../api'

const user = ref('')
const leaves = ref([])
const newLeave = reactive({ leave_type: '', start_date: '', end_date: '', reason: '' })

// Fetch all leave requests for current user
async function fetchLeaves() {
  try {
    const res = await api.get('/leaves/')
    leaves.value = res.data
    if (res.data.length > 0) user.value = res.data[0].user
  } catch (e) {
    window.$flash('Failed to fetch leaves', 'error')
  }
}

// Create a new leave request
async function createLeave() {
  try {
    await api.post('/leaves/', newLeave)
    window.$flash('Leave requested!', 'success')
    newLeave.leave_type = ''
    newLeave.start_date = ''
    newLeave.end_date = ''
    newLeave.reason = ''
    fetchLeaves()
  } catch (e) {
    window.$flash('Failed to create leave', 'error')
  }
}

// Logout user
function logout() {
  localStorage.removeItem('token')
  window.location.href = '/signin'
}

// Return CSS class based on status
function statusClass(status) {
  if (status === 'APPROVED') return 'status-approved'
  if (status === 'REJECTED') return 'status-rejected'
  return 'status-pending'
}

onMounted(fetchLeaves)
</script>

<style scoped>
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600&family=Roboto:wght@400;500&display=swap');

.dashboard-container {
  font-family: 'Roboto', sans-serif;
  max-width: 900px;
  margin: 40px auto;
  padding: 0 20px;
}

/* Header */
.dashboard-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
}

.dashboard-header h1 {
  font-family: 'Montserrat', sans-serif;
  color: #4f46e5;
}

.logout-btn {
  background: #f87171;
  color: white;
  padding: 10px 18px;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 5px;
  transition: all 0.3s ease;
}

.logout-btn:hover {
  background: #ef4444;
  transform: translateY(-2px);
}

/* Leave Form */
.leave-form-section {
  background: white;
  padding: 25px 20px;
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
  margin-bottom: 40px;
}

.leave-form select,
.leave-form input,
.leave-form textarea {
  width: 100%;
  padding: 12px 15px;
  margin-bottom: 15px;
  border-radius: 10px;
  border: 1px solid #ccc;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.leave-form select:focus,
.leave-form input:focus,
.leave-form textarea:focus {
  border-color: #4f46e5;
  box-shadow: 0 0 8px rgba(79, 70, 229, 0.3);
  outline: none;
}

.submit-btn {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  padding: 12px 20px;
  font-weight: 700;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
}

.submit-btn:hover {
  background: linear-gradient(135deg, #764ba2, #667eea);
  transform: translateY(-2px);
}

/* Leave List */
.leave-list {
  list-style: none;
  padding: 0;
  display: grid;
  gap: 15px;
}

.leave-list li {
  padding: 15px 20px;
  border-radius: 15px;
  box-shadow: 0 8px 20px rgba(0,0,0,0.08);
  background: white;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.leave-list li:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 25px rgba(0,0,0,0.15);
}

.status-approved {
  border-left: 5px solid #34d399; /* green */
}

.status-rejected {
  border-left: 5px solid #f87171; /* red */
}

.status-pending {
  border-left: 5px solid #facc15; /* yellow */
}

.leave-info {
  font-weight: 600;
  margin-bottom: 5px;
}

.leave-status span {
  font-weight: 700;
}
</style>
