🤖 AI Customer Support Chatbot
An AI-powered customer support chatbot built with Python, Streamlit, Pandas, and Google Gemini. The application allows businesses to upload a knowledge base in CSV format and provide intelligent responses to customer inquiries through a conversational interface.

🚀 Features
Interactive chat interface
CSV-based knowledge base upload
AI-generated responses using Google Gemini
Conversation history
User-friendly Streamlit dashboard
Environment variable support for secure API key management
📊 How It Works
Upload a CSV file containing frequently asked questions and answers.
The application processes the knowledge base.
Users can ask questions through the chat interface.
Gemini generates responses based on the uploaded information.
🛠️ Tech Stack
Python
Streamlit
Pandas
Google Gemini API
Python Dotenv
📁 Project Structure
ai-customer-support-chatbot/
│
├── app.py
├── faq.csv
├── requirements.txt
├── .env
├── .gitignore
└── README.md
⚙️ Installation
Clone the repository
git clone https://github.com/jairguerrerol/AI-Customer-Support-Chatbot
cd ai-customer-support-chatbot
Create a virtual environment
python -m venv venv
Activate the virtual environment
Windows:

venv\Scripts\activate
Install dependencies
pip install -r requirements.txt
🔐 Environment Variables
Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here
▶️ Run the Application
streamlit run app.py
💡 Example Use Cases
Customer support automation
Small business FAQ assistant
Internal company knowledge base chatbot
Service information assistant
AI-powered self-service support
🎯 Skills Demonstrated
API Integration
Prompt Engineering
Data Processing with Pandas
AI Application Development
Streamlit Dashboard Development
Environment Variable Management
Git & GitHub Workflow
📜 License
This project is licensed under the MIT License.