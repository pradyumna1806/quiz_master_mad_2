<script>
import axios from "axios";

export default {
    data() {
        return {
            name: "",
            description: "",
            error: "",
            message: "",
            chapterName: ""
        };
    },
    mounted() {
        this.chapterName = this.$route.params.chapter_name;
        this.loadChapter();
    },
    methods: {
        async loadChapter() {
            try {
                const token = localStorage.getItem("token");
                const response = await axios.get(
                    `http://127.0.0.1:5000/api/edit_chapter/${encodeURIComponent(this.chapterName)}`,
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                this.name = response.data.name;
                this.description = response.data.description;
            } catch (error) {
                this.error = error.response?.data?.message || "Error loading chapter.";
            }
        },
        async saveChapter() {
            try {
                const token = localStorage.getItem("token");
                const response = await axios.put(
                    `http://127.0.0.1:5000/api/edit_chapter/${encodeURIComponent(this.chapterName)}`,
                    {
                        name: this.name,
                        description: this.description
                    },
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                this.message = response.data.message;
                this.error = "";
                this.$router.push("/dashboard");
            } catch (error) {
                this.error = error.response?.data?.message || "Error saving chapter.";
            }
        },
        cancel() {
            this.$router.push("/dashboard");
        }
    }
};
</script>

<template>
    <div class="container my-5">
        <div class="card">
            <div class="card-header bg-primary text-white">Edit Chapter</div>
            <div class="card-body">
                <div v-if="message" class="alert alert-success">{{ message }}</div>
                <div v-if="error" class="alert alert-danger">{{ error }}</div>

                <div class="mb-3">
                    <label for="name" class="form-label">Chapter Name</label>
                    <input
                        type="text"
                        id="name"
                        v-model="name"
                        class="form-control"
                        placeholder="Enter chapter name"
                    />
                </div>

                <div class="mb-3">
                    <label for="description" class="form-label">Description</label>
                    <textarea
                        id="description"
                        v-model="description"
                        class="form-control"
                        rows="4"
                        placeholder="Enter chapter description"
                    ></textarea>
                </div>

                <button v-on:click="saveChapter" class="btn btn-success me-2">Save</button>
                <button v-on:click="cancel" class="btn btn-secondary">Cancel</button>
            </div>
        </div>
    </div>
</template>

<style scoped>
body {
    overflow: hidden;
}
</style>
