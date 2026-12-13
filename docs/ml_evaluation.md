# Machine Learning Evaluation

## 1. Model Overview

The machine learning model predicts possible fibre
network faults using synthetic fibre measurements.

The input features include:

- OTDR distance.
- Event loss.
- Reflectance.
- Received optical power.
- Link status.

## 2. Evaluation Results

| Metric | Result |
|---|---:|
| Test samples | 200 |
| Correct predictions | 164 |
| Incorrect predictions | 36 |
| Overall accuracy | 82% |
| Error rate | 18% |

## 3. Classification Performance

| Fault Type | Correct | Total | Recall |
|---|---:|---:|---:|
| Connector Fault | 39 | 40 | 97.5% |
| Fibre Bending | 22 | 40 | 55% |
| Fibre Break | 40 | 40 | 100% |
| High Loss Splice | 25 | 40 | 62.5% |
| Normal Link | 38 | 40 | 95% |

## 4. Confusion Matrix

Rows represent actual classes and columns represent
predicted classes.

| Actual / Predicted | CF | FB | BR | HS | NL |
|---|---:|---:|---:|---:|---:|
| Connector Fault (CF) | 39 | 1 | 0 | 0 | 0 |
| Fibre Bending (FB) | 0 | 22 | 0 | 16 | 2 |
| Fibre Break (BR) | 0 | 0 | 40 | 0 | 0 |
| High Loss Splice (HS) | 1 | 12 | 0 | 25 | 2 |
| Normal Link (NL) | 0 | 1 | 0 | 1 | 38 |

## 5. Critical Evaluation

The model achieved an overall accuracy of 82%.

All 40 fibre break samples were correctly identified
in the synthetic test dataset.

However, 16 fibre bending samples were incorrectly
classified as high-loss splices, while 12 high-loss
splice samples were classified as fibre bending.

These results suggest that similar optical measurements
may make certain fault types difficult to distinguish.

Incorrect predictions could increase engineer travel,
diagnosis time and service restoration delays.

## 6. Recommended Improvements

- Increase the diversity of training data.
- Include verified real-world OTDR measurements.
- Introduce additional fault-related features.
- Compare alternative classification algorithms.
- Apply cross-validation and hyperparameter tuning.
- Introduce prediction confidence thresholds.
- Monitor model performance and drift.

## 7. Ethical Considerations

The model provides recommendations rather than
autonomous operational decisions.

Engineer verification is required before any network
maintenance or infrastructure changes.

## 8. Limitations

The model was evaluated using synthetic data rather
than actual BT Group network records.

The reported accuracy cannot guarantee equivalent
performance in a real telecommunications environment.

The prototype demonstrates machine learning-based
fault classification rather than a complete autonomous
agentic AI system.
