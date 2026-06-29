# AI Voice Patient Bot

## Overview

This project is an AI-powered voice patient simulator built for the Pretty Good AI Engineering Challenge.

The bot automatically calls the Pretty Good AI test line using Twilio, simulates realistic patient scenarios, and interacts with the AI receptionist through natural voice conversations. Each call uses a randomly selected patient profile and maintains conversation history throughout the interaction.

The goal of the project is to create realistic patient behavior, evaluate voice agent performance, and identify conversation quality issues through real phone calls.

---

## Features

- Automated outbound phone calls using Twilio
- Random patient scenario selection
- Natural conversational behavior powered by OpenAI
- Conversation memory throughout each call
- Multiple patient personalities and goals
- Call recording and transcription support
- Real-world testing against the Pretty Good AI receptionist

---

## Project Structure

```
VOICEBOT/
│
├── app.py                # Flask voice server
├── make_call.py          # Starts an outbound phone call
├── patients.py           # Patient scenarios
├── BUG_REPORT.md
├── ARCHITECTURE.md
├── requirements.txt
├── .env.example
└── README.md
```

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file with the following values:

```
OPENAI_API_KEY=
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=
```

---

## Running the Project

Start the Flask server:

```bash
python app.py
```

Expose the local server using ngrok:

```bash
ngrok http 5000
```

Update the ngrok URL inside `make_call.py`, then start an outbound call:

```bash
python make_call.py
```

---

## Technologies

- Python
- Flask
- OpenAI API
- Twilio Voice API
- ngrok

---

## Notes

This project was designed to simulate realistic patient phone calls rather than scripted benchmark conversations. Different patient profiles are randomly selected to create diverse and natural interactions for testing the AI receptionist.