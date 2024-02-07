# Telecom Churn Prediction

[Kaggle](https://www.kaggle.com/competitions/telecom-churn-case-study-hackathon-c56) · [Notebook](telecom_churn.ipynb)

Local validation on the 2024 competition data. No predictions were submitted to Kaggle. Both Git author and committer dates follow a reconstructed study schedule for 2024 (UTC+3).

---

Результаты получены локально на данных соревнования 2024 года. На Kaggle прогнозы не отправлялись. Даты авторства и записи коммитов в Git отражают условный график занятий за 2024 год по Минску.

## Results / Результаты

| Model | OOF accuracy | Recall |
|---|---:|---:|
| All stay | 0.89811 | 0.00000 |
| Logistic regression | 0.90491 | 0.08290 |
| Boosting, August | 0.94196 | 0.61374 |
| Boosting, three months | 0.94203 | 0.62583 |
| Monthly changes | 0.94216 | 0.62373 |
| Full model | 0.94348 | 0.64721 |
| Full model, threshold 0.49 | **0.94353** | 0.65142 |

Five-fold validation used 55,999 rows. On the remaining 14,000 rows the selected model reached **94.06% accuracy** and found 886 of 1,426 churners.

Кросс-валидация на пяти фолдах включала 55 999 строк. На оставшихся 14 000 строках модель получила **94,06% accuracy** и нашла 886 из 1 426 ушедших абонентов.
