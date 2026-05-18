<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            searchType: "subject",
            subjects: {},
            quizzes: [],
            users: [],
            selectedSubject: "",
            selectedChapter: "",
            selectedUserName: "",
            filteredUser: null,
            error: "",
        };
    },
    computed: {
        selectedSubjectData() {
            return this.subjects[this.selectedSubject] || null;
        },
        filteredQuizzes() {
            return this.quizzes.filter(
                quiz =>
                    quiz.subject_name === this.selectedSubject &&
                    quiz.chapter_name === this.selectedChapter
            );
        }
    },
    mounted() {
        this.token = localStorage.getItem("token") || "";
        this.fetchAdminSearchData();
    },
    methods: {
        async fetchAdminSearchData() {
            try {
                const response = await axios.get("http://127.0.0.1:5000/api/admin_search", {
                    headers: {
                        Authorization: `Bearer ${this.token}`
                    }
                });
                this.subjects = response.data.subjects;
                this.quizzes = response.data.quizzes;
                this.users = response.data.users;
            } catch (error) {
                this.error = error.response?.data?.message || "Failed to load data.";
            }
        },
        searchUser() {
            this.filteredUser = this.users.find(
                user => user.user_name.toLowerCase() === this.selectedUserName.toLowerCase()
            ) || null;
        },
        formatDate(datetimeString) {
            const date = new Date(datetimeString);
            const day = date.getDate().toString().padStart(2, "0");
            const month = (date.getMonth() + 1).toString().padStart(2, "0");
            const year = date.getFullYear();
            return `${day}/${month}/${year}`;
        },
        extractQuizId(quiz) {
            return quiz.quiz_id;
        },
        async deleteQuestion(question_id) {
            if (!confirm("Are you sure you want to delete this question?")) return;
            await axios.delete(`http://127.0.0.1:5000/api/delete_question/${question_id}`, {
                headers: { Authorization: `Bearer ${this.token}` }
            });
            this.fetchAdminSearchData();
        },
        async deleteQuiz(quiz_id) {
            if (!confirm("Are you sure you want to delete this quiz and all its questions?")) return;
            await axios.delete(`http://127.0.0.1:5000/api/delete_quiz/${quiz_id}`, {
                headers: { Authorization: `Bearer ${this.token}` }
            });
            this.fetchAdminSearchData();
        },
        async deleteChapter(chapterName) {
            if (!confirm("Are you sure you want to delete this chapter?")) return;
            await axios.delete(
                `http://127.0.0.1:5000/api/delete_chapter/${encodeURIComponent(chapterName)}`,
                { headers: { Authorization: `Bearer ${this.token}` } }
            );
            this.fetchAdminSearchData();
        },
        async deleteSubject(subjectId) {
            if (!confirm("Are you sure you want to delete this subject and all related chapters?")) return;
            await axios.delete(
                `http://127.0.0.1:5000/api/delete_subject/${subjectId}`,
                { headers: { Authorization: `Bearer ${this.token}` } }
            );
            this.fetchAdminSearchData();
        }
    }
};
</script>

