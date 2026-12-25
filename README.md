# App Popularity Predictor

**Question:** can we guess whether a new app will be popular before it is released?

"Popular" means at least 1 million installs on Google Play.

## What I know before release

| Information | Known before release? | Used in the model? |
|---|---|---|
| Category | Yes | Yes |
| Size | Yes | Yes |
| Price | Yes, I choose it | Yes |
| Content rating (age) | Yes | Yes |
| User rating | No, nobody has used it yet | No |
| Number of reviews | No | No |

Ratings and reviews come after an app becomes popular. If the model sees them, it is like cheating: it reads the answer from the question.

Comments from test users would also be useful before release, but they are not in this dataset.

## My guess before looking at the data

Category matters the most. Price is also important, but people have to like the app first. If an app convinces them, they will pay for it.

## Plan

1. Prepare the data and mark the popular apps
2. Split it into training and test data
3. Make the simplest possible guess to compare with
4. Train a first model and improve it
5. Look at the mistakes
6. Try it on an app I imagine

## Data

The [Google Play Store Apps](https://www.kaggle.com/datasets/lava18/google-play-store-apps) dataset by Lavanya Gupta (CC BY 3.0), cleaned in my [google-play-data-cleaning](https://github.com/gozdekcr/google-play-data-cleaning) project.

## Inspired by

[Machine Learning Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) by DataTalks.Club. I only took the idea of going from a question to a tested model. The course repository has no license file, so I did not copy any code or text from it.
