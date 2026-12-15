from data import data_manager

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class JobNotFoundError(Exception):
    pass

def add_job(company, position):
    company = company.strip()
    position = position.strip()

    if company == "":
        raise ValueError("公司名称不能为空！")

    if position == "":
        raise ValueError("岗位名称不能为空！")

    jobs = data_manager.load_jobs()

    new_job = {
        "company": company,
        "position": position
    }

    jobs.append(new_job)
    data_manager.save_jobs(jobs)

    logging.info(f"成功添加求职记录：{company} - {position}")

    return new_job

def get_all_jobs():
    jobs = data_manager.load_jobs()
    return jobs

def find_jobs_by_company(company):
    jobs = data_manager.load_jobs()

    result = []

    for job in jobs:
        if job["company"] == company:
            result.append(job)

    return result

def delete_job(company, position):
    jobs = data_manager.load_jobs()

    for job in jobs:
        if job["company"] == company and job["position"] == position:
            jobs.remove(job)
            data_manager.save_jobs(jobs)
            return True

    raise JobNotFoundError("没有找到这条求职记录！")

def update_job(company, old_position, new_position):
    company = company.strip()
    old_position = old_position.strip()
    new_position = new_position.strip()

    if company == "":
        raise ValueError("公司名称不能为空！")

    if old_position == "":
        raise ValueError("原岗位名称不能为空！")

    if new_position == "":
        raise ValueError("新岗位名称不能为空！")

    jobs = data_manager.load_jobs()

    for job in jobs:
        if job["company"] == company and job["position"] == old_position:
            job["position"] = new_position

            data_manager.save_jobs(jobs)

            logging.info(f"成功修改岗位：{company} - {old_position} -> {new_position}")

            return True

    raise JobNotFoundError("没有找到需要修改的求职记录！")