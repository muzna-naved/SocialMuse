import os
from datetime import date
import streamlit as st
from groq import Groq

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="SocialMuse | AI Social Media Manager",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

MODEL_NAME = "openai/gpt-oss-120b"
# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

    :root {
        --pink: #e85d91;
        --pink-dark: #c83d73;
        --pink-light: #fff0f5;
        --ink: #292333;
        --muted: #817987;
        --line: #f0e6ec;
        --surface: #ffffff;
    }
    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 85% 0%, rgba(255,221,235,.55), transparent 25%),
          #fffafd;
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: rgba(255,250,253,.82); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fff2f7 0%, #fffafd 100%);
        border-right: 1px solid #f4e2eb;
    }
    [data-testid="stSidebar"] > div { padding-top: 1.4rem; }
    .brand {
        font-family: 'Playfair Display', serif;
        color: #bd3e70;
        font-size: 1.75rem;
        font-weight: 700;
        letter-spacing: -.5px;
        margin-bottom: 0;
    }
    .brand-sub { color: #987f8c; font-size: .78rem; margin-top: -4px; }
    .hero {
        background: linear-gradient(120deg, #fff0f6 0%, #fff8fb 58%, #f8efff 100%);
        border: 1px solid #f4dce8;
        border-radius: 24px;
        padding: 2rem 2.1rem;
        margin: .3rem 0 1.35rem 0;
    }
    .eyebrow {
        color: #c34b7a;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: .70rem;
        font-weight: 800;
    }
    .hero h1 {
        font-family: 'Playfair Display', serif;
        font-size: clamp(2rem, 4vw, 3.05rem);
        line-height: 1.08;
        color: #302536;
        margin: .5rem 0 .55rem 0;
    }
    .hero p { color: #766777; font-size: 1rem; max-width: 650px; margin-bottom: 0; }
    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.65rem;
        color: #342938;
        margin: .3rem 0 .15rem 0;
    }
    .muted { color: #887d89; font-size: .9rem; }
    .metric-card {
        background: white; border: 1px solid #f0e3ea; border-radius: 17px;
        padding: 1rem 1.1rem; min-height: 105px;
        box-shadow: 0 5px 18px rgba(90,40,65,.035);
    }
    .metric-label { color: #8d7d88; font-size: .78rem; font-weight: 600; }
    .metric-value { color: #3a2d39; font-size: 1.8rem; font-weight: 800; margin-top: .2rem; }
    .metric-icon { font-size: 1.1rem; float: right; }
    .feature-card {
        background: #fff; border: 1px solid #f0e4eb; border-radius: 18px;
        padding: 1.15rem; min-height: 145px;
        box-shadow: 0 5px 18px rgba(90,40,65,.035);
    }
    .feature-icon { font-size: 1.5rem; }
    .feature-card h4 { color: #382c38; font-size: 1rem; margin: .45rem 0 .25rem; }
    .feature-card p { color: #887d89; font-size: .83rem; margin: 0; }
    .result-box {
        background: #fff; border: 1px solid #f0dce6; border-left: 4px solid #e85d91;
        border-radius: 13px; padding: 1.2rem 1.35rem; margin: .7rem 0;
        color: #3d3340; line-height: 1.65; white-space: pre-wrap;
    }
    .tip {
        background: #fff3f7; border: 1px solid #f6dce7; color: #79556a;
        padding: .85rem 1rem; border-radius: 12px; font-size: .86rem;
    }
    div.stButton > button, div.stDownloadButton > button {
        border-radius: 12px; border: 0; font-weight: 700;
        background: linear-gradient(100deg, #e85d91, #cf5cae);
        color: white; min-height: 2.75rem;
        box-shadow: 0 5px 13px rgba(218,83,143,.17);
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        color: white; border: 0; filter: brightness(.97);
        box-shadow: 0 7px 17px rgba(218,83,143,.24);
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
        border-radius: 11px !important;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] { border-radius: 10px; padding: 8px 14px; }
    footer { visibility: hidden; }
    #MainMenu { visibility: hidden; }
    /* Responsive layout */
.block-container {
    width: 100%;
    max-width: 1200px;
    padding-left: clamp(1rem, 3vw, 2.5rem);
    padding-right: clamp(1rem, 3vw, 2.5rem);
}

/* Tablet */
@media (max-width: 900px) {
    .hero {
        padding: 1.6rem;
    }

    .hero h1 {
        font-size: clamp(1.9rem, 6vw, 2.6rem);
    }

    .feature-card {
        min-height: 125px;
    }
}

/* Mobile */
@media (max-width: 640px) {
    .block-container {
        padding-left: .85rem;
        padding-right: .85rem;
    }

    .hero {
        padding: 1.25rem;
        border-radius: 16px;
    }

    .hero h1 {
        font-size: 2rem;
    }

    .hero p {
        font-size: .9rem;
    }

    .section-title {
        font-size: 1.35rem;
    }

    .metric-card {
        padding: .8rem;
        min-height: 88px;
    }

    .feature-card {
        padding: .85rem;
        min-height: 115px;
    }

    div.stButton > button,
    div.stDownloadButton > button {
        width: 100%;
        min-height: 2.8rem;
    }

    .result-box {
        padding: .9rem;
        overflow-wrap: anywhere;
    }
}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []
if "generated_count" not in st.session_state:
    st.session_state.generated_count = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = ""

# ---------------------------------------------------------
# GROQ CLIENT + GENERATION
# ---------------------------------------------------------
def get_api_key():
    """Read the API key from Streamlit Secrets or an environment variable."""
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")


def generate_with_groq(prompt: str, temperature: float = 0.75, max_tokens: int = 1400) -> str:
    api_key = get_api_key()
    if not api_key:
        st.error(
            "Groq API key not found. Add GROQ_API_KEY to "
            "`.streamlit/secrets.toml` locally or to Streamlit Cloud → App settings → Secrets."
        )
        return ""

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are SocialMuse, an expert social media strategist and creative copywriter. "
                        "Create original, useful, platform-aware content. Follow the user's requested "
                        "tone and format. Avoid fake statistics, fabricated claims, misleading promises, "
                        "and irrelevant hashtags. Use clear headings and readable formatting. "
                        "When appropriate, include a concise call to action."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        result = response.choices[0].message.content
        if result:
            st.session_state.generated_count += 1
            st.session_state.last_result = result
            st.session_state.history.insert(
                0, {"date": date.today().isoformat(), "result": result}
            )
            st.session_state.history = st.session_state.history[:20]
            return result.strip()
        st.warning("The AI returned an empty response. Please try again.")
        return ""
    except Exception as exc:
        message = str(exc)
        if "401" in message or "authentication" in message.lower():
            st.error("Groq rejected the API key. Check that your key is correct and active.")
        elif "429" in message or "rate_limit" in message.lower():
            st.error("The Groq rate limit was reached. Wait a little and try again.")
        else:
            st.error(f"Something went wrong while contacting Groq: {message}")
        return ""


def show_result(result: str, filename: str = "socialmuse_content.txt"):
    if result:
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown(result)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button(
            "⬇ Download your content",
            data=result,
            file_name=filename,
            mime="text/plain",
            use_container_width=False,
        )


def add_history_note():
    st.caption(f"Generated content this session: {st.session_state.generated_count}")


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand">SocialMuse ✦</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-sub">Your creative social media studio</div>', unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio(
        "WORKSPACE",
        [
            "✦  Overview",
            "✍️  Caption Studio",
            "#️⃣  Hashtag Lab",
            "💡  Content Ideas",
            "🗓️  Weekly Planner",
            "🪄  Rewrite Studio",
        ],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown(
        '<div class="tip"><b>Creative reminder</b><br>Great content starts with a clear audience, a helpful message and your own brand voice.</div>',
        unsafe_allow_html=True,
    )
    st.markdown("")
    add_history_note()
    st.caption("Powered by Groq · Built with Streamlit")


# ---------------------------------------------------------
# OVERVIEW
# ---------------------------------------------------------
if page == "✦  Overview":
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">YOUR AI-POWERED CONTENT PARTNER</div>
            <h1>Make your next post<br>your best post.</h1>
            <p>Dream up ideas, write scroll-stopping captions and plan consistent content — all in one creative space.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="section-title">Your creative workspace</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Choose a tool and turn your next idea into ready-to-use content.</p>', unsafe_allow_html=True)

    cards = [
        ("✍️", "Caption Studio", "Write platform-ready captions that sound like your brand."),
        ("#️⃣", "Hashtag Lab", "Find relevant hashtags for your topic and audience."),
        ("💡", "Content Ideas", "Get fresh post, story and reel ideas for your niche."),
        ("🗓️", "Weekly Planner", "Build a practical seven-day content calendar."),
        ("🪄", "Rewrite Studio", "Refresh existing copy with a new tone and style."),
        ("✦", "AI-powered", "Generate tailored content with Groq language models."),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(cards):
        with cols[i % 3]:
            st.markdown(
                f'<div class="feature-card"><div class="feature-icon">{icon}</div><h4>{title}</h4><p>{desc}</p></div>',
                unsafe_allow_html=True,
            )
        if i in (2,):
            cols = st.columns(3)

    st.write("")
    a, b, c = st.columns(3)
    with a:
        st.markdown('<div class="metric-card"><span class="metric-icon">✦</span><div class="metric-label">CONTENT GENERATED</div><div class="metric-value">' + str(st.session_state.generated_count) + '</div></div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="metric-card"><span class="metric-icon">♡</span><div class="metric-label">TOOLS AVAILABLE</div><div class="metric-value">5</div></div>', unsafe_allow_html=True)
    with c:
        st.markdown('<div class="metric-card"><span class="metric-icon">⚡</span><div class="metric-label">AI ENGINE</div><div class="metric-value" style="font-size:1.35rem;">Groq</div></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown(
        '<div class="tip">✨ <b>Quick tip:</b> The more context you provide — audience, goal, product and tone — the more relevant your content will be.</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# CAPTION STUDIO
# ---------------------------------------------------------
elif page == "✍️  Caption Studio":
    st.markdown('<div class="section-title">Caption Studio ✍️</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Create captions that fit your platform, audience and brand personality.</p>', unsafe_allow_html=True)

    with st.form("caption_form"):
        c1, c2 = st.columns(2)
        with c1:
            platform = st.selectbox("Platform", ["Instagram", "Facebook", "LinkedIn", "TikTok", "X (Twitter)"])
            content_type = st.selectbox("Post type", ["Photo post", "Carousel", "Reel / short video", "Story", "Professional update"])
            tone = st.selectbox("Writing tone", ["Friendly", "Funny / witty", "Professional", "Inspirational", "Minimal / aesthetic", "Bold and confident", "Educational"])
        with c2:
            audience = st.text_input("Target audience", placeholder="e.g. university students, skincare lovers")
            goal = st.selectbox("Main goal", ["Increase engagement", "Promote a product or service", "Educate my audience", "Build brand awareness", "Drive website visits", "Announce something"])
            length = st.selectbox("Caption length", ["Short and catchy", "Medium", "Detailed"])
        topic = st.text_area("What is your post about?", placeholder="Describe the photo/video, product, announcement or message...", height=115)
        brand_voice = st.text_input("Brand / page name (optional)", placeholder="e.g. Bloom Studio")
        include_cta = st.checkbox("Include a call to action", value=True)
        submitted = st.form_submit_button("✦ Generate caption", use_container_width=True)

    if submitted:
        if not topic.strip():
            st.warning("Please describe your post first.")
        else:
            prompt = f"""
Create a ready-to-publish social media caption.

Platform: {platform}
Post format: {content_type}
Topic/context: {topic}
Target audience: {audience or "A general relevant audience"}
Goal: {goal}
Tone: {tone}
Length: {length}
Brand/page: {brand_voice or "Not specified"}
Call to action: {"Include a natural CTA" if include_cta else "Do not force a CTA"}

Requirements:
- Make the opening line engaging and relevant.
- Use platform-appropriate formatting.
- Keep the language natural, specific and not generic.
- Do not invent product features, prices, statistics or facts.
- Provide ONE polished caption, not an explanation.
- Add a small number of relevant emojis only if suitable.
"""
            with st.spinner("Your caption is being created..."):
                result = generate_with_groq(prompt, temperature=0.85, max_tokens=900)
            show_result(result, "socialmuse_caption.txt")


# ---------------------------------------------------------
# HASHTAG LAB
# ---------------------------------------------------------
elif page == "#️⃣  Hashtag Lab":
    st.markdown('<div class="section-title">Hashtag Lab #️⃣</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Build a focused hashtag set around your content and audience.</p>', unsafe_allow_html=True)

    with st.form("hashtag_form"):
        topic = st.text_input("Post topic or niche", placeholder="e.g. modest fashion, handmade candles, coffee shop")
        platform = st.selectbox("Platform", ["Instagram", "TikTok", "LinkedIn", "Facebook", "YouTube"])
        audience = st.text_input("Who do you want to reach?", placeholder="e.g. women in Pakistan interested in fashion")
        count = st.slider("Number of hashtags", 5, 30, 15)
        mix = st.selectbox("Hashtag mix", ["Balanced: broad + niche + community", "Mostly niche", "Mostly broad / discoverable", "Local audience"])
        submit = st.form_submit_button("✦ Generate hashtags", use_container_width=True)

    if submit:
        if not topic.strip():
            st.warning("Enter a topic or niche to continue.")
        else:
            prompt = f"""
Generate {count} relevant hashtags for a {platform} post.
Topic: {topic}
Target audience: {audience or "People interested in this topic"}
Preferred mix: {mix}

Return:
1. A clean, copy-ready line of hashtags.
2. A second section grouping them into Broad, Niche and Community/Local (where relevant).
3. One short tip on choosing hashtags.

Only use hashtags that are genuinely relevant. Do not promise virality or guaranteed reach. Avoid duplicates and banned/spammy-looking tags. Do not add numbering to the copy-ready line.
"""
            with st.spinner("Finding relevant hashtags..."):
                result = generate_with_groq(prompt, temperature=0.55, max_tokens=800)
            show_result(result, "socialmuse_hashtags.txt")


# ---------------------------------------------------------
# CONTENT IDEAS
# ---------------------------------------------------------
elif page == "💡  Content Ideas":
    st.markdown('<div class="section-title">Content Ideas 💡</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Never stare at a blank content calendar again.</p>', unsafe_allow_html=True)

    with st.form("ideas_form"):
        niche = st.text_input("Your niche / industry", placeholder="e.g. beauty, education, fashion, food")
        audience = st.text_input("Target audience", placeholder="e.g. young professionals, small business owners")
        platform = st.selectbox("Main platform", ["Instagram", "TikTok", "Facebook", "LinkedIn", "YouTube"])
        number = st.slider("How many ideas?", 5, 25, 10)
        formats = st.multiselect("Content formats", ["Reels / short videos", "Carousel posts", "Single-image posts", "Stories", "Polls / questions"], default=["Reels / short videos", "Carousel posts", "Stories"])
        objective = st.selectbox("Content objective", ["Educate", "Entertain", "Build trust", "Promote products/services", "Grow community", "A mix of everything"])
        submit = st.form_submit_button("✦ Brainstorm content ideas", use_container_width=True)

    if submit:
        if not niche.strip():
            st.warning("Please enter your niche.")
        else:
            prompt = f"""
Act as a creative social media strategist.
Create {number} original content ideas for:
Niche: {niche}
Audience: {audience or "Relevant general audience"}
Platform: {platform}
Formats to use: {", ".join(formats) if formats else "Choose the best formats"}
Objective: {objective}

For every idea include:
- A catchy working title or hook
- Format
- A 1-2 sentence concept
- A suggested CTA

Make ideas varied, practical and specific to the niche. Avoid repeating the same idea with different wording. Format as a numbered list.
"""
            with st.spinner("Brainstorming fresh ideas..."):
                result = generate_with_groq(prompt, temperature=0.9, max_tokens=1600)
            show_result(result, "socialmuse_content_ideas.txt")


# ---------------------------------------------------------
# WEEKLY PLANNER
# ---------------------------------------------------------
elif page == "🗓️  Weekly Planner":
    st.markdown('<div class="section-title">Your Weekly Content Planner 🗓️</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Turn your goals into a balanced seven-day posting plan.</p>', unsafe_allow_html=True)

    with st.form("planner_form"):
        brand = st.text_input("Brand / page name", placeholder="e.g. The Cozy Corner")
        niche = st.text_input("Your niche", placeholder="e.g. home decor, fitness, fashion")
        audience = st.text_input("Target audience", placeholder="Who are you creating content for?")
        platform = st.selectbox("Platform", ["Instagram", "TikTok", "Facebook", "LinkedIn", "Multiple platforms"])
        posts = st.slider("How many posts this week?", 2, 14, 5)
        goal = st.selectbox("Weekly goal", ["Grow engagement", "Build brand awareness", "Generate leads or sales", "Educate followers", "Build a community"])
        special = st.text_area("Important dates, offers or topics (optional)", placeholder="e.g. product launch on Friday, weekend sale...", height=80)
        submit = st.form_submit_button("✦ Create my weekly plan", use_container_width=True)

    if submit:
        if not niche.strip():
            st.warning("Please enter your niche.")
        else:
            prompt = f"""
Create a practical seven-day social media content calendar.
Brand: {brand or "Not specified"}
Niche: {niche}
Audience: {audience or "Relevant target audience"}
Platform: {platform}
Posting frequency: {posts} posts across seven days
Goal: {goal}
Important dates/context: {special or "None supplied"}

Use a markdown table with columns:
Day | Content pillar | Post idea / hook | Format | Suggested CTA

Include exactly {posts} posting days and mark the remaining days as rest, community engagement or story-only days. Make the schedule varied and realistic. Then add 3 short execution tips.
"""
            with st.spinner("Planning your week..."):
                result = generate_with_groq(prompt, temperature=0.7, max_tokens=1600)
            show_result(result, "socialmuse_weekly_calendar.txt")


# ---------------------------------------------------------
# REWRITE STUDIO
# ---------------------------------------------------------
elif page == "🪄  Rewrite Studio":
    st.markdown('<div class="section-title">Rewrite Studio 🪄</div>', unsafe_allow_html=True)
    st.markdown('<p class="muted">Keep your message, improve the way it lands.</p>', unsafe_allow_html=True)

    with st.form("rewrite_form"):
        original = st.text_area("Paste your existing caption or post", height=180, placeholder="Paste your draft here...")
        new_tone = st.selectbox("New tone", ["Friendly and conversational", "Professional and polished", "Funny and playful", "Confident and persuasive", "Warm and inspiring", "Simple and direct", "Luxury / premium"])
        platform = st.selectbox("Adapt for platform", ["Keep original style", "Instagram", "Facebook", "LinkedIn", "TikTok", "X (Twitter)"])
        action = st.selectbox("What should the AI improve?", ["Make it more engaging", "Make it shorter", "Make it clearer", "Make it more persuasive", "Add a stronger hook", "Improve grammar and flow"])
        preserve = st.checkbox("Keep the original meaning and important details", value=True)
        submit = st.form_submit_button("✦ Rewrite my content", use_container_width=True)

    if submit:
        if not original.strip():
            st.warning("Paste some content to rewrite.")
        else:
            prompt = f"""
Rewrite the following social media content.
Original content:
{original}

Desired tone: {new_tone}
Platform: {platform}
Main improvement: {action}
Preserve original meaning/details: {preserve}

Return:
1. The improved version.
2. A short list of 2-3 meaningful improvements made.

Do not add unsupported facts, offers, prices or claims. Keep names, links and factual details accurate.
"""
            with st.spinner("Polishing your content..."):
                result = generate_with_groq(prompt, temperature=0.7, max_tokens=1100)
            show_result(result, "socialmuse_rewritten_content.txt")


# ---------------------------------------------------------
# RECENT GENERATIONS
# ---------------------------------------------------------
with st.sidebar.expander("Recent generations", expanded=True):
    if st.session_state.history:
        for idx, item in enumerate(st.session_state.history[:10]):
            preview = item["result"].replace("\n", " ")[:55]

            if st.button(
                f"📄 {item['date']} — {preview}...",
                key=f"history_open_{idx}",
                use_container_width=True
            ):
                st.session_state.selected_history_result = item["result"]

    else:
        st.caption("Your generated content will appear here.")

# Display the selected full generation
if st.session_state.get("selected_history_result"):
    st.markdown("---")
    st.markdown("## 📄 Your Saved Generation")

    st.markdown(
        st.session_state.selected_history_result
    )

    st.download_button(
        "⬇ Download content",
        data=st.session_state.selected_history_result,
        file_name="socialmuse_saved_content.txt",
        mime="text/plain"
    )

    if st.button("✖ Close preview"):
        st.session_state.selected_history_result = None
        st.rerun()
