
<script lang="js" setup>
import router from '@/router';

// Uncomment this when Store/user is done
// function profileClicked() {
//     console.log("The profile button has been clicked");

//     if (userStore.isLoggedIn) {
//         router.push({ name: 'profile' });
//     }
//     else {
//         router.push({ name: 'login' });
//     }
// }

function profileClicked() {
    router.push({ name: 'profile' })
}

</script>


<template>
    <div class="header">
        <div class="inner">
            <RouterLink :to="{ name: 'home' }" class="logo">
                <h1>iLaunch</h1>
            </RouterLink>
        </div>

        <div class="profile">
            <button class="profile__button" @click="profileClicked()">
                <i class="pi pi-user"></i>
            </button>
        </div>
    </div>

</template>


<style lang="css">

.header {
    width: 100%;
    height: 90px;

    background: #f6f3ee;

    border-bottom: 1px solid #e8e1d8;

    display: flex;
    align-items: center;
    justify-content: center;

    position: relative;

    z-index: 1000;
}

.logo {
    text-decoration: none;

    position: absolute;
    left: 50%;
    top: 50%;

    transform: translate(-50%, -50%);

    display: flex;
    align-items: center;
    justify-content: center;
}

.logo h1 {
    margin: 0;

    font-size: 2rem;
    font-weight: 300;

    letter-spacing: 4px;
    text-transform: uppercase;

    color: #1d1d1d;

    line-height: 1;

    transition: opacity 0.25s ease;
}

.logo:hover h1 {
    opacity: 0.7;
}

.profile {
    position: absolute;
    right: 3rem;

    display: flex;
    align-items: center;
    justify-content: center;
}

.profile__button {
    width: 44px;
    height: 44px;

    border: none;

    background: transparent;

    color: #4f4a45;

    display: flex;
    align-items: center;
    justify-content: center;

    cursor: pointer;

    transition: all 0.25s ease;
}

.profile__button:hover {
    color: #1d1d1d;
    transform: translateY(-1px);
}

.profile__button:active {
    transform: scale(0.96);
}

.profile__button i {
    font-size: 1.15rem;
}

@media (max-width: 768px) {
    .header {
        height: 80px;
    }

    .logo h1 {
        font-size: 1.6rem;
        letter-spacing: 3px;
    }

    .profile {
        right: 1.5rem;
    }
}

</style>