"""
Plotting utilities for consistent, brand-aligned visualizations across projects.

This module provides helper functions for common data science plots with:
- Consistent brand colors
- Flexible customization via parameters
- Automatic saving to 08_reporting directory
- Support for custom labels and client-friendly naming
- Interactive Plotly visualizations
"""

import os
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Union, Tuple

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# Brand colors
BRAND_COLORS = {
    'primary_teal': '#00D9B4',
    'dark_bg': '#0A0A0A',
    'black': '#000000',
    'white': '#FFFFFF',
    'accent_green': '#00F5C4',
    'gray_dark': '#1A1A1A',
    'gray_medium': '#333333',
    'gray_light': '#CCCCCC',
}

# Color sequences for different use cases
SEQUENTIAL_COLORS = [
    BRAND_COLORS['primary_teal'],
    BRAND_COLORS['accent_green'],
    '#7B68EE',  # Purple
    '#FFB347',  # Orange
    '#6C8EBF',  # Blue
    '#D4A5A5',  # Rose
    '#98D8C8',  # Mint
    '#F7DC6F',  # Yellow
]

DIVERGING_COLORS = [
    '#FF6B6B',  # Red for negative
    BRAND_COLORS['gray_light'],
    BRAND_COLORS['primary_teal'],
]


def get_template():
    """
    Get the custom Plotly template with brand styling.
    
    Returns
    -------
    dict
        Plotly template configuration
    """
    template = {
        'layout': {
            'paper_bgcolor': BRAND_COLORS['black'],
            'plot_bgcolor': BRAND_COLORS['dark_bg'],
            'font': {
                'color': BRAND_COLORS['white'],
                'family': 'Arial, sans-serif',
                'size': 12,
            },
            'title': {
                'font': {
                    'size': 18,
                    'color': BRAND_COLORS['white'],
                },
                'x': 0.5,
                'xanchor': 'center',
            },
            'xaxis': {
                'gridcolor': BRAND_COLORS['gray_medium'],
                'linecolor': BRAND_COLORS['primary_teal'],
                'color': BRAND_COLORS['gray_light'],
            },
            'yaxis': {
                'gridcolor': BRAND_COLORS['gray_medium'],
                'linecolor': BRAND_COLORS['primary_teal'],
                'color': BRAND_COLORS['gray_light'],
            },
            'colorway': SEQUENTIAL_COLORS,
            'hovermode': 'closest',
        }
    }
    return template


def save_plot(
    fig: go.Figure,
    filename: str,
    output_dir: str = 'data/08_reporting',
    timestamp: bool = True,
    format: str = 'html',
    width: Optional[int] = None,
    height: Optional[int] = None,
) -> str:
    """
    Save a Plotly figure to the reporting directory with consistent naming.
    
    Parameters
    ----------
    fig : go.Figure
        The Plotly figure object to save
    filename : str
        Base filename (without extension)
    output_dir : str
        Directory to save the plot (default: data/08_reporting)
    timestamp : bool
        Whether to append timestamp to filename (default: True)
    format : str
        Output format: 'html' (interactive) or 'png' (static image)
    width : int, optional
        Width in pixels for static image export
    height : int, optional
        Height in pixels for static image export
    
    Returns
    -------
    str
        Full path to the saved file
    """
    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Add timestamp if requested
    if timestamp:
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{filename}_{ts}"
    
    # Add appropriate extension
    if format == 'html':
        if not filename.endswith('.html'):
            filename = f"{filename}.html"
        filepath = os.path.join(output_dir, filename)
        fig.write_html(filepath)
    elif format == 'png':
        if not filename.endswith('.png'):
            filename = f"{filename}.png"
        filepath = os.path.join(output_dir, filename)
        fig.write_image(filepath, width=width, height=height)
    else:
        raise ValueError(f"Format must be 'html' or 'png', got '{format}'")
    
    print(f"Plot saved to: {filepath}")
    return filepath


