def generate_remark(
    student_name,
    strongest_subject,
    weakest_subject,
    improvement_percentage
):

    remark = f"{student_name} has shown "

    # Growth Analysis
    if improvement_percentage >= 15:
        remark += "excellent academic growth over the last five years. "

    elif improvement_percentage >= 5:
        remark += "steady academic improvement over the last five years. "

    elif improvement_percentage > 0:
        remark += "slight academic improvement over the last five years. "

    else:
        remark += "a decline in academic performance and may require additional support. "

    # Strongest Subject
    if strongest_subject in ["Math", "Science"]:
        remark += (
            f"The student demonstrates strong analytical abilities "
            f"with outstanding performance in {strongest_subject}. "
        )

    else:
        remark += (
            f"The student shows excellent communication and language skills "
            f"with strong performance in {strongest_subject}. "
        )

    # Weakest Subject
    remark += (
        f"Additional focus on {weakest_subject} is recommended "
        f"to achieve a more balanced academic profile."
    )

    return remark