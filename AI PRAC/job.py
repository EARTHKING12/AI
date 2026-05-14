# Job Scheduling Problem using Greedy Method

# Input number of jobs
n = int(input("Enter number of jobs: "))

jobs = []

print("\nEnter Job ID, Deadline, Profit")

for i in range(n):

    job_id = input("Job ID: ")
    deadline = int(input("Deadline: "))
    profit = int(input("Profit: "))

    jobs.append([job_id, deadline, profit])

# Sort jobs by profit in descending order
jobs.sort(key=lambda x: x[2], reverse=True)

max_deadline = max(job[1] for job in jobs)

slots = [-1] * max_deadline

total_profit = 0

# Schedule jobs
for job in jobs:

    job_id, deadline, profit = job

    for j in range(deadline - 1, -1, -1):

        if slots[j] == -1:

            slots[j] = job_id
            total_profit += profit
            break

print("\nSelected Jobs:")

for job in slots:

    if job != -1:
        print(job)

print("\nTotal Profit =", total_profit)