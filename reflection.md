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
- We wanted to get the project running on a second computer after cloning it from GitHub so we could develop and test the application.
- We asked the AI Copilot how to configure the local environment, install the required dependencies, and set up the API key.
- The AI Copilot explained that the `.env` file is ignored by Git for security reasons and provided instructions on creating a local `.env` file and obtaining an OpenRouter API key.
- We created the `.env` file, added the API key, installed the requirements, and successfully started the server.

### Interaction 2: Implementing Study History
- We wanted to allow users to access previously generated study sessions rather than losing their questions when refreshing or closing the webpage.
- We asked the AI Copilot how to retrieve previously saved study sessions from the SQLite database and allow users to open and delete them.
- The AI Copilot provided GET and DELETE routes for `app.py` and JavaScript functions for retrieving, displaying, and deleting saved study sessions in `index.html`.
- We integrated the code into the existing application and added functionality to automatically refresh the study history whenever a session is generated or deleted.

### Interaction 3: Added OpenRouter a free AI
- We wanted to add OpenRouter a free  AI provider as backup because we were worried about hitting rate limits on Gemini. 
- We prompted Copilot to switch the app to use OpenRouter with the meta-llama/llama-3.2-3b-instruct:free model.
- When we tested it, the app crashed with a 404 error because OpenRouter had removed the free version of that specific model.
-We went back to Copilot and asked it to update the model string to nvidia/nemotron-3-ultra-550b-a55b:free. We restarted the server, and it worked perfectly, giving us a free backup provider.
### Interaction 4: Implementing AI-Generated Answers
- We wanted to generate answers alongside the practice questions so users could check their understanding.
- We asked the AI Copilot how to modify the existing AI prompt to generate both questions and answers and add buttons to show and hide the answers.
- The AI Copilot provided an updated prompt, JSON response format, validation code, and JavaScript for displaying the questions and answers.
- During implementation, we encountered a Python syntax error caused by incorrect indentation in the validation loop. We provided the error to the AI assistant and used the corrected code to revise `app.py`. We also maintained compatibility with previously saved questions that did not contain answers.

### Interaction 5: Improving the User Interface
- We wanted to improve the application's layout by moving the study history into a sidebar instead of displaying it underneath the practice questions.
- We asked the AI Copilot: "Can we put the history in the sidebar?" We also requested that the original color scheme be maintained.
- The AI Copilot provided an updated HTML structure and CSS Flexbox styling to separate the webpage into a header, study history sidebar, and main study area.
- We revised the layout to maintain the original colors and added a New Session button that allows users to clear their current workspace without deleting previously saved study sessions.
