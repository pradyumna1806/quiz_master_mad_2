<script>
import axios from "axios";
import { Chart, BarElement, BarController, CategoryScale, LinearScale, Tooltip, Legend, ArcElement, PieController } from "chart.js";

Chart.register(BarElement, BarController, CategoryScale, LinearScale, Tooltip, Legend, ArcElement, PieController);

export default {
    data() {
        return {
            token: "",
            topScores: {},
            attempts: {},
        };
    },
    mounted() {
        this.token = localStorage.getItem("token") || "";
        this.fetchSummary();
    },
    methods: {
        fetchSummary() {
            axios.get("http://127.0.0.1:5000/api/admin_summary", {
                headers: {
                    Authorization: `Bearer ${this.token}`
                }
            }).then(response => {
                this.topScores = response.data.subject_top_scores;
                this.attempts = response.data.subject_attempts;
                this.renderBarChart();
                this.renderPieChart();
            });
        },
        renderBarChart() {
            const ctx = document.getElementById("barChart").getContext("2d");
            new Chart(ctx, {
                type: "bar",
                data: {
                    labels: Object.keys(this.topScores),
                    datasets: [{
                        label: "Top Scores",
                        data: Object.values(this.topScores),
                        backgroundColor: ["#add8e6", "#f08080", "#90ee90", "#ffd700", "#ffb6c1"]
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            display: false
                        },
                        tooltip: {
                            callbacks: {
                                label: context => `Score: ${context.raw}`
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            });
        },
        renderPieChart() {
            const ctx = document.getElementById("pieChart").getContext("2d");
            new Chart(ctx, {
                type: "pie",
                data: {
                    labels: Object.keys(this.attempts),
                    datasets: [{
                        label: "User Attempts",
                        data: Object.values(this.attempts),
                        backgroundColor: ["#ff9999", "#66b3ff", "#99ff99", "#ffcc99"]
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            position: "right"
                        }
                    }
                }
            });
        }
    }
};
</script>

<template>
    <div class="container my-5">
        <h3 class="mb-4 text-center">Admin Summary</h3>
        <div class="row">
            <div class="col-md-6">
                <canvas id="barChart"></canvas>
                <p class="text-center mt-3">Subject wise top scores</p>
            </div>
            <div class="col-md-6 d-flex flex-column align-items-center">
                <canvas id="pieChart" style="max-width: 300px;"></canvas>
                <p class="text-center mt-3">Subject wise user attempts</p>
            </div>
        </div>
    </div>
</template>

<style scoped>
canvas {
    width: 100% !important;
    height: auto !important;
}
</style>
