
<script setup lang="js">
import { ref } from "vue";
import api from '@/api';
import router from "@/router";

const name = ref("");
const userName = ref("");
const email = ref("");
const password = ref("");
const confirmPassword = ref("");

const nameError = ref("");
const userNameError = ref("");
const emailError = ref("");
const passwordError = ref("");
const confirmPasswordError = ref("");
const apiError = ref("");


function validate() {
    nameError.value = "";
    userNameError.value = "";
    emailError.value = "";
    passwordError.value = "";
    confirmPasswordError.value = "";
    apiError.value = "";

    let valid = true;

    if (!name.value.trim()) {
        nameError.value = "Please enter your name";
        valid = false;
    }

    if (!userName.value.trim()) {
        userNameError.value = "Please enter your username";
        valid = false;
    }

    if (!email.value.trim()) {
        emailError.value = "Please enter your email";
        valid = false;
    }

    if (!password.value.trim()) {
        passwordError.value = "Please enter your password";
        valid = false;
    }

    if (!confirmPassword.value.trim()) {
        confirmPasswordError.value = "Please enter your password confirmation";
        valid = false;
    }

    return valid;
}


const signUpUser = async () => {
    console.log("The button has been pressed: ")
    if (!validate()) {
        return;
    }

    // if (!name.value || !userName.value || !email.value || !password.value || !confirmPassword.value) {
    //     console.log("You have to fill in all the fields");
    //     return;
    // }

    if (password.value !== confirmPassword.value) {
        console.log("The passwords do not match");
        apiError.value = "The passwords do not match";
        return;
    }

    const nameRegex = /^(?!.*(--|''))[A-Za-z'](?:[A-Za-z' ]|-(?=[A-Za-z]))*[A-Za-z']?$/;
    const emailRegex = /^[A-Za-z0-9]+(\.[A-Za-z0-9]+)*@[A-Za-z0-9]+(\.[A-Za-z0-9]+)*$/;

    if (!nameRegex.test(name.value) || !emailRegex.test(email.value)) {
        console.log("The name or email is not in the valid format");
        apiError.value = "The name or email is not in the valid format";
        return;
    }

    if (password.value.length < 8 || password.value.length > 16) {
        console.log("The passsword should not be shorter than 8 characters or longer than 15 characters");
        apiError.value = "The passsword should not be shorter than 8 characters or longer than 15 characters";
        return;
    }

    try {
        const { data } = await api.post("/authentication/register", {
            username: name.value,
            userNickName: userName.value,
            email: email.value,
            password: password.value
        })

        router.push({ name: 'login' });

    } 
    catch (err) {
        console.log("An error occured while signing you up", err);
        apiError.value = "An error occured while signing you up";
    }

}

</script>


<template>
    <div class="content">
        <div class="box">
            <h1 class="signUpLogo">Sign Up</h1>
            <p>Full Name:</p>
            <input class="name__input" v-model="name" name="name" :class="{ invalid: nameError }">
            <p v-if="nameError" class="errorMessage">
                {{ nameError }}
            </p>

            <p>User Name:</p>
            <input class="userName__input" v-model="userName" name="userName" :class="{ invalid: userNameError }">
            <p v-if="userNameError" class="errorMessage">
                {{ userNameError }}
            </p>

            <p>Email:</p>
            <input class="email__input" v-model="email" name="email" :class="{ invalid: emailError }">
            <p v-if="emailError" class="errorMessage">
                {{ emailError }}
            </p>

            <p>Password:</p>
            <input class="password__input" type="password" v-model="password" name="password" :class="{ invalid: passwordError }">
            <p v-if="passwordError" class="errorMessage">
                {{ passwordError }}
            </p>

            <p>Confirm Password:</p>
            <input class="confirmPassword__input" type="password" v-model="confirmPassword" name="confirmPassword" :class="{ invalid: confirmPasswordError }">
            <p v-if="confirmPasswordError" class="errorMessage">
                {{ confirmPasswordError }}
            </p>

            <div v-if="apiError" class="apiError">
                {{ apiError }}
            </div>

            <button class="submitButton" @click="signUpUser()">
                SignUp
            </button>
        </div>
    </div>
</template>


<style lang="css" scoped>

.content {
    width: 100%;
    min-height: calc(100vh - 90px);

    display: flex;
    align-items: center;
    justify-content: center;

    padding: 3rem;

    background: #f6f3ee;

    box-sizing: border-box;
}

.box {
    width: 100%;
    max-width: 500px;

    background: #ffffff;

    border: 1px solid #e8e1d8;

    padding: 3rem;

    display: flex;
    flex-direction: column;

    box-sizing: border-box;
}

.signUpLogo {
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

.name__input,
.userName__input,
.email__input,
.password__input,
.confirmPassword__input {
    width: 100%;

    padding: 1rem 0;

    margin-bottom: 1.6rem;

    border: none;
    border-bottom: 1px solid #d9d0c5;

    background: transparent;

    color: #1d1d1d;

    font-size: 1rem;

    outline: none;

    transition: border-color 0.25s ease;

    box-sizing: border-box;
}

.name__input::placeholder,
.userName__input::placeholder,
.email__input::placeholder,
.password__input::placeholder,
.confirmPassword__input::placeholder {
    color: #aaa39b;
}

.name__input:focus,
.userName__input:focus,
.email__input:focus,
.password__input:focus,
.confirmPassword__input:focus {
    border-bottom-color: #8c7761;
}

.submitButton {
    width: 100%;

    margin-top: 1rem;

    padding: 1rem;

    border: 1px solid #1d1d1d;

    background: #1d1d1d;
    color: #ffffff;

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

@media (max-width: 768px) {
    .content {
        padding: 2rem 1.5rem;
    }

    .box {
        padding: 2rem;
    }

    .signUpLogo {
        font-size: 2rem;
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