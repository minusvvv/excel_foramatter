
import pandas as pd
import io


def export_csv(df):

    output = io.BytesIO()
    csv_data = df.to_csv(
        index=False,
        encoding="utf-8-sig"
    )
    output.write(csv_data.encode("utf-8-sig"))

    return output.getvalue()


def verify_output(csv_bytes, original_df, selected_cols):

    # Read exported CSV
    check = pd.read_csv(
        io.BytesIO(csv_bytes),
        dtype=str,
        keep_default_na=False
    )

    # Get expected values from original dataset
    expected = original_df[selected_cols].copy()

    # Normalize both datasets for comparison
    expected = expected.fillna("").astype(str)
    check = check.fillna("").astype(str)

    # Verify columns, rows and every cell
    if not expected.equals(check):
        raise ValueError(
            "Data preservation check failed. "
            "Some values may have changed during formatting or export."
        )

    return True
