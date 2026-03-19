"""
A complete MCP server demonstrating all three primitives: Tools, Resources, and Prompts.
"""
from mcp.server.fastmcp import FastMCP
from datetime import datetime
import json
import math

mcp = FastMCP("ml-toolkit")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TOOLS — executable functions the LLM can call
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@mcp.tool()
def compute_statistics(values: list[float]) -> dict:
    """Compute basic statistics (mean, std, min, max, count) for a list of numbers."""
    n = len(values)
    if n == 0:
        return {"error": "Empty list"}
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n
    return {
        "count": n,
        "mean": round(mean, 4),
        "std": round(math.sqrt(variance), 4),
        "min": min(values),
        "max": max(values),
    }


@mcp.tool()
def confusion_matrix_metrics(tp: int, fp: int, fn: int, tn: int) -> dict:
    """Calculate precision, recall, F1, and accuracy from confusion matrix values.

    Args:
        tp: True positives
        fp: False positives
        fn: False negatives
        tn: True negatives
    """
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    accuracy = (tp + tn) / (tp + fp + fn + tn) if (tp + fp + fn + tn) > 0 else 0.0
    return {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "accuracy": round(accuracy, 4),
    }


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# RESOURCES — read-only data sources
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# Static resource — fixed URI
@mcp.resource("config://model-defaults")
def get_model_defaults() -> str:
    """Default hyperparameters for training."""
    return json.dumps({
        "learning_rate": 0.001,
        "batch_size": 32,
        "epochs": 100,
        "optimizer": "adamw",
        "weight_decay": 0.01,
        "scheduler": "cosine",
    }, indent=2)


# Dynamic resource — URI template with parameters
@mcp.resource("experiment://{experiment_id}/config")
def get_experiment_config(experiment_id: str) -> str:
    """Get configuration for a specific experiment by ID."""
    # In a real server, this would query a database or experiment tracker
    experiments = {
        "exp-001": {"model": "resnet50", "dataset": "imagenet", "lr": 0.001},
        "exp-002": {"model": "bert-base", "dataset": "squad", "lr": 3e-5},
        "exp-003": {"model": "gpt2-small", "dataset": "openwebtext", "lr": 6e-4},
    }
    config = experiments.get(experiment_id, {"error": f"Unknown experiment: {experiment_id}"})
    return json.dumps(config, indent=2)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PROMPTS — reusable templates for common interactions
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@mcp.prompt()
def analyze_results(metrics_json: str, model_name: str = "the model") -> str:
    """Generate a prompt for analyzing ML experiment results."""
    return f"""You are an ML research assistant. Analyze the following evaluation metrics
for {model_name} and provide:

1. Overall assessment of model performance
2. Potential issues (overfitting, class imbalance, etc.)
3. Suggested next steps for improvement

Metrics:
{metrics_json}
"""


@mcp.prompt()
def debug_training(error_message: str, framework: str = "PyTorch") -> str:
    """Generate a prompt for debugging training issues."""
    return f"""You are an expert {framework} developer. A training run failed with this error:

```
{error_message}
```

Please:
1. Explain what caused this error
2. Provide the fix
3. Suggest how to prevent it in the future
"""


if __name__ == "__main__":
    mcp.run(transport="stdio")
