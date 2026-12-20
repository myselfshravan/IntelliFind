import requests
import streamlit as st

API_BASE = "https://in35zed2ta.execute-api.us-east-1.amazonaws.com/api"
FOUND_URL = f"{API_BASE}/admin/found"
GALLERY_URL = f"{API_BASE}/client/getimages/843eab46-d153-4710-999f-06e5048cd1eb"
REQUEST_TIMEOUT = 15  # seconds

CATEGORIES = {
    "Electronics": ("Phone", "Earphone", "Headphone", "Other"),
    "Clothing": ("Shirt", "Pant", "Shoes", "Other"),
    "Accessories": ("Wallet", "Watch", "Belt", "Other"),
}

st.write('''## Welcome to IntelliFind!''')

st.write('''#### Please select an option from the sidebar.''')

st.sidebar.write('''## Options''')

option = st.sidebar.selectbox(
    'What would you like to do?',
    ('Home', 'Lost', 'Found', 'About Us', "Get")
)

if option == 'Home':
    st.write("You can Find your lost item in the lost section in sidebar")
    st.write("You can also add your found item in the found section in sidebar")


elif option == 'Lost':
    cate = st.selectbox("what category does your item fall under?", (*CATEGORIES, "Other"))
    if cate in CATEGORIES:
        st.selectbox(f"what type of {cate.lower()} is it?", CATEGORIES[cate])
    else:
        st.text_input("Please specify the category of your item")

elif option == 'Found':
    uploaded_file = st.file_uploader("Choose an image file", type=["png", "jpg", "jpeg"], accept_multiple_files=False)

    if uploaded_file is None:
        st.info("Upload a photo of the item you found to report it.")
    else:
        st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    submit_button = st.button("Send POST Request", disabled=uploaded_file is None)
    if submit_button and uploaded_file is not None:
        try:
            # Send the image as multipart form-data with its real filename and type
            files = {"image": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            response = requests.post(FOUND_URL, files=files, timeout=REQUEST_TIMEOUT)

            if response.status_code == 200:
                st.success("POST request sent successfully.")
            else:
                st.error(f"Error sending POST request. Status code: {response.status_code}")
        except requests.RequestException as e:
            st.error(f"Error sending POST request: {e}")

elif option == 'About Us':
    st.write("IntelliFind is built by Team Wysteria to take the chaos out of campus lost and found.")

elif option == 'Get':

    submit_button1 = st.button("Send GET Request")
    if submit_button1:
        try:
            # Retrieve every reported item's images from the backend
            response = requests.get(GALLERY_URL, timeout=REQUEST_TIMEOUT)
            if response.status_code == 200:
                all_images = response.json().get("all_images", [])
                if not all_images:
                    st.info("No found items have been reported yet.")
                for image_data in all_images:
                    image = image_data["filenames"]
                    st.write("Image:", image)
                    st.image(image)
                st.success("GET request sent successfully.")
            else:
                st.error(f"Error sending GET request. Status code: {response.status_code}")
        except (requests.RequestException, ValueError, KeyError) as e:
            st.error(f"Error sending GET request: {e}")

hide_streamlit_style = """
                    <style>
                    #MainMenu {visibility: hidden;}
                    footer {visibility: hidden;}
                    footer:after {
                    content:'Made by Team Wysteria';
                    visibility: visible;
                    display: block;
                    position: relative;
                    padding: 15px;
                    top: 2px;
                    }
                    </style>
                    """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
