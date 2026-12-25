# AI Voice Assistant

An AI Voice Assistant built using **Python and Django** that allows users to interact with a web application through voice commands or text input. The main goal of this project is to make common browser activities easier by allowing users to open websites and perform basic actions without manually typing URLs.

Instead of navigating to websites one by one, users can enter a command or use their microphone to request an action. The application processes the command and redirects the user to the corresponding website.

## Project Overview

The AI Voice Assistant provides a simple interface where users can:

- Give commands using their voice.
- Enter commands through a text input field.
- Open supported websites using simple instructions.
- Receive spoken and text-based feedback after processing a command.

For example, a user can say **"Open YouTube"**, and the application processes the command and redirects the browser to YouTube.

The project combines Python-based backend logic with a simple frontend interface to demonstrate how voice recognition and web application functionality can work together.

## Features

### 1. Voice-Based Interaction
- Uses the SpeechRecognition Python library to capture and recognize voice input.
- Converts spoken commands into text.
- Passes the recognized text to the Django backend for processing.

### 2. Text-Based Commands
- Users can enter commands manually instead of using the microphone.
- The application processes the entered text using the same command-handling logic.

### 3. Website Navigation
- Supports opening configured websites based on user commands.
- Examples include:
  - YouTube
  - WhatsApp Web
  - Instagram
  - Other websites configured in the application.

### 4. Text-to-Speech Feedback
- Uses the pyttsx3 library to generate spoken responses.
- Provides feedback after processing a command.
- For example: "Opening WhatsApp."

### 5. Simple User Interface
- Built using HTML, CSS, and JavaScript.
- Provides controls for starting voice input and entering text commands.
- Displays responses to the user's requests.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language and backend logic |
| Django | Backend web framework |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| SpeechRecognition | Converts speech into text |
| pyttsx3 | Converts text responses into speech |

## How the Application Works

The application follows a straightforward request-processing flow:

1. The user opens the Django application in a browser.
2. The user either enters a command manually or starts voice input.
3. For voice input, SpeechRecognition processes the audio and converts it into text.
4. The command is sent to the Django backend.
5. Django processes the command and identifies the requested website or action.
6. The application returns the corresponding response or navigation result.
7. The assistant provides feedback through text and speech.

### Example

**User command:**

`Open YouTube`

**Processing:**
- The command is received by the application.
- The backend identifies the requested website.
- The application maps the command to the configured YouTube URL.

**Result:**

The browser navigates to YouTube, and the assistant provides a confirmation response.

## Project Structure

The project is organized into a Django application structure.

```text
AI-VOICE-ASSISTANT/
│
├── virtualassistant/
│   │
│   ├── manage.py
│   │
│   ├── virtualassistant/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── userapp/
│   │   ├── __init__.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── ...
│   │
│   └── templete/
│       └── ...
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: This is a representative structure. The exact files and template folder names may differ slightly in the repository.*

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YashwanthRohan/AI-VOICE-ASSISTANT.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-VOICE-ASSISTANT
cd virtualassistant
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\env\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r ../requirements.txt
```

### 6. Run Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Django Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

`http://127.0.0.1:8000/`

The application should now be accessible locally.

## Example Commands

The following are examples of commands supported through the configured command-handling logic:

| Command | Expected Action |
|---|---|
| Open YouTube | Opens YouTube |
| Open WhatsApp | Opens WhatsApp Web |
| Open Instagram | Opens Instagram |
| Open Spotify | Opens Spotify |

The supported commands depend on the website mappings implemented in the backend.

## Learning Outcomes

While developing this project, I explored:

- Building a web application using the Django framework.
- Understanding how frontend requests communicate with backend views.
- Working with voice recognition to convert speech into text.
- Processing user commands using Python.
- Using text-to-speech functionality to generate spoken responses.
- Connecting frontend interactions with backend functionality.
- Organizing a Python project using a Django application structure.

## Current Limitations

This project is currently designed as a local development application and has some limitations:

- Voice recognition may depend on microphone access, audio quality, and network availability.
- The assistant primarily handles commands supported by its configured command mappings.
- It does not currently provide unrestricted natural-language understanding.
- Some websites may require users to log in separately.
- The application has not been deployed as a publicly accessible production service.

## Future Improvements

Some improvements that could be considered in future versions:

- Integrating an AI-based language model to understand more flexible user commands.
- Improving error handling for unclear or unrecognized voice input.
- Supporting more websites and application actions.
- Adding authentication and user-specific settings.
- Improving the interface and making it responsive across devices.
- Deploying the application so that it can be accessed outside the local development environment.

## Author

**Yashwanth Rohan**

GitHub: [YashwanthRohan](https://github.com/YashwanthRohan)

---

*This project was developed as a practical exploration of Python, Django, voice recognition, and text-to-speech technologies.*
