# 🩺 MEDOR — Medical Report Decoder

An AI-powered application that reads medical lab reports and explains them in plain, non-medical language — flagging abnormal values, generating a doctor-ready summary, and suggesting questions to ask your healthcare provider.

## ✨ Features

### 📸 Screenshots

**Home Page**
![MEDOR Home](screenshots/ui_home.png)

**Analysis Result**
![Analysis Result](screenshots/analysis_result.png)

- 📄 Upload a lab report (PDF)
- 🧪 Automatically identify test values (Hemoglobin, WBC, Glucose, Cholesterol, etc.)
- 📊 Compare values against normal reference ranges
- ⚠️ Abnormal-first results view, so the important findings surface immediately
- 🤖 Plain-English explanations generated via LLM
- 📋 Overall health summary in a few sentences
- 🩺 Suggested questions to ask your doctor
- ⚠️ Clear medical disclaimer on every result

## 🛠 Tech Stack

**App**
- Python
- Gradio

**AI**
- Groq API (Llama 3.3 70B)

**Parsing & Data**
- PyMuPDF (digital PDF text extraction)

**Tools**
- Git
- GitHub
- VS Code

## 🏗 Architecture

```
User
  │
  ▼
Gradio Web App
  │
  ├── Upload Report (PDF)
  │
  ▼
Text Extraction (PyMuPDF)
  │
  ▼
Structured Test Extraction (Groq LLM → JSON)
  │
  ▼
Compare Against Normal Ranges
  │
  ▼
Abnormal-First Sorting
  │
  ▼
LLM Explanation + Summary + Doctor Questions
  │
  ▼
Results Displayed in Gradio UI
```

## 📁 Folder Structure

```
MEDOR
│
├── medor
│   ├── app.py          # Gradio app entry point
│   ├── extract.py      # PDF text extraction
│   ├── parser.py       # Structured test-value extraction (Groq)
│   ├── ranges.py       # Normal reference range lookups
│   ├── explain.py      # Plain-English explanations + doctor questions
│   ├── summary.py      # Overall health summary generation
│   └── utils.py        # Shared helper functions
│
├── outputs
│   └── explained_report.json
│
├── sample_reports
│   └── digital
│
├── screenshots
│   ├── ui_home.png
│   └── analysis_result.png
│
├── requirements.txt
├── LICENSE
└── README.md
```

## 🚀 Installation

**Clone Repository**
```bash
git clone https://github.com/Kishore2K04/MEDOR.git
cd MEDOR
```

**Set Up Environment**
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
```

**Add Your Groq API Key**

Create a `.env` file in the project root:
```
GROQ_API_KEY=your_key_here
```

**Run the App**
```bash
python medor/app.py
```

## 📖 Usage

1. Launch the app and open the Gradio link in your browser.
2. Upload a digital (text-based) PDF lab report.
3. MEDOR extracts test values automatically.
4. Abnormal values are flagged and shown first.
5. Read the plain-English explanation and overall summary.
6. Review the suggested questions to ask your doctor.

## 📌 Version 1 Features

- PDF Upload
- Structured Test Extraction
- Range Comparison & Flagging
- Abnormal-First Display
- LLM-Generated Explanations
- Overall Health Summary
- Doctor Questions

## 🚧 Current Limitations

- Only supports digital (text-based) PDFs — scanned/photographed reports not yet supported
- Reference ranges default to general adult values when a report doesn't print its own range
- Not a diagnostic tool — general education only
- Single-report analysis (no history tracking yet)

## 🚀 Roadmap (Version 2)

- OCR support for scanned reports and photos (pytesseract)
- OCR confidence scoring
- Lifestyle and diet suggestions
- Small biomedical NER model as an extraction cross-check
- Session history / saved reports
- Deployment on Hugging Face Spaces or Streamlit Cloud

## 📄 License

MIT License

## 👨‍💻 Author

Developed by **Kishore S**<br>
Computer Science Engineering Student<br>
AI & Full-Stack Developer