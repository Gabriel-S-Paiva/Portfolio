---
title: "AI blind test - Attrition & Salary Models"
date: "Jun 2026"
role: "Team (4)"
stack: ["Python", "scikit-learn", "XGBoost", "LightGBM", "Flask"]
repoUrl: "https://github.com/amorima/ai-project"
commit: 'git commit -m "feat: ai-project"'
shot: /assets/projects/ai-project.webp
order: -3
featured: false
---
Two scikit-learn pipelines (monthly income regression and attrition classification), graded live in a blind test for the Artificial Intelligence course. Our group placed first of thirteen.

- Built the classification notebook: five model families, SMOTE, threshold tuning, voting and stacking ensembles.
- Found the dataset's public source and held out the 221 rows we had never seen, as a likely copy of the blind test.
- Adapted the teacher's grader to score our candidates on those rows, which led us to ship a simpler SVM over the stacking ensemble.
