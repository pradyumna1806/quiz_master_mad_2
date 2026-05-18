<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'

import LandingNavBar from './components/LandingNavBar.vue'
import UserNavBar from './components/UserNavBar.vue'
import AdminNavBar from './components/AdminNavBar.vue'
import FootPage from './components/FootPage.vue'

const route = useRoute()

const currentRole = computed(() => localStorage.getItem("role"))
const currentToken = computed(() => localStorage.getItem("token"))
const userName = computed(() => localStorage.getItem("name"))

const showLandingNav = computed(() =>
    ['/', '/login', '/user/register'].includes(route.path)
)

const showUserNav = computed(() =>
    currentToken.value && currentRole.value === 'user'
)

const showAdminNav = computed(() =>
    currentToken.value && currentRole.value === 'admin'
)
</script>

<template>
    <div class="app-container">
        <LandingNavBar v-if="showLandingNav" />
        <UserNavBar v-else-if="showUserNav" :name="userName" />
        <AdminNavBar v-else-if="showAdminNav" />

        <div class="main-content-wrapper">
            <RouterView />
        </div>

        <FootPage />
    </div>
</template>

<style>

html, body {
    height: auto;
    min-height: 100%;
    overflow-y: auto;
    margin: 0;
    padding: 0;
}

.app-container {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    width: 100%;
    background-color: #f8f9fa;
}

.main-content-wrapper {
    flex-grow: 1;
    width: 100%;
}
</style>

