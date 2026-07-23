# 🩺 MEDOR - Medical Report Decoder

## 📌 Overview

MEDOR is an AI-powered Medical Report Decoder that helps users understand laboratory reports in simple English.

Users can upload a PDF or scanned laboratory report and receive:

- Overall health summary
- Detection of abnormal values
- Plain-English explanations
- Questions to discuss with a doctor
- Medical disclaimer

---

## ✨ Features

- 📄 Digital PDF Extraction (PyMuPDF)
- 🖼 OCR Support for Scanned Reports (Tesseract OCR)
- 🤖 AI Medical Report Parsing (Groq Llama 3.3 70B)
- 📊 Automatic Range Analysis
- 🩺 Overall Health Summary
- 💬 Plain-English Medical Explanations
- 🌐 Gradio Web Interface

---

## 🏗 Project Architecture

Medical Report
      │
      ▼
Text Extraction
      │
      ▼
AI Parsing
      │
      ▼
Range Analysis
      │
      ▼
Medical Explanation
      │
      ▼
Overall Summary
      │
      ▼
Gradio Web Application

---

## 📁 Project Structure

MEDOR/
│
├── app.py
├── medor/
├── sample_reports/
├── outputs/
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore

---

## 🛠 Tech Stack

- Python
- Google Colab
- Gradio
- Groq API
- Llama 3.3 70B
- PyMuPDF
- pdfplumber
- pytesseract

---

## ⚠ Disclaimer

This project is for educational purposes only.
It does not provide medical diagnosis or treatment advice.

Always consult a qualified healthcare professional.

---

## 👨‍💻 Author

Kishore S
=======
# MEDOR
AI-powered Medical Report Decoder that converts complex lab reports into simple, patient-friendly explanations using OCR, LLMs, and rule-based medical intelligence.