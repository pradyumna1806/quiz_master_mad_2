<script>
import axios from "axios";
import { useRouter } from "vue-router";

export default {
    name: "AdminNewSubject",
    data() {
        return {
            name: "",
            description: "",
            error: "",
            success: ""
        };
    },
    setup() {
        const router = useRouter();
        return { router };
    },
    methods: {
        saveSubject() {
            const token = localStorage.getItem("token");
            axios.post("http://127.0.0.1:5000/api/new_subject", {
                name: this.name,
                description: this.description
            }, {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            })
            .then((response) => {
                this.success = response.data.message;
                this.error = "";
                this.router.push("/dashboard");
            })
            .catch((error) => {
                if (error.response && error.response.data) {
                    this.error = error.response.data.message;
                } else {
                    this.error = "An error occurred.";
                }
            });
        },
        cancel() {
            this.router.push("/dashboard");
        }
    }
};
</script>

<template>
    <div class="container my-5">
        <div class="card p-4 shadow rounded">
            <h2 class="mb-4">Add New Subject</h2>
            <div v-if="error" class="alert alert-danger">{{ error }}</div>
            <div v-if="success" class="alert alert-success">{{ success }}</div>
            <div class="mb-3">
                <label for="subjectName" class="form-label">Subject Name</label>
                <input type="text" class="form-control" id="subjectName" v-model="name" required>
            </div>
            <div class="mb-3">
                <label for="subjectDescription" class="form-label">Description</label>
                <textarea class="form-control" id="subjectDescription" rows="4" v-model="description" required></textarea>
            </div>
            <div class="d-flex justify-content-end">
                <button class="btn btn-secondary me-2" @click="cancel">Cancel</button>
                <button class="btn btn-success" @click="saveSubject">Save</button>
            </div>
        </div>
    </div>
</template>

<style scoped>
.card {
    max-width: 600px;
    margin: auto;
}
</style>
