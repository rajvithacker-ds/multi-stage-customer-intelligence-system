"""Multi-Stage Customer Intelligence System
=========================================
End-to-end ML pipeline for customer churn prediction, risk scoring,
customer segmentation, and retention recommendations.

Tech Stack: Python · Pandas · Scikit-learn · XGBoost · Streamlit · FastAPI · AWS
Dataset: IBM Telco Customer Churn (7,043 customers × 21 features)
"""
__version__ = "1.0.0"
__author__ = "Ninad Joshi, Rajvi Thacker"

# ── UI v3 chart theme ─────────────────────────────────────────────────────────
# Pages request template="plotly_dark"; that name is redefined here as the
# light v3 theme so every chart picks it up without touching chart code.
try:
    import plotly.graph_objects as _go
    import plotly.io as _pio

    _ink, _ink2, _ink3, _grid = "#1E1E22", "#6B6B75", "#9A9AA3", "#E4E4EA"
    _axis = dict(gridcolor=_grid, zerolinecolor=_grid, linecolor="rgba(0,0,0,0)",
                 tickfont=dict(color=_ink3, size=11), ticks="",
                 title=dict(font=dict(color=_ink2, size=12)), automargin=True)
    _layout = dict(
        font=dict(family="Plus Jakarta Sans, -apple-system, sans-serif", color=_ink2, size=12),
        title=dict(font=dict(family="Plus Jakarta Sans, sans-serif", color=_ink, size=15),
                   x=0.02, xanchor="left"),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        colorway=["#7F9AD6", "#E07B73", "#D9B45C", "#9C8AD0", "#6FB1B8", "#E3A6B8", "#2A2A2E"],
        xaxis=_axis, yaxis=_axis,
        legend=dict(font=dict(color=_ink2), bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#232327", bordercolor="#232327",
                        font=dict(color="#FFFFFF", family="Plus Jakarta Sans")),
        polar=dict(bgcolor="rgba(0,0,0,0)",
                   radialaxis=dict(gridcolor=_grid, linecolor=_grid, tickfont=dict(color=_ink3)),
                   angularaxis=dict(gridcolor=_grid, linecolor=_grid, tickfont=dict(color=_ink2))),
        bargap=0.28,
        margin=dict(t=56, l=48, r=24, b=44),
    )
    try:
        _pio.templates["plotly_dark"] = _go.layout.Template(layout=dict(_layout, barcornerradius=10))
    except Exception:  # older plotly without rounded bars
        _pio.templates["plotly_dark"] = _go.layout.Template(layout=_layout)
except Exception:  # plotly not installed (API-only deploys)
    pass
