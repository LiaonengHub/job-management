import json

def save_jobs(jobs):
    with open("jobs.json", "w", encoding="utf-8") as file:
        json.dump(jobs, file, ensure_ascii=False, indent=4)

def load_jobs():
    with open("jobs.json", "r", encoding="utf-8") as file:
        jobs = json.load(file)

    return jobs