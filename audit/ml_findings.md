# Machine-learning results and checks

## Datasets

The analysis uses the original lab's supplied `dataset_part_3.csv` (90 rows, 83 features) and labels from `dataset_part_2.csv`. All 83 feature columns reconstruct exactly in the same row order from the labelled data. The separate EDA output has 80 columns: it leaves three Boolean variables as 0/1 rather than six False/True dummy columns. This explains the discrepancy.

## Model setup

- StandardScaler now runs inside each GridSearchCV Pipeline, preventing validation-fold information from entering the scaling statistics. Raw inputs are split before fitting.
- Removed the repeated `rbf` SVM choice without removing any distinct choice.
- Replaced the obsolete classifier `auto` feature setting by its equivalent `sqrt`; removed the earlier incorrect replacement `None`. Tree random_state=2 makes the exercise reproducible.
- Retained 20% test size, split seed 2, ten stratified folds without shuffle, and all four required model families.
- Omitted the deprecated explicit logistic `penalty='l2'` argument; default L2 with lbfgs preserves the lab setting.
- Added a model accuracy comparison chart, model-specific confusion matrices, a selected-by-CV confusion chart, a CSV result table and machine-readable evidence.
- Replaced fixed narrative counts with measured output; documented ties, target semantics and limitations.
- Normalized notebook schema to 4.5, removed invalid metadata fields from markdown, assigned stable cell IDs and passed nbformat.validate.

## Model results

| Model | Mean 10-fold CV accuracy | Test accuracy | Correct test predictions |
|---|---:|---:|---:|
| Logistic regression | 84.6429% | 83.3333% | 15/18 |
| SVM | 82.1429% | 83.3333% | 15/18 |
| Decision tree | 87.6786% | 83.3333% | 15/18 |
| KNN | 84.8214% | 83.3333% | 15/18 |

Decision tree is selected using training CV, not by repeatedly checking test results. All four models tie on the 18-row test set and make the same predictions in this run. Every confusion matrix has TN 3, FP 3, FN 0, TP 12. Always predicting class 1 scores 12/18 = 66.67% on this test set. One changed prediction changes accuracy by 5.56 percentage points.

The SVM CV mean is now 82.14%, replacing the earlier 84.82% computed with the scaler fitted before CV. Test accuracy remains 83.33%. The SVM search now selects a linear kernel. The earlier README's SVM result must not be reused.

## Reproducibility checks

- 72 training and18 test rows; indices are disjoint and cover all 90 rows.
- Features are finite and align with labels; source file hashes recorded.
- Final refit scalers use only72 training observations. A check of the first cross-validation fold fitted only 64 training rows, excluding that fold's 8 validation rows.
- All 507 distinct grid candidates produced finite means across 10 folds (5070 CV fits), and confusion-matrix traces match correct counts.
- All 35 code cells executed sequentially in a fresh Python namespace, capturing stdout,stderr and figures; there were no errors or stderr warnings.
- Actual Jupyter kernel execution could not be verified: this environment denies ZMQ socket binding with Operation not permitted (including IPC). Direct execution is recorded in notebook metadata and audit/ml_execution_log.json.
- Accuracy and selected-model confusion figures were rendered and visually checked: labels and values are legible, with no clipping or overlaps. The four other confusion matrices share the same plotting function/layout and counts.

## Limitations

This fixes scaler leakage; it does not reconstruct earlier preprocessing in the supplied snapshot. Imputation and category vocabulary were already established upstream. Random splitting and snapshot reuse fields are not a prospective launch forecast: prediction-time feature availability and temporal/grouped validation remain outside this course benchmark. Successful ocean landings are class 1; classification success is not proof of recovered reusable boosters or financial savings. Small-sample CV means are used for this comparison; fold SD is not a confidence interval. No test or parameter changes were made to chase a target score.

## Outputs

- notebooks/SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb
- results/ml_model_comparison.csv
- results/ml_accuracy_comparison.png
- results/ml_confusion_logistic_regression.png
- results/ml_confusion_svm.png
- results/ml_confusion_decision_tree.png
- results/ml_confusion_knn.png
- results/ml_selected_model_confusion.png
- audit/ml_model_results.json (params, indices, versions, hashes and checks)
- audit/ml_execution_log.json
- audit/ml_execute_notebook.py (explicit direct-cell runner for this sandbox limitation)

## Technical references

- scikit-learn 1.8 common pitfalls: data leakage,https://scikit-learn.org/1.8/common_pitfalls.html#data-leakage
- scikit-learn 1.1 DecisionTreeClassifier max_features semantics,https://scikit-learn.org/1.1/modules/generated/sklearn.tree.DecisionTreeClassifier.html
