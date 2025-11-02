# Module 2: Principles of Screening

## Learning Objectives
By the end of this module, students will be able to:
- Define and calculate sensitivity, specificity, and predictive values
- Understand ROC curves and their interpretation
- Explain concepts of lead time bias and length bias
- Discuss overdiagnosis and its implications

## Basic Concepts in Screening Test Performance

### Test Results and Disease Status

|  | Disease Present | Disease Absent | Total |
|---|----------------|----------------|-------|
| Test Positive | True Positive (TP) | False Positive (FP) | TP + FP |
| Test Negative | False Negative (FN) | True Negative (TN) | FN + TN |
| Total | TP + FN | FP + TN | Total Population |

### Sensitivity (True Positive Rate)
Sensitivity = TP / (TP + FN) × 100%

- Proportion of people with the disease who test positive
- Measures the test's ability to identify those with the disease
- High sensitivity minimizes false negatives

**Example**: A mammogram with 90% sensitivity will detect 90% of women who actually have breast cancer.

### Specificity (True Negative Rate)
Specificity = TN / (FP + TN) × 100%

- Proportion of people without the disease who test negative
- Measures the test's ability to identify those without the disease
- High specificity minimizes false positives

**Example**: A mammogram with 90% specificity will correctly identify 90% of women who do not have breast cancer.

### Positive Predictive Value (PPV)
PPV = TP / (TP + FP) × 100%

- Probability that a positive test result indicates disease
- Depends on disease prevalence in the population
- Higher in high-prevalence populations

### Negative Predictive Value (NPV)
NPV = TN / (FN + TN) × 100%

- Probability that a negative test result indicates no disease
- Higher in low-prevalence populations

## Relationship Between Sensitivity, Specificity, and Prevalence

### Effect of Prevalence on Predictive Values

| Prevalence | Sensitivity | Specificity | PPV | NPV |
|------------|-------------|-------------|-----|-----|
| 1% | 95% | 95% | 16% | 99.9% |
| 10% | 95% | 95% | 68% | 99.5% |
| 50% | 95% | 95% | 95% | 95% |

*Note: Even with excellent sensitivity and specificity, PPV can be low in low-prevalence populations.*

## Receiver Operating Characteristic (ROC) Curves

### What is an ROC Curve?
- Plot of sensitivity (y-axis) vs. 1-specificity (x-axis)
- Shows trade-off between sensitivity and specificity
- Different cut-off points create different points on the curve

### Area Under the Curve (AUC)
- Measures overall test performance
- AUC = 1.0: Perfect test
- AUC = 0.5: Random guessing
- AUC > 0.8: Good test
- AUC > 0.9: Excellent test

### Interpreting ROC Curves
```
Sensitivity
^
|     .  (High sensitivity, low specificity)
|    .
|   . 
|  .   (Optimal cut-off point)
| .    
|      .  (Low sensitivity, high specificity)
+-----------------> 1 - Specificity
```

## Bias in Screening Evaluation

### Lead Time Bias
- Screening appears to prolong survival by detecting disease earlier
- Actual survival time from diagnosis to death unchanged
- Illusion created by earlier diagnosis

**Example**: Prostate cancer screening may show "improved survival" but patients die at the same age.

### Length Bias
- Screening more likely to detect slow-growing tumors
- Fast-growing tumors may be missed or present symptomatically
- Overestimates screening benefit

**Example**: Screening detects indolent cancers that would never cause symptoms.

### Overdiagnosis
- Detection of cancers that would never become clinically significant
- Leads to unnecessary treatment and anxiety
- Particularly problematic in prostate and thyroid cancer screening

## Likelihood Ratios

### Positive Likelihood Ratio (LR+)
LR+ = Sensitivity / (1 - Specificity)

- How much more likely a positive test is in diseased vs. non-diseased
- LR+ > 10: Strong evidence for disease
- LR+ 5-10: Moderate evidence
- LR+ 2-5: Weak evidence

### Negative Likelihood Ratio (LR-)
LR- = (1 - Sensitivity) / Specificity

- How much less likely a negative test is in diseased vs. non-diseased
- LR- < 0.1: Strong evidence against disease
- LR- 0.1-0.2: Moderate evidence
- LR- 0.2-0.5: Weak evidence

## Choosing Between Tests

### High Sensitivity Tests
- Preferred when missing disease is serious
- More false positives acceptable
- Examples: HIV screening, cancer screening

### High Specificity Tests
- Preferred when false positives are problematic
- More false negatives acceptable
- Examples: Confirmatory tests, expensive treatments

## Clinical Scenarios

### Scenario 1: Rare Disease Screening
A test with 99% sensitivity and 95% specificity is used in a population with 0.1% prevalence.

Calculate:
- PPV = ?
- NPV = ?

*Solution: PPV ≈ 1.9%, NPV ≈ 99.99%*

### Scenario 2: ROC Curve Interpretation
A new screening test has AUC = 0.85. What does this mean?

*Interpretation: The test correctly discriminates between diseased and non-diseased individuals 85% of the time.*

## Summary

Understanding test performance metrics is crucial for evaluating screening tests. Sensitivity and specificity are inherent test properties, while predictive values depend on prevalence. ROC curves help visualize the trade-off between sensitivity and specificity, and likelihood ratios provide clinically useful information.

## Self-Assessment Questions

1. Calculate sensitivity and specificity given: TP=90, FP=10, FN=5, TN=895
2. Explain why PPV decreases as disease prevalence decreases
3. What is lead time bias and how does it affect screening evaluation?
4. When would you prefer a high-sensitivity vs. high-specificity test?

## References
- Fletcher RH, Fletcher SW. Clinical Epidemiology: The Essentials. 5th ed. Lippincott Williams & Wilkins, 2014
- Pepe MS. The Statistical Evaluation of Medical Tests for Classification and Prediction. Oxford University Press, 2003
- Zweig MH, Campbell G. Receiver-operating characteristic (ROC) plots: a fundamental evaluation tool in clinical medicine. Clinical Chemistry, 1993
