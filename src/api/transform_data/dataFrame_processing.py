import pandas as pd
from src.api.transform_data.res_trasnform import (
    df_transform_arbeitnow_jobs,
    df_transform_jsearch_jobs
)

def combine_jobs_to_dataframe(arbeitnow_jobs=None, jsearch_jobs=None):
    """
    Combine normalized job data from multiple APIs into one DataFrame
    """
    frames = []

    if arbeitnow_jobs:
        frames.append(df_transform_arbeitnow_jobs(arbeitnow_jobs))

    if jsearch_jobs:
        frames.append(df_transform_jsearch_jobs(jsearch_jobs))

    if not frames:
        return pd.DataFrame(columns=[
            "job_id", "company_name", "job_title", "job_description",
            "is_remote", "registered_office", "posted_date", "job_url",
            "source_api"
        ])

    return pd.concat(frames, ignore_index=True)


def dedupe_jobs(df, method="url"):
    """
    Remove duplicate jobs from DataFrame

    method:
    - "url" => dedupe by job_url
    - "title_company_location" => dedupe by company/title/location
    """
    if df.empty:
        return df

    if method == "url":
        return df.drop_duplicates(subset=["job_url"])

    elif method == "title_company_location":
        return df.drop_duplicates(
            subset=["company_name", "job_title", "registered_office"]
        )

    else:
        raise ValueError("method must be 'url' or 'title_company_location'")


def dataframe_to_jobs_list(df):
    """
    Convert DataFrame back to list of dicts for API/DB usage
    """
    #df = df.where(pd.notnull(df), None)
    df = df.astype(object).where(pd.notnull(df), None)
    return df.to_dict(orient="records")
