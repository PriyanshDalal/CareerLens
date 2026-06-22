import pandas as pd
import random

data = []

for i in range(500):

    cgpa = round(random.uniform(5.0, 10.0), 2)

    projects = random.randint(0, 6)

    internships = random.randint(0, 3)

    coding = random.randint(40, 100)

    communication = random.randint(40, 100)

    aptitude = random.randint(40, 100)

    score = (
        cgpa * 10
        + projects * 5
        + internships * 10
        + coding * 0.3
        + communication * 0.2
        + aptitude * 0.2
    )

    placed = 1 if score > 140 else 0

    data.append([
        cgpa,
        projects,
        internships,
        coding,
        communication,
        aptitude,
        placed
    ])

df = pd.DataFrame(
    data,
    columns=[
        "CGPA",
        "Projects",
        "Internships",
        "Coding_Score",
        "Communication_Score",
        "Aptitude_Score",
        "Placed"
    ]
)

df.to_csv(
    "data/placement_dataset.csv",
    index=False
)

print("Dataset Generated Successfully")
print(df.head())