<script>
import axios from "axios"
export default {
    data() {
        return {
            formData: {
                email: "",
                password: "",
                repeat_pass: "",
                full_name: "",
                qualification: "",
                dob: ""
            },
            registration_status: "",
            isError: false
        }
    },
    methods: {
        registerUser(event) {
            event.preventDefault();
            this.registration_status = "";
            this.isError = false;
            if (this.formData.password === this.formData.repeat_pass) {
                const response = axios.post("http://127.0.0.1:5000/api/register", JSON.stringify(this.formData), {
                    headers: {
                        "Content-Type": "application/json"
                    }
                })
                response
                    .then(res => {
                        this.registration_status = res.data.message;
                        this.isError = false;
                        console.log(res.data.message);
                    })
                    .catch(err => {
                        this.isError = true;
                        if (err.response) {
                            this.registration_status = err.response.data.message;
                            console.error("Registration error :", err.response.data.message);
                        } else if (err.request) {
                            this.registration_status = "Network error";
                            console.error("Registration error :", err.request);
                        } else {
                            this.registration_status = "An unexpected error occurred.";
                            console.error("Registration error :", err.message);
                        }
                    })
            } else {
                this.registration_status = "Confirm password should match the password!";
                this.isError = true;
                console.log("Confirm password should match the password!")
            }
        },
    },
    mounted() {
        document.body.style.overflow = "auto";
    },
    unmounted() {
        document.body.style.overflow = "hidden";
    }
}
</script>

<template>
    <div class="register-page-wrapper">
        <div class="register-inner-wrapper">
            <h3 class="register-heading">Register</h3>
            <div class="card register-card">
                <div class="card-body">
                    <p :class="{'text-danger': isError, 'text-success': !isError && registration_status}" v-if="registration_status">
                        {{ registration_status }}
                    </p>
                    <form @submit="registerUser">
                        <div class="mb-3">
                            <label for="email" class="form-label">Email</label>
                            <input type="email" class="form-control" id="email" v-model="formData.email" placeholder="Enter your email id" required>
                        </div>
                        <div class="mb-4">
                            <label for="password" class="form-label">Password</label>
                            <input type="password" class="form-control" id="password" v-model="formData.password" placeholder="Enter your password" required>
                        </div>
                        <div class="mb-4">
                            <label for="repeat_pass" class="form-label">Confirm Password</label>
                            <input type="password" class="form-control" id="repeat_pass" v-model="formData.repeat_pass" placeholder="Re-enter your password" required>
                        </div>
                        <div class="mb-4">
                            <label for="full_name" class="form-label">Full name</label>
                            <input type="text" class="form-control" id="full_name" v-model="formData.full_name" placeholder="Enter your full name" required>
                        </div>
                        <div class="mb-4">
                            <label for="qualification" class="form-label">Qualification</label>
                            <input type="text" class="form-control" id="qualification" v-model="formData.qualification" placeholder="Enter your qualification" required>
                        </div>
                        <div class="mb-4">
                            <label for="dob" class="form-label">Date of birth</label>
                            <input type="text" class="form-control" id="dob" v-model="formData.dob" placeholder="YYYY-MM-DD" required>
                        </div>
                        <div class="d-grid gap-2">
                            <input type="submit" class="btn btn-sm btn-outline-firebrick" value="Register"/>
                        </div>
                        <div class="text-center mt-3">
                            <a href="/login" class="text-decoration-none create-account-link">Login</a>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</template>

<style scoped>
.register-page-wrapper {
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 3rem 1rem;
    min-height: 100vh;
    width: 100%;
    overflow-y: auto;
    box-sizing: border-box;
}

.register-inner-wrapper {
    width: 100%;
    max-width: 480px;
}

.register-card {
    border-radius: 1rem;
    box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
}

.register-card .card-body {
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

.register-heading {
    margin-bottom: 2rem;
    color: #030303;
    font-weight: 700;
    text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.15);
    text-align: center;
}

.text-danger {
    color: red;
    margin-bottom: 1rem;
}

.text-success {
    color: green;
    margin-bottom: 1rem;
}
</style>
