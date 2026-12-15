# SocialMuse — AI Social Media Manager 

SocialMuse is a project I built to make social media content creation easier with the help of AI.

It helps users come up with content ideas, write captions, find hashtags, plan their weekly posts, and improve existing content. I built this app using Python, Streamlit, and the Groq API.

# SocialMuse — AI Social Media Manager 

 **[Try Live Demo](https://socialmuse.streamlit.app/)**

## What can it do?

- **Caption Studio:** Generate captions for different social media platforms.
- **Hashtag Lab:** Find relevant hashtags based on your content.
- **Content Ideas:** Get creative ideas for posts, reels, and stories.
- **Weekly Planner:** Create a 7-day social media content plan.
- **Rewrite Studio:** Improve existing captions and change their tone.
- **Download Content:** Download your generated content as a text file.

## Technologies Used

- Python
- Streamlit
- Groq API
- LLM (AI language model)

## Run the Project Locally

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_LINK
cd YOUR_PROJECT_FOLDER
```

**2. Install the required packages**

```bash
pip install -r requirements.txt
```

**3. Set up your Groq API key**

Create a folder named `.streamlit` and a file inside it named `secrets.toml`.

Add your API key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

**4. Run the application**

```bash
streamlit run app.py
```

## Important

Keep your API key private. Never upload your `secrets.toml` file to GitHub.

## About the Project

I created SocialMuse as a way to explore AI integration with Python and build something practical. Through this project, I got hands-on experience working with APIs, Streamlit, and AI-powered content generation.

Hope you enjoy exploring SocialMuse!
