
from dataclasses import dataclass

AVAILABLE_HOURS = 40   

@dataclass
class Task:
    id: int
    title: str
    category: str          
    urgency: int           
    impact: int            
    business_value: int    
    effort: int            
    score: float = 0       

def calculate_priority(task):
    """
    Calculate priority score using weighted formula.
    Higher score means higher priority.
    """

    score = (
        task.urgency * 0.3 +
        task.impact * 0.3 +
        task.business_value * 0.3 -
        task.effort * 0.1
    )

    return round(score, 2)

def rank_tasks(task_list):
    for task in task_list:
        task.score = calculate_priority(task)

    return sorted(task_list, key=lambda x: x.score, reverse=True)
    
def allocate_tasks(sorted_tasks, available_hours):
    allocated = []
    used_hours = 0

    for task in sorted_tasks:
        if used_hours + task.effort <= available_hours:
            allocated.append(task)
            used_hours += task.effort

    return allocated, used_hours

def load_sample_tasks():
    return [
        Task(1, "Fix payment gateway bug", "Bug", 5, 5, 5, 6),
        Task(2, "Develop analytics dashboard", "Feature", 3, 4, 4, 15),
        Task(3, "Refactor authentication module", "Tech Debt", 2, 3, 3, 10),
        Task(4, "Resolve VIP customer issue", "Customer", 5, 4, 5, 5),
        Task(5, "Add export to CSV feature", "Feature", 3, 3, 3, 8),
    ]

def main():

    print("\n========== RESOURCE ALLOCATION REPORT ==========\n")

    tasks = load_sample_tasks()

    ranked_tasks = rank_tasks(tasks)

    print("---- Priority Ranking ----")
    for task in ranked_tasks:
        print(f"{task.title} | Score: {task.score} | Effort: {task.effort} hrs")

    allocated_tasks, hours_used = allocate_tasks(ranked_tasks, AVAILABLE_HOURS)

    print("\n---- Allocated Tasks ----")
    for task in allocated_tasks:
        print(f"✔ {task.title} ({task.effort} hrs)")

    print("\nTotal Hours Used :", hours_used)
    print("Hours Remaining  :", AVAILABLE_HOURS - hours_used)

    print("\n================================================\n")

if __name__ == "__main__":
    main()

