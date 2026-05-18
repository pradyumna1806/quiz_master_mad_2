<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            quizzes: [],
            subject: "",
            error: ""
        };
    },
    mounted() {
        this.loadToken();
        this.loadQuizzes();
    },
    methods: {
        loadToken() {
            this.token = localStorage.getItem("token");
        },
        loadQuizzes() {
            const subjectId = this.$route.params.subject_id;
            axios
                .get(`http://127.0.0.1:5000/api/user_quizzes/${subjectId}`, {
                    headers: {
                        "Content-Type": "application/json",
                        Authorization: `Bearer ${this.token}`
                    }
                })
                .then((res) => {
                    this.quizzes = res.data.quizzes;
                    this.subject = res.data.subject;
                })
                .catch((err) => {
                    this.error = err?.response?.data?.message || "Error loading quizzes";
                });
        }
    }
};
</script>

<template>
    <div class="container my-5">
        <div v-if="quizzes.length">
            <div class="card quiz-table-card">
                <div class="card-header">Upcoming Quizzes for {{ subject }}</div>
                <div class="card-body p-0">
                    <table class="table table-hover table-responsive">
                        <thead>
                            <tr>
                                <th scope="col">ID</th>
                                <th scope="col">Chapter</th>
                                <th scope="col">No. of Questions</th>
                                <th scope="col">Date</th>
                                <th scope="col">Duration (hh:mm)</th>
                                <th scope="col">Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="quiz in quizzes" :key="quiz.quiz_id">
                                <td>{{ quiz.quiz_id }}</td>
                                <td>{{ quiz.chapter_name }}</td>
                                <td>{{ quiz.no_of_questions }}</td>
                                <td>{{ quiz.date }}</td>
                                <td>{{ quiz.duration }}</td>
                                <td>
                                    <router-link :to="`/user/view_quiz/${quiz.quiz_id}`" class="btn btn-view me-2">View</router-link>
                                    <router-link :to="`/user/attempt_quiz/${quiz.quiz_id}`" class="btn btn-start">Start</router-link>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <div v-else class="text-center text-muted">
            <p>No quizzes found for this subject.</p>
        </div>
    </div>
</template>

<style>
body {
    background-color: #f8f9fa;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    padding-top: 3rem;
    padding-bottom: 3rem;
    overflow: hidden;
}

.quiz-table-card {
    border-radius: 1rem;
    box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.08);
    border: none;
    overflow: hidden;
}

.quiz-table-card .card-header {
    background-color: #007bff;
    color: white;
    font-weight: 600;
    font-size: 1.5rem;
    padding: 1.25rem 1.5rem;
    border-top-left-radius: calc(1rem - 1px);
    border-top-right-radius: calc(1rem - 1px);
    border-bottom: none;
    text-align: center;
}

.quiz-table-card .table {
    margin-bottom: 0;
}

.quiz-table-card .table thead th {
    background-color: #e0f2f7;
    color: #000080;
    font-weight: 600;
    border-bottom: 2px solid #007bff;
    vertical-align: middle;
    padding: 1rem;
    text-align: center;
}

.quiz-table-card .table tbody td {
    vertical-align: middle;
    padding: 1rem;
    color: #343a40;
    text-align: center;
}

.quiz-table-card .table tbody tr:nth-child(odd) {
    background-color: #f2f7fb;
}

.quiz-table-card .table tbody tr:hover {
    background-color: #e9f5ff;
}

.btn-view {
    background-color: #007bff;
    border-color: #007bff;
    color: white;
    border-radius: 0.5rem;
    font-size: 0.875rem;
    padding: 0.5rem 1rem;
    transition: background-color 0.2s ease, transform 0.2s ease;
}

.btn-view:hover {
    background-color: #0056b3;
    border-color: #0056b3;
    transform: translateY(-1px);
    color: white;
}

.btn-start {
    background-color: #28a745;
    border-color: #28a745;
    color: white;
    border-radius: 0.5rem;
    font-size: 0.875rem;
    padding: 0.5rem 1rem;
    transition: background-color 0.2s ease, transform 0.2s ease;
}

.btn-start:hover {
    background-color: #218838;
    border-color: #218838;
    transform: translateY(-1px);
    color: white;
}

.footer-text {
    font-size: 0.9rem;
    color: #6c757d;
    margin-top: 3rem;
    padding-bottom: 1rem;
}
</style>
