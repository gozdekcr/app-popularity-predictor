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

## Results

I trained the same model (a decision tree) five times and gave it different information each time. The score is the share of correct answers on 1,932 apps it had never seen.

| What the model sees | Correct |
|---|---|
| Nothing, always says "not popular" | 64.8% |
| Category | 67.3% |
| **Size** | **70.0%** |
| Price | 64.8% |
| Content rating | 64.6% |
| All four together | 69.7% |

**My guess was wrong.** I expected category to matter the most, but size alone did better and category came second.

- **Size:** when the size is "Varies with device", 74% of the apps are popular. For the others it is 30%. My guess is that big teams prepare a different version for each device, so the model may be noticing big teams, not size itself.
- **Category:** it says a lot at the extremes (84% of entertainment apps are popular, but only 5% of medical apps). Most apps are somewhere in the middle, where it does not help much.
- **Price:** it did not beat the simplest guess. Only 3% of paid apps are popular, but "not popular" was already the default answer.

Even the best model is only about 5 points better than always saying "not popular". So these four things are not enough to predict popularity.

## Run it

```bash
pip install -r requirements.txt
python prepare.py
python train.py
python compare.py
```

`prepare.py` marks the popular apps, `train.py` trains the first model and `compare.py` makes the table above.

## Limits

- This shows what popular apps have in common. It does not prove what makes an app popular.
- The sizes were collected in 2018, after the apps were released and updated. The size on release day may have been different.
- The data does not include marketing, the team behind the app or comments from test users.

## Next steps

- Find out why all four together did worse than size alone
- Look at the mistakes
- Try it on an app I imagine

## Data

The [Google Play Store Apps](https://www.kaggle.com/datasets/lava18/google-play-store-apps) dataset by Lavanya Gupta (CC BY 3.0), cleaned in my [google-play-data-cleaning](https://github.com/gozdekcr/google-play-data-cleaning) project.

## Inspired by

[Machine Learning Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) by DataTalks.Club. I only took the idea of going from a question to a tested model. The course repository has no license file, so I did not copy any code or text from it.

Claude helped me with the code and the English text. The question and the guess are mine.
