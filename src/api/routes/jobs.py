from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from pathlib import Path
import json

from src.api.transform_data.res_trasnform import test_arbit_now_transform , test_jsearch_transform

from src.api.transform_data.dataFrame_processing import ( 
    combine_jobs_to_dataframe,
    dedupe_jobs,
    dataframe_to_jobs_list
 )

# import os

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]   # goes to /src
DATA_FILE = BASE_DIR / "SampleData" / "transformRes_Arbeitnow.json"



from src.api.fetchAnyClient import nyf_ApiClient


def load_jobs_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {DATA_FILE}")
        return {"dataT": []}
    except json.JSONDecodeError:
        print(f"Invalid JSON in file: {DATA_FILE}")
        return {"dataT": []}
    except Exception as e:
        print(f"Unexpected error loading jobs data: {e}")
        return {"dataT": []}


@router.get("/")
async def root():
    return {"message": "JOBS BOARD"}

@router.get("/jobs-Arbeit-test-data")
async def get_jobs_arbeit(
    is_remote: Optional[bool] = Query(None),
    location: Optional[str] = Query(None),
    title: Optional[str] = Query(None),
):
    try:
        data_jobs = load_jobs_data()
        # print(data_jobs)
        jobs_list_a = data_jobs.get("dataT", [])
        # print("jlist", jobs_list[:1])
        jobs_list = jobs_list_a[:30]
        

        return {"data": jobs_list}

    except Exception as e:
        print(f"Error getting sample jobs data: {e}")
        raise HTTPException(status_code=500, detail="Failed to get jobs")


@router.get("/jobs-jsearch-raw-data")
async def get_jobs():
    api_client = nyf_ApiClient.NfyApiClient()
    route_obj = {
        "method": "GET",
        "query": "Java developer in Texas, USA",
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    print("route_obj:", route_obj)
    print("api_client:", api_client)
    try:
        jsearch_response = await api_client.search_jsearch_api(route_obj)
        
        # arbeitnow_response = await api_client.search_arbeitnow_api(route_obj)
        
        return {"jsearch": jsearch_response}
        # return {"Airbit": arbeitnow_response}

    except Exception as e:
        print("ERROR IN /jobs ROUTE:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch jobs data: {str(e)}"
        )

@router.get("/jobs-arbit-raw-data")
async def get_jobs():
    api_client = nyf_ApiClient.NfyApiClient()
    route_obj = {
        "method": "GET",
        "query": "Java developer in Texas, USA",
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    print("route_obj:", route_obj)
    print("api_client:", api_client)
    try: 
        arbeitnow_response = await api_client.search_arbeitnow_api(route_obj)
       
        return {"Airbit": arbeitnow_response}

    except Exception as e:
        print("ERROR IN /jobs ROUTE:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch jobs data: {str(e)}"
        )


@router.get("/jobs-db")
async def select_all_db_data_rh():
    return {"message": "Fetch all jobs from DB (not implemented yet)"}


@router.get("/refresh-db")
async def refresh_db_with_all_api():
    return {"message": "Refresh DB with API data (not implemented yet)"}



    

@router.get("/jobs-Arbeit-normalized")
async def get_jobs_arbeit_norm():
    api_client = nyf_ApiClient.NfyApiClient()
    route_obj = {
        "method": "GET",
        "query": "Java developer in Texas, USA",
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    try:
        arbeitnow_response = await api_client.search_arbeitnow_api(route_obj)
        
        normalized_jobs = test_arbit_now_transform(arbeitnow_response)
        # print(data_jobs)

        return {"norm_data": normalized_jobs}

    except Exception as e:
        print("ERROR IN /jobs-Arbeit-normalized ROUTE:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch jobs data: {str(e)}"
        )

@router.get("/jobs-jsearch-normalized")
async def get_jobs_arbeit_norm():
    api_client = nyf_ApiClient.NfyApiClient()
    route_obj = {
        "method": "GET",
        "query": "Java developer in Texas, USA",
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    try:
        jsearch_response = await api_client.search_jsearch_api(route_obj)
        
        normalized_jobs = test_jsearch_transform(jsearch_response)
        # print(data_jobs)

        return {"norm_data": normalized_jobs}

    except Exception as e:
        print("ERROR IN /jobs-Arbeit-normalized ROUTE:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch jobs data: {str(e)}"
        )
    
@router.get("/jobs-data-frame")
async def get_jobs_arbeit_norm():
    api_client = nyf_ApiClient.NfyApiClient()
    route_obj = {
        "method": "GET",
        "query": "Java developer in Texas, USA",
        "page": 1,
        "num_pages": 1,
        "country": "us",
        "date_posted": "all",
    }

    try:
        jsearch_response = await api_client.search_jsearch_api(route_obj)
        arbeitnow_response = await api_client.search_arbeitnow_api(route_obj)
        
        df = combine_jobs_to_dataframe(arbeitnow_response, jsearch_response)
        df = dedupe_jobs(df, method="url")
        print("data-fram", df)
        jobs = dataframe_to_jobs_list(df)
        # print(data_jobs)

        return {"fromDf_data": jobs}

    except Exception as e:
        print("ERROR IN /jobs-Arbeit-normalized ROUTE:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch jobs data: {str(e)}"
        )