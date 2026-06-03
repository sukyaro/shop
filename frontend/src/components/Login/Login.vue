
<script setup lang="js">
import router from "@/router";
import { ref } from "vue";
import { GoogleLogin } from "vue3-google-login";
import api from '@/api';


const email = ref("");
const password = ref("");

const emailError = ref("");
const passwordError = ref("");
const apiError = ref("");


function validate() {
    emailError.value = "";
    passwordError.value = "";
    apiError.value = "";

    let valid = true;

    if (!email.value.trim()) {
        emailError.value = "Please enter your email";
        valid = false;
    }

    if (!password.value.trim()) {
        passwordError.value = "Please enter your password";
        valid = false;
    }

    return valid;
}

async function loginUser() {
    console.log("Logging the user in");
    if (!validate()) {
        return;
    }

    try {
        const result = await api.post("/authentication/login", {
            email: email.value,
            password: password.value
        })
        console.log(result.data);
        console.log(result.status);
        console.log("The user is getting logged in");
        localStorage.setItem('token', result.data.token);
		localStorage.setItem('refresh_token', result.data.refresh_token);
		localStorage.setItem('userID', String(result.data.id));
        console.log("You arr succesfully logged in");
        router.push({ name: 'profile' })
    }
    catch (err) {
        console.log("STATUS:", err.response?.status);
        console.log("DATA:", err.response?.data);

        apiError.value = "Unable to Log in";
    }
}

async function googleLogin(response) {
    console.log("Google login response:", response);

    try {
        const result = await api.post(
            'http://localhost:8000/authentication/google',
            {
                token: response.credential
            }
        )
        console.log(result.data)
        localStorage.setItem('token', result.data.token);
		localStorage.setItem('refresh_token', result.data.refresh_token);
		localStorage.setItem('userID', String(result.data.id));
        console.log("You arr succesfully logged in");
        router.push({ name: 'profile' })
    }
    catch (err) {
        apiError.value = "There was a problem logging you in through Google";
        console.log("There was an error with logging in through google: ", err);
    }
}
</script>



<template>
    <div class="content">
        <div class="box">
            <h1 class="loginLogo">Login</h1>
            <p>Your email</p>
            <input class="username__input" v-model="email" name="username" :class="{ invalid: emailError }"> 
            <p v-if="emailError" class="errorMessage">
                {{ emailError }}
            </p>

            <p>Your Password</p>
            <input class="password_input" type="password" v-model="password" name="password" :class="{ invalid: passwordError }"> 
            <p v-if="passwordError" class="errorMessage">
                {{ passwordError }}
            </p>

            <div v-if="apiError" class="apiError">
                {{ apiError }}
            </div>

            <button class="submitButton" @click="loginUser()">
                Login
            </button>

            <i class="notRegistered" @click="router.push({ name: 'register' })">
                Don't have an account yet?
            </i>

            <div class="divider">
                <span>or continue with</span>
            </div>

            <GoogleLogin :callback="googleLogin" />

        </div>
    </div>
</template>


<style lang="css" scoped>

.content {
    width: 100%;
    min-height: calc(100vh - 72px);

    display: flex;
    align-items: center;
    justify-content: center;

    padding: 3rem;

    background: #f6f3ee;
    box-sizing: border-box;
}

.box {
    width: 100%;
    max-width: 440px;

    background: #ffffff;

    padding: 3rem;

    border: 1px solid #e8e1d8;
    border-radius: 0;

    display: flex;
    flex-direction: column;

    box-sizing: border-box;
}

.loginLogo {
    margin: 0 0 2.5rem 0;

    text-align: center;

    font-size: 2.3rem;
    font-weight: 300;
    letter-spacing: 3px;
    text-transform: uppercase;

    color: #1d1d1d;
}

.box p {
    margin: 0 0 0.6rem 0;

    font-size: 0.85rem;
    font-weight: 500;
    letter-spacing: 1px;
    text-transform: uppercase;

    color: #6e675f;
}

.username__input,
.password_input {
    width: 100%;

    padding: 1rem 0;

    border: none;
    border-bottom: 1px solid #d9d0c5;
    border-radius: 0;

    background: transparent;

    color: #1d1d1d;

    font-size: 1rem;

    outline: none;

    transition: all 0.25s ease;

    margin-bottom: 1rem;

    box-sizing: border-box;
}

.username__input::placeholder,
.password_input::placeholder {
    color: #aaa39b;
}

.username__input:focus,
.password_input:focus {
    border-bottom-color: #8c7761;
}

.submitButton {
    width: 100%;

    margin-top: 1rem;
    padding: 1rem;

    border: 1px solid #1d1d1d;

    background: #1d1d1d;
    color: white;

    font-size: 0.9rem;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;

    cursor: pointer;

    transition: all 0.25s ease;
}

.submitButton:hover {
    background: transparent;
    color: #1d1d1d;
}

.submitButton:active {
    transform: scale(0.99);
}

.notRegistered {
    margin-top: 1.5rem;

    text-align: center;

    font-style: normal;
    font-size: 0.9rem;

    color: #7d746b;

    cursor: pointer;

    transition: color 0.25s ease;
}

.notRegistered:hover {
    color: #1d1d1d;
}

.divider {
    position: relative;

    margin: 2rem 0;

    text-align: center;
}

.divider::before {
    content: "";

    position: absolute;
    left: 0;
    right: 0;
    top: 50%;

    height: 1px;

    background: #e8e1d8;
}

.divider span {
    position: relative;

    padding: 0 1rem;

    background: white;

    color: #8a8178;

    font-size: 0.8rem;
    letter-spacing: 1px;
    text-transform: uppercase;
}

@media (max-width: 500px) {
    .content {
        padding: 1.5rem;
    }

    .box {
        padding: 2rem;
    }

    .loginLogo {
        font-size: 1.9rem;
    }
}

.invalid {
    border-bottom-color: #c94f4f !important;
}

.errorMessage {
    color: #c94f4f !important;
    font-size: 0.8rem !important;
    text-transform: none !important;
    letter-spacing: 0 !important;
    font-weight: 400 !important;

    margin-top: -0.5rem !important;
    margin-bottom: 1.2rem !important;
}

.apiError {
    margin-bottom: 1rem;
    padding: 0.9rem;

    border: 1px solid #e2b5b5;

    background: #faf1f1;

    color: #b44545;

    font-size: 0.85rem;

    text-align: center;
}

</style>