def plot_confusion_matrix(
    y_true: Union[np.ndarray, pd.Series, List],
    y_pred: Union[np.ndarray, pd.Series, List],
    labels: Optional[List[str]] = None,
    label_map: Optional[Dict[str, str]] = None,
    normalize: Optional[str] = None,
    title: str = 'Confusion Matrix',
    width: int = 800,
    height: int = 700,
    save: bool = True,
    filename: str = 'confusion_matrix',
    **save_kwargs
) -> go.Figure:
    """
    Plot a confusion matrix with brand styling.
    
    Parameters
    ----------
    y_true : array-like
        True labels
    y_pred : array-like
        Predicted labels
    labels : list of str, optional
        List of label names in order
    label_map : dict, optional
        Mapping from internal labels to client-friendly display names
        Example: {'0': 'Low Risk', '1': 'High Risk'}
    normalize : {'true', 'pred', 'all'}, optional
        Normalize confusion matrix
    title : str
        Plot title
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    from sklearn.metrics import confusion_matrix
    
    # Compute confusion matrix
    cm = confusion_matrix(y_true, y_pred, labels=labels, normalize=normalize)
    
    # Apply label mapping if provided
    if label_map and labels:
        display_labels = [label_map.get(str(label), str(label)) for label in labels]
    elif labels:
        display_labels = [str(label) for label in labels]
    else:
        unique_labels = sorted(set(list(y_true) + list(y_pred)))
        display_labels = [str(label) for label in unique_labels]
    
    # Create annotations for cell values
    annotations = []
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            value = cm[i, j]
            text = f'{value:.2f}' if normalize else f'{int(value)}'
            annotations.append(
                dict(
                    x=j,
                    y=i,
                    text=text,
                    showarrow=False,
                    font=dict(
                        color=BRAND_COLORS['white'] if value > cm.max() / 2 else BRAND_COLORS['dark_bg'],
                        size=14,
                    )
                )
            )
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=display_labels,
        y=display_labels,
        colorscale=[
            [0, BRAND_COLORS['dark_bg']],
            [0.5, BRAND_COLORS['gray_medium']],
            [1, BRAND_COLORS['primary_teal']]
        ],
        showscale=True,
        colorbar=dict(
            title='Count' if not normalize else 'Proportion',
            titleside='right',
        )
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title='Predicted Label', side='bottom'),
        yaxis=dict(title='True Label', autorange='reversed'),
        width=width,
        height=height,
        annotations=annotations,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_feature_importance(
    importance_values: Union[np.ndarray, pd.Series, List],
    feature_names: Optional[List[str]] = None,
    feature_map: Optional[Dict[str, str]] = None,
    top_n: Optional[int] = 20,
    title: str = 'Feature Importance',
    xlabel: str = 'Importance',
    width: int = 900,
    height: int = 700,
    save: bool = True,
    filename: str = 'feature_importance',
    **save_kwargs
) -> go.Figure:
    """
    Plot feature importance as a horizontal bar chart.
    
    Parameters
    ----------
    importance_values : array-like
        Feature importance values
    feature_names : list of str, optional
        Names of features
    feature_map : dict, optional
        Mapping from technical feature names to client-friendly display names
        Example: {'txn_amt_log': 'Transaction Amount (log)', 'user_age': 'Customer Age'}
    top_n : int, optional
        Number of top features to display (default: 20, None for all)
    title : str
        Plot title
    xlabel : str
        Label for x-axis
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    # Convert to pandas DataFrame for easier handling
    if isinstance(importance_values, pd.Series):
        importance_df = pd.DataFrame({
            'feature': importance_values.index,
            'importance': importance_values.values
        })
    else:
        if feature_names is None:
            feature_names = [f'Feature_{i}' for i in range(len(importance_values))]
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importance_values
        })
    
    # Sort by importance
    importance_df = importance_df.sort_values('importance', ascending=True)
    
    # Select top N
    if top_n is not None:
        importance_df = importance_df.tail(top_n)
    
    # Apply feature mapping if provided
    if feature_map:
        importance_df['display_name'] = importance_df['feature'].map(
            lambda x: feature_map.get(x, x)
        )
    else:
        importance_df['display_name'] = importance_df['feature']
    
    # Create horizontal bar chart
    fig = go.Figure(data=go.Bar(
        x=importance_df['importance'],
        y=importance_df['display_name'],
        orientation='h',
        marker=dict(
            color=BRAND_COLORS['primary_teal'],
            line=dict(color=BRAND_COLORS['accent_green'], width=2)
        ),
        text=importance_df['importance'].round(4),
        textposition='outside',
        textfont=dict(color=BRAND_COLORS['white']),
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title=xlabel),
        yaxis=dict(title=''),
        width=width,
        height=height,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_shap_summary(
    shap_values: np.ndarray,
    features: pd.DataFrame,
    feature_map: Optional[Dict[str, str]] = None,
    max_display: int = 20,
    title: str = 'SHAP Feature Importance',
    width: int = 900,
    height: int = 700,
    save: bool = True,
    filename: str = 'shap_summary',
    **save_kwargs
) -> go.Figure:
    """
    Plot SHAP values summary (mean absolute SHAP values).
    
    Note: For full SHAP beeswarm plots, use shap library directly. This creates a
    simplified brand-styled version showing mean absolute importance.
    
    Parameters
    ----------
    shap_values : np.ndarray
        SHAP values matrix (samples x features)
    features : pd.DataFrame
        Feature dataframe
    feature_map : dict, optional
        Mapping from technical feature names to client-friendly display names
    max_display : int
        Maximum number of features to display
    title : str
        Plot title
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    # Calculate mean absolute SHAP values
    mean_abs_shap = np.abs(shap_values).mean(axis=0)
    
    # Create dataframe
    shap_df = pd.DataFrame({
        'feature': features.columns,
        'mean_abs_shap': mean_abs_shap
    }).sort_values('mean_abs_shap', ascending=True).tail(max_display)
    
    # Apply feature mapping if provided
    if feature_map:
        shap_df['display_name'] = shap_df['feature'].map(
            lambda x: feature_map.get(x, x)
        )
    else:
        shap_df['display_name'] = shap_df['feature']
    
    # Create horizontal bar chart
    fig = go.Figure(data=go.Bar(
        x=shap_df['mean_abs_shap'],
        y=shap_df['display_name'],
        orientation='h',
        marker=dict(
            color=BRAND_COLORS['primary_teal'],
            line=dict(color=BRAND_COLORS['accent_green'], width=2)
        ),
        text=shap_df['mean_abs_shap'].round(4),
        textposition='outside',
        textfont=dict(color=BRAND_COLORS['white']),
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title='Mean |SHAP Value|'),
        yaxis=dict(title=''),
        width=width,
        height=height,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_roc_curve(
    fpr: np.ndarray,
    tpr: np.ndarray,
    auc_score: float,
    title: str = 'ROC Curve',
    width: int = 800,
    height: int = 700,
    save: bool = True,
    filename: str = 'roc_curve',
    **save_kwargs
) -> go.Figure:
    """
    Plot ROC curve with brand styling.
    
    Parameters
    ----------
    fpr : np.ndarray
        False positive rates
    tpr : np.ndarray
        True positive rates
    auc_score : float
        Area under the curve score
    title : str
        Plot title
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    fig = go.Figure()
    
    # Add ROC curve
    fig.add_trace(go.Scatter(
        x=fpr,
        y=tpr,
        mode='lines',
        name=f'ROC Curve (AUC = {auc_score:.3f})',
        line=dict(color=BRAND_COLORS['primary_teal'], width=3),
        fill='tozeroy',
        fillcolor=f"rgba(0, 217, 180, 0.2)",
    ))
    
    # Add diagonal reference line
    fig.add_trace(go.Scatter(
        x=[0, 1],
        y=[0, 1],
        mode='lines',
        name='Random Classifier',
        line=dict(color=BRAND_COLORS['gray_light'], width=2, dash='dash'),
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title='False Positive Rate', range=[0, 1]),
        yaxis=dict(title='True Positive Rate', range=[0, 1]),
        width=width,
        height=height,
        showlegend=True,
        legend=dict(x=0.7, y=0.1),
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_precision_recall_curve(
    precision: np.ndarray,
    recall: np.ndarray,
    avg_precision: float,
    title: str = 'Precision-Recall Curve',
    width: int = 800,
    height: int = 700,
    save: bool = True,
    filename: str = 'precision_recall_curve',
    **save_kwargs
) -> go.Figure:
    """
    Plot Precision-Recall curve with brand styling.
    
    Parameters
    ----------
    precision : np.ndarray
        Precision values
    recall : np.ndarray
        Recall values
    avg_precision : float
        Average precision score
    title : str
        Plot title
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    fig = go.Figure()
    
    # Add PR curve
    fig.add_trace(go.Scatter(
        x=recall,
        y=precision,
        mode='lines',
        name=f'PR Curve (AP = {avg_precision:.3f})',
        line=dict(color=BRAND_COLORS['primary_teal'], width=3),
        fill='tozeroy',
        fillcolor=f"rgba(0, 217, 180, 0.2)",
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title='Recall', range=[0, 1]),
        yaxis=dict(title='Precision', range=[0, 1.05]),
        width=width,
        height=height,
        showlegend=True,
        legend=dict(x=0.7, y=0.9),
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_distribution(
    data: Union[np.ndarray, pd.Series, List],
    title: str = 'Distribution Plot',
    xlabel: str = 'Value',
    ylabel: str = 'Count',
    nbins: int = 30,
    show_rug: bool = False,
    width: int = 900,
    height: int = 600,
    save: bool = True,
    filename: str = 'distribution',
    **save_kwargs
) -> go.Figure:
    """
    Plot distribution with histogram.
    
    Parameters
    ----------
    data : array-like
        Data to plot
    title : str
        Plot title
    xlabel : str
        Label for x-axis
    ylabel : str
        Label for y-axis
    nbins : int
        Number of histogram bins
    show_rug : bool
        Whether to show rug plot at the bottom
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    # Convert to array and remove NaNs
    data_clean = np.array(data)[~np.isnan(data)]
    
    fig = go.Figure()
    
    # Add histogram
    fig.add_trace(go.Histogram(
        x=data_clean,
        nbinsx=nbins,
        marker=dict(
            color=BRAND_COLORS['primary_teal'],
            line=dict(color=BRAND_COLORS['accent_green'], width=1.5)
        ),
        name='Distribution',
    ))
    
    # Add rug plot if requested
    if show_rug:
        fig.add_trace(go.Box(
            x=data_clean,
            name='Rug',
            marker=dict(color=BRAND_COLORS['accent_green']),
            boxpoints='all',
            jitter=0.3,
            pointpos=-1.8,
            fillcolor='rgba(0,0,0,0)',
            line=dict(color='rgba(0,0,0,0)'),
        ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title=xlabel),
        yaxis=dict(title=ylabel),
        width=width,
        height=height,
        showlegend=False,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_correlation_matrix(
    data: pd.DataFrame,
    feature_map: Optional[Dict[str, str]] = None,
    method: str = 'pearson',
    title: str = 'Correlation Matrix',
    width: int = 1000,
    height: int = 900,
    save: bool = True,
    filename: str = 'correlation_matrix',
    **save_kwargs
) -> go.Figure:
    """
    Plot correlation matrix heatmap.
    
    Parameters
    ----------
    data : pd.DataFrame
        Dataframe with features to correlate
    feature_map : dict, optional
        Mapping from technical feature names to client-friendly display names
    method : str
        Correlation method ('pearson', 'spearman', 'kendall')
    title : str
        Plot title
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    # Compute correlation matrix
    corr = data.corr(method=method)
    
    # Apply feature mapping if provided
    if feature_map:
        display_labels = [feature_map.get(col, col) for col in corr.columns]
        corr.columns = display_labels
        corr.index = display_labels
    
    # Create annotations for cell values
    annotations = []
    for i, row in enumerate(corr.index):
        for j, col in enumerate(corr.columns):
            value = corr.iloc[i, j]
            annotations.append(
                dict(
                    x=j,
                    y=i,
                    text=f'{value:.2f}',
                    showarrow=False,
                    font=dict(
                        color=BRAND_COLORS['white'] if abs(value) > 0.5 else BRAND_COLORS['dark_bg'],
                        size=10,
                    )
                )
            )
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.index,
        colorscale=[
            [0, '#FF6B6B'],      # Red for -1
            [0.5, BRAND_COLORS['gray_light']],  # Gray for 0
            [1, BRAND_COLORS['primary_teal']]   # Teal for +1
        ],
        zmid=0,
        zmin=-1,
        zmax=1,
        showscale=True,
        colorbar=dict(
            title='Correlation',
            titleside='right',
        )
    ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(side='bottom'),
        yaxis=dict(autorange='reversed'),
        width=width,
        height=height,
        annotations=annotations,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_time_series(
    data: pd.DataFrame,
    x_col: str,
    y_cols: Union[str, List[str]],
    label_map: Optional[Dict[str, str]] = None,
    title: str = 'Time Series Plot',
    xlabel: Optional[str] = None,
    ylabel: Optional[str] = None,
    width: int = 1200,
    height: int = 600,
    save: bool = True,
    filename: str = 'time_series',
    **save_kwargs
) -> go.Figure:
    """
    Plot time series data.
    
    Parameters
    ----------
    data : pd.DataFrame
        Dataframe containing the time series data
    x_col : str
        Column name for x-axis (typically time/date)
    y_cols : str or list of str
        Column name(s) for y-axis values
    label_map : dict, optional
        Mapping from column names to client-friendly display names
    title : str
        Plot title
    xlabel : str, optional
        Label for x-axis
    ylabel : str, optional
        Label for y-axis
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    if isinstance(y_cols, str):
        y_cols = [y_cols]
    
    fig = go.Figure()
    
    # Add traces for each y column
    for i, col in enumerate(y_cols):
        display_name = label_map.get(col, col) if label_map else col
        fig.add_trace(go.Scatter(
            x=data[x_col],
            y=data[col],
            mode='lines',
            name=display_name,
            line=dict(color=SEQUENTIAL_COLORS[i % len(SEQUENTIAL_COLORS)], width=2),
        ))
    
    # Update layout
    template = get_template()
    fig.update_layout(
        title=title,
        xaxis=dict(title=xlabel if xlabel else x_col),
        yaxis=dict(title=ylabel if ylabel else 'Value'),
        width=width,
        height=height,
        showlegend=len(y_cols) > 1,
        **template['layout']
    )
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_scatter(
    data: pd.DataFrame,
    x_col: str,
    y_col: str,
    color_col: Optional[str] = None,
    size_col: Optional[str] = None,
    label_map: Optional[Dict[str, str]] = None,
    title: str = 'Scatter Plot',
    xlabel: Optional[str] = None,
    ylabel: Optional[str] = None,
    width: int = 900,
    height: int = 700,
    save: bool = True,
    filename: str = 'scatter',
    **save_kwargs
) -> go.Figure:
    """
    Plot scatter plot with optional color and size encoding.
    
    Parameters
    ----------
    data : pd.DataFrame
        Dataframe containing the data
    x_col : str
        Column name for x-axis
    y_col : str
        Column name for y-axis
    color_col : str, optional
        Column name for color encoding
    size_col : str, optional
        Column name for size encoding
    label_map : dict, optional
        Mapping from column names to client-friendly display names
    title : str
        Plot title
    xlabel : str, optional
        Label for x-axis
    ylabel : str, optional
        Label for y-axis
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    # Apply label mapping
    x_label = label_map.get(x_col, x_col) if label_map else x_col
    y_label = label_map.get(y_col, y_col) if label_map else y_col
    
    # Create scatter plot
    fig = px.scatter(
        data,
        x=x_col,
        y=y_col,
        color=color_col,
        size=size_col,
        labels=label_map if label_map else {},
        title=title,
        color_discrete_sequence=SEQUENTIAL_COLORS,
        width=width,
        height=height,
    )
    
    # Update with brand template
    template = get_template()
    fig.update_layout(**template['layout'])
    
    # Override labels if provided
    if xlabel:
        fig.update_xaxes(title=xlabel)
    if ylabel:
        fig.update_yaxes(title=ylabel)
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig


def plot_box(
    data: pd.DataFrame,
    y_col: str,
    x_col: Optional[str] = None,
    label_map: Optional[Dict[str, str]] = None,
    title: str = 'Box Plot',
    ylabel: Optional[str] = None,
    width: int = 900,
    height: int = 600,
    save: bool = True,
    filename: str = 'box_plot',
    **save_kwargs
) -> go.Figure:
    """
    Plot box plot for distribution comparison.
    
    Parameters
    ----------
    data : pd.DataFrame
        Dataframe containing the data
    y_col : str
        Column name for y-axis (values)
    x_col : str, optional
        Column name for x-axis (categories)
    label_map : dict, optional
        Mapping from column names to client-friendly display names
    title : str
        Plot title
    ylabel : str, optional
        Label for y-axis
    width : int
        Figure width in pixels
    height : int
        Figure height in pixels
    save : bool
        Whether to save the plot
    filename : str
        Base filename for saving
    **save_kwargs
        Additional arguments passed to save_plot()
    
    Returns
    -------
    go.Figure
        The Plotly figure object
    """
    fig = px.box(
        data,
        x=x_col,
        y=y_col,
        labels=label_map if label_map else {},
        title=title,
        color=x_col,
        color_discrete_sequence=SEQUENTIAL_COLORS,
        width=width,
        height=height,
    )
    
    # Update with brand template
    template = get_template()
    fig.update_layout(**template['layout'])
    
    # Override ylabel if provided
    if ylabel:
        fig.update_yaxes(title=ylabel)
    
    if save:
        save_plot(fig, filename, **save_kwargs)
    
    return fig
