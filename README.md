# 🎬 CineSchema

Transform movie descriptions into structured metadata using AI.

CineSchema is an AI-powered web application that extracts structured movie information from unstructured text. Built with **Streamlit**, **LangChain**, **Mistral AI**, and **Pydantic**, it converts natural language movie descriptions into clean, validated JSON containing essential movie metadata.

---

## ✨ Features

* 🎬 Extracts movie title
* 📅 Identifies release year
* 🎭 Detects director
* 👥 Extracts cast
* 🏷 Recognizes genres
* ⭐ Extracts IMDb rating
* 📝 Generates a concise plot summary
* 📦 Produces structured JSON output using Pydantic
* 🎨 Modern, responsive Streamlit interface

---

## 🖥️ Demo

> Add a screenshot of your application here.

```text
screenshots/app.png
```

Example:

```markdown
![CineSchema UI](screenshots/app.png)
```

---

## 🛠️ Tech Stack

| Category        | Technologies  |
| --------------- | ------------- |
| Frontend        | Streamlit     |
| LLM             | Mistral AI    |
| Framework       | LangChain     |
| Data Validation | Pydantic      |
| Language        | Python        |
| Environment     | python-dotenv |

---

## 📂 Project Structure

```text
CineSchema/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
└── screenshots/
    └── app.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/CineSchema.git
cd CineSchema
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal (typically `http://localhost:8501`).

---

## 🚀 How It Works

1. Paste a movie description into the input box.
2. Click **Analyze Movie**.
3. LangChain sends the prompt to the Mistral language model.
4. The model extracts structured movie information.
5. Pydantic validates the output against a predefined schema.
6. CineSchema displays the extracted details along with the corresponding JSON.

---

## 📄 Example Output

```json
{
  "title": "Interstellar",
  "release_year": 2014,
  "genre": [
    "Adventure",
    "Drama",
    "Science Fiction"
  ],
  "director": "Christopher Nolan",
  "cast": "Matthew McConaughey, Anne Hathaway, Jessica Chastain",
  "rating": 8.7,
  "summary": "A group of astronauts travels through a wormhole in search of a new habitable planet as Earth faces environmental collapse."
}
```

---

## 🔮 Future Improvements

* Support multiple LLM providers
* Movie poster retrieval using TMDb API
* Export results as JSON or CSV
* Batch extraction for multiple movie descriptions
* Movie recommendation support
* Docker deployment

---

## 🤝 Contributing

Contributions, feature requests, and suggestions are welcome. Feel free to fork the repository, create a new branch, and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Suraj Manjunatha**

If you found this project helpful, consider giving it a ⭐ on GitHub.
