
import streamlit as st

# ==========================================
# LESSONMATCH
# Content-Based Short-Form Educational Video Recommender
# ==========================================

st.set_page_config(
    page_title="LessonMatch",
    page_icon="📚"
)

st.title("📚 LessonMatch")
st.subheader("Content-Based Short-Form Educational Video Recommender")
st.header("TEST VIDEO")

st.video("https://www.youtube.com/watch?v=eWRfhZUzrAc")


# ==========================================
# STEP 1: SAMPLE EDUCATIONAL VIDEO DATASET
# ==========================================

videos = [

    {
        "id": 1,
        "title": "Introduction to Artificial Intelligence",
        "subject": "Technology",
        "difficulty": "Beginner",
        "duration": 120,
        "tags": ["AI", "technology", "computer"],
        "summary": "Learn the basic meaning of Artificial Intelligence and how it is used in everyday life.",
        "video_url": "https://www.youtube.com/watch?v=vBjQuf4eRz8"         
    },

    {
        "id": 2,
        "title": "Understanding Climate Change",
        "subject": "Science",
        "difficulty": "Beginner",
        "duration": 180,
        "tags": ["climate", "environment", "global warming"],
        "summary": "Understand what climate change is and how it affects the environment.",
        "video_url": "https://www.youtube.com/watch?v=DYHAZaasdxI"
    },

    {
        "id": 3,
        "title": "Basic English Grammar",
        "subject": "English",
        "difficulty": "Beginner",
        "duration": 90,
        "tags": ["grammar", "English", "language"],
        "summary": "Learn basic English grammar, including nouns, verbs and adjectives.",
        "video_url": "https://www.youtube.com/watch?v=nvVdIJ0las0"
    },

    {
        "id": 4,
        "title": "Introduction to Digital Marketing",
        "subject": "Business",
        "difficulty": "Intermediate",
        "duration": 240,
        "tags": ["marketing", "business", "social media"],
        "summary": "Explore how businesses use digital platforms to promote their products and services.",
        "video_url": "https://www.youtube.com/watch?v=GLr_wNteZFU"
    },

    {
         "id": 5,
         "title": "Understanding the Solar System",
         "subject": "Science",
         "difficulty": "Beginner",
         "duration": 150,
         "tags": ["space", "planets", "astronomy"],
         "summary": "Discover the planets and other objects found in our solar system.",
         "video_url": "https://www.youtube.com/watch?v=e8YzKyot4Pc"
    },

    {
         "id": 6,
         "title": "Introduction to Python Programming",
         "subject": "Technology",
         "difficulty": "Beginner",
         "duration": 210,
         "tags": ["Python", "programming", "coding"],
         "summary": "Learn what Python programming is and understand its basic uses.",
         "video_url": "https://www.youtube.com/watch?v=eWRfhZUzrAc"
                
    },

    {
        "id": 7,
        "title": "Basic Financial Management",
        "subject": "Finance",
        "difficulty": "Intermediate",
        "duration": 180,
        "tags": ["finance", "budgeting", "saving"],
        "summary": "Learn how to manage personal money through budgeting and saving.",
        "video_url": "https://www.youtube.com/watch?v=FdMcujFfR_Q"
                     
    },

    {
        "id": 8,
        "title": "Introduction to Islamic History",
        "subject": "Islamic Studies",
        "difficulty": "Beginner",
        "duration": 200,
        "tags": ["Islam", "history", "civilisation"],
        "summary": "Explore important events and developments in early Islamic history.",
        "video_url": "https://www.youtube.com/watch?v=k2ExG9Nc_aA"
                     
    },

    {
        "id": 9,
        "title": "Understanding Human Communication",
        "subject": "Communication",
        "difficulty": "Intermediate",
        "duration": 150,
        "tags": ["communication", "media", "interaction"],
        "summary": "Understand how people exchange information and communicate with each other.",
        "video_url": "https://www.youtube.com/watch?v=KujFJsEOPTs"
    },

    {
        "id": 10,
        "title": "Introduction to Cybersecurity",
        "subject": "Technology",
        "difficulty": "Advanced",
        "duration": 270,
        "tags": ["cybersecurity", "internet", "online safety"],
        "summary": "Explore cybersecurity concepts and understand common online security threats.",
        "video_url": "https://www.youtube.com/watch?v=l5b05kfctzk"                 
    },

    {
        "id": 11,
        "title": "Basic Human Anatomy",
        "subject": "Biology",
        "difficulty": "Intermediate",
        "duration": 240,
        "tags": ["human body", "anatomy", "biology"],
        "summary": "Learn about the main organs and systems of the human body.",
        "video_url": "https://www.youtube.com/watch?v=aT1YbedFkQk"
                     
    },

    {
        "id": 12,
        "title": "Introduction to Critical Thinking",
        "subject": "Education",
        "difficulty": "Advanced",
        "duration": 300,
        "tags": ["critical thinking", "problem solving", "learning"],
        "summary": "Learn how to analyse information and evaluate ideas.",
        "video_url": "https://www.youtube.com/watch?v=6OLPL5p0fMg"
    }

]


# ==========================================
# STEP 2: KEYWORD EXTRACTION
# ==========================================

def get_keywords(text):

    words = text.lower().split()

    keywords = []

    for word in words:

        word = word.strip(".,!?;:()[]'\"")

        if word not in [
            "the", "and", "is", "are", "to",
            "of", "in", "a", "an", "how",
            "what", "it", "for", "with",
            "learn", "understand", "about"
        ]:

            if word != "" and word not in keywords:
                keywords.append(word)

    return keywords


