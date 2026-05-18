<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            userData: {},
            subjects: [],
            quizzes: [],
            selectedSubjectId: "",
            selectedSubjectName: "",
            chapters: [],
            selectedChapter: "",
            subjectSearchResults: [],
            chapterSearchResults: [],
            error: ""
        };
    },
    mounted() {
        this.token = localStorage.getItem("token") || "";
        this.loadDashboard();
    },
    methods: {
        async loadDashboard() {
            try {
                const response = await axios.get("http://127.0.0.1:5000/api/dashboard", {
                    headers: { Authorization: `Bearer ${this.token}` }
                });
                this.userData = response.data.user_details;
                this.subjects = response.data.subjects;
            } catch (err) {
                this.error = err?.response?.data?.message || "Error loading data.";
            }
        },
        async onSubjectChange() {
            this.selectedChapter = "";
            this.subjectSearchResults = [];
            this.chapterSearchResults = [];
            const selected = this.subjects.find(s => s.subject_id === this.selectedSubjectId);
            if (selected) {
                this.selectedSubjectName = selected.name;
                this.subjectSearchResults = [selected];
                const quizResponse = await axios.get(`http://127.0.0.1:5000/api/user_quizzes/${this.selectedSubjectId}`, {
                    headers: { Authorization: `Bearer ${this.token}` }
                });
                this.quizzes = quizResponse.data.quizzes;
                this.chapters = [...new Set(this.quizzes.map(q => q.chapter_name))];
            }
        },
        onChapterChange() {
            if (!this.selectedChapter) {
                this.chapterSearchResults = [];
                return;
            }
            this.chapterSearchResults = this.quizzes.filter(q => q.chapter_name === this.selectedChapter);
        }
    }
};
</script>

<template>
    <div class="container my-5">
        <div class="mb-4">
            <label class="form-label fw-bold">Select Subject</label>
            <select v-model="selectedSubjectId" @change="onSubjectChange" class="form-select">
                <option disabled value="">-- Choose Subject --</option>
                <option v-for="s in subjects" :key="s.subject_id" :value="s.subject_id">
                    {{ s.name }}
                </option>
            </select>
        </div>

        <div v-if="chapters.length > 0" class="mb-4">
            <label class="form-label fw-bold">Select Chapter</label>
            <select v-model="selectedChapter" @change="onChapterChange" class="form-select">
                <option disabled value="">-- Choose Chapter --</option>
                <option v-for="c in chapters" :key="c">{{ c }}</option>
            </select>
        </div>

        <div v-if="subjectSearchResults.length > 0 && !selectedChapter">
            <div class="row g-4">
                <div class="col-sm-6 col-md-4 col-lg-3" v-for="subject in subjectSearchResults" :key="subject.subject_id">
                    <div class="card subject-card h-100">
                        <div class="card-header">{{ subject.name }}</div>
                        <div class="card-body">
                            <p class="card-text">{{ subject.description }}</p>
                            <router-link :to="`/user/quizzes/${subject.subject_id}`" class="btn btn-view-quizzes">View Quizzes</router-link>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="chapterSearchResults.length > 0">
            <div class="card quiz-table-card">
                <div class="card-header">Quizzes in Chapter: {{ selectedChapter }}</div>
                <div class="card-body p-0">
                    <table class="table table-hover table-responsive">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Chapter</th>
                                <th>Questions</th>
                                <th>Date</th>
                                <th>Duration</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="quiz in chapterSearchResults" :key="quiz.quiz_id">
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

        <div v-if="error" class="alert alert-danger mt-4">{{ error }}</div>
    </div>
</template>

<style scoped>
.subject-card {
    border-radius: 1rem;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
    border: none;
}

.subject-card .card-header {
    background-color: #007bff;
    color: white;
    font-weight: 600;
    font-size: 1.25rem;
    padding: 1rem 1.5rem;
}

.subject-card .card-body {
    padding: 1.5rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.btn-view-quizzes {
    background-color: firebrick;
    color: white;
    border-radius: 0.75rem;
    font-weight: 600;
    padding: 0.5rem 1rem;
    transition: 0.2s ease;
}

.btn-view-quizzes:hover {
    background-color: darkred;
}

.quiz-table-card {
    margin-top: 2rem;
    border-radius: 1rem;
    box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.08);
    border: none;
    overflow: hidden;
}

.quiz-table-card .card-header {
    background-color: #007bff;
    color: white;
    font-weight: 600;
    font-size: 1.25rem;
    padding: 1.25rem;
    text-align: center;
}
</style>
