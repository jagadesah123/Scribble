# 📝 Scribble to Digital

Messy Notes Image → Clean Text + To-Do List

## 🔧 Tech Stack

- **Python** – Core language
- **Streamlit** – UI framework
- **OpenCV** – Image enhancement
- **EasyOCR** – OCR text extraction
- **Google Gemini API** – Context correction & task extraction

## 📁 Project Structure

scribble/
│
├ app.py
├ requirements.txt
├ README.md
├ .env (Create this for your API key)
│
├ utils/
│   ├ ocr_processor.py
│   ├ ai_processor.py
│   └ file_export.py

## 📦 Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 Set Gemini API Key

1. Create a `.env` file in the root directory.
2. Add your Gemini API key:
```env
GEMINI_API_KEY="your_api_key_here"
```


## 🧠 Functionalities Breakdown

### 1️⃣ OCR Enhancement (Brighten + Clean Image)
- Improves messy notes before OCR processing
- Uses OpenCV to enhance contrast and clarity
- Applies binary thresholding for optimal text extraction

### 2️⃣ Contextual Logic (GenAI)
- Fixes wrong words detected by OCR
- Repairs broken sentences
- Corrects spelling errors using context

### 3️⃣ To-Do Extraction
- Separates tasks from general notes
- Identifies action items
- Organizes output in a structured format

## ▶️ Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📝 How It Works

1. **Upload** a messy handwritten notes image
2. **View** the original and enhanced versions
3. **Extract** raw OCR text
4. **Click** "Convert to Digital" to:
   - Clean the text using AI
   - Extract and organize to-do items
   - Generate formatted output

## 🛠️ File Descriptions

- **app.py** – Main Streamlit application with UI and workflow
- **utils/** – Helper functions for image enhancement, OCR, and AI processing
- **requirements.txt** – Python dependencies

---

Made with ❤️ for cleaner notes!
