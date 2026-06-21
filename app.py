import streamlit as st
import requests

st.title("User Management System")

menu = st.sidebar.selectbox(
    "Choose Option",
    ["Register", "Login", "View Users", "Update Password", "Delete User"]
)

# REGISTER
if menu == "Register":

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        data = {
            "username": username,
            "password": password
        }

        response = requests.post(
            "http://127.0.0.1:8000/register",
            json=data
        )

        st.success(response.json()["message"])

# LOGIN
elif menu == "Login":

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        data = {
            "username": username,
            "password": password
        }

        response = requests.post(
            "http://127.0.0.1:8000/login",
            json=data
        )

        st.write(response.json()["message"])

# GET USERS
elif menu == "View Users":

    if st.button("Show Users"):

        response = requests.get(
            "http://127.0.0.1:8000/users"
        )

        st.write(response.json())

# UPDATE USER
elif menu == "Update Password":

    username = st.text_input("Username")
    new_password = st.text_input(
        "New Password",
        type="password"
    )

    if st.button("Update"):

        data = {
            "password": new_password
        }

        response = requests.put(
            f"http://127.0.0.1:8000/update/{username}",
            json=data
        )

        st.write(response.json()["message"])

# DELETE USER
elif menu == "Delete User":

    username = st.text_input("Username")

    if st.button("Delete"):

        response = requests.delete(
            f"http://127.0.0.1:8000/delete/{username}"
        )

        st.write(response.json()["message"])