# A/B Test Verdict — Day 8

## 1. Observed Submission Rates

- Lure A (Finance): 17 submissions out of 60 targets (28.3%).
- Lure B (GitLab): 5 submissions out of 60 targets (8.3%).

The observed submission-rate difference is 20 percentage points, with Lure A higher than Lure B.

## 2. Z-Test Score and Meaning

The calculated z-score is 2.83.

This compares the two simulated submission proportions. A larger absolute z-score indicates stronger evidence of a difference between the proportions.
## 3. Statistical Significance Verdict

The absolute z-score (2.83) is greater than the 5% significance threshold (1.96).

Therefore, the difference is statistically significant under this two-proportion z-test.

Lure A has the higher observed submission rate in this simulated dataset. This does not prove that the same result would occur with real participants.
## 4. Sample Size Needed to Detect the Observed Gap

Each simulated group contains 60 targets.

The observed submission-rate difference is approximately 20 percentage points (28.3% versus 8.3%).

A larger sample would provide a more stable estimate and help assess whether this difference persists across repeated tests.

No formal prospective sample-size calculation was performed in this lab.

## 5. Operational Recommendation

- Treat Lure A's higher submission rate as an observation from synthetic lab data only.
- Do not generalize these results to real people or organizations.
- Use the findings to identify topics for defensive security awareness training.
- Reinforce sender verification, link inspection, and reporting of suspicious messages.
- Continue using offline synthetic datasets for validation.
- Do not launch deceptive campaigns or collect real credentials.

## Conclusion

The offline A/B analysis completed successfully. The simulated submission-rate difference was statistically significant under the selected test. No real recipients or credentials were involved.
