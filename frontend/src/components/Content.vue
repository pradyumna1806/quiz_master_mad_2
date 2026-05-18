<script>
export default {
  methods: {
    toLogin() {
      this.$router.push("/login");
    },
    toRegister(){
      this.$router.push("/user/register");
    }
  }
}
</script>

<template>
  <div class="landing-container">
    <div class="landing-buttons-wrapper d-flex flex-column justify-content-center align-items-center">
      <button v-on:click="toLogin" class="btn btn-primary mb-3 landing-button">Login</button>
      <button v-on:click="toRegister" class="btn btn-outline-secondary landing-button">Sign Up</button>
    </div>
  </div>
</template>


<style scoped>
.landing-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.navbar-landing {
  background-color: #e0f2f7;
  border-radius: 0 0 0.75rem 0.75rem;
  padding: 0.75rem 1.5rem; 
  margin: 1rem 1.5rem 0; 
  box-sizing: border-box;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.08);
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  width: auto;
  z-index: 1030;
}



.landing-buttons-wrapper {
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background-color: #f8f9fa;
  padding-top: 80px;
}

.landing-button {
  width: 80%;
  max-width: 180px;
  padding: 0.7rem 1.4rem;
  font-size: 1rem;
  border-radius: 0.75rem;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.landing-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.1);
}

.btn-primary {
  background-color: #007bff;
  border-color: #007bff;
}

.btn-primary:hover {
  background-color: #0056b3;
  border-color: #0056b3;
}

.btn-outline-secondary {
  color: #6c757d;
  border-color: #6c757d;
}

.btn-outline-secondary:hover {
  background-color: #6c757d;
  color: white;
}

@media (max-width: 767.98px) {
  .landing-button {
    width: 90%;
    font-size: 1.1rem;
  }
}
</style>
