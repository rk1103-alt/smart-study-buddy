# Smart Study Buddy Reflection

## Project Overview

Smart Study Buddy is a Flask web application that helps students turn class notes into practice questions using Google Gemini AI. Generated study questions and the original notes are stored in a SQLite database for later review.


## Student 1: Robert Kipruto

### Interaction 1: Building the Initial Frontend and Backend
- We focused on building a basic single-page application where a user can input notes, click a button, and see AI-generated questions.
- To do this we prompted the AI Copilot to: "Create a Python Flask backend with a SQLite database, and an HTML/JS frontend with a text box, a button, and a div to display results."
- The AI Copilot generated the initial code structure for `app.py`, `index.html`, and `requirements.txt`. It set up the database schema and the basic routes.
- Then next we tested it locally and it loaded the UI. However, we discovered our OpenAI account had no credits, so we had to opt to a free alternative.

### Interaction 2: Troubleshooting the Blank Page (Frontend JS)
-When we clicked the "Generate" button, the webpage went completely blank instead of showing the loading text.
- We asked the AI Copilot: "My HTML page goes blank when I click the button. Here is my JavaScript, can you find the syntax error?"
- The AI Copilot provided a corrected version of the `index.html` file, ensuring the `DOMContentLoaded` event listener and element IDs matched perfectly.
- We replaced our old HTML with the new one, hard-refreshed the browser (`Ctrl + Shift + R`), and the UI loaded correctly.

### Interaction 3: Solving the "Ghost Server" Database Error
- **We wanted to get the full workflow working, but we kept getting an old `502 Bad Gateway` error in the browser and a generic "Question generation failed" error in the terminal.
- We asked the AI Copilot: "Why is my terminal showing the old error message even after I updated the code to use Gemini and print the error?"
- The AI Copilot realized that our old Python server was still running in the background on Port 5000. The new server never actually started.
- We used the terminal command `netstat -ano | findstr :5000` to find the old PID, and `taskkill /PID [number] /F` to forcefully kill it. After restarting, the new debug statements appeared, and we finally saw the real error.

---

## Student 2: Shafer, Cassidey J

### Interaction 1: Setting Up the Local Environment
- Getting the project running on my own computer after cloning it from GitHub, so I could test the app.
- I asked Copilot: "I cloned this repository but when I run `python app.py` I get an error about the GEMINI_API_KEY missing. How do I fix this?"
- Copilot explained that the `.env` file is ignored by Git for security reasons and provided instructions on how to create a local `.env` file and where to generate a free Google Gemini API key.
- I created the `.env` file, added my own key, installed the requirements, and successfully started the server on my machine.

### Interaction 2: Fixing the Outdated AI Model Error
- When we first tried to generate questions, we got a `404 Not Found` error in the terminal.
- We asked Copilot: "What does `models/gemini-1.5-flash-latest is not found` mean and how do we fix it?"
-Copilot explained that Google frequently updates and retires model names. It suggested changing the code to use `gemini-1.5-flash` or `gemini-2.5-flash` which are the currently supported models.
-We updated the model name in `app.py`, restarted the server, and the AI successfully generated questions without the 404 error.

### Interaction 3: Added OpenRouter a free AI
- We wanted to add OpenRouter a free  AI provider as backup because we were worried about hitting rate limits on Gemini. 
- We prompted Copilot to switch the app to use OpenRouter with the meta-llama/llama-3.2-3b-instruct:free model.
- When we tested it, the app crashed with a 404 error because OpenRouter had removed the free version of that specific model.
-We went back to Copilot and asked it to update the model string to nvidia/nemotron-3-ultra-550b-a55b:free. We restarted the server, and it worked perfectly, giving us a free backup provider.
