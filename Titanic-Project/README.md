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

## Data Cleaning
- Filled missing Age values with the mean
- Dropped Cabin from analysis (about 77% missing)
- ## Prediction Model
- Features: Sex, Pclass, Age, FamilySize, Fare
- Logistic Regression: 80.4% accuracy
- Decision Tree: 75.9% (overfits without a depth limit)
- Confusion matrix (Logistic): [[92 13] [22 52]]

## Tools
Python, Pandas, Matplotlib

## Next Steps
- Build a prediction model with scikit-learn
