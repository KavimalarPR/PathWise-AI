# PathWise AI

**Personalized AI learning roadmap generator powered by IBM Granite via IBM watsonx.ai.**

PathWise AI takes your name, learning interests, existing skills, skill level and available study hours, then uses IBM Granite to generate a structured 12-week learning plan. You can track your progress, manage weekly tasks and ask the built-in AI assistant questions at any time.

---

## Features

| Feature | Description |
|---|---|
| **Learning Roadmap** | AI-generated 12-week plan with weekly goals, tasks, time allocation and deliverables |
| **AI Learning Assistant** | IBM Granite-powered Q&A for coding concepts, debugging and explanations |
| **Weekly Study Planner** | Auto-imported tasks from the roadmap; mark tasks complete, add custom tasks |
| **Progress Tracker** | Charts and metrics showing overall and per-week completion |
| **Home Dashboard** | Live metrics: roadmap status, tasks done, hours completed, overall progress |

---

## Technologies Used

- **Python 3.9+**
- **Streamlit 1.35+** — web application framework
- **IBM watsonx.ai** — AI platform
- **IBM Granite** (`ibm/granite-4-h-small`) — large language model
- **ibm-watsonx-ai** — official IBM Python SDK
- **pandas** — data handling for charts
- **python-dotenv** — loading `.env` credentials locally

---

## Project Structure

```
PathWise-AI/
├── app.py                  # Main Streamlit application (all 5 pages)
├── ibm_granite.py          # IBM watsonx.ai integration and AI functions
├── requirements.txt        # Python dependencies
├── .env.example            # Credential template (copy to .env and fill in)
├── .env                    # Your real credentials — NOT committed to Git
├── .gitignore              # Git exclusion rules
├── .streamlit/
│   └── secrets.toml.example  # Streamlit Cloud secrets template
└── README.md               # This file
```

---

## Installation

### Prerequisites

- Python 3.9 or higher — [python.org/downloads](https://www.python.org/downloads/)
- Git — [git-scm.com](https://git-scm.com/)
- An IBM Cloud account with an IBM watsonx.ai project

### Steps

**1. Clone or download the repository**

```bash
git clone https://github.com/YOUR_USERNAME/PathWise-AI.git
cd PathWise-AI
```

**2. Create a virtual environment**

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

> If you get an execution policy error on Windows, run this once:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## IBM watsonx.ai Credential Setup

You need three values from your IBM Cloud account:

| Variable | Where to find it |
|---|---|
| `IBM_API_KEY` | IBM Cloud → Manage → Access → API Keys |
| `WATSONX_PROJECT_ID` | IBM watsonx.ai project → Manage → General → Project ID |
| `WATSONX_URL` | Usually `https://us-south.ml.cloud.ibm.com` for US South region |

**4. Create your `.env` file**

```bash
# Copy the template
cp .env.example .env     # macOS/Linux
copy .env.example .env   # Windows
```

Then open `.env` in a text editor and replace the placeholder values:

```
IBM_API_KEY=your_actual_api_key
WATSONX_PROJECT_ID=your_actual_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
```

> Your `.env` file is listed in `.gitignore` and will never be committed to Git.

---

## Running the Application Locally

```bash
# Make sure your virtual environment is activated first
streamlit run app.py
```

The application opens automatically at `http://localhost:8501`.

---

## GitHub Setup Instructions

If you want to upload this project to your own GitHub account:

**1. Create a new repository on GitHub**

Go to [github.com/new](https://github.com/new), give it a name (e.g. `PathWise-AI`), set it to Public or Private, and click **Create repository**. Do NOT initialize with a README (you already have one).

**2. Initialize and push from your local folder**

```bash
cd PathWise-AI
git init
git add .
git commit -m "Initial commit — PathWise AI"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/PathWise-AI.git
git push -u origin main
```

**3. Verify `.env` is not uploaded**

Before pushing, check with:
```bash
git status
```
You should NOT see `.env` in the list. Only `.env.example` should be tracked.

---

## Streamlit Community Cloud Deployment

**1. Push your code to GitHub** (see above).

**2. Go to** [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.

**3. Click "New app"** and select:
- Repository: `YOUR_USERNAME/PathWise-AI`
- Branch: `main`
- Main file: `app.py`

**4. Add your secrets** — click **Advanced settings → Secrets** and paste:

```toml
IBM_API_KEY = "your_actual_api_key"
WATSONX_PROJECT_ID = "your_actual_project_id"
WATSONX_URL = "https://us-south.ml.cloud.ibm.com"
```

**5. Click Deploy.** Streamlit Cloud will install dependencies from `requirements.txt` automatically.

> Never put real credentials in `requirements.txt`, `app.py` or any committed file. Only use the Secrets panel in the Streamlit Cloud dashboard.

---

## Screenshots

> *Screenshots will be added after the first deployment.*

| Home Dashboard | Learning Roadmap |
|---|---|
| *(screenshot)* | *(screenshot)* |

| AI Assistant | Progress Tracker |
|---|---|
| *(screenshot)* | *(screenshot)* |

---

## License

This project was created as a college demonstration project. You may use and modify it for educational purposes.

---

## Author

Built with IBM watsonx.ai and IBM Granite.
