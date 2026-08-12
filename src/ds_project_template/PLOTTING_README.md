# Plotting Utilities Documentation

Brand-consistent, interactive plotting functions for data science projects using Plotly Express.

## Overview

This module provides helper functions for common data science visualizations with:
- Consistent brand colors (teal/turquoise theme from company brochure)
- Interactive Plotly visualizations
- Automatic saving to data/08_reporting/ directory
- Support for client-friendly labels via mapping dictionaries
- Flexible customization of titles, axes, and styling

## Installation

Import from notebooks:

```python
from ds_project_template.plotting_utils import (
    plot_confusion_matrix,
    plot_feature_importance,
    plot_shap_summary,
    plot_roc_curve,
    plot_precision_recall_curve,
    plot_distribution,
    plot_correlation_matrix,
    plot_time_series,
    plot_scatter,
    plot_box,
)
```

## Available Functions

### Classification Metrics

Confusion Matrix
```python
plot_confusion_matrix(
    y_true=y_test,
    y_pred=y_pred,
    labels=[0, 1],
    label_map={'0': 'Low Risk', '1': 'High Risk'},
    title='Confusion Matrix'
)
```

ROC Curve
```python
from sklearn.metrics import roc_curve, auc
fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
roc_auc = auc(fpr, tpr)

plot_roc_curve(fpr=fpr, tpr=tpr, auc_score=roc_auc)
```

Precision-Recall Curve
```python
from sklearn.metrics import precision_recall_curve, average_precision_score
precision, recall, _ = precision_recall_curve(y_test, y_pred_proba)
avg_precision = average_precision_score(y_test, y_pred_proba)

plot_precision_recall_curve(precision=precision, recall=recall, avg_precision=avg_precision)
```

### Model Interpretation

Feature Importance
```python
feature_map = {
    'txn_amt_log': 'Transaction Amount (log)',
    'customer_age': 'Customer Age',
    'credit_score': 'Credit Score'
}

plot_feature_importance(
    importance_values=model.feature_importances_,
    feature_names=feature_names,
    feature_map=feature_map,
    top_n=20
)
```

SHAP Summary
```python
plot_shap_summary(
    shap_values=shap_values,
    features=X_train,
    feature_map=feature_map,
    max_display=20
)
```

### Exploratory Data Analysis

Distribution Plot
```python
plot_distribution(
    data=df['age'],
    title='Age Distribution',
    xlabel='Age (years)',
    nbins=30
)
```

Correlation Matrix
```python
plot_correlation_matrix(
    data=df[numeric_features],
    feature_map=feature_map,
    method='pearson'
)
```

Scatter Plot
```python
plot_scatter(
    data=df,
    x_col='age',
    y_col='income',
    color_col='risk_level',
    label_map=feature_map
)
```

Box Plot
```python
plot_box(
    data=df,
    x_col='category',
    y_col='value',
    label_map=feature_map
)
```

Time Series Plot
```python
plot_time_series(
    data=df,
    x_col='date',
    y_cols=['metric1', 'metric2'],
    label_map=feature_map
)
```

## Key Parameters

### Common Parameters

All functions accept:
- title: Plot title (str)
- save: Whether to save the plot (bool, default=True)
- filename: Base filename for saving (str)
- timestamp: Whether to append timestamp to filename (bool, default=True)
- width, height: Figure dimensions in pixels (int)

### Label Mapping

Use dictionaries to translate technical names to client-friendly display names:

```python
# For feature names
feature_map = {
    'txn_amt_log': 'Transaction Amount (log)',
    'cust_age': 'Customer Age',
    'acc_bal': 'Account Balance'
}

# For class labels
label_map = {
    '0': 'Low Risk',
    '1': 'High Risk'
}
```

### Saving Options

By default, plots save to data/08_reporting/ as interactive HTML files:

```python
# Default: saves as HTML with timestamp
plot_feature_importance(..., save=True, timestamp=True)
# Output: data/08_reporting/feature_importance_20241223_143022.html

# Save as static PNG (requires kaleido package)
plot_feature_importance(..., format='png', width=1200, height=800)

# Display only (do not save)
plot_feature_importance(..., save=False)

# Custom output directory
plot_feature_importance(..., output_dir='reports/model_v2')
```

## Brand Colors

Colors extracted from company brochure:
- Primary Teal: #00D9B4
- Accent Green: #00F5C4
- Dark Background: #0A0A0A
- Black: #000000
- White: #FFFFFF
- Grays: Various shades for gridlines and secondary elements

All plots use dark backgrounds with teal accents for consistent, professional appearance.

## Usage Guidelines

### Label Mapping for Client Deliverables

Always provide client-friendly names:

```python
# Technical names
plot_feature_importance(importance_values, feature_names=['f1', 'f2', 'f3'])

# Client-friendly names (preferred)
feature_map = {'f1': 'Customer Age', 'f2': 'Account Balance', 'f3': 'Credit Score'}
plot_feature_importance(importance_values, feature_names=['f1', 'f2', 'f3'], feature_map=feature_map)
```

### Timestamps in Production

Enable timestamps to track versions:

```python
# Development (optional)
plot_feature_importance(..., timestamp=False)

# Production (recommended)
plot_feature_importance(..., timestamp=True)  # default
```

### Descriptive Titles

Use specific, descriptive titles:

```python
# Generic
plot_confusion_matrix(..., title='Confusion Matrix')

# Specific (preferred)
plot_confusion_matrix(..., title='Model v2.1 - Customer Churn Prediction - Confusion Matrix')
```

### Organized Filenames

Use consistent naming conventions:

```python
plot_feature_importance(..., filename='model_v2_feature_importance')
plot_confusion_matrix(..., filename='model_v2_confusion_matrix')
plot_roc_curve(..., filename='model_v2_roc_curve')
```

## Example Workflow

```python
# Import utilities
from ds_project_template.plotting_utils import *

# Define label mappings
feature_map = {
    'txn_amt': 'Transaction Amount',
    'age': 'Customer Age',
    'balance': 'Account Balance'
}

label_map = {'0': 'Low Risk', '1': 'High Risk'}

# Train model and generate predictions
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

# Generate plots
plot_confusion_matrix(y_test, y_pred, label_map=label_map, 
                     filename='model_v1_confusion_matrix')

plot_feature_importance(model.feature_importances_, feature_names, 
                       feature_map=feature_map, filename='model_v1_features')

fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
plot_roc_curve(fpr, tpr, auc(fpr, tpr), filename='model_v1_roc')

# Check outputs in data/08_reporting/
```

## Examples

See notebooks/plotting_examples.ipynb for comprehensive examples.

## Troubleshooting

### Import Errors

Ensure src directory is in path when using notebooks:
```python
import sys
sys.path.insert(0, '../src')
```

### Missing Dependencies

Install required packages:
```bash
pip install plotly scikit-learn numpy pandas
```

For PNG export support:
```bash
pip install kaleido
```

### Plots Not Saving

Verify data/08_reporting/ directory exists and path is correct relative to notebook location. Functions will create directory if it does not exist.
