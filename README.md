# 🧠 Prompt Refinement Pipeline for AI Assistant

## 📌 Overview
This project implements a **Prompt Refinement Layer** that transforms messy, unstructured user inputs into clean, structured prompts before sending them to an LLM.

The goal is to improve response quality, consistency, and user experience in AI-based helper chat systems.

---

## 🎯 Objective
Users often provide vague or noisy inputs.  
This system:

- Cleans raw user input
- Identifies user intent
- Extracts key entities
- Detects missing information
- Outputs structured JSON for better LLM responses

---

## 🏗️ Architecture

User Input

↓

Preprocessing (Rule-Based Cleaning)

↓

Prompt Refiner (LLM - Ollama)

↓

Structured JSON Output

↓

Validation + Fallback

↓

Final Prompt (Helper Chat)


---

## ⚙️ Features

- 🔹 Rule-based text preprocessing
- 🔹 LLM-based prompt refinement (Ollama - llama3)
- 🔹 Strict JSON output format
- 🔹 Few-shot prompting for consistency
- 🔹 Validation layer for JSON correctness
- 🔹 Fallback handling for invalid outputs
- 🔹 Clarification handling for unclear inputs
- 🔹 Exit command support

---


---

## 🚀 Installation

### Clone the repository

git clone https://github.com/your-username/prompt-refiner.git
cd prompt-refiner

## Install dependencies

pip install -r requirements.txt

## Install and run Ollama

ollama pull llama3
ollama run llama3

▶️ Usage

Run the application:

python main.py

Example:

Enter your query: payment failed idk why
🧪 Sample Output
{
  "intent": "payment_issue",
  "cleaned_query": "User is unable to make a successful payment",
  "entities": ["payment"],
  "missing_info": ["error message", "amount"],
  "confidence": 0.8
}

## 📌 Task Description

Built a prompt refinement pipeline using rule-based preprocessing and LLM (Ollama) to convert unstructured user input into structured JSON for improved response quality.

## Author
Akshayaa