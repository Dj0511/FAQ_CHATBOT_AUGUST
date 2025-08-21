Here's the `README.md` file for  PopTalk FAQ Chatbot:

```markdown
# PopTalk FAQ Chatbot

An intelligent FAQ chatbot for PopTalk that uses natural language processing to answer user questions about the platform.

## Features

- **Intent Detection**: Automatically detects user intent (greeting, FAQ query, small talk, or fallback)
- **Natural Language Understanding**: Uses Google Gemini LLM to understand questions and provide accurate answers
- **Streamlit UI**: Clean, interactive chat interface
- **FAQ Database**: Answers based on a comprehensive JSON FAQ database
- **Smart Routing**: Routes queries to appropriate response handlers based on intent

## Installation

1. Clone this repository
2. Install required dependencies:
```bash
pip install streamlit langchain-google-genai transformers python-dotenv
```

3. Set up your Google Gemini API key:
   - Create a `.env` file in the root directory
   - Add your API key: `GOOGLE_API_KEY=your_api_key_here`

## File Structure

```
popTalk-chatbot/
├── app.py # Main Streamlit application
├── faq_llm.py # LLM integration and FAQ processing
├── popTalk_faq.json # FAQ database (JSON format)
├── .env # Environment variables (API keys)
├── .gitignore # Git ignore file
└── README.md # This file
```

## Usage

1. Run the chatbot:
```bash
streamlit run app.py
```

2. Open your browser and navigate to the local URL shown in the terminal

3. Start chatting! Try questions like:
   - "Hi"
   - "How do I reset my PopTalk password?"
   - "Can I report inappropriate content?"
   - "Is PopTalk available worldwide?"
   - "Tell me a joke"

## FAQ Database Format

The `popTalk_faq.json` file contains questions and answers in this format:
```json
[
  {
    "question": "Does PopTalk support live streaming?",
    "answer": "Yes, PopTalk Live lets users stream events, concerts, and fan Q&A sessions in real time."
  },
  {
    "question": "How do I reset my PopTalk password?",
    "answer": "Go to the login screen, click 'Forgot Password', and follow the instructions to reset it."
  }
]
```

## How It Works

1. **Intent Detection**: The system first classifies user input into categories:
   - Greeting: "hi", "hello", etc.
   - Small talk: "how are you", "tell me a joke", etc.
   - FAQ queries: Questions about PopTalk features
   - Fallback: Unrecognized queries

2. **FAQ Processing**: For FAQ queries, the LLM:
   - Reads the entire FAQ database
   - Finds the most relevant question-answer pair
   - Generates a natural, conversational response

3. **Response Generation**: The system provides:
   - Pre-defined responses for greetings and small talk
   - LLM-generated answers for FAQ questions
   - Helpful fallback suggestions for unrecognized queries

## Technologies Used

- **Streamlit**: Web application framework
- **Google Gemini LLM**: Natural language processing
- **LangChain**: LLM integration and prompt management
- **Transformers** (optional): HuggingFace zero-shot classification

## Customization

- Modify `popTalk_faq.json` to add/update questions and answers
- Adjust intent detection keywords in `app.py`
- Customize response templates in `faq_llm.py`

## Support

For issues or questions, please check:
- The FAQ database for existing answers
- The intent detection keywords in the code
- Your API key configuration in the `.env` file
