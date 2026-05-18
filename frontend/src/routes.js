import { createWebHistory, createRouter } from "vue-router";
import Content from "./components/Content.vue";
import LoginPage from "./components/LoginPage.vue";
import RegisterPage from "./components/RegisterPage.vue";
import Dashboard from "./components/Dashboard.vue";
import UserQuizzes from "./components/UserQuizzes.vue";
import UserViewQuiz from "./components/UserViewQuiz.vue";
import UserAttemptQuiz from "./components/UserAttemptQuiz.vue";
import UserScores from "./components/UserScores.vue";
import UserSummary from "./components/UserSummary.vue";
import UserSearch from "./components/UserSearch.vue";
import AdminNewChapter from "./components/AdminNewChapter.vue";
import AdminChapterEdit from "./components/AdminChapterEdit.vue";
import AdminNewSubject from "./components/AdminNewSubject.vue";
import AdminNewQuiz from "./components/AdminNewQuiz.vue";
import AdminNewQuestion from "./components/AdminNewQuestion.vue";
import AdminQuizzes from "./components/AdminQuizzes.vue";
import AdminSearch from "./components/AdminSearch.vue";
import AdminSummary from "./components/AdminSummary.vue";
import AdminEditQuestion from "./components/AdminEditQuestion.vue";

const routes = [
    { path: "/", component: Content },
    { path: "/login", component: LoginPage },
    { path: "/user/register", component: RegisterPage },
    { path: "/dashboard", component: Dashboard },
    { path: "/user/quizzes/:subject_id", component: UserQuizzes },
    { path: "/user/view_quiz/:quiz_id", component: UserViewQuiz },
    { path: "/user/attempt_quiz/:quiz_id", component: UserAttemptQuiz },
    { path: "/user/scores", component: UserScores },
    { path: "/user/summary", component: UserSummary },
    { path: "/user/search", component: UserSearch },
    { path: "/admin/new_subject", component: AdminNewSubject },
    { path: "/admin/new_chapter/:subject_id", component: AdminNewChapter },
    { path : "/admin/edit_chapter/:chapter_name", component : AdminChapterEdit },
    { path: "/admin/new_quiz", component: AdminNewQuiz },
    { path: "/admin/new_question/:quiz_id", component: AdminNewQuestion },
    { path : "/admin/edit_question/:question_id", component : AdminEditQuestion },
    { path: "/admin/quizzes", component: AdminQuizzes },
    { path: "/admin/search", component: AdminSearch },
    { path: "/admin/summary", component: AdminSummary }
];

export const router = createRouter({
    history: createWebHistory(),
    routes
});
