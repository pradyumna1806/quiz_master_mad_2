<template>
    <nav class="navbar navbar-expand-lg navbar-light navbar-user">
        <div class="container-fluid">
            <a class="navbar-brand me-4" href="#">
                <img src="https://placehold.co/40x40/007bff/ffffff?text=</>" alt="Quiz Master Logo" class="rounded-circle">
                <span class="ms-2 fw-bold text-black d-none d-sm-inline">QuizMaster</span>
            </a>

            <div class="d-flex w-100 justify-content-between align-items-center flex-wrap">
                <ul class="navbar-nav d-flex flex-row me-auto mb-2 mb-lg-0">
                    <li class="nav-item me-3">
                        <router-link class="nav-link" style="color : #000080" to="/dashboard">Home</router-link>
                    </li>
                    <li class="nav-item me-3">
                        <router-link class="nav-link" style="color : #000080" to="/user/scores">Scores</router-link>
                    </li>
                    <li class="nav-item me-3">
                        <router-link class="nav-link" style="color : #000080" to="/user/summary">Summary</router-link>
                    </li>
                    <li class="nav-item me-3">
                        <router-link class="nav-link" style="color : #000080" to="/user/search">Search</router-link>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" style="color : #000080" href="#" @click="logout">Logout</a>
                    </li>
                </ul>
                <form class="d-flex mx-auto mx-lg-0 mb-2 mb-lg-0">
                    <input class="form-control me-2" type="search" placeholder="Search" aria-label="Search">
                    <button class="btn btn-outline-navy" type="submit">Search</button>
                </form>
                <span class="navbar-text ms-lg-auto text-navy fw-bold"></span>
            </div>
        </div>
    </nav>
</template>

<script>
export default {
    props: ['name'],
    methods: {
        logout() {
            localStorage.clear();
            window.location.replace("/login");
        }
    }
}
</script>

<style scoped>
.navbar-user {
    background-color: #b3daf0;
    padding: 0.75rem 1.5rem;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.08);
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 1030;
    margin: 0;
    border-radius: 0;
}

.navbar-user .nav-link {
    color: #007bff;
    font-weight: 500;
    padding: 0.5rem 1rem;
    border-radius: 0.5rem;
    transition: background-color 0.2s ease;
}

.navbar-user .nav-link:hover {
    background-color: #cce5ff;
}

.navbar-user .form-control {
    border-radius: 0.5rem;
    border: 1px solid #ced4da;
}

.navbar-brand img {
    vertical-align: middle;
}

.btn-outline-navy {
    color: #000080;
    border-color: #000080;
}

.btn-outline-navy:hover {
    background-color: #000080;
    color: white;
}
</style>
