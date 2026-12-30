# AccuKnox AI Security Engineer Trainee: Problem Statement

Murshid M

## Assignment 1

### 1. Books from an API into SQLite

Code: [mock_api.py](question_1/mock_api.py), [get_book.py](question_1/get_book.py)

The API works like a waiter: when it is called, it fetches the books and hands them over to be saved in SQLite.

Assumptions:
- No external API was given, so I built a mock API with FastAPI.
- A book with no year is skipped.
- A repeated book is ignored. A book is the same only if title, author and year all match.

### 2. Student scores, averages and bar chart

Code: [apitest.py](question_2/apitest.py), [get_scores.py](question_2/get_scores.py)

Assumptions:
- Scores come from a mock API, subject by subject.
- A missing score is left out of the average.
- A score below 0 or above 100 is invalid and is also left out.
- I show the average for each student and each subject, and a bar chart of the subject averages.

![Average score per subject](question_2/average_scores.png)

### 3. CSV of users into SQLite

Code: [import_users.py](question_3/import_users.py), [users.csv](question_3/users.csv)

Assumptions:
- Emails are unique, so a repeated email is ignored.
- People with the same name but different emails are different people.
- A person with no email is still a real person, so the email is stored as NULL.
- A row with no name is skipped.

### 4. Most complex Python code

[conformer.py](https://github.com/murshidmujeeb/speech-to-text/blob/main/src/stt/models/conformer.py), from my speech-to-text model.

### 5. Most complex database code

[all_models.py](https://github.com/murshidmujeeb/Med-Ease/blob/main/backend/app/models/all_models.py), from Med-Ease, my pharmacy application.

## Assignment 2

### 1. Self rating

A: can code independently. B: can code under supervision. C: little or no experience.

| Area | Rating |
|---|---|
| LLM | B |
| Deep Learning | B |
| AI | B |
| ML | B |

### 2. High level components of an LLM chatbot

1. **User message:** the user's message goes to the LLM through an API.
2. **Instructions:** they tell the model how it should answer.
3. **Memory:** the model does not remember every chat. Within a conversation, it works from the context window.
4. **Knowledge:** company documents are split into pieces and stored in a vector database.
5. **Retrieval:** for each question, the application fetches the most relevant pieces and adds them to the prompt. This is RAG (Retrieval Augmented Generation).
6. **Action:** the part that carries out actions.
7. **Answer:** the LLM writes the answer from the prompt, following the instructions.

### 3. Vector databases

A vector database stores related data close together, like nearby points on a map.

A normal database search matches word by word. A vector database searches by meaning. If I search for "money", it can also return related things such as "wealth" or "refund". It uses an index to find the nearby points and retrieve them.

## Assignment 3

### A project I am proud of: [speech-to-text](https://github.com/murshidmujeeb/speech-to-text)

1. **What I built:** my own speech-to-text model for a meeting summarizer, trained on my laptop GPU with 100 hours of audio (12.4M parameters).
2. **Why it was hard:** at first there was no language model and the training audio was clean, with 15.4% word error. Adding a language model brought it down to 9.1% on clean test audio.
3. **Where it still fails:** in real meetings, with about 73% error on headset audio. Real rooms sound very different from clean training audio, so training on meeting and noisy audio is my next step.
