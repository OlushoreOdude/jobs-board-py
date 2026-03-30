import pandas as pd
from src.api.transform_data.utility_fns import ( 
    truncate_string, 
    convert_unix_timestamp_to_timestamp as convert_to_timestamp,
    strip_html
    )

def test_arbit_now_transform(data_arr):
    return [
        {
            "job_id": truncate_string(job["slug"]),
            "company_name": job["company_name"],
            "job_title": job["title"],
            "job_description": job["description"],
            "is_remote": job["remote"],
            "registered_office": job["location"],
            "posted_date": convert_to_timestamp(job["created_at"]),
            "job_url": job["url"],
        }
        for job in data_arr
    ]



def test_jsearch_transform(data_arr):
    return [
        {
            "job_id": job["job_id"],
            "company_name": job["employer_name"],
            "job_title": job["job_title"],
            "job_description": job["job_description"],
            "is_remote": job["job_is_remote"],
            "registered_office": job["job_city"],
            "posted_date": convert_to_timestamp(job["job_posted_at_timestamp"]),
            "job_url": job["job_apply_link"],
        }
        for job in data_arr
    ]


# --------- API-dataframe-specific transforms ----------------

def df_transform_arbeitnow_jobs(data_arr):
    """
    Transform Arbeitnow-style jobs into normalized DataFrame
    """
    return pd.DataFrame([
        {
            "job_id": truncate_string(job.get("slug", "")),
            "company_name": job.get("company_name"),
            "job_title": job.get("title"),
            "job_description": strip_html(job.get("description")),
            "is_remote": job.get("remote"),
            "registered_office": job.get("location"),
            "posted_date": convert_to_timestamp(job.get("created_at")),
            "job_url": job.get("url"),
            "source_api": "arbeitnow",
        }
        for job in data_arr
    ])


def df_transform_jsearch_jobs(data_arr):
    """
    Transform JSearch-style jobs into normalized DataFrame
    """
    return pd.DataFrame([
        {
            "job_id": job.get("job_id"),
            "company_name": job.get("employer_name"),
            "job_title": job.get("job_title"),
            "job_description": strip_html(job.get("job_description")),
            "is_remote": job.get("job_is_remote"),
            "registered_office": job.get("job_city") or job.get("job_location"),
            "posted_date": convert_to_timestamp(job.get("job_posted_at_timestamp")),
            "job_url": job.get("job_apply_link") or job.get("job_google_link"),
            "source_api": "jsearch",

        }
        for job in data_arr
    ])
