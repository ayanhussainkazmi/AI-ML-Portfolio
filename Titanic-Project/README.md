# Titanic Survival Analysis

Exploratory data analysis of the Titanic dataset (891 passengers) using Python, Pandas and Matplotlib.

## Questions
- Which groups of passengers were most likely to survive?
- How did sex, ticket class, family size and port of embarkation relate to survival?

## Key Findings
- Overall survival rate: 38%
- Women: 74% survived, men: 19%
- By class: 1st 63%, 2nd 47%, 3rd 24%
- Family size: 4 people had the highest survival rate (72%), solo travelers 30%
- Port of embarkation: Cherbourg 55%, Queenstown 39%, Southampton 34%
- Cherbourg's higher rate is partly explained by more first-class passengers (about 51% vs 20% at Southampton)

## Prediction Model
* Features: Sex, Pclass, Age, FamilySize, Fare
* Logistic Regression: 80.4% accuracy
* Decision Tree (default): 75.9% accuracy (overfits without a depth limit)
* Decision Tree (`max_depth=3`): 79.9% accuracy (reduced overfitting)
* Confusion Matrix (Logistic Regression): `[[92, 13], [22, 52]]`

## Tools
Python, Pandas, Matplotlib, Scikit-learn
## Model Comparison (same 179-passenger test set)
| Model | Accuracy |
|---|---|
| Decision Tree (unlimited depth) | 75.9% |
| Decision Tree (max_depth=3) | 79.9% |
| Logistic Regression | 80.4% |
| Random Forest (100 trees, max_depth=5) | 81.0% |

Most important feature (Random Forest): Sex (47%), then Fare (19%), Pclass (14%).

## Next Steps
* Experiment with Random Forest and ensemble models
* Apply feature engineering to improve model accuracy
## Next Steps
- Build a prediction model with scikit-learn
