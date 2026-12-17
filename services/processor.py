
def format_employee_data(df, selected_cols):

    if not selected_cols:
        raise ValueError("No columns selected.")

    missing_cols = [
        col for col in selected_cols
        if col not in df.columns
    ]

    if missing_cols:
        raise ValueError(
            f"Missing columns: {missing_cols}"
        )

    output_df = df[selected_cols].copy()

    return output_df
