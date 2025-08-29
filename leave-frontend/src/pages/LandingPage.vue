<template>
  <section class="landing-page">
    <!-- Hero Title -->
    <div class="hero text-center">
      <h1 class="hero-title animate-bounce">
        Simple Leave Management
      </h1>
      <p class="hero-subtitle">
        Request and track your leave quickly. Sign up to get started.
      </p>

      <!-- Buttons -->
      <div class="hero-buttons">
        <router-link
          to="/signup"
          class="btn-primary"
        >
          <i class="fas fa-user-plus"></i>
          Create Account
        </router-link>

        <router-link
          to="/signin"
          class="btn-secondary"
        >
          <i class="fas fa-sign-in-alt"></i>
          Sign In
        </router-link>
      </div>
    </div>

    <!-- Feature Icons -->
    <div class="features">
      <div class="feature-card">
        <i class="fas fa-calendar-check feature-icon animate-pulse"></i>
        <h3>Track Leaves</h3>
        <p>Keep all your leave requests organized and visible.</p>
      </div>

      <div class="feature-card">
        <i class="fas fa-bell feature-icon animate-bounce"></i>
        <h3>Get Notifications</h3>
        <p>Receive instant updates about approvals and status.</p>
      </div>

      <div class="feature-card">
        <i class="fas fa-chart-line feature-icon animate-spin-slow"></i>
        <h3>Analytics</h3>
        <p>View leave statistics to manage your team effectively.</p>
      </div>
    </div>
  </section>
</template>

<script setup>
// No JS needed for now
</script>

<style>
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600&family=Roboto:wght@400;500&display=swap');

/* Page background */
.landing-page {
  font-family: 'Roboto', sans-serif;
  background: linear-gradient(135deg, #c2e9fb, #a1c4fd);
  min-height: 100vh;
  padding: 60px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

/* Hero section */
.hero {
  max-width: 700px;
  text-align: center;
  color: #1e3a8a;
}

.hero-title {
  font-family: 'Montserrat', sans-serif;
  font-size: 3.5rem;
  font-weight: 700;
  margin-bottom: 20px;
}

.hero-subtitle {
  font-size: 1.25rem;
  color: #4b5563;
  margin-bottom: 40px;
}

/* Buttons */
.hero-buttons {
  display: flex;
  justify-content: center;
  gap: 20px;
  flex-wrap: wrap;
}

.btn-primary, .btn-secondary {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 25px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  text-decoration: none;
}

.btn-primary {
  background: linear-gradient(135deg, #4f46e5, #6366f1);
  color: white;
}

.btn-primary:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 20px rgba(0,0,0,0.15);
}

.btn-secondary {
  border: 2px solid #4f46e5;
  color: #4f46e5;
  background: white;
}

.btn-secondary:hover {
  background: #e0e7ff;
  transform: translateY(-3px);
}

/* Feature cards */
.features {
  margin-top: 60px;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
  width: 100%;
  max-width: 1000px;
  text-align: center;
}

.feature-card {
  background: white;
  padding: 30px 20px;
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0,0,0,0.2);
}

.feature-icon {
  font-size: 3rem;
  color: #4f46e5;
  margin-bottom: 15px;
}

/* Slow spin animation */
@keyframes spin-slow {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.animate-spin-slow {
  animation: spin-slow 8s linear infinite;
}
</style>
