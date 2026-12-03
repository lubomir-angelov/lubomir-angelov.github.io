Title: Why a ten-hour Spark job ran on one machine
Organization: Engineering note
Category: Data platforms
Status: Field note
Summary: Moving a Python workflow onto Databricks changed where it ran. The loops still executed on the driver.
Visual: edge

## The misleading part was the successful run
The preprocessing job completed. It produced the expected data. What seemed strange was how long it took on a cluster. The original implementation had been written for local machines, and its lists and loops still determined where most of the work happened.
## The change that mattered
I moved the expensive transformations into PySpark so Spark could partition the work across executors. The same stage went from ten hours to about one. Increasing the cluster size would have left the driver-bound part of the job in place.
## A question I now ask earlier
When reviewing a slow pipeline, I start by asking which process owns the expensive operation. A driver collecting records into Python and a worker executing a partition can sit inside the same application while using very different amounts of the available compute.
