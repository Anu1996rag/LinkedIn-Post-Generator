import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_posts

st.title("LinkedIn Post Gen")

def main():
    col1, col2, col3 = st.columns(3)
    fs = FewShotPosts()
    with col1:
        selected_topic = st.selectbox("Topic", options=fs.get_tags())

    with col2:
        selected_length = st.selectbox("Length", options=fs.get_lengths())

    with col3:
        selected_language = st.selectbox("Language", options=fs.get_languages())

    if st.button("Generate Posts"):
        st.write(f"Generating Posts for {selected_topic} having {selected_length} length in {selected_language}...")
        generated_post = generate_posts(selected_topic, selected_length, selected_language)
        st.write(generated_post)



if __name__ == '__main__':
    main()