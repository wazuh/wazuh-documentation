.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh Cloud stores your data as indexed data and archive data. Learn how archive data works and how it complements indexed data.

Archive data
============

Wazuh Cloud keeps your data in two places:

-  **Indexed data** is what you search in the Wazuh dashboard. **Indexed Data Retention** and **Indexed Data Capacity** limit how much is kept.

-  **Archive data** is a copy of your findings that Wazuh stores in AWS S3 within 30 minutes of receiving them. Use it to keep findings for a long time, for example for compliance. **Archive Data Retention** sets how long it's kept.

The **Archive capacity used** metric on the details page shows how much archive storage you use. See :doc:`Monitor usage </cloud-service/your-environment/monitor-environment-usage>`.

Data storage example
--------------------

An example environment has an **Indexed Data Retention** of 3 months, an **Indexed Data Capacity** of 100 GB, and an **Archive Data Retention** of 12 months.

It indexes 1 GB of data a day. After 3 months, the indexed data is about 90 GB, under the 100 GB capacity, so the retention limit applies first. You can search the last 3 months in the Wazuh dashboard, and download the last 12 months of findings from archive data.

.. toctree::
   :maxdepth: 1

   filename-format
   access
