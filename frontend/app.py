import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Novel Lounge", layout="centered")
st.title("Novel Lounge")
st.write("Welcome to Novel Lounge! This is where book reviews spark conversations")

with st.sidebar:
    st.image("logo.png", width = 180)

# Add a Book

with st.expander("Add Book"):
    title = st.text_input("Book Title")
    author = st.text_input("Author")
    if st.button("Add Book"):
        if title and author:
            response = requests.post(f"{BASE_URL}/books/", json={"title": title, "author": author})
            if response.status_code == 200:
                st.success("✅ Book added successfully!")
            else:
                st.error("❌ Failed to add book")
        else:
            st.warning("Please enter both title and author")
# Delete a Book by Title
with st.expander("Delete a Book"):
    book_title_to_delete = st.text_input("Enter Book Title to Delete", key="delete_title")

    if st.button("Delete Book", key="delete_book_btn"):
        if book_title_to_delete:
            response = requests.delete(f"{BASE_URL}/books/title/{book_title_to_delete}")
            if response.status_code == 200:
                st.success(response.json()["message"])
            else:
                st.error("❌ Something went wrong")
        else:
            st.warning("⚠️ Please enter a book title")

# Show all Books
st.subheader("Our List of Books")
response = requests.get(f"{BASE_URL}/books/")
if response.status_code == 200:
    books = response.json()
    #st.table(books)
    if books:
        for book in books:
            st.write(f"**{book['title']}** by {book['author']}")
    else:
        st.info("No books yet.")


