<script setup lang="ts">
import Header from './components/Header/Header.vue';

</script>



<template>
  <Header />
  <router-view />
</template>

<style>

@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600&family=Inter:wght@300;400;500;600&display=swap');

* {
    box-sizing: border-box;
}

html,
body,
#app {
    margin: 0;
    padding: 0;

    min-height: 100vh;

    background: #f6f3ee;
}

body {
    font-family: "Inter", sans-serif;

    color: #1d1d1d;

    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

a {
    color: inherit;
}

button,
input,
textarea,
select {
    font-family: inherit;
}

</style>