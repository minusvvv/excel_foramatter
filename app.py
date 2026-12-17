
import streamlit as st

from config import REQUIRED_COLS
from services.reader import read_file
from services.processor import format_employee_data
from services.exporter import export_csv, verify_output

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Employee Data Formatter",
    page_icon="assets/logo.png",
    layout="wide"
)
st.markdown("""
<style>



.st-key-column_operations .stButton > button:hover {
    background-color: #6b0300;
    color: white;
    border-color: #1F6B45;
}

/* Selection status cards */
.status-card {
    background-color: #E8E9EB;
    border: 1px solid #222021;
    border-radius: 5px;
    text-align: center;
    color: #222021;
    font-size: 16px;
    font-weight: 400;
    min-height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    white-space: nowrap;
    opacity: 0.90;
}

/* Responsive text */
@media (max-width: 768px) {
    .status-card {
        font-size: 14px;
        padding: 10px 5px;
        white-space: normal;
    }
}


/* Format and Download buttons */
.stButton > button[kind="primary"],
.stDownloadButton > button {
    background-color: #000000 !important;
    color: #FFFFFF !important;
    border: 1px solid #000000 !important;
}

/* Hover effect */
.stButton > button[kind="primary"]:hover,
.stDownloadButton > button:hover {
    background-color: #333333 !important;
    color: #FFFFFF !important;
    border-color: #333333 !important;
}

</style>
""", unsafe_allow_html=True)



st.title("Employee Data Formatter")

st.write(
    "Upload your employee dataset and generate "
    "a formatted output with your required columns."
)


# -----------------------------------
# FILE UPLOAD
# -----------------------------------

uploaded_file = st.file_uploader(
    "Upload Employee Excel File",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    try:

        # READ UPLOADED FILE
        df = read_file(uploaded_file)

        st.subheader("Uploaded Dataset")

        col1, col2 = st.columns(2)
        col1.metric("Total Rows", df.shape[0])
        col2.metric("Available Columns", df.shape[1])

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        st.divider()


        # INITIALISE COLUMN SELECTION
        available_cols = list(df.columns)

        file_key = (
            uploaded_file.name,
            uploaded_file.size
        )

        # Reset selection when a new file is uploaded
        if st.session_state.get("current_file") != file_key:
            st.session_state.current_file = file_key
            st.session_state.selected_columns = {
                col for col in REQUIRED_COLS
                if col in available_cols
            }

        selected = st.session_state.selected_columns

        # Identify missing default columns
        missing_defaults = [
            col for col in REQUIRED_COLS
            if col not in available_cols
        ]

        if missing_defaults:

            st.warning(
                f"{len(missing_defaults)} default columns "
                "are not present in the uploaded file."
            )


        # SELECTION SUMMARY
        selected_cols = [
            col for col in REQUIRED_COLS
            if col in selected
        ]

        selected_cols += [
            col for col in available_cols
            if col in selected and col not in REQUIRED_COLS
        ]

        added_cols = [
            col for col in selected_cols
            if col not in REQUIRED_COLS
        ]

        pending_defaults = [
            col for col in REQUIRED_COLS
            if col in available_cols and col not in selected
        ]

        status1, status2, status3 = st.columns(3)

        with status1:
            st.markdown(
                f'<div class="status-card">'
                f'Selected Columns:  {len(selected_cols)}'
                f'</div>',
                unsafe_allow_html=True
            )

        with status2:
            st.markdown(
                f'<div class="status-card">'
                f'Additional columns:  {len(added_cols)}'
                f'</div>',
                unsafe_allow_html=True
            )

        with status3:
            st.markdown(
                f'<div class="status-card">'
                f'Pending defaults:  {len(pending_defaults)}'
                f'</div>',
                unsafe_allow_html=True
            )

        st.write("")

        # CUSTOMIZE OUTPUT COLUMNS
        with st.expander(
            "Customize Output Columns",
            expanded=False
        ):

            st.caption(
                "Click a column tile to add or remove it "
                "from your output."
            )
            st.markdown("#### Available Columns")

            # COLUMN TILE GRID
            tiles_per_row = 4

            for start in range(0,len(available_cols),tiles_per_row):

                tile_cols = st.columns(tiles_per_row)
                for j, col in enumerate(available_cols[start:start + tiles_per_row]):

                    is_selected = col in selected
                    with tile_cols[j]:

                        label = (
                            f"✓ {col}"
                            if is_selected
                            else f"+ {col}"
                        )

                        if st.button(
                            label,
                            key=f"tile_{start + j}",
                            type=(
                                "primary"
                                if is_selected
                                else "secondary"
                            ),
                            use_container_width=True
                        ):

                            if is_selected:
                                selected.remove(col)
                            else:
                                selected.add(col)

                            st.rerun()

            st.divider()

        
            # COLUMN OPERATIONS
            
            with st.container(key="column_operations"):
                st.subheader("Column Operations")

                action1, action2, action3 = st.columns(3)

                with action1:

                    if st.button("Reset to Default",type="primary",use_container_width=True):
                        selected.clear()
                        selected.update(
                            col for col in REQUIRED_COLS
                            if col in available_cols
                        )
                        st.rerun()

                with action2:

                    if st.button("Select All",type="primary",use_container_width=True):
                        selected.update(available_cols)
                        st.rerun()

                with action3:

                    if st.button("Clear All",type="primary",use_container_width=True):
                        selected.clear()
                        st.rerun()



        # FINALISE SELECTED COLUMNS
        selected_cols = [
            col for col in REQUIRED_COLS
            if col in selected
        ]

        selected_cols += [
            col for col in available_cols
            if col in selected
            and col not in REQUIRED_COLS
        ]


        # FORMAT AND EXPORT
        st.divider()

        if st.button(
            "Format Employee Data",
            type="primary",
            use_container_width=True
        ):

            if not selected_cols:

                st.error(
                    "Please select at least one column "
                    "before formatting."
                )

            else:

                with st.spinner(
                    "Formatting employee data..."
                ):

                    output_df = format_employee_data(
                        df,
                        selected_cols
                    )

                    csv_bytes = export_csv(output_df)

                    verify_output(
                        csv_bytes,
                        output_df,
                        selected_cols
                    )

                st.success(
                    "Formatting completed successfully!"
                )

                # -----------------------------------
                # OUTPUT PREVIEW
                # -----------------------------------

                st.subheader("Formatted Output")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Total Rows",
                    output_df.shape[0]
                )

                col2.metric(
                    "Output Columns",
                    output_df.shape[1]
                )

                st.dataframe(
                    output_df.head(10),
                    use_container_width=True
                )

                # DOWNLOAD
                st.download_button(
                    label="Download Formatted CSV",
                    
                    type="primary",
                    data=csv_bytes,
                    file_name="formatted_employee_data.csv",
                    mime="text/csv",
                    use_container_width=True
                )

    except Exception as e:

        st.error(
            f"Processing failed: {e}"
        )
