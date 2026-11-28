
import hashlib

import pandas as pd
import streamlit as st

from services.batch_service import BatchService


# 1. Configure the page
st.set_page_config(
    page_title="AI Inbox Helper",
    page_icon="📨",
    layout="wide"
)


# 2. Initialize session state
if "results" not in st.session_state:
    st.session_state.results = []

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None


# 3. Application heading
st.title("📨 AI Inbox Helper")

st.caption(
    "Classify candidate messages and "
    "generate professional draft replies."
)

st.info(
    "All AI-generated replies require human review. "
    "Use synthetic candidate data only."
)


# 4. File upload
uploaded_file = st.file_uploader(
    "Upload candidate CSV",
    type=["csv"]
)


# 5. Read and validate uploaded file
if uploaded_file is not None:

    current_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    # Clear old results when a new file is uploaded
    if current_hash != st.session_state.file_hash:

        st.session_state.results = []
        st.session_state.file_hash = current_hash

    try:

        batch_service = BatchService()

        uploaded_file.seek(0)

        data = batch_service.read_csv(
            uploaded_file
        )

        st.success(
            f"CSV loaded successfully: {len(data)} messages."
        )

        st.subheader("Candidate Messages")

        st.dataframe(
            data,
            hide_index=True
        )

        # 6. Process messages only on button click
        if st.button(
            "Process with AI",
            type="primary",
            disabled=bool(st.session_state.results)
        ):

            with st.spinner(
                "Analyzing candidate messages..."
            ):

                results = batch_service.process_messages(
                    data
                )

                st.session_state.results = results

            st.success("Batch processing completed.")

    except (ValueError, OSError) as error:

        st.error(f"Processing error: {error}")

    except Exception:

        st.error(
            "An unexpected error occurred. "
            "Please check the application configuration."
        )


# 7. Clear results when file is removed
else:

    st.session_state.results = []
    st.session_state.file_hash = None


# 8. Display processed results
if st.session_state.results:

    results = st.session_state.results

    successful = [
        item for item in results
        if item["status"] == "pending_review"
    ]

    failed = [
        item for item in results
        if item["status"] == "failed"
    ]

    not_processed = [
        item for item in results
        if item["status"] == "not_processed"
    ]


    # 9. Summary dashboard
    st.divider()

    st.subheader("Processing Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Messages",
        len(results)
    )

    col2.metric(
        "Pending Review",
        len(successful)
    )

    col3.metric(
        "Failed",
        len(failed)
    )

    col4.metric(
        "Not Processed",
        len(not_processed)
    )


    # 10. Group successful messages by intent
    if successful:

        result_df = pd.DataFrame(successful)

        grouped = (
            result_df.groupby("intent")
            .size()
            .reset_index(name="count")
        )

        st.subheader("Intent Distribution")

        st.bar_chart(
            grouped.set_index("intent")["count"]
        )


        # 11. Intent filter
        st.subheader("Candidate Results")

        selected_intent = st.selectbox(
            "Filter by intent",
            ["All"] + sorted(
                result_df["intent"].unique().tolist()
            )
        )

        if selected_intent == "All":

            filtered = result_df

        else:

            filtered = result_df[
                result_df["intent"] == selected_intent
            ]


        # 12. Display generated replies
        st.dataframe(
            filtered[
                [
                    "id",
                    "name",
                    "message",
                    "intent",
                    "reply",
                    "status"
                ]
            ],
            hide_index=True
        )


    # 13. Display failed records
    if failed or not_processed:

        with st.expander("Processing Errors"):

            st.dataframe(
                pd.DataFrame(
                    failed + not_processed
                ),
                hide_index=True
            )


    # 14. Debugging information
    with st.expander("AI Response Details"):

        st.json(
            results,
            expanded=False
        )


    # 15. Reset results
    if st.button("Clear Results"):

        st.session_state.results = []

        st.rerun()
