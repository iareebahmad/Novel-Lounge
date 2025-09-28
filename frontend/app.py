import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

# Page setup
st.set_page_config(page_title="Novel Lounge", layout="centered")
st.logo("logo.png")
st.title("Novel Lounge")
st.write("Welcome to Novel Lounge! This is where book reviews spark conversations")

# Add a Book
with st.expander("🆕 Add Book"):
    title = st.text_input("Book Title", key="add_title")
    author = st.text_input("Author", key="add_author")
    if st.button("Add Book", key="add_book_btn"):
        if title and author:
            response = requests.post(f"{BASE_URL}/books/", json={"title": title, "author": author})
            if response.status_code == 200:
                st.success("✅ Book added successfully!")
            else:
                st.error("❌ Failed to add book")
        else:
            st.warning("⚠️ Please enter both title and author")

# Delete a Book
with st.expander("🗑️ Delete a Book"):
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

# Fetch Books
response = requests.get(f"{BASE_URL}/books/")
books = response.json() if response.status_code == 200 else []
book_titles = [b["title"] for b in books]  # for dropdowns

st.subheader("📚 Our List of Books")
if books:
    for book in books:
        st.write(f"**{book['title']}** by {book['author']}")
        st.markdown("---")
else:
    st.info("No books yet.")

# Add Review
with st.expander("📝 Add Review"):
    if not book_titles:
        st.info("No books available. Add a book first!")
    else:
        selected_book = st.selectbox("Select a Book", book_titles, key="review_book")
        user_name = st.text_input("Your Name", key="review_user")
        rating = st.slider("Rating (1-5)", 1, 5, 5, key="review_rating")
        comment = st.text_area("Comment", key="review_comment")
        if st.button("Submit Review", key="submit_review"):
            if selected_book and user_name and comment:
                # Find book_id
                book_id = next((b["id"] for b in books if b["title"] == selected_book), None)
                if book_id:
                    payload = {"user_name": user_name, "rating": rating, "comment": comment}
                    response = requests.post(f"{BASE_URL}/books/{book_id}/reviews", json=payload)
                    if response.status_code == 200:
                        st.success("✅ Review added successfully!")
                    else:
                        st.error("❌ Failed to add review")
                else:
                    st.error("❌ Book not found")
            else:
                st.warning("⚠️ Please fill in all fields")

# View Reviews
with st.expander("📖 View Reviews"):
    if not book_titles:
        st.info("No books available. Add a book first!")
    else:
        selected_book_view = st.selectbox("Select a Book", book_titles, key="view_book")
        if st.button("Show Reviews", key="show_reviews"):
            book_id = next((b["id"] for b in books if b["title"] == selected_book_view), None)
            if book_id:
                response = requests.get(f"{BASE_URL}/books/{book_id}/reviews")
                if response.status_code == 200:
                    reviews = response.json()
                    if reviews:
                        for r in reviews:
                            st.write(f"**{r['user_name']}** rated **{r['rating']} / 5**")
                            st.write(f"Comment: {r['comment']}")
                            st.markdown("---")
                    else:
                        st.info("No reviews yet for this book.")
                else:
                    st.error("❌ Failed to fetch reviews")
            else:
                st.error("❌ Book not found")
