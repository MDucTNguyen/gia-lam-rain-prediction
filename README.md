# Predicting next-day rain in Gia Lam, Hanoi

**VinUniversity · DATA1010 · Group D**  
Python · pandas · scikit-learn · Matplotlib · Seaborn

How many rainy days could we catch by lowering the warning threshold? On 548 test days, lowering the logistic regression cutoff from 0.50 to 0.30 caught **25 more rainy days** and triggered **40 additional false alarms**. The right cutoff depends on the cost of each error.

![Five probability cutoffs compared by missed rain events and false alarms](thresholds.png)

## My contribution

I’m Nguyen The Minh Duc. I led the logistic regression analysis and worked with teammates on model comparison and threshold selection. I examined standardized coefficients, compared our baseline with linear and RBF support vector machines, and counted the errors at five probability cutoffs. Data collection, exploratory analysis, SVMs and clustering were part of our team project.

## What the models learned

The team used six daily measurements to predict whether the next day would receive **more than 1 mm** of precipitation. Relative humidity, cloud cover and surface pressure had the largest absolute standardized logistic regression coefficients. Temperature, wind speed and precipitation were also included.

| Model | Training accuracy | Test accuracy | Missed rainy days | False alarms |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression (0.50) | 77.51% | 75.91% | 58 | 74 |
| Linear SVM | 77.70% | 76.28% | 59 | 71 |
| RBF SVM | 81.17% | 76.64% | 63 | 65 |

The RBF SVM had the highest accuracy, yet it missed five more rainy days than logistic regression. With the logistic model, we could change the warning cutoff directly. At 0.30, rain recall rose from 76.4% to 86.6% while accuracy fell to 73.18%.

The team also used K-Means to explore four weather patterns and PCA to visualize them. The original run grouped 206 cool and dry days, 451 hot and humid days, 148 storm or heavy rain days, and 290 cool and cloudy days.

## Run the analysis

Open a terminal in this folder with Python 3.11 or 3.12. A virtual environment is recommended.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab analysis.ipynb
```

Run the notebook from top to bottom. [weather.py](weather.py) requests daily observations from the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) for 21.0144° N, 105.9432° E, using UTC+7. The date range covers 1 January 2023 to 31 December 2025. The last day supplies the final label, leaving 1,095 examples. The first run needs internet access. Later runs use the cached CSV.

If you already have the original processed file, place it beside the notebook as `gialam_weather_2023_2025.csv`. Historical data revisions and software versions may affect results. The figures above come from the original course run. [View the analysis notebook](analysis.ipynb).

## Evaluation limits

We stratified a random 50/50 split by the target (547 training days and 548 test days, seed 42) and fitted the scaler on the training set. Dates from the same period appear in both sets. We also inspected thresholds on the test set. These results describe the course experiment. To evaluate a future forecast, train on earlier dates, select the cutoff on a separate validation period and evaluate once on later dates.
