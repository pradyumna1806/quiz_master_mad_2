<script>
import axios from "axios";
import Chart from "chart.js/auto";

export default {
    data() {
        return {
            token: "",
            summaryData: [],
        };
    },
    mounted() {
        this.token = localStorage.getItem("token") || "";
        this.fetchSummaryData();
        document.body.style.overflow = "hidden";
    },
    methods: {
        fetchSummaryData() {
            axios.get("http://127.0.0.1:5000/api/user_summary", {
                headers: {
                    Authorization: `Bearer ${this.token}`
                }
            }).then((res) => {
                this.summaryData = res.data;
                this.renderCharts();
            }).catch((err) => {
                console.error("Error loading summary data", err);
            });
        },
        renderCharts() {
            const subjectData = this.summaryData[0];
            const monthData = this.summaryData[1];

            const subjectLabels = Object.keys(subjectData);
            const subjectCounts = Object.values(subjectData);

            const monthLabels = Object.keys(monthData).map(m => String(m).padStart(2, '0'));
            const monthCounts = Object.values(monthData);

            const subjectChartCtx = document.getElementById("subjectChart").getContext("2d");
            new Chart(subjectChartCtx, {
                type: "bar",
                data: {
                    labels: subjectLabels,
                    datasets: [{
                        label: "Number of Quizzes",
                        data: subjectCounts,
                        backgroundColor: ["#ADD8E6", "#4CAF50", "#FFC0CB"]
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            display: false
                        },
                        title: {
                            display: true,
                            text: "Subject wise no. of quizzes"
                        }
                    }
                }
            });

            const monthChartCtx = document.getElementById("monthChart").getContext("2d");
            new Chart(monthChartCtx, {
                type: "pie",
                data: {
                    labels: monthLabels,
                    datasets: [{
                        label: "Quizzes Attempted",
                        data: monthCounts,
                        backgroundColor: ["#FFC0CB", "#FF9999", "#FF6666", "#FF3333"]
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        title: {
                            display: true,
                            text: "Month wise no. of quizzes attempted"
                        }
                    }
                }
            });
        }
    }
};
</script>

<template>
    <br>
    <br>
    <div>
        <div class="container py-3">
            <h2 class="mb-4 text-center">Summary Charts</h2>
            <div class="row">
                <div class="col-md-6 d-flex justify-content-center align-items-center">
                    <canvas id="subjectChart" class="chart-canvas"></canvas>
                </div>
                <div class="col-md-6 d-flex justify-content-center align-items-center">
                    <canvas id="monthChart" class="chart-canvas"></canvas>
                </div>
            </div>
        </div>
    </div>
</template>

<style scoped>
.chart-canvas {
    max-width: 90%;
    max-height: 300px;
}
</style>
