# AI Interview Answer Evaluator (NLP)

An AI-powered tool that evaluates interview answers by comparing a candidate’s response with an ideal answer using semantic similarity.
The system uses sentence embeddings to measure how close the candidate’s answer is to the expected response.

---

## 📌 Overview

This project demonstrates how techniques from Natural Language Processing can be used to automatically evaluate interview answers.
Instead of checking for exact keywords, the system analyzes the **meaning of the response** and compares it with a reference answer.

The application provides:

* Automated answer evaluation
* Semantic similarity scoring
* Instant feedback for interview practice
* Interactive web interface

---

## 🧠 Technologies Used

* Python
* Streamlit
* Sentence Transformers
* PyTorch

These tools allow the system to generate sentence embeddings and compute similarity between answers.

---

## 📂 Project Structure

```
AI-Interview-Evaluator
│
├── app.py
├── questions.txt
└── README.md
```

### File Descriptions

**app.py**
Main application file containing the evaluation logic and the Streamlit user interface.

**questions.txt**
Dataset containing interview questions and their ideal answers.

**README.md**
Project documentation explaining the system.

---

## 📄 Dataset Format

The `questions.txt` file contains interview questions and their ideal answers.

Each line must follow this format:

```
Question | Ideal Answer
```

Example:

```
What is Natural Language Processing?|Natural Language Processing is a field of artificial intelligence that enables computers to understand and process human language.

What is tokenization?|Tokenization is the process of breaking text into smaller units such as words or sentences called tokens.
```

The system reads this dataset and generates embeddings for the ideal answers.

---

## ⚙️ Installation

1. Clone the repository

```
git clone https://github.com/harithaharikumar100-gif/AI-Interview-Answer-Evaluator.git
cd AI-Interview-Answer-Evaluator
```

2. Install dependencies

```
pip install streamlit sentence-transformers
```

---

## ▶️ Running the Application

Run the Streamlit application using:

```
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 🧩 How It Works

1. The system loads interview questions and ideal answers from `questions.txt`.
2. Ideal answers are converted into vector embeddings.
3. When a user submits an answer:

   * The answer is converted into an embedding.
   * Cosine similarity is calculated between the user answer and the ideal answer.
4. The similarity score is used to evaluate the response and generate feedback.

---

## 📊 Example

**Question**

```
What is tokenization?
```

**User Answer**

```
Tokenization is splitting text into words or sentences.
```

**Output**

```
Similarity Score: 88%

Good answer. You covered the main idea.
```

---

## 🚀 Features

* Semantic answer evaluation
* Instant scoring system
* Feedback based on similarity score
* Support for multiple interview questions
* Interactive web interface

---

## 📈 Possible Improvements

Future enhancements could include:

* Adding more interview topics
* Grammar and keyword analysis
* Multi-question interview simulation
* Detailed feedback generation
* Support for larger datasets

---

## 🎯 Project Goal

The goal of this project is to demonstrate how NLP models can be used to evaluate textual responses automatically and assist users in preparing for technical interviews.

---

## 👨‍💻 Author

Haritha P

---

## ⭐ Contribution

Feel free to fork this repository, improve the model, or add more interview questions.
