<script>
import axios from "axios";

export default {
    data() {
        return {
            subjects: [],
            chapters: [],
            subject_id: "",
            chapter_id: "",
            date_of_quiz: "",
            time_duration: "",
            remarks: "",
            message: "",
            error: ""
        };
    },
    mounted() {
        this.loadFormData();
    },
    methods: {
        async loadFormData() {
            const token = localStorage.getItem("token");
            try {
                const response = await axios.get("http://127.0.0.1:5000/api/new_quiz", {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });
                this.subjects = response.data.subjects;
                this.chapters = response.data.chapters;
            } catch (error) {
                this.error = error.response?.data?.message || "Failed to load data.";
            }
        },
        async saveQuiz() {
            const token = localStorage.getItem("token");
            try {
                const response = await axios.post("http://127.0.0.1:5000/api/new_quiz", {
                    subject_id: this.subject_id,
                    chapter_id: this.chapter_id,
                    date_of_quiz: this.date_of_quiz,
                    time_duration: this.time_duration,
                    remarks: this.remarks
                }, {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });
                this.message = response.data.message;
                this.error = "";
                this.clearForm();
            } catch (error) {
                this.error = error.response?.data?.message || "Failed to save quiz.";
                this.message = "";
            }
        },
        clearForm() {
            this.subject_id = "";
            this.chapter_id = "";
            this.date_of_quiz = "";
            this.time_duration = "";
            this.remarks = "";
        },
        cancel() {
            this.$router.back();
        }
    }
};
</script>

<template>
    <div class="container my-4" style="max-width: 720px;">
        <div class="card shadow-sm">
            <div class="card-header bg-primary text-white py-2">Add New Quiz</div>
            <div class="card-body p-3">
                <div class="row g-2 mb-2">
                    <div class="col">
                        <label class="form-label mb-1">Subject</label>
                        <select class="form-select form-select-sm" v-model="subject_id">
                            <option disabled value="">Select Subject</option>
                            <option v-for="s in subjects" :key="s.id" :value="s.id">
                                {{ s.name }}
                            </option>
                        </select>
                    </div>
                    <div class="col">
                        <label class="form-label mb-1">Chapter</label>
                        <select class="form-select form-select-sm" v-model="chapter_id">
                            <option disabled value="">Select Chapter</option>
                            <option
                                v-for="c in chapters.filter(ch => ch.subject_id == subject_id)"
                                :key="c.id"
                                :value="c.id"
                            >
                                {{ c.name }}
                            </option>
                        </select>
                    </div>
                </div>

                <div class="row g-2 mb-2">
                    <div class="col">
                        <label class="form-label mb-1">Date (YYYY-MM-DD)</label>
                        <input type="date" class="form-control form-control-sm" v-model="date_of_quiz" />
                    </div>
                    <div class="col">
                        <label class="form-label mb-1">Duration (HH:MM)</label>
                        <input type="time" class="form-control form-control-sm" v-model="time_duration" />
                    </div>
                </div>

                <div class="mb-2">
                    <label class="form-label mb-1">Remarks</label>
                    <textarea class="form-control form-control-sm" v-model="remarks" rows="2"></textarea>
                </div>

                <div class="d-flex justify-content-between mt-3">
                    <button class="btn btn-success btn-sm px-4" @click="saveQuiz">Save</button>
                    <button class="btn btn-secondary btn-sm px-4" @click="cancel">Cancel</button>
                </div>

                <div class="mt-2 text-success" v-if="message">{{ message }}</div>
                <div class="mt-2 text-danger" v-if="error">{{ error }}</div>
            </div>
        </div>
    </div>
</template>

<style scoped>
textarea {
    resize: none;
}
</style>