# ==========================================
# STEP 3: RECOMMENDATION ENGINE
# ==========================================

def recommend_videos(search_topic, subject=None,
                     difficulty=None, max_duration=None,
                     exclude_video_id=None):

    search_keywords = get_keywords(search_topic)

    recommendations = []

    for video in videos:

        # Exclude selected video
        if video["id"] == exclude_video_id:
            continue

        # Filter by subject
        if subject is not None:
            if video["subject"].lower() != subject.lower():
                continue

        # Filter by difficulty
        if difficulty is not None:
            if video["difficulty"].lower() != difficulty.lower():
                continue

        # Filter by maximum duration
        if max_duration is not None:
            if video["duration"] > max_duration:
                continue

        # Combine video title, tags and summary
        video_text = (
            video["title"] + " " +
            " ".join(video["tags"]) + " " +
            video["summary"]
        )

        video_keywords = get_keywords(video_text)

        matched_keywords = []

        for keyword in search_keywords:

            if keyword in video_keywords:
                matched_keywords.append(keyword)

        # Calculate match percentage
        if len(search_keywords) > 0:

            match_percentage = (
                len(matched_keywords) / len(search_keywords)
            ) * 100

        else:
            match_percentage = 0

        # Keep only videos with positive scores
        if match_percentage > 0:

            result = video.copy()

            result["match_percentage"] = round(
                match_percentage, 2
            )

            result["matched_keywords"] = matched_keywords

            recommendations.append(result)

    # Sort recommendations from highest to lowest
    recommendations = sorted(
        recommendations,
        key=lambda x: x["match_percentage"],
        reverse=True
    )

    # Return top 5 recommendations
    return recommendations[:5]


# ==========================================
# STEP 4: FIND SIMILAR VIDEOS
# ==========================================

def find_similar_videos(video_id, subject=None,
                        difficulty=None, max_duration=None):

    selected_video = None

    for video in videos:

        if video["id"] == video_id:
            selected_video = video
            break

    if selected_video is None:
        return []

    # Use selected video's title, tags and summary
    selected_content = (
        selected_video["title"] + " " +
        " ".join(selected_video["tags"]) + " " +
        selected_video["summary"]
    )

    # Find other similar videos
    return recommend_videos(
        selected_content,
        subject,
        difficulty,
        max_duration,
        exclude_video_id=video_id
    )


# ==========================================
# STEP 5: STREAMLIT USER INTERFACE
# ==========================================

st.write("Welcome to LessonMatch!")
st.write("Find educational videos based on your learning interests.")

st.divider()

st.header("Find Educational Videos")

search_topic = st.text_input(
    "What topic would you like to learn?",
    placeholder="Example: Python programming"
)

# Filter options

subject_options = ["All"] + sorted(
    list(set(video["subject"] for video in videos))
)

difficulty_options = [
    "All", "Beginner", "Intermediate", "Advanced"
]

selected_subject = st.selectbox(
    "Select Subject",
    subject_options
)

selected_difficulty = st.selectbox(
    "Select Difficulty",
    difficulty_options
)

max_duration = st.slider(
    "Maximum Video Duration (seconds)",
    min_value=60,
    max_value=300,
    value=300
)

# Search button

if st.button("Find Recommendations"):

    if search_topic.strip() == "":

        st.warning("Please enter a learning topic.")

    else:

        # Apply selected filters
        subject_filter = None
        difficulty_filter = None

        if selected_subject != "All":
            subject_filter = selected_subject

        if selected_difficulty != "All":
            difficulty_filter = selected_difficulty

        results = recommend_videos(
            search_topic,
            subject_filter,
            difficulty_filter,
            max_duration
        )

        st.subheader("Your Recommended Videos")

        if len(results) == 0:

            st.info("No matching videos found. Try another topic.")

        else:

            st.success(
                str(len(results)) + " recommended video(s) found."
            )

            for video in results:

                with st.expander(video["title"]):

                    st.write("Video ID:", video["id"])
                    st.write("Subject:", video["subject"])
                    st.write("Difficulty:", video["difficulty"])

                    st.write(
                        "Duration:",
                        video["duration"],
                        "seconds"
                    )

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


# ==========================================
# STEP 6: FIND SIMILAR LESSONS
# ==========================================

st.divider()

st.header("Find Similar Lessons")

video_options = {}

for video in videos:

    video_options[video["title"]] = video["id"]

selected_title = st.selectbox(
    "Choose an educational video",
    list(video_options.keys()),
    key="similar_video"
)

if st.button("Find Similar Videos"):

    selected_id = video_options[selected_title]

    similar_results = find_similar_videos(selected_id)

    st.subheader("Similar Educational Videos")

    if len(similar_results) == 0:

        st.info("No similar videos found.")

    else:

        for video in similar_results:

            st.write("**" + video["title"] + "**")

            st.write(
                "Match:",
                str(video["match_percentage"]) + "%"
            )

            st.write("Subject:", video["subject"])

            st.write("Matched Keywords:",
                     ", ".join(video["matched_keywords"]))

            st.divider()


# ==========================================
# STEP 7: DISPLAY ALL AVAILABLE VIDEOS
# ==========================================

st.header("Available Educational Videos")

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
