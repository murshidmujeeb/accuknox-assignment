# AccuKnox AI Security Engineer Trainee: Problem Statement

Murshid M

## Assignment 1

### 1. Books from an API into SQLite

Code: [mock_api.py](question_1/mock_api.py), [get_book.py](question_1/get_book.py)

I think of my API like a waiter in a hotel. When it is called, it goes and gets the books and gives them to the SQLite database. I was not given any external API, so I made a mock one with FastAPI. If a book has no year, I skip it. If the same book comes again, with the same title, author and year, I ignore it and the program continues.

To run it, inside `question_1`:

```
pip install "fastapi[standard]" requests
fastapi dev mock_api.py
python get_book.py      (in a second terminal)
```

### 2. Student scores, averages and bar chart

Code: [apitest.py](question_2/apitest.py), [get_scores.py](question_2/get_scores.py)

I took the scores subject by subject for each student. A score should be between 0 and 100, so anything above 100 or below 0 is not counted, and a missing score is also left out. I show the average for each student and for each subject, and the bar chart shows the subject averages.

To run it, inside `question_2`, install matplotlib, start `fastapi dev apitest.py` and then run `python get_scores.py` in a second terminal.

![Average score per subject](question_2/average_scores.png)

### 3. CSV of users into SQLite

Code: [import_users.py](question_3/import_users.py), [users.csv](question_3/users.csv)

Subash is a real person but has no email, so I keep them and store the email as NULL. Repeated users are ignored. Many people can have the same name, but email is always unique, so two people with the same name and different emails are two different people. A row without a name is skipped.

To run it, inside `question_3`: `python import_users.py`

### 4. Most complex Python code

[conformer.py](https://github.com/murshidmujeeb/speech-to-text/blob/main/src/stt/models/conformer.py), from my speech-to-text model.

### 5. Most complex database code

[all_models.py](https://github.com/murshidmujeeb/Med-Ease/blob/main/backend/app/models/all_models.py), from Med-Ease, my pharmacy application.

## Assignment 2

### 1. Self rating

LLM: B, Deep Learning: B, AI: B, ML: B

### 2. High level components of an LLM chatbot

When I chat with a bot, my message goes to the LLM through its API, and the model works out what I am saying and writes a reply following its instructions. The model does not remember every chat. Inside one conversation, what it has is the context window.

For company documents, we store them in pieces in a vector database. For each question, the application fetches the closest pieces and puts them in the prompt, and the LLM answers from that. This is called RAG. Some bots can also do actions, not only answer.

Before the answer is shown, I would check that it comes from those pieces. If nothing relevant is found, the bot should say it does not know.

### 3. Vector databases

A vector database stores related data together, or nearby. If I search with a word like money, it can bring back things related to it, like wealth or refund. A normal database only searches word by word, but a vector database searches by meaning. It looks for nearby points on the map, and it uses an index to find them.

As a problem, take a nutrition club where staff ask about club rules in their own words, not the words written in the documents. I would choose pgvector, because I have already used Supabase, which runs on Postgres, so everything can stay in one place.

## Assignment 3

### A project I am proud of: [speech-to-text](https://github.com/murshidmujeeb/speech-to-text)

I wanted to build a Chrome extension that summarizes meetings. There were many ready options, but I wanted to build and test my own model, so I started on my own laptop GPU, with 100 hours of audio and a 12.4M parameter model.

It was hard because at first I trained on plain audio with no language model, and the word error was 15.4%. After adding a language model it came down to 9.1% on clean test audio.

It still fails in real meetings, with about 73% error on headset audio. That is my next thing to fix.
