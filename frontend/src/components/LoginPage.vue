<template>
    <div class="login-fullscreen d-flex flex-column justify-content-center align-items-center">
        <h3 class="login-heading">Login</h3>
        <div class="card login-card">
            <div class="card-body">
                <p class="err" v-if="error">{{ error }}</p>
                <form @submit="loginUser">
                    <div class="mb-3">
                        <label for="email" class="form-label">Email</label>
                        <input type="email" class="form-control" id="email" v-model="formData.email" required />
                    </div>
                    <div class="mb-4">
                        <label for="password" class="form-label">Password</label>
                        <input type="password" class="form-control" id="password" v-model="formData.password" required />
                    </div>
                    <div class="d-grid gap-2">
                        <input type="submit" class="btn btn-sm btn-outline-firebrick" value="Login" />
                    </div>
                    <div class="text-center mt-3">
                        <a href="/user/register" class="text-decoration-none create-account-link">Create account</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</template>

<script>
import axios from "axios"
export default {
    data() {
        return {
            formData: {
                email: "",
                password: ""
            },
            token: "",
            role: "",
            name: "",
            error: ""
        }
    },
    methods: {
        loginUser(event) {
            event.preventDefault()
            axios.post("http://127.0.0.1:5000/api/login", JSON.stringify(this.formData), {
                headers: {
                    "Content-Type": "application/json"
                }
            })
            .then(res => {
                this.token = res.data.access_token
                this.role = res.data.role
                this.name = res.data.name
                localStorage.setItem("token", this.token)
                localStorage.setItem("role", this.role)
                localStorage.setItem("name", this.name)
                this.$router.push("/dashboard")
            })
            .catch(err => {
                this.error = err.response?.data?.message || "Login failed"
            })
        }
    }
}
</script>

<style scoped>
.login-fullscreen {
    height: 100vh;
    overflow: hidden;
    background-color: #f8f9fa;
}

.login-card {
    max-width: 400px;
    width: 100%;
    border-radius: 1rem;
    box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
}
.login-card .card-body {
    padding: 2.5rem;
    border-top-left-radius: 1rem;
    border-top-right-radius: 1rem;
}
.form-control:focus {
    border-color: #007bff;
    box-shadow: 0 0 0 0.25rem rgba(0, 123, 255, 0.25);
}

.btn-outline-firebrick {
    color: firebrick;
    border-color: firebrick;
}
.btn-outline-firebrick:hover {
    color: #fff;
    background-color: firebrick;
    border-color: firebrick;
}
.btn-outline-firebrick:active {
    color: #fff;
    background-color: firebrick;
    border-color: firebrick;
}

.create-account-link {
    color: firebrick;
}

.login-heading {
    margin-bottom: 2rem;
    color: #030303;
    font-weight: 700;
    text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.15);
}

.err {
    color: red;
}
</style>
