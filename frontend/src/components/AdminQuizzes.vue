<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            quizzes: {},
            error: ""
        };
    },
    mounted() {
        this.token = localStorage.getItem("token") || "";
        this.loadQuizzes();
    },
    methods: {
        async loadQuizzes() {
            try {
                const response = await axios.get("http://127.0.0.1:5000/api/quizzes", {
                    headers: {
                        Authorization: `Bearer ${this.token}`
                    }
                });
                this.quizzes = response.data;
            } catch (error) {
                this.error = error.response?.data?.message || "Failed to load quizzes.";
            }
        },
        extractQuizId(key) {
            return key.split("/").pop();
        },
        async deleteQuestion(question_id) {
            if (!confirm("Are you sure you want to delete this question?")) return;
            try {
                await axios.delete(`http://127.0.0.1:5000/api/delete_question/${question_id}`, {
                    headers: {
                        Authorization: `Bearer ${this.token}`
                    }
                });
                this.loadQuizzes();
            } catch (error) {
                alert(error.response?.data?.message || "Failed to delete question.");
            }
        },
        async deleteQuiz(quiz_id) {
            if (!confirm("Are you sure you want to delete this quiz and all its questions?")) return;
            try {
                await axios.delete(`http://127.0.0.1:5000/api/delete_quiz/${quiz_id}`, {
                    headers: {
                        Authorization: `Bearer ${this.token}`
                    }
                });
                this.loadQuizzes();
            } catch (error) {
                alert(error.response?.data?.message || "Failed to delete quiz.");
            }
        }
    }
};
</script>

<template>
    <br>
    <br>
    <div class="container my-4">
        <div class="row">
            <div
                class="col-md-6 mb-4"
                v-for="(questions, key) in quizzes"
                :key="key"
            >
                <div class="card shadow-sm border-primary">
                    <div class="card-header fw-bold">
                        {{ key }}
                    </div>
                    <div class="card-body p-0">
                        <table class="table mb-0">
                            <thead class="table-light">
                                <tr>
                                    <th>ID</th>
                                    <th>Q_Title</th>
                                    <th>Action</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="(q, index) in questions" :key="q.question_id">
                                    <td>{{ index + 1 }}</td>
                                    <td>{{ q.question_statement }}</td>
                                    <td>
                                        <router-link :to="`/admin/edit_question/${q.question_id}`" class="btn btn-sm btn-outline-primary me-2">
                                            Edit
                                        </router-link>
                                        <button class="btn btn-sm btn-outline-danger" v-on:click="deleteQuestion(q.question_id)">
                                            Delete
                                        </button>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                        <div class="d-flex justify-content-between align-items-center p-2">
                            <router-link class="btn btn-sm btn-outline-danger" :to="`/admin/new_question/${extractQuizId(key)}`">
                                + Question
                            </router-link>
                            <button class="btn btn-sm btn-outline-dark" @click="deleteQuiz(extractQuizId(key))">
                                Delete Quiz
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <div class="text-center mt-4">
            <router-link to="/admin/new_quiz" class="btn btn-success">
                + New Quiz
            </router-link>
        </div>
    </div>
</template>


<style scoped>
table {
    font-size: 0.9rem;
}
.card-header {
    background-color: #f5faff;
}
</style>
