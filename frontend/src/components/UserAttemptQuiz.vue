<template>
    <div class="quiz-container" v-if="!timeUp">
        <header class="quiz-header">
            <div class="question-progress">
                Question <span class="current-question">{{ currentQuestionIndex + 1 }}</span> / <span class="total-questions">{{ totalQuestions }}</span>
            </div>
            <div class="timer">
                Time Left: <span class="time">{{ formattedTime }}</span>
            </div>
        </header>

        <main class="quiz-content">
            <div class="question-statement">
                <p>{{ currentQuestion.question_statement }}</p>
            </div>

            <div class="options-grid">
                <label
                    class="option-card"
                    v-for="(option, index) in options"
                    :key="index"
                >
                    <input
                        type="radio"
                        :name="'question_' + currentQuestion.id"
                        :value="'option' + (index + 1)"
                        v-model="userAnswers[currentQuestion.id]"
                    />
                    <span class="option-text">{{ option }}</span>
                </label>
            </div>
        </main>

        <footer class="quiz-footer">
            <button class="btn btn-save-next" @click="nextQuestion" :disabled="currentQuestionIndex === totalQuestions - 1">
                Save & Next
            </button>
            <button class="btn btn-submit-quiz" @click="submitQuiz">
                Submit Quiz
            </button>
        </footer>
    </div>
    <div v-else class="quiz-container">
        <h2>Time is up! Submitting your quiz...</h2>
    </div>
</template>

<script>
import axios from 'axios';

export default {
    data() {
        return {
            quizId: this.$route.params.quiz_id,
            questions: [],
            currentQuestionIndex: 0,
            timer: null,
            timeLeft: 0,
            userAnswers: {},
            duration: '',
            timeUp: false,
        };
    },
    computed: {
        currentQuestion() {
            return this.questions[this.currentQuestionIndex] || {};
        },
        totalQuestions() {
            return this.questions.length;
        },
        options() {
            return [
                this.currentQuestion.option1,
                this.currentQuestion.option2,
                this.currentQuestion.option3,
                this.currentQuestion.option4,
            ];
        },
        formattedTime() {
            const minutes = Math.floor(this.timeLeft / 60).toString().padStart(2, '0');
            const seconds = (this.timeLeft % 60).toString().padStart(2, '0');
            return `${minutes}:${seconds}`;
        },
    },
    mounted() {
        this.fetchQuiz();
    },
    methods: {
        fetchQuiz() {
            axios
                .get(`http://127.0.0.1:5000/api/attempt_quiz/${this.quizId}`, {
                    headers: {
                        Authorization: `Bearer ${localStorage.getItem('token')}`,
                    },
                })
                .then((res) => {
                    this.questions = res.data.questions;
                    this.duration = res.data.duration;
                    const [hh, mm] = this.duration.split(":").map(Number);
                    this.timeLeft = hh * 3600 + mm * 60;
                    this.startTimer();
                });
        },
        startTimer() {
            this.timer = setInterval(() => {
                if (this.timeLeft > 0) {
                    this.timeLeft--;
                } else {
                    clearInterval(this.timer);
                    this.timeUp = true;
                    this.submitQuiz();
                }
            }, 1000);
        },
        nextQuestion() {
            if (this.currentQuestionIndex < this.totalQuestions - 1) {
                this.currentQuestionIndex++;
            }
        },
        submitQuiz() {
            clearInterval(this.timer);
            axios
                .post(`http://127.0.0.1:5000/api/submit_quiz/${this.quizId}`,
                    { answers: this.userAnswers },
                    {
                        headers: {
                            Authorization: `Bearer ${localStorage.getItem('token')}`,
                        },
                    }
                )
                .then(() => {
                    alert("Quiz submitted successfully!");
                    this.$router.push("/dashboard");
                });
        },
    },
};
</script>

<style scoped>
.quiz-container {
    max-width: 800px;
    margin: 2rem auto;
    padding: 2rem;
    background-color: #ffffff;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    font-family: 'Segoe UI', sans-serif;
}

.quiz-header,
.quiz-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
}

.question-statement {
    margin-bottom: 1.5rem;
    font-size: 1.25rem;
    font-weight: 500;
}

.options-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
}

.option-card {
    background-color: #f8f9fa;
    padding: 1rem;
    border-radius: 8px;
    border: 1px solid #dee2e6;
    cursor: pointer;
    display: flex;
    align-items: center;
    transition: all 0.2s;
}

.option-card:hover {
    background-color: #e2e6ea;
}

.option-card input {
    margin-right: 0.5rem;
}

.btn {
    padding: 0.5rem 1.5rem;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-size: 1rem;
}

.btn-save-next {
    background-color: #0d6efd;
    color: white;
}

.btn-submit-quiz {
    background-color: #198754;
    color: white;
}

.timer {
    font-size: 1.1rem;
    font-weight: bold;
    color: #dc3545;
}

.question-progress {
    font-size: 1.1rem;
}
</style>
