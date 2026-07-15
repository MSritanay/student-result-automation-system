import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="College Result Automation",
    layout="wide"
)

st.title("🎓 College Result Automation System")

# --------------------------------------------------
# REGISTRATION NUMBER INPUT
# --------------------------------------------------

reg_no = st.text_input(
    "Enter Registration Number"
)

# --------------------------------------------------
# GET RESULT BUTTON
# --------------------------------------------------

if st.button("Get Result"):

    url = (
        f"http://127.0.0.1:8000/student/"
        f"{reg_no}/complete-result"
    )

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        # --------------------------------------------------
        # STUDENT INFORMATION
        # --------------------------------------------------

        student = data["student"]

        st.subheader("👨‍🎓 Student Information")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Registration No",
            student["reg_no"]
        )

        col2.metric(
            "Name",
            student["student_name"]
        )

        col3.metric(
            "Branch",
            student["branch"]
        )

        st.divider()

        # --------------------------------------------------
        # SEMESTER RESULTS
        # --------------------------------------------------

        semester_df = pd.DataFrame(
            data["semester_results"]
        )

        latest_cgpa = semester_df.iloc[-1]["cgpa"]
        highest_sgpa = semester_df["sgpa"].max()

        total_subjects = len(
            data["subject_results"]
        )

        passed_subjects = sum(
            1
            for subject in data["subject_results"]
            if subject["result"].upper() == "PASS"
        )

        failed_subjects = (
            total_subjects - passed_subjects
        )

        st.subheader("📊 Performance Summary")

        c1, c2, c3, c4, c5 = st.columns(5)

        c1.metric(
            "CGPA",
            round(latest_cgpa, 2)
        )

        c2.metric(
            "Highest SGPA",
            round(highest_sgpa, 2)
        )

        c3.metric(
            "Total Subjects",
            total_subjects
        )

        c4.metric(
            "Passed",
            passed_subjects
        )

        c5.metric(
            "Failed",
            failed_subjects
        )

        st.divider()

        # --------------------------------------------------
        # CLEAN SEMESTER TABLE
        # --------------------------------------------------

        st.subheader("📚 Semester Results")

        semester_display_df = semester_df[
            [
                "semester",
                "sgpa",
                "cgpa",
                "total_credits",
                "credits_secured"
            ]
        ]

        st.dataframe(
            semester_display_df,
            use_container_width=True
        )

        st.divider()

        # --------------------------------------------------
        # SGPA PROGRESS CHART
        # --------------------------------------------------

        st.subheader("📈 SGPA Progress")

        fig, ax = plt.subplots(figsize=(6, 3))

        ax.plot(
            semester_display_df["semester"],
            semester_display_df["sgpa"],
            marker="o"
        )

        ax.set_xlabel("Semester")
        ax.set_ylabel("SGPA")
        ax.set_title("Semester-wise SGPA")

        st.pyplot(fig)

        st.divider()

        # --------------------------------------------------
        # SUBJECT RESULTS
        # --------------------------------------------------

        st.subheader("📝 Subject Results")

        subject_df = pd.DataFrame(
            data["subject_results"]
        )

        subject_display_df = subject_df[
            [
                "semester",
                "subject_code",
                "subject_name",
                "internal_marks",
                "external_marks",
                "total_marks",
                "grade",
                "result"
            ]
        ]

        st.dataframe(
            subject_display_df,
            use_container_width=True
        )

        st.divider()

        # --------------------------------------------------
        # DOWNLOAD CSV
        # --------------------------------------------------

        csv = subject_display_df.to_csv(
            index=False
        )

        st.download_button(
            label="⬇ Download Subject Results CSV",
            data=csv,
            file_name=f"{reg_no}_results.csv",
            mime="text/csv"
        )

    else:

        st.error(
            "❌ Student not found"
        )