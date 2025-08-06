def organize_by_level(resources):
    total = len(resources)
    beginner = resources[:total // 3]
    intermediate = resources[total // 3: 2 * total // 3]
    advanced = resources[2 * total // 3:]
    return {
        "Beginner": beginner,
        "Intermediate": intermediate,
        "Advanced": advanced
    }