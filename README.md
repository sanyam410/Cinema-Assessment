# Cinema Assessment

A cinema knowledge assessment website for people who love films and want
to explore how much they know about cinema.

## About the Project

Cinema Assessment is an interactive quiz covering 12 dimensions of
cinema, including film knowledge, directing, cinematography, editing,
sound and music, screenwriting, film history, world cinema, and film
theory.

Each assessment contains 120 multiple-choice questions. The questions
are untimed, and users receive an overall score, results for each
dimension, and explanations for the questions.

## Features

-   12 dimensions of cinema
-   A question bank of 360 multiple-choice questions
-   120 questions selected for each assessment, with 10 from each
    dimension
-   Four options for each question
-   One correct answer and an explanation
-   Untimed assessments
-   Overall score and dimension-wise results
-   Review of answers after completing the assessment
-   Cinematic intermissions featuring memorable film dialogue
-   Responsive, editorial-style design

## Built With

-   Python and Flask
-   MongoDB
-   HTML and CSS
-   JSON for the question bank
-   Render for deployment

## How It Works

1.  Questions are stored in a JSON question bank and loaded into
    MongoDB.
2.  When a user starts an assessment, the app selects 120 questions
    across the 12 dimensions.
3.  Answers are saved during the assessment.
4.  Once completed, the app calculates the overall score and scores for
    each dimension.
5.  Users can review their answers and read explanations.

## Run Locally

1.  Clone this repository.

2.  Install the required packages:

    ``` bash
    pip install -r requirements.txt
    ```

3.  Set the required environment variables, including your MongoDB
    connection string (`MONGO_URI`) and Flask secret key (`SECRET_KEY`).

4.  Make sure your MongoDB database is configured and the question bank
    has been imported.

5.  Start the app:

    ``` bash
    python app.py
    ```

6.  Open the local address shown in your terminal, usually
    `http://127.0.0.1:5000`.

## Note

The question bank was developed with AI assistance using established
cinema knowledge and organised into 12 dimensions. It is intended as an
enthusiast-focused cinema assessment, not a formally certified
examination.

------------------------------------------------------------------------

Made for people who love cinema.
