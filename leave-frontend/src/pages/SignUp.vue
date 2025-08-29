<template>
  <div class="signup-container">
    <!-- Back Arrow -->
    <router-link to="/" class="back-arrow">
      <i class="fas fa-arrow-left"></i> Back
    </router-link>

    <div class="signup-card">
      <h2>Create Account</h2>
      <form @submit.prevent="register">
        <label>
          Username
          <input v-model="form.username" placeholder="Enter username" required />
        </label>

        <label>
          Email
          <input type="email" v-model="form.email" placeholder="Enter email" required />
        </label>

        <label>
          Password
          <input type="password" v-model="form.password" placeholder="Enter password" minlength="6" required />
        </label>

        <button type="submit">Sign Up</button>
      </form>

      <p class="signin-link">
        Already have an account? <router-link to="/signin">Sign in</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import api from '../api'

const form = reactive({ username: '', email: '', password: '' })

async function register() {
  try {
    await api.post('/auth/register/', form)
    window.$flash('Account created! Please sign in.', 'success')
    window.location.href = '/signin'
  } catch (e) {
    const errorMsg = e.response?.data?.username
      ? e.response.data.username[0]
      : e.response?.data?.email
      ? e.response.data.email[0]
      : 'Sign up failed. Try a different username or email.'
    window.$flash(errorMsg, 'error')
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500&family=Montserrat:wght@600&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

.signup-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #a1c4fd, #c2e9fb);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px 20px;
}

/* Back arrow */
.back-arrow {
  align-self: flex-start;
  margin-bottom: 20px;
  color: #4f46e5;
  font-weight: 600;
  text-decoration: none;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.3s ease;
}
.back-arrow:hover {
  color: #6366f1;
  transform: translateX(-3px);
}

/* Card */
.signup-card {
  background: white;
  padding: 40px 30px;
  border-radius: 20px;
  box-shadow: 0 15px 35px rgba(0,0,0,0.2);
  width: 100%;
  max-width: 450px;
  text-align: center;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.signup-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 25px 45px rgba(0,0,0,0.3);
}

/* Heading */
.signup-card h2 {
  font-family: 'Montserrat', sans-serif;
  color: #4f46e5;
  font-size: 2rem;
  margin-bottom: 30px;
}

/* Form */
label {
  display: block;
  text-align: left;
  margin-bottom: 15px;
  font-weight: 500;
  color: #333;
}

input {
  width: 100%;
  padding: 12px 15px;
  border-radius: 10px;
  border: 1px solid #ccc;
  margin-top: 5px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

input:focus {
  border-color: #4f46e5;
  box-shadow: 0 0 8px rgba(79, 70, 229, 0.3);
  outline: none;
}

/* Button */
button {
  width: 100%;
  padding: 14px;
  margin-top: 20px;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white;
  font-weight: 700;
  font-size: 1rem;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

button:hover {
  background: linear-gradient(135deg, #764ba2, #667eea);
  transform: translateY(-3px);
  box-shadow: 0 10px 20px rgba(0,0,0,0.2);
}

/* Sign in link */
.signin-link {
  margin-top: 20px;
  font-size: 0.95rem;
  color: #555;
}

.signin-link a {
  color: #4f46e5;
  font-weight: 600;
  text-decoration: none;
  transition: color 0.3s ease;
}

.signin-link a:hover {
  color: #764ba2;
  text-decoration: underline;
}
</style>
