# --------------------------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for license information.
# --------------------------------------------------------------------------------------------

from collections import OrderedDict


def transform_log_collection_output(result):
    if isinstance(result, list):
        return [transform_log_collection_output(item) for item in result]
    if result is None or not result.get("properties"):
        return result
    names = {
        "fromDate": "logRangeStartTime",
        "toDate": "logRangeEndTime",
        "startTime": "jobStartTime",
        "endTime": "jobEndTime",
        "collectionTime": "collectionStartTime",
    }
    return {
        **result,
        "properties": {names.get(key, key): value for key, value in result["properties"].items()},
    }


def transform_log_collection_list(result):
    rows = []
    for item in result:
        properties = item.get("properties") or {}
        rows.append(OrderedDict([
            ("Name", item.get("name")),
            ("ProvisioningState", properties.get("provisioningState")),
            ("State", properties.get("state")),
            ("JobType", properties.get("jobType")),
            ("StartTime", properties.get("jobStartTime")),
            ("EndTime", properties.get("jobEndTime")),
        ]))
    return rows
