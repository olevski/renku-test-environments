"""Simple Gradio dashboard for testing Renku apps."""

import os

import gradio as gr
import numpy as np
import pandas as pd


def make_data(n_points: int, noise: float, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(int(seed))
    x = np.linspace(0, 10, int(n_points))
    y = np.sin(x) + rng.normal(0, noise, size=x.shape)
    return pd.DataFrame({"x": x, "y": y})


def update(n_points: int, noise: float, seed: int):
    df = make_data(n_points, noise, seed)
    stats = df["y"].describe().to_frame().T.round(3)
    return df, stats


with gr.Blocks(title="Renku Gradio demo", analytics_enabled=False) as demo:
    gr.Markdown("# Renku Gradio demo\nA noisy sine wave. Move the sliders to regenerate it.")
    with gr.Row():
        n_points = gr.Slider(10, 1000, value=200, step=10, label="Points")
        noise = gr.Slider(0.0, 1.0, value=0.2, step=0.05, label="Noise")
        seed = gr.Number(value=42, precision=0, label="Seed")
    plot = gr.LinePlot(x="x", y="y", height=400)
    stats = gr.Dataframe(label="Summary statistics")

    inputs = [n_points, noise, seed]
    for component in inputs:
        component.change(update, inputs=inputs, outputs=[plot, stats])
    demo.load(update, inputs=inputs, outputs=[plot, stats])


if __name__ == "__main__":
    # Renku apps must listen on RENKU_SESSION_PORT and RENKU_SESSION_IP (0.0.0.0).
    demo.launch(
        server_name=os.environ.get("RENKU_SESSION_IP", "0.0.0.0"),
        server_port=int(os.environ.get("RENKU_SESSION_PORT", "7860")),
    )
