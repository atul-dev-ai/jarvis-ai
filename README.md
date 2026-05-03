<div align="center">
<h1>Jarvis AI Assistant - Full Stack AI Agent 🤖</h1> 
</div>
Jarvis holo ekta advanced AI assistant ja voice ebong text command er madhume file ebong folder read korte pare, segulo analyze kore answer dite pare ebong automatic note toiri kore dey. 

## 🚀 Features

- **Voice & Text Interface:** Mukhe bole ba likhe command deya jay.
- **File/Folder Analysis:** PDF, Text ba anyanya document scan kore analysis kora jay.
- **Smart Note Making:** AI diye druto note toiri kora ebong segulo save kora.
- **Modern UI:** Tailwind CSS diye toiri fully responsive design.
- **Context Awareness:** Purono kothabarta mone rekhe uttor deyar khomota.

## 🛠️ Tech Stack

**Frontend:**
- Next.js
- Tailwind CSS (Mobile Responsive)
- Web Speech API (for Voice Recognition)

**Backend:**
- Python (FastAPI/Flask)
- LangChain / LlamaIndex (RAG Architecture)
- Google Gemini API / OpenAI API

**Database & Storage:**
- Supabase (for authentication and data)
- ChromaDB (Vector database for file search)

## 📁 Project Structure

```text
jarvis-ai/
├── frontend/       # Next.js frontend code
├── backend/        # Python backend API
├── .gitignore      # Git ignore rules
└── README.md       # Project documentation
```

## ⚙️ Installation & Setup
### 1. Repository Clone
Bash
```bash
  git clone [https://github.com/your-username/jarvis-assistant.git](https://github.com/your-username/jarvis-assistant.git)
```

```bash
  cd jarvis-assistant
```

### 2. Frontend Setup
```ash
cd frontend
```

```bash
npm install
```

```bash
npm run dev
```

### 3. Backend Setup
```bash
cd backend
```

```bash
python -m venv venv
```

source venv/Scripts/activate  # For Windows: venv\Scripts\activate
```bash
pip install -r requirements.txt
```

```bash
python main.py
```

### 4. Environment Variables
> `Frontend` ebong `Backend` e `.env` file toiri kore apnar API Keys gulo set korun:

> `GEMINI_API_KEY`

> `NEXT_PUBLIC_API_URL`

## 📝 Future Improvements
Multi-language support (Bangla & English).

Cloud storage integration (Google Drive/Dropbox).

More advanced data visualization.

Developed with ❤️ by Atul Paul
