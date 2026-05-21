def calculate_progress(completed_tasks, total_tasks):

    if total_tasks == 0:
        percentage = 0
    else:
        percentage = (completed_tasks / total_tasks) * 100

    return {
        "percentage": round(percentage, 2)
    }


# teste local
result = calculate_progress(7, 10)

print(result)