<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            quiz: {},
            error: ""
        };
    },
    mounted() {
        this.loadToken();
        this.loadQuiz();
    },
    methods: {
        loadToken() {
            this.token = localStorage.getItem("token");
        },
        loadQuiz() {
            const quiz_id = this.$route.params.quiz_id;
            axios
                .get(`http://127.0.0.1:5000/api/view_quiz/${quiz_id}`, {
                    headers: {
                        "Content-Type": "application/json",
                        Authorization: `Bearer ${this.token}`
                    }
                })
                .then((res) => {
                    this.quiz = res.data;
                })
                .catch((err) => {
                    this.error = err?.response?.data?.message || "Error loading quiz";
                });
        }
    }
};
</script>


<template>
    <div class="quiz-container">
        <div class="quiz-row">
            <div class="quiz-label">ID :</div>
            <div class="quiz-input">{{ quiz["quiz_id"] }}</div>
        </div>
        <div class="quiz-row">
            <div class="quiz-label">Subject :</div>
            <div class="quiz-input">{{ quiz["subject_name"] }}</div>
        </div>
        <div class="quiz-row">
            <div class="quiz-label">Chapter :</div>
            <div class="quiz-input">{{ quiz["chapter_name"] }}</div>
        </div>
        <div class="quiz-row">
            <div class="quiz-label">Number of Questions :</div>
            <div class="quiz-input">{{ quiz["no_of_questions"] }}</div>
        </div>
        <div class="quiz-row">
            <div class="quiz-label">Scheduled Date :</div>
            <div class="quiz-input">{{ quiz["date"] }}</div>
        </div>
        <div class="quiz-row">
            <div class="quiz-label">Duration(hh:mm) :</div>
            <div class="quiz-input">{{ quiz["duration"] }}</div>
        </div>
        <div class="button-row">
            <button class="btn btn-primary" @click="$router.back()">Close</button>
        </div>
    </div>
</template>


<style scoped>
.quiz-container {
    width: 400px;
    margin: 60px auto;
    background: white;
    border: 2px solid #2b6cb0;
    border-radius: 16px;
    padding: 24px;
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    box-shadow: 4px 4px 0 rgba(0, 0, 0, 0.15);
}

.quiz-row {
    display: flex;
    justify-content: space-between;
    margin-bottom: 14px;
}

.quiz-label {
    color: #1e3a8a;
    font-weight: 600;
    font-size: 16px;
    flex: 1.1;
}

.quiz-input {
    background: #e6f7ff;
    border: 2px solid #1e3a8a;
    border-radius: 8px;
    padding: 4px 12px;
    font-size: 15px;
    font-weight: bold;
    color: #1b5e20;
    flex: 1;
    text-align: center;
}

.button-row {
    text-align: center;
    margin-top: 20px;
}

.btn-close {
    background-color: #add8ff;
    color: #003366;
    border: none;
    padding: 8px 24px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 15px;
    cursor: pointer;
    box-shadow: 2px 2px 0 rgba(0, 0, 0, 0.1);
}

.btn-close:hover {
    background-color: #007bff;
    color: white;
}
</style>