<template>
    <br>
    <br>
    <div class="container my-4">
        <div class="mb-4">
            <label class="form-label fw-bold">Search By</label>
            <select class="form-select" v-model="searchType">
                <option value="subject">Subject</option>
                <option value="user">User</option>
            </select>
        </div>

        <div v-if="searchType === 'subject'">
            <div class="mb-4">
                <label class="form-label fw-bold">Select Subject</label>
                <select class="form-select" v-model="selectedSubject">
                    <option value="" disabled>Select Subject</option>
                    <option v-for="(data, name) in subjects" :key="name" :value="name">{{ name }}</option>
                </select>
            </div>

            <div v-if="selectedSubjectData">
                <div class="row g-4 mb-4">
                    <div class="col-md-6">
                        <div class="card subject-card h-100">
                            <div class="card-header">{{ selectedSubject }}</div>
                            <div class="card-body p-0">
                                <table class="table table-hover mb-0">
                                    <thead>
                                        <tr>
                                            <th scope="col">Chapter name</th>
                                            <th scope="col">No.of Questions</th>
                                            <th scope="col">Action</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr v-for="chapter in selectedSubjectData.chapters" :key="chapter.chapter_id">
                                            <td>{{ chapter.chapter_name }}</td>
                                            <td>{{ chapter.no_of_quizzes }}</td>
                                            <td>
                                                <router-link
                                                    :to="`/admin/edit_chapter/${encodeURIComponent(chapter.chapter_name)}`"
                                                    class="btn btn-sm btn-outline-primary btn-action me-2"
                                                >Edit</router-link>
                                                <button class="btn btn-sm btn-outline-danger btn-action" @click="deleteChapter(chapter.chapter_name)">Delete</button>
                                            </td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                            <div class="card-footer d-flex justify-content-between align-items-center">
                                <button @click="deleteSubject(selectedSubjectData.subject_id)" class="btn btn-sm btn-outline-danger">Delete Subject</button>
                                <router-link :to="`/admin/new_chapter/${selectedSubjectData.subject_id}`" class="btn btn-add-chapter">+ Chapter</router-link>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mb-4">
                    <label class="form-label fw-bold">Select Chapter</label>
                    <select class="form-select" v-model="selectedChapter">
                        <option value="" disabled>Select Chapter</option>
                        <option
                            v-for="chapter in selectedSubjectData.chapters"
                            :key="chapter.chapter_id"
                            :value="chapter.chapter_name"
                        >{{ chapter.chapter_name }}</option>
                    </select>
                </div>
            </div>

            <div v-if="selectedChapter" class="row">
                <div
                    class="col-md-6 mb-4"
                    v-for="quiz in filteredQuizzes"
                    :key="quiz.quiz_id"
                >
                    <div class="card shadow-sm border-primary">
                        <div class="card-header fw-bold">
                            {{ quiz.subject_name }}/{{ quiz.chapter_name }}/{{ quiz.quiz_id }}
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
                                    <tr v-for="(q, index) in quiz.questions" :key="q.question_id">
                                        <td>{{ index + 1 }}</td>
                                        <td>{{ q.question_statement }}</td>
                                        <td>
                                            <router-link
                                                :to="`/admin/edit_question/${q.question_id}`"
                                                class="btn btn-sm btn-outline-primary me-2"
                                            >Edit</router-link>
                                            <button
                                                class="btn btn-sm btn-outline-danger"
                                                @click="deleteQuestion(q.question_id)"
                                            >Delete</button>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                            <div class="d-flex justify-content-between align-items-center p-2">
                                <router-link
                                    class="btn btn-sm btn-outline-danger"
                                    :to="`/admin/new_question/${quiz.quiz_id}`"
                                >+ Question</router-link>
                                <button
                                    class="btn btn-sm btn-outline-dark"
                                    @click="deleteQuiz(quiz.quiz_id)"
                                >Delete Quiz</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div v-else>
            <div class="mb-3">
                <label class="form-label fw-bold">Enter User Name</label>
                <input type="text" class="form-control" v-model="selectedUserName" placeholder="Enter full name" />
                <button class="btn btn-primary mt-2" @click="searchUser">Search</button>
            </div>

            <div v-if="filteredUser">
                <h5>User ID: {{ filteredUser.user_id }}</h5>
                <h5>User Name: {{ filteredUser.user_name }}</h5>
                <div class="card">
                    <div class="card-header bg-primary text-white">User Scores</div>
                    <div class="card-body p-0">
                        <div v-if="filteredUser.scores.length > 0">
                            <div class="table-header">
                                <div class="row-item">Score ID</div>
                                <div class="row-item">Chapter</div>
                                <div class="row-item">No. of Questions</div>
                                <div class="row-item">Date</div>
                                <div class="row-item">Score</div>
                            </div>
                            <div
                                class="table-row"
                                v-for="score in filteredUser.scores"
                                :key="score.score_id"
                            >
                                <div class="row-item">{{ score.score_id }}</div>
                                <div class="row-item">{{ score.chapter_name }} ({{ score.subject_name }})</div>
                                <div class="row-item">{{ score.no_of_questions }}</div>
                                <div class="row-item">{{ formatDate(score.time_stamp_of_attempt) }}</div>
                                <div class="row-item">{{ score.total_score }}/100</div>
                            </div>
                        </div>
                        <div v-else class="p-3 text-center">No scores available.</div>
                    </div>
                </div>
            </div>
            <div v-else class="p-3 text-center">No user found.</div>
        </div>
    </div>
</template>

<style scoped>
.subject-card {
    border-radius: 1rem;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
    transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
    border: none;
}
.subject-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.12);
}
.subject-card .card-header {
    background-color: #007bff;
    color: white;
    font-weight: 600;
    font-size: 1.5rem;
    padding: 1.25rem 1.5rem;
}
.subject-card .table th,
.subject-card .table td {
    vertical-align: middle;
    padding: 0.75rem;
}
.btn-action {
    font-size: 0.875rem;
    padding: 0.375rem 0.75rem;
    border-radius: 0.5rem;
}
.btn-add-chapter {
    background-color: firebrick;
    border-color: firebrick;
    color: white;
    border-radius: 0.75rem;
    font-weight: 600;
}
.btn-add-chapter:hover {
    background-color: darkred;
    border-color: darkred;
}
.table-header,
.table-row {
    display: flex;
    justify-content: space-between;
    padding: 1rem;
    border-bottom: 1px solid #dee2e6;
}
.table-header {
    background-color: #f8f9fa;
    font-weight: bold;
}
.row-item {
    flex: 1;
    text-align: center;
}
</style>
