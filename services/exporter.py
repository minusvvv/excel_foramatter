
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

    check = pd.read_csv(
        io.BytesIO(csv_bytes),
        dtype=str,
        keep_default_na=False
    )

    expected = original_df[selected_cols].copy()

    expected = expected.fillna("").astype(str)
    check = check.fillna("").astype(str)

    if not expected.equals(check):
        raise ValueError(
            "Data preservation check failed. "
            "Exported values do not match the original data."
        )

    return True