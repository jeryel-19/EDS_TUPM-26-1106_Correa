
import pandas as pd
import numpy as np
import os


# =========================================
# OUTPUT FOLDERS
# =========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OUTPUT_FOLDER = os.path.join(BASE_DIR, "instance", "outputs")
GRAPH_FOLDER = os.path.join(OUTPUT_FOLDER, "graphs")
ANIMATION_FOLDER = os.path.join(OUTPUT_FOLDER, "animations")


# =========================================
# 1. LOAD THE DATASET
# =========================================

def load_dataset():
    file_path = os.path.join(BASE_DIR, "data", "ai4i2020.csv")
    df = pd.read_csv(file_path)
    return df


# =========================================
# 2. CLEAN THE DATASET
# =========================================

def clean_dataset(df):
    original_count = len(df)

    df = df.copy()

    # Remove duplicate records
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()

    # Remove rows with missing values
    missing_count = df.isnull().any(axis=1).sum()
    df = df.dropna()

    cleaning_summary = {
        "Original Records": original_count,
        "Duplicates Removed": int(duplicate_count),
        "Missing Records Removed": int(missing_count),
        "Records After Cleaning": len(df)
    }

    return df, cleaning_summary


# =========================================
# 3. FILTER THE DATASET
# =========================================

def filter_dataset(df):
    original_count = len(df)

    df = df.copy()

    # Keep valid product types
    df = df[df["Type"].isin(["L", "M", "H"])]

    filtering_summary = {
        "Records Before Filtering": original_count,
        "Records Removed": original_count - len(df),
        "Records After Filtering": len(df)
    }

    return df, filtering_summary


# =========================================
# 4. CALCULATE DESCRIPTIVE STATISTICS
# =========================================

def calculate_statistics(df):
    columns = [
        "Tool wear [min]",
        "Torque [Nm]"
    ]

    statistics = {}

    for column in columns:
        statistics[column] = {
            "Count": int(df[column].count()),
            "Mean": float(np.mean(df[column])),
            "Median": float(np.median(df[column])),
            "Standard Deviation": float(np.std(df[column], ddof=1)),
            "Variance": float(np.var(df[column], ddof=1)),
            "Skewness": float(df[column].skew()),
            "Range": float(df[column].max() - df[column].min())
        }

    return statistics


# =========================================
# 5. CALCULATE CORRELATION
# =========================================

def calculate_correlation(df):
    correlation = df[
        [
            "Tool wear [min]",
            "Torque [Nm]",
            "Rotational speed [rpm]"
        ]
    ].corr()

    return correlation


# =========================================
# 6. COMPARE TOOL WEAR ACROSS PRODUCT TYPES
# =========================================

def compare_product_types(df):
    comparison = df.groupby("Type")["Tool wear [min]"].agg(
        ["count", "mean", "median", "std", "min", "max"]
    )

    return comparison


# =========================================
# 7. DETECT OUTLIERS USING THE IQR METHOD
# =========================================

def detect_outliers(df):
    column = "Tool wear [min]"

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    return outliers


# =========================================
# 8. RUN THE COMPLETE ANALYSIS
# =========================================

def run_analysis():
    # Load original dataset
    original_df = load_dataset()

    # Clean dataset
    cleaned_df, cleaning_summary = clean_dataset(original_df)

    # Filter dataset
    filtered_df, filtering_summary = filter_dataset(cleaned_df)

    # Calculate statistics
    statistics = calculate_statistics(filtered_df)

    # Calculate correlation
    correlation = calculate_correlation(filtered_df)

    # Compare product types
    comparison = compare_product_types(filtered_df)

    # Detect outliers
    outliers = detect_outliers(filtered_df)

    # Return all analysis results
    return {
        "data": filtered_df,
        "statistics": statistics,
        "correlation": correlation,
        "comparison": comparison,
        "outliers": outliers,
        "cleaning_summary": cleaning_summary,
        "filtering_summary": filtering_summary,
        "original_data": original_df
    }


# =========================================
# 9. CREATE TOOL WEAR DISTRIBUTION GRAPH
# =========================================

def plot_tool_wear_distribution(df):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(GRAPH_FOLDER, exist_ok=True)

    plt.figure(figsize=(10, 6))

    plt.hist(
        df["Tool wear [min]"],
        bins=20,
        color="#F4A6C1",
        edgecolor="#B84A75"
    )

    plt.title("Distribution of Tool Wear")
    plt.xlabel("Tool Wear (minutes)")
    plt.ylabel("Frequency")
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        os.path.join(GRAPH_FOLDER, "tool_wear_distribution.png")
    )

    plt.close()


# =========================================
# 10. CREATE TOOL WEAR COMPARISON GRAPH
# =========================================

def plot_tool_wear_by_type(df):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import seaborn as sns

    os.makedirs(GRAPH_FOLDER, exist_ok=True)

    plt.figure(figsize=(10, 6))

    sns.boxplot(
        data=df,
        x="Type",
        y="Tool wear [min]",
        color="#F4A6C1"
    )

    plt.title("Tool Wear by Product Type")
    plt.xlabel("Product Type")
    plt.ylabel("Tool Wear (minutes)")

    plt.tight_layout()

    plt.savefig(
        os.path.join(GRAPH_FOLDER, "tool_wear_by_type.png")
    )

    plt.close()


# =========================================
# 11. CREATE TOOL WEAR VERSUS TORQUE GRAPH
# =========================================

def plot_tool_wear_vs_torque(df):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(GRAPH_FOLDER, exist_ok=True)

    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["Torque [Nm]"],
        df["Tool wear [min]"],
        color="#E879A5",
        alpha=0.5,
        edgecolors="#B84A75"
    )

    plt.title("Tool Wear versus Torque")
    plt.xlabel("Torque (Nm)")
    plt.ylabel("Tool Wear (minutes)")

    plt.tight_layout()

    plt.savefig(
        os.path.join(GRAPH_FOLDER, "tool_wear_vs_torque.png")
    )

    plt.close()


