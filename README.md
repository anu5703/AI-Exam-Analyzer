# 💸 AI Expense Tracker

An AI-powered expense tracking web app that converts natural language inputs into structured financial insights, visual analytics, and spending recommendations.

---

## 🚀 Features

* 🧠 **Natural Language Input**

  * Enter expenses like:

    ```
    4k on swiggy, 2k on uber, 1500 on amazon
    ```
  * No strict format required

* 🤖 **LLM-Based Processing**

  * Parses expenses
  * Categorizes spending
  * Calculates totals
  * Generates insights

* 📊 **Donut Chart Visualization**

  * Clean and modern chart
  * Category-wise spending breakdown
  * Centered total display
  * Side legend for clarity

* 📈 **Smart Insights**

  * Spending patterns
  * Highest expense category
  * Actionable suggestions

* 🎨 **Modern UI**

  * Glassmorphism design
  * Gradient background
  * Interactive cards
  * Smooth UX

* 🔁 **Input Persistence**

  * Previously entered input stays visible for verification

---

## 🧱 Tech Stack

* **Backend:** Python, Flask
* **Frontend:** HTML, CSS
* **Visualization:** Matplotlib
* **AI Model:** Google Gemini (`gemini-2.5-flash-lite`)

---

## 📂 Project Structure

```
expense-tracker/
│
├── app.py
├── llm.py
├── parser.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── .env
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

---

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install flask matplotlib python-dotenv google-genai
```

---

### 4. Add your API key

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 5. Run the app

```
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User enters expenses in natural language
2. Input is sent to Gemini LLM
3. LLM:

   * extracts items
   * categorizes expenses
   * computes totals
   * generates insights
4. Flask renders:

   * donut chart
   * breakdown
   * insights

---

## 📌 Example Input

```
Spent 900 on swiggy, 1200 on amazon, 600 on uber, 1100 on instamart and 3000 in rent
```

---

## 📊 Output Includes

* Total spending
* Category-wise breakdown
* Highest spending category
* Donut chart visualization
* AI-generated insights

---

## ⚠️ Limitations

* Depends on LLM accuracy
* May occasionally miscategorize or miscalculate
* Free API tier has request limits

---

## 🚀 Future Improvements

* 📅 Expense history tracking
* 📈 Monthly analytics dashboard
* 💡 Budget recommendations
* 🔔 Alerts for overspending
* ⚡ Interactive charts

---

## 💡 Key Learnings

* LLM-based data extraction and structuring
* Prompt engineering for reliable outputs
* Building AI-powered full-stack apps
* UI/UX design for data-driven applications

---

## 📜 License

This project is for educational and portfolio purposes.

---

## 🙌 Acknowledgements

* Google Gemini API
* Flask
* Matplotlib

---

## ⭐ If you like this project

Give it a star ⭐ and share feedback!
