<script>
import axios from "axios";

export default {
    data() {
        return {
            token: "",
            role: "",
            userData: "",
            subjects: [],
            error: ""
        };
    },
    mounted() {
        this.loadToken();
        this.loadUser();
    },
    methods: {
        loadToken() {
            this.token = localStorage.getItem("token") || "";
        },
        loadUser() {
            axios.get("http://127.0.0.1:5000/api/dashboard", {
                headers: {
                    Authorization: `Bearer ${this.token}`
                }
            })
            .then(res => {
                this.role = res.data.role;
                if (res.data.role === "user") {
                    this.userData = res.data.user_details;
                    this.subjects = res.data.subjects;
                } else if (res.data.role === "admin") {
                    delete res.data.role;
                    this.subjects = res.data;
                }
            })
            .catch(err => {
                this.error = err?.response?.data?.message || "Error loading user";
            });
        },
        async deleteChapter(chapterName) {
            if (!confirm("Are you sure you want to delete this chapter?")) return;

            try {
                const token = localStorage.getItem("token");
                const response = await axios.delete(
                    `http://127.0.0.1:5000/api/delete_chapter/${encodeURIComponent(chapterName)}`,
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                this.message = response.data.message;
                this.error = "";
                this.loadUser();
            } catch (error) {
                this.error = error.response?.data?.message || "Error deleting chapter.";
            }
        },
        async deleteSubject(subjectId) {
            if (!confirm("Are you sure you want to delete this subject and all related chapters?")) return;

            try {
                const token = localStorage.getItem("token");
                const response = await axios.delete(
                    `http://127.0.0.1:5000/api/delete_subject/${subjectId}`,
                    {
                        headers: {
                            Authorization: `Bearer ${token}`
                        }
                    }
                );
                this.message = response.data.message;
                this.error = "";
                this.loadUser();
            } catch (error) {
                this.error = error.response?.data?.message || "Error deleting subject.";
            }
        }

    }
};
</script>

<template>
    <div v-if="token" class="dashboard-wrapper">
        <div class="dashboard-content">
            <div v-if="role === 'user'">
                <div class="page-header text-center">
                    <h2 class="fw-bold mb-0">Welcome, {{ userData.name }}</h2>
                </div>

                <div class="container my-4">
                    <div class="row g-4 justify-content-center">
                        <div
                            v-for="subject in subjects"
                            :key="subject.subject_id"
                            class="col-sm-6 col-md-4 col-lg-3"
                        >
                            <div class="card subject-card h-100">
                                <div class="card-header">{{ subject.name }}</div>
                                <div class="card-body">
                                    <p class="card-text">{{ subject.description }}</p>
                                    <router-link :to="`user/quizzes/${subject.subject_id}`" class="btn btn-view-quizzes">
                                        View Quizzes
                                    </router-link>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div v-else-if="role == 'admin'">
                <div class="container my-4">
                    <div class="row g-4">
                        <div
                            class="col-md-6"
                            v-for="(subjectData, subjectName) in subjects"
                            :key="subjectName"
                        >
                            <div class="card subject-card h-100">
                                <div class="card-header">{{ subjectName }}</div>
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
                                            <tr v-for="chapter in subjectData.chapters" :key="chapter.chapter_id">
                                                <td>{{ chapter.chapter_name }}</td>
                                                <td>{{ chapter.no_of_quizzes }}</td>
                                                <td>
                                                    <router-link :to="`/admin/edit_chapter/${encodeURIComponent(chapter.chapter_name)}`" class="btn btn-sm btn-outline-primary btn-action me-2">
                                                        Edit
                                                    </router-link>

                                                    <button v-on:click="deleteChapter(chapter.chapter_name)" class="btn btn-sm btn-outline-danger btn-action">
                                                        Delete
                                                    </button>
                                                </td>
                                            </tr>
                                        </tbody>
                                    </table>
                                </div>
                                <div class="card-footer d-flex justify-content-between align-items-center">
                                    <button @click="deleteSubject(subjectData.subject_id)" class="btn btn-sm btn-outline-danger">
                                        Delete Subject
                                    </button>

                                    <router-link :to="`/admin/new_chapter/${subjectData.subject_id}`" class="btn btn-add-chapter">
                                        + Chapter
                                    </router-link>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="d-flex justify-content-center my-5">
                        <router-link to="/admin/new_subject" class="btn btn-add-subject">
                            +
                        </router-link>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div v-else>
        <h1>Please Login</h1>
    </div>
</template>

<style>
body {
    background-color: #f8f9fa;
    font-family: 'Inter', sans-serif;
}

.dashboard-wrapper {
    width: 100%;
    display: flex;
    flex-direction: column;
}

.dashboard-content {
    padding: 2rem 3rem;
    width: 100%;
}

.page-header {
    background-color: #e9ecef;
    padding: 2rem 0;
    border-bottom: 1px solid #dee2e6;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    margin-bottom: 3rem;
}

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
    border-top-left-radius: calc(1rem - 1px);
    border-top-right-radius: calc(1rem - 1px);
    border-bottom: none;
}

.subject-card .card-body {
    padding: 2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 180px;
}

.subject-card .card-text {
    color: #495057;
    margin-bottom: 1.5rem;
    flex-grow: 1;
}

.btn-view-quizzes {
    background-color: firebrick;
    border-color: firebrick;
    color: white;
    border-radius: 0.75rem;
    font-weight: 600;
    padding: 0.75rem 1.5rem;
    transition: background-color 0.2s ease, transform 0.2s ease;
    width: 100%;
}

.btn-view-quizzes:hover {
    background-color: darkred;
    border-color: darkred;
    transform: translateY(-2px);
    color: white;
}

.footer-text {
    font-size: 0.9rem;
    color: #6c757d;
    margin-top: 5rem;
    padding-bottom: 2rem;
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
    transition: background-color 0.2s ease;
}

.btn-add-chapter:hover {
    background-color: darkred;
    border-color: darkred;
    color: white;
}

.btn-add-subject {
    background-color: #28a745;
    border-color: #28a745;
    color: white;
    border-radius: 50%;
    width: 60px;
    height: 60px;
    font-size: 2rem;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-add-subject:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
    background-color: #218838;
    border-color: #1e7e34;
    color: white;
}
</style>