# =========================================
# 12. CREATE ALL STATIC GRAPHS
# =========================================

def create_static_graphs(df):
    os.makedirs(GRAPH_FOLDER, exist_ok=True)

    plot_tool_wear_distribution(df)
    plot_tool_wear_by_type(df)
    plot_tool_wear_vs_torque(df)


# =========================================
# 13. CREATE CUMULATIVE TOOL WEAR ANIMATION
# =========================================

def create_tool_wear_animation(df):
    import plotly.graph_objects as go

    os.makedirs(ANIMATION_FOLDER, exist_ok=True)

    df = df.reset_index(drop=True).copy()
    df["Observation"] = df.index + 1

    frames = []

    # Create progressive frames of 1,000 observations
    for end in range(1000, len(df) + 1, 1000):
        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=df["Observation"][:end],
                        y=df["Tool wear [min]"][:end],
                        mode="markers",
                        marker=dict(
                            color="#E879A5",
                            size=6,
                            opacity=0.6
                        )
                    )
                ],
                name=str(end)
            )
        )

    # Initial graph
    fig = go.Figure(
        data=[
            go.Scatter(
                x=df["Observation"][:1000],
                y=df["Tool wear [min]"][:1000],
                mode="markers",
                marker=dict(
                    color="#E879A5",
                    size=6,
                    opacity=0.6
                )
            )
        ],
        frames=frames
    )

    fig.update_layout(
        title="Cumulative Tool Wear Observations",
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Observation Number",
        yaxis_title="Tool Wear (minutes)",
        xaxis=dict(range=[0, len(df) + 100]),
        yaxis=dict(range=[0, df["Tool wear [min]"].max() + 20]),
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="Play",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {
                                    "duration": 700,
                                    "redraw": True
                                },
                                "transition": {"duration": 300},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="Pause",
                        method="animate",
                        args=[
                            [None],
                            {
                                "frame": {
                                    "duration": 0,
                                    "redraw": False
                                },
                                "mode": "immediate"
                            }
                        ]
                    )
                ]
            )
        ]
    )

    fig.write_html(
        os.path.join(ANIMATION_FOLDER, "tool_wear_animation.html")
    )


# =========================================
# 14. CREATE PRODUCT TYPE COMPARISON ANIMATION
# =========================================

def create_product_type_animation(df):
    import plotly.graph_objects as go

    os.makedirs(ANIMATION_FOLDER, exist_ok=True)

    types = ["L", "M", "H"]

    values = {
        product_type: df[
            df["Type"] == product_type
        ]["Tool wear [min]"]
        for product_type in types
    }

    fig = go.Figure(
        data=[
            go.Box(
                y=values["L"],
                name="L",
                marker_color="#E879A5",
                boxmean=True
            ),
            go.Box(
                y=[],
                name="M",
                marker_color="#C47F91",
                boxmean=True
            ),
            go.Box(
                y=[],
                name="H",
                marker_color="#A75F75",
                boxmean=True
            )
        ]
    )

    frames = [
        go.Frame(
            data=[
                go.Box(
                    y=values["L"],
                    name="L",
                    marker_color="#E879A5",
                    boxmean=True
                ),
                go.Box(
                    y=[],
                    name="M",
                    marker_color="#C47F91",
                    boxmean=True
                ),
                go.Box(
                    y=[],
                    name="H",
                    marker_color="#A75F75",
                    boxmean=True
                )
            ],
            traces=[0, 1, 2],
            name="1"
        ),
        go.Frame(
            data=[
                go.Box(
                    y=values["L"],
                    name="L",
                    marker_color="#E879A5",
                    boxmean=True
                ),
                go.Box(
                    y=values["M"],
                    name="M",
                    marker_color="#C47F91",
                    boxmean=True
                ),
                go.Box(
                    y=[],
                    name="H",
                    marker_color="#A75F75",
                    boxmean=True
                )
            ],
            traces=[0, 1, 2],
            name="2"
        ),
        go.Frame(
            data=[
                go.Box(
                    y=values["L"],
                    name="L",
                    marker_color="#E879A5",
                    boxmean=True
                ),
                go.Box(
                    y=values["M"],
                    name="M",
                    marker_color="#C47F91",
                    boxmean=True
                ),
                go.Box(
                    y=values["H"],
                    name="H",
                    marker_color="#A75F75",
                    boxmean=True
                )
            ],
            traces=[0, 1, 2],
            name="3"
        )
    ]

    fig.frames = frames

    fig.update_layout(
        title="Tool Wear Comparison Across Product Types",
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Product Type",
        yaxis_title="Tool Wear (minutes)",
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                buttons=[
                    dict(
                        label="Play",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {
                                    "duration": 1200,
                                    "redraw": True
                                },
                                "transition": {"duration": 500},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="Pause",
                        method="animate",
                        args=[
                            [None],
                            {
                                "frame": {
                                    "duration": 0,
                                    "redraw": False
                                },
                                "mode": "immediate"
                            }
                        ]
                    )
                ]
            )
        ]
    )

    fig.write_html(
        os.path.join(ANIMATION_FOLDER, "product_type_animation.html")
    )


# =========================================
# 15. GENERATE ALL VISUALIZATIONS
# =========================================

def create_all_visualizations(df):
    os.makedirs(GRAPH_FOLDER, exist_ok=True)
    os.makedirs(ANIMATION_FOLDER, exist_ok=True)

    create_static_graphs(df)
    create_tool_wear_animation(df)
    create_product_type_animation(df)
