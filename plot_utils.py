# plot_utils.py

import plotly.graph_objects as go

def plot_tax_comparison(old_tax, new_tax):

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["Old Regime", "New Regime"],
        y=[old_tax, new_tax]
    ))

    fig.update_layout(
        title="Old vs New Regime Tax Comparison",
        xaxis_title="Regime",
        yaxis_title="Tax Amount (₹)"
    )

    return fig