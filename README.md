# Telecom Churn Prediction

[Kaggle](https://www.kaggle.com/competitions/telecom-churn-case-study-hackathon-c56) · [Notebook](telecom_churn.ipynb)

Local validation on the 2024 competition data. No predictions were submitted to Kaggle.

---

Результаты получены локально на данных соревнования 2024 года. На Kaggle прогнозы не отправлялись.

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

## Reproduce / Запуск

Place data_dictionary.csv, sample.csv, test.csv, train.csv next to the notebook. Use a fresh Python 3.12 environment and run all cells in order. The last cell writes submission.csv. Check the [public data mirror](https://github.com/gbhar/telecom-churn-case-study-hackathon-c56/tree/d904ff9d11bca5f352f9d76fcfe5a0726b4a9349) for the exact input snapshot.

Положи входные CSV рядом с ноутбуком. В новом окружении Python 3.12 запусти команды ниже и выполни ячейки по порядку. Последняя ячейка сохранит submission.csv. Контрольные суммы относятся к файлам из [публичной копии](https://github.com/gbhar/telecom-churn-case-study-hackathon-c56/tree/d904ff9d11bca5f352f9d76fcfe5a0726b4a9349).

```bash
python check_inputs.py
python -m pip install -r requirements.txt
jupyter notebook telecom_churn.ipynb
```

## Checks / Проверки

Run `python check_submission.py` after the notebook to check IDs and predictions. The holdout is a random stratified split. Performance on new time periods may differ.

После ноутбука запусти `python check_submission.py` для проверки идентификаторов и прогнозов. Отложенная выборка случайная, со стратификацией. На данных за другой период качество может измениться.

Git author and committer dates were reconstructed retrospectively to reflect a 2024 study schedule.
