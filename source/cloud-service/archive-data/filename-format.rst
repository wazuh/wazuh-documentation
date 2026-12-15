.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn the path and filename format of the archive data files that Wazuh Cloud stores in AWS S3.

Filename format
===============

Archive files are stored in folders by delivery date, the date Wazuh adds the file to archive data.

The path follows this format:

.. code-block:: none

   wazuh-cloud-cold-<REGION>/<CLOUD_ID>/<CATEGORY>/<SUBCATEGORY>/<YEAR>/<MONTH>/<DAY>

Each file has the following name:

.. code-block:: none

   events-<YYYYMMDDTHHMMSS>-<UUID>.<FORMAT>

+-----------------------+----------------------------------------------------------------------+
| **Field**             | **Description**                                                      |
+=======================+======================================================================+
| ``<REGION>``          | The region where the environment is located, for example,            |
|                       | ``us-east-1``.                                                       |
+-----------------------+----------------------------------------------------------------------+
| ``<CLOUD_ID>``        | The Cloud ID of the environment.                                     |
+-----------------------+----------------------------------------------------------------------+
| ``<CATEGORY>``        | The category of the file. The value is ``output``.                   |
+-----------------------+----------------------------------------------------------------------+
| ``<SUBCATEGORY>``     | The type of data in the file. The value is ``findings``.             |
+-----------------------+----------------------------------------------------------------------+
| ``<YEAR>``            | The year when the file was delivered.                                |
+-----------------------+----------------------------------------------------------------------+
| ``<MONTH>``           | The month when the file was delivered.                               |
+-----------------------+----------------------------------------------------------------------+
| ``<DAY>``             | The day when the file was delivered.                                 |
+-----------------------+----------------------------------------------------------------------+
| ``<YYYYMMDDTHHMMSS>`` | The year, month, day, hour, minute, and second of the export run.    |
|                       | Hours are in 24-hour format and in UTC.                              |
+-----------------------+----------------------------------------------------------------------+
| ``<UUID>``            | A unique ID that keeps files from being overwritten. It has no       |
|                       | meaning, and log processing software can ignore it.                  |
+-----------------------+----------------------------------------------------------------------+
| ``<FORMAT>``          | The encoding of the file. The value is ``ndjson.gz``, which means a  |
|                       | gzip-compressed NDJSON file with one finding per line. Each line has |
|                       | the document ID in ``_id`` and the finding in ``_source``.           |
+-----------------------+----------------------------------------------------------------------+

For example, the following file contains findings of the environment ``0123456789ab`` exported on August 18, 2026, at 22:32:15 UTC:

.. code-block:: none

   wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz
