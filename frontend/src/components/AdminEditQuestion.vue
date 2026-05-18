<script>
import axios from "axios";

export default {
    data() {
        return {
            question_statement: "",
            option1: "",
            option2: "",
            option3: "",
            option4: "",
            correct_option: "",
            message: "",
            error: ""
        };
    },
    mounted() {
        this.fetchQuestion();
    },
    methods: {
        async fetchQuestion() {
            const token = localStorage.getItem("token");
            const question_id = this.$route.params.question_id;

            try {
                const response = await axios.get(
                    `http://127.0.0.1:5000/api/edit_question/${question_id}`,
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                const q = response.data;
                this.question_statement = q.question_statement;
                this.option1 = q.option1;
                this.option2 = q.option2;
                this.option3 = q.option3;
                this.option4 = q.option4;
                this.correct_option = q.correct_option;
            } catch (error) {
                this.error = "Failed to load question.";
            }
        },
        async saveQuestion() {
            const token = localStorage.getItem("token");
            const question_id = this.$route.params.question_id;

            try {
                const response = await axios.put(
                    `http://127.0.0.1:5000/api/edit_question/${question_id}`,
                    {
                        question_statement: this.question_statement,
                        option1: this.option1,
                        option2: this.option2,
                        option3: this.option3,
                        option4: this.option4,
                        correct_option: this.correct_option
                    },
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                this.message = response.data.message;
                this.error = "";
            } catch (error) {
                this.error = error.response?.data?.message || "Error updating question.";
                this.message = "";
            }
        },
        cancel() {
            this.$router.back();
        }
    }
};
</script>

<template>
    <div class="container my-3" style="max-width: 600px;">
        <div class="card shadow-sm">
            <div class="card-header bg-primary text-white py-2 px-3">Edit Question</div>
            <div class="card-body px-3 py-2">
                <div class="mb-2">
                    <label class="form-label mb-1">Question Statement</label>
                    <textarea class="form-control form-control-sm" rows="2" v-model="question_statement"></textarea>
                </div>
                <div class="mb-2">
                    <label class="form-label mb-1">Option 1</label>
                    <input class="form-control form-control-sm" v-model="option1" />
                </div>
                <div class="mb-2">
                    <label class="form-label mb-1">Option 2</label>
                    <input class="form-control form-control-sm" v-model="option2" />
                </div>
                <div class="mb-2">
                    <label class="form-label mb-1">Option 3</label>
                    <input class="form-control form-control-sm" v-model="option3" />
                </div>
                <div class="mb-2">
                    <label class="form-label mb-1">Option 4</label>
                    <input class="form-control form-control-sm" v-model="option4" />
                </div>
                <div class="mb-3">
                    <label class="form-label mb-1">Correct Option</label>
                    <input class="form-control form-control-sm" v-model="correct_option" />
                </div>
                <div class="d-flex justify-content-between mb-2">
                    <button class="btn btn-sm btn-success px-3" v-on:click="saveQuestion">Save</button>
                    <button class="btn btn-sm btn-secondary px-3" v-on:click="cancel">Cancel</button>
                </div>
                <div class="text-success small" v-if="message">{{ message }}</div>
                <div class="text-danger small" v-if="error">{{ error }}</div>
            </div>
        </div>
    </div>
</template>

<style scoped>
textarea {
    resize: none;
}
</style>
