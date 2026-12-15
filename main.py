from services import job_service
import logging
try:
    job_service.add_job("腾讯", "Agent开发工程师")
    job_service.update_job(
        "腾讯",
        "Agent开发工程师",
        "Python开发工程师"
    )

except Exception as e:
    logging.error(f"操作失败：{e}")