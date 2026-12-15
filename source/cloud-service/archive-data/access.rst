.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Get temporary AWS credentials from the Wazuh Console API and download the archive data of your Wazuh Cloud environment with the AWS CLI.

Access
======

To download archive data, get temporary AWS credentials from the Wazuh Console API, then use them with the AWS CLI. The credentials give read access to one environment.

Prerequisites
-------------

-  **An organization API key.** You need the **Editor** role to create one. See :doc:`API keys </cloud-service/organization/api-keys>`.

-  **The Cloud ID of your environment.** To get it:

   a. In the sidebar, under **Wazuh Cloud**, select **Environments**.

   b. Open the environment.

   c. Select the copy icon next to **ID**.

-  **The AWS CLI** installed on your computer. See the `AWS CLI documentation <https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html>`__.

.. _cloud_access_request_temporary_credentials:

Request temporary credentials
-----------------------------

Run this command. Replace ``<CLOUD_ID>`` with your Cloud ID and ``<API_KEY>`` with your API key.

.. code-block:: console
   :emphasize-lines: 1,2

   $ curl -X POST "https://console.cloud.wazuh.com/api/v1/platform/environments/<CLOUD_ID>/storage/credentials" \
     -H "Authorization: Bearer <API_KEY>" \
     -H "Content-Type: application/json" \
     -d '{"token_expiration": 3600}'

``token_expiration`` is how long the credentials last, in seconds, from ``900`` (15 minutes) to ``43200`` (12 hours).

The response contains the temporary credentials:

.. code-block:: json

   {
     "data": {
       "access_key_id": "ASIAXXXXXXXXXXXXXXXX",
       "secret_access_key": "qEzCk63a224...5aB+e4fC1BR0G",
       "session_token": "MRg3t7HIuoA...4o4BXSAcPfUD8",
       "expires_at": "2026-03-05T16:00:00Z",
       "bucket": "wazuh-cloud-cold-us-east-1/0123456789ab",
       "region": "us-east-1"
     }
   }

+-----------------------+------------------------------------------------------------------------+
| **Field**             | **Description**                                                        |
+=======================+========================================================================+
| ``access_key_id``     | AWS access key ID.                                                     |
+-----------------------+------------------------------------------------------------------------+
| ``secret_access_key`` | AWS secret access key.                                                 |
+-----------------------+------------------------------------------------------------------------+
| ``session_token``     | AWS session token. The credentials don't work without it.              |
+-----------------------+------------------------------------------------------------------------+
| ``expires_at``        | Date and time, in UTC, when the credentials expire.                    |
+-----------------------+------------------------------------------------------------------------+
| ``bucket``            | S3 location of the archive data of your environment, in the format     |
|                       | ``wazuh-cloud-cold-<REGION>/<CLOUD_ID>``. Use it as ``s3://<bucket>/`` |
|                       | in AWS CLI commands.                                                   |
+-----------------------+------------------------------------------------------------------------+
| ``region``            | AWS region where the archive data is stored.                           |
+-----------------------+------------------------------------------------------------------------+

When the credentials expire, request them again.

Error responses
^^^^^^^^^^^^^^^

``401`` and ``503`` errors return a JSON body with an ``errors.detail`` message, for example ``{"errors": {"detail": "Unauthorized"}}``. ``422`` errors return a ``detail`` message that names the invalid field, for example ``[body.token_expiration] Field required``.

+------------+------------------------------------------------------------------------+
| **Status** | **Cause**                                                              |
+============+========================================================================+
| ``401``    | The API key is missing or invalid, or the environment doesn't exist or |
|            | doesn't belong to the organization of the API key.                     |
+------------+------------------------------------------------------------------------+
| ``422``    | The request body is not valid. For example, ``token_expiration`` is    |
|            | missing or out of range.                                               |
+------------+------------------------------------------------------------------------+
| ``503``    | The credentials are temporarily unavailable. Try again later.          |
+------------+------------------------------------------------------------------------+

Configure an AWS CLI profile
----------------------------

Add the credentials to ``~/.aws/credentials`` as a profile. Copy the ``access_key_id``, ``secret_access_key``, and ``session_token`` values from the response into the matching lines below.

.. code-block:: ini
   :emphasize-lines: 2,3,4

   [wazuh_cloud_storage]
   aws_access_key_id = ASIAXXXXXXXXXXXXXXXX
   aws_secret_access_key = qEzCk63a224...5aB+e4fC1BR0G
   aws_session_token = MRg3t7HIuoA...4o4BXSAcPfUD8

Replace the three values each time you get new credentials.

List archive data
-----------------

List the files. In this command and the ones below, replace ``us-east-1`` with the ``region`` value from the response, and ``wazuh-cloud-cold-us-east-1/0123456789ab`` with the ``bucket`` value.

.. code-block:: console

   $ aws --profile wazuh_cloud_storage --region us-east-1 s3 ls --recursive s3://wazuh-cloud-cold-us-east-1/0123456789ab/

The command output looks similar to this:

.. code-block:: none
   :class: output

   2026-08-18 19:32:20        493 0123456789ab/output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz
   2026-08-18 20:02:18      77759 0123456789ab/output/findings/2026/08/18/events-20260818T230215-6f1c2b9e-4a7d-4c35-9e0b-2d8f5a1c7e64.ndjson.gz

See :doc:`Filename format </cloud-service/archive-data/filename-format>` for the meaning of each part of the path.

Download archive data
---------------------

Download multiple files
^^^^^^^^^^^^^^^^^^^^^^^

Download all files to ``/home/test/``:

.. code-block:: console

   $ aws --profile wazuh_cloud_storage --region us-east-1 s3 cp --recursive s3://wazuh-cloud-cold-us-east-1/0123456789ab/ /home/test/

The command output looks similar to this:

.. code-block:: none
   :class: output

   download: s3://wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz to output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz
   download: s3://wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/18/events-20260818T230215-6f1c2b9e-4a7d-4c35-9e0b-2d8f5a1c7e64.ndjson.gz to output/findings/2026/08/18/events-20260818T230215-6f1c2b9e-4a7d-4c35-9e0b-2d8f5a1c7e64.ndjson.gz

To download only some files, add more of the path. For example, the path ``s3://wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/`` downloads the findings delivered in August 2026.

Download a single file
^^^^^^^^^^^^^^^^^^^^^^

Download one file to ``/home/test/``:

.. code-block:: console

   $ aws --profile wazuh_cloud_storage --region us-east-1 s3 cp s3://wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz /home/test/

The command output looks similar to this:

.. code-block:: none
   :class: output

   download: s3://wazuh-cloud-cold-us-east-1/0123456789ab/output/findings/2026/08/18/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz to /home/test/events-20260818T223215-28da8677-ed85-456d-9a04-73f894d4eb23.ndjson.gz
