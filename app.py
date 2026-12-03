
import streamlit as st

from LessonMatch import videos, recommend_videos, find_similar_videos


# ==========================================
# LESSONMATCH
# ==========================================

st.set_page_config(
    page_title="LessonMatch",
    page_icon="📚",
    layout="wide"
)

st.title("📚 LessonMatch")
st.subheader("Content-Based Short-Form Educational Video Recommender")

st.write("Welcome to LessonMatch!")
st.write("Find educational videos based on your learning interests.")

st.divider()


# ==========================================
# STEP 1: WATCH LIST
# ==========================================

if "watch_list" not in st.session_state:
    st.session_state.watch_list = []

if "search_results" not in st.session_state:
    st.session_state.search_results = []

if "similar_results" not in st.session_state:
    st.session_state.similar_results = []


# ==========================================
# STEP 2: DISPLAY VIDEO RESULTS
# ==========================================

def display_video_results(results, section_name):

    if len(results) == 0:
        st.info("No matching videos found. Try another search or filter.")
        return

    st.success(str(len(results)) + " video(s) found.")

    for video in results:

        with st.expander(video["title"]):

            st.write("Video ID:", video["id"])
            st.write("Subject:", video["subject"])
            st.write("Difficulty:", video["difficulty"])
            st.write("Duration:", video["duration"], "seconds")

            st.write(
                "Match Percentage:",
                str(video["match_percentage"]) + "%"
            )

            st.write(
                "Matched Keywords:",
                ", ".join(video["matched_keywords"])
            )

            st.write("Tags:", ", ".join(video["tags"]))
            st.write("Summary:", video["summary"])

            # Display YouTube video
            if video.get("video_url"):
                st.video(video["video_url"])
            else:
                st.info("Video link has not been added yet.")

            # Add to watch list
            if st.button(
                "Add to Watch List",
                key=section_name + "_save_" + str(video["id"])
            ):

                already_saved = False

                for saved_video in st.session_state.watch_list:

                    if saved_video["id"] == video["id"]:
                        already_saved = True
                        break

                if already_saved:
                    st.warning("This video is already in your watch list.")

                else:
                    st.session_state.watch_list.append(video.copy())
                    st.success("Video added to your watch list!")


# ==========================================
# STEP 3: SEARCH EDUCATIONAL VIDEOS
# ==========================================

st.header("Find Educational Videos")

search_topic = st.text_input(
    "What topic would you like to learn?",
    placeholder="Example: Python programming",
    key="lessonmatch_search_topic"
)


# ==========================================
# STEP 4: FILTER OPTIONS
# ==========================================

subject_options = ["All"] + sorted(
    list(set(video["subject"] for video in videos))
)

difficulty_options = [
    "All",
    "Beginner",
    "Intermediate",
    "Advanced"
]

selected_subject = st.selectbox(
    "Select Subject",
    subject_options,
    key="search_subject"
)

selected_difficulty = st.selectbox(
    "Select Difficulty",
    difficulty_options,
    key="search_difficulty"
)

max_duration = st.slider(
    "Maximum Video Duration (seconds)",
    min_value=60,
    max_value=300,
    value=300,
    key="search_duration"
)


# ==========================================
# STEP 5: RECOMMENDATIONS
# ==========================================

if st.button("Find Recommendations", key="search_button"):

    if search_topic.strip() == "":
        st.warning("Please enter a learning topic.")

    else:

        subject_filter = None
        difficulty_filter = None

        if selected_subject != "All":
            subject_filter = selected_subject

        if selected_difficulty != "All":
            difficulty_filter = selected_difficulty

        st.session_state.search_results = recommend_videos(
            search_topic,
            subject_filter,
            difficulty_filter,
            max_duration
        )

st.subheader("Your Recommended Videos")

display_video_results(
    st.session_state.search_results,
    "search"
)


# ==========================================
# STEP 6: SIMILAR LESSONS
# ==========================================

st.divider()

st.header("Find Similar Lessons")

video_options = {}

for video in videos:
    video_options[video["title"]] = video["id"]

selected_title = st.selectbox(
    "Choose an educational video",
    list(video_options.keys()),
    key="selected_similar_video"
)

if st.button("Find Similar Videos", key="similar_button"):

    subject_filter = None
    difficulty_filter = None

    if selected_subject != "All":
        subject_filter = selected_subject

    if selected_difficulty != "All":
        difficulty_filter = selected_difficulty

    selected_id = video_options[selected_title]

    st.session_state.similar_results = find_similar_videos(
        selected_id,
        subject_filter,
        difficulty_filter,
        max_duration
    )

st.subheader("Similar Educational Videos")

display_video_results(
    st.session_state.similar_results,
    "similar"
)


# ==========================================
# STEP 7: MY WATCH LIST
# ==========================================

st.divider()

st.header("My Watch List")

if len(st.session_state.watch_list) == 0:

    st.info("Your watch list is currently empty.")

else:

    st.write(
        "Saved videos:",
        len(st.session_state.watch_list)
    )

    for video in st.session_state.watch_list:

        with st.expander(video["title"]):

            st.write("Subject:", video["subject"])
            st.write("Difficulty:", video["difficulty"])
            st.write("Duration:", video["duration"], "seconds")
            st.write("Summary:", video["summary"])

            if video.get("video_url"):
                st.video(video["video_url"])

            if st.button(
                "Remove from Watch List",
                key="remove_" + str(video["id"])
            ):

                st.session_state.watch_list = [
                    saved_video
                    for saved_video in st.session_state.watch_list
                    if saved_video["id"] != video["id"]
                ]

                st.rerun()


# ==========================================
# STEP 8: ALL AVAILABLE VIDEOS
# ==========================================

st.divider()

st.header("All Available Educational Videos")

for video in videos:

    with st.expander(video["title"]):

        st.write("Video ID:", video["id"])
        st.write("Subject:", video["subject"])
        st.write("Difficulty:", video["difficulty"])
        st.write("Duration:", video["duration"], "seconds")
        st.write("Tags:", ", ".join(video["tags"]))
        st.write("Summary:", video["summary"])

        if video.get("video_url"):
            st.video(video["video_url"])
        else:
            st.info("Video link has not been added yet.")


st.success("LessonMatch is ready!")
