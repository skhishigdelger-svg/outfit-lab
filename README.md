# OUTFIT LAB — Clueless-inspired wardrobe stylist

A bilingual (English/Mongolian) Streamlit fashion-tech application. Users upload one clothing item per photo, confirm detected details, organize a digital closet, and generate outfit combinations from items they actually own. Optional add-ons are shown separately.

## Run locally

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:
   - macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`
   - Windows: `py -m venv .venv && .venv\\Scripts\\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `streamlit run app.py`

## AI clothing recognition

For vision-based identification, set `OPENAI_API_KEY` in your environment or Streamlit secrets. Without a key, the app uses a simple local fallback (dominant-color estimate and filename hints). Every detected field can be reviewed and edited before saving. Do not commit API keys.

## Pages

- Home
- My Closet — one image per clothing item, recognition and confirmation
- AI Stylist — rule-based outfit combinations using saved items
- Explore — style inspiration guidance
- Saved Looks
- Fashion Analytics
- Profile

## Dataset

`data/` includes a documented style guide, category vocabulary, a Mongolia seasonal styling context dataset, and a small sample wardrobe. The sample data is illustrative, not a representative survey of Mongolian consumers. For a stronger research submission, expand it using a documented local survey or properly licensed local fashion dataset, and cite its source.

## Database and image storage

SQLite database is created automatically at `database/outfit_lab.db`. Uploaded images are stored in `assets/uploads/`. For Streamlit Community Cloud, local files may not be persistent across app restarts/redeployments. For a real public app, connect persistent storage (e.g. Supabase Storage + database) before collecting important user photos.

## Deploy to Streamlit Community Cloud

1. Push this project folder to a GitHub repository.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Select **Create app**, choose your repository, branch, and `app.py`.
4. Deploy. The resulting `https://....streamlit.app` URL is your public URL.
5. If using OpenAI recognition, add `OPENAI_API_KEY` under app Settings → Secrets.

## Clone link

After creating the GitHub repository, use its HTTPS URL, e.g. `https://github.com/YOUR-USERNAME/OUTFIT_LAB.git`. This is a template only; replace it with your actual repository URL.

## Project purpose

How can a personalized fashion recommendation system help university students in Mongolia create stylish, weather-aware outfits using their existing wardrobe while reducing unnecessary clothing purchases?

## Limitations

- The outfit generator is a transparent rule-based recommender, not a trained machine-learning model.
- Vision recognition requires a configured OpenAI API key; local fallback is approximate.
- Weather temperature is entered by the user; no live weather API is connected.
- The included Mongolia seasonal dataset is contextual guidance, not a measured climate dataset.
