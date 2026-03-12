  FinTel - Alternative Credit Scoring System (API & MVP)

This project is an alternative credit scoring engine based on telecommunications data. It is designed to promote financial inclusion for "unbanked" or "underbanked" individuals who lack traditional credit histories.

Developed as a Minimum Viable Product (MVP), this system utilizes a rule-based algorithm to assess a customer's risk profile, provides a RESTful API built with Flask, and logs historical queries using an SQLite database.

  Tech Stack
* *Backend:* Python, Flask
* *Database:* SQLite
* *Frontend:* HTML, CSS (Bootstrap 5), Jinja2
* *Architecture:* RESTful API, MVC-like structure, Rule-Based Decision Engine

  Business Logic
Instead of relying on traditional banking records, the algorithm analyzes alternative data points (proxy data):
1. **Payment Habits:** Average invoice delay (in days) and active auto-payment mandates.
2. **Income Estimation:** Mobile device segment (Premium, Mid-range, Entry-level).
3. **Lifestyle Stability:** Location stability (regular home/work/school routes) and subscriber tenure (in months).

The system processes these inputs to generate a "FinTel Trust Score" ranging from 0 to 1000, instantly returning an approval or rejection recommendation to the bank.

 Installation and Usage

To run this project locally on your machine, follow these steps:

1. Clone or download the repository to your local machine.
2. Navigate to the project folder via the terminal.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
