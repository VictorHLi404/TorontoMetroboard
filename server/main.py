import requests
import typing
from config import CKAN_BASE_URL, CKAN_PACKAGE_ID, STOPS_FILE_PATH
from helper import parse_stops_from_csv

def get_gtfs_rt_url(package_id: str) -> str:
    # Toronto Open Data is stored in a CKAN instance. It's APIs are documented here:
    # https://docs.ckan.org/en/latest/api/

    # Datasets are called "packages". Each package can contain many "resources"
    # To retrieve the metadata for this package and its resources, use the package name in this page's URL:
    url = CKAN_BASE_URL + "/api/3/action/package_show"
    params = {"id": package_id}
    package = requests.get(url, params=params).json()

    # To get resource data:
    metadata_list = []
    for resource in package["result"]["resources"]:
        # To get metadata for non datastore_active resources:
        if not resource["datastore_active"]:
            url = CKAN_BASE_URL + "/api/3/action/resource_show?id=" + resource["id"]
            resource_metadata = requests.get(url).json()
            metadata_list.append(resource_metadata)
    return metadata_list[0]['result']['url']

def get_position_data_url() -> str:
    return get_gtfs_rt_url(CKAN_PACKAGE_ID)


if __name__ == "__main__":
    gtfs_rt_url = get_gtfs_rt_url(CKAN_PACKAGE_ID)
    print(gtfs_rt_url)
    stops_mappping = parse_stops_from_csv(STOPS_FILE_PATH)
    print(stops_mappping)