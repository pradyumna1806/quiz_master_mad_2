<script>
import axios from "axios";

export default {
    data() {
        return {
            scores: [],
            token: ""
        };
    },
    mounted() {
        this.token = localStorage.getItem("token");
        this.fetchScores();
    },
    methods: {
        fetchScores() {
            axios
                .get("http://127.0.0.1:5000/api/scores", {
                    headers: {
                        Authorization: `Bearer ${this.token}`
                    }
                })
                .then((response) => {
                    this.scores = response.data;
                })
                .catch((error) => {
                    console.error("Error fetching scores:", error);
                });
        },
        formatDate(datetimeString) {
            const date = new Date(datetimeString);
            const day = date.getDate().toString().padStart(2, "0");
            const month = (date.getMonth() + 1).toString().padStart(2, "0");
            const year = date.getFullYear();
            return `${day}/${month}/${year}`;
        }
    }
};
</script>


<template>
    <div class="container my-5">
        <div class="card">
            <div class="card-header bg-primary text-white">Your Scores</div>
            <div class="card-body p-0">
                <div v-if="scores.length > 0">
                    <div class="table-header">
                        <div class="row-item">Score ID</div>
                        <div class="row-item">Chapter</div>
                        <div class="row-item">No. of Questions</div>
                        <div class="row-item">Date</div>
                        <div class="row-item">Score</div>
                    </div>
                    <div
                        class="table-row"
                        v-for="score in scores"
                        :key="score.score_id"
                    >
                        <div class="row-item">{{ score.score_id }}</div>
                        <div class="row-item">
                            {{ score.chapter_name }} ({{ score.subject_name }})
                        </div>
                        <div class="row-item">{{ score.no_of_questions }}</div>
                        <div class="row-item">
                            {{ formatDate(score.time_stamp_of_attempt) }}
                        </div>
                        <div class="row-item">{{ score.total_score }}/100</div>
                    </div>
                </div>
                <div v-else class="p-3 text-center">No scores available.</div>
            </div>
        </div>
    </div>
</template>

<style scoped>
.card {
    border-radius: 1rem;
    box-shadow: 0 4px 8px rgba(0, 0, 128, 0.2);
    overflow: hidden;
}
.card-header {
    font-size: 1.25rem;
    font-weight: bold;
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
