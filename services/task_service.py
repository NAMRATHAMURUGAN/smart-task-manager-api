def categorize(task):

    task = task.lower()

    if "urgent" in task or "asap" in task:

        return "High"

    return "Normal"