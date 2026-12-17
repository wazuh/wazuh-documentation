.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn how to access your Wazuh Cloud archive data using an AWS token generated from the Wazuh Cloud API.

Access
======

To access your archive data, you need an AWS token that grants permission on the AWS S3 bucket of your environment. This token can be generated using the Wazuh Cloud API.

.. note::

   See the :doc:`Wazuh Cloud CLI </cloud-service/cli/index>` section to learn how to list and download your archive data automatically.


Getting your API key and the AWS token
--------------------------------------

#. Obtain your Wazuh Cloud API key by following the steps outlined in the API :doc:`Authentication </cloud-service/apis/authentication>` section.
#. Use the ``POST /platform/environments/<CLOUD_ID>/storage/credentials`` API endpoint with your key to get temporary AWS credentials. For example, the following request generates credentials valid for ``3600`` seconds that grant access to the archive data of the environment with Cloud ID ``012345678ab``.

   .. code-block:: bash
      :emphasize-lines: 1

      curl -X POST "https://console.cloud.wazuh.com/api/v1/platform/environments/012345678ab/storage/credentials" -H "Authorization: Bearer <YOUR_API_KEY>" -H "Content-Type: application/json" --data '
      {
         "token_expiration": 3600
      }'

   .. code-block:: console
      :class: output
      :emphasize-lines: 3-6

      {
        "data": {
          "access_key_id": "ASIAXXXXXXXXXXXXXXXX",
          "secret_access_key": "qEzCk63a224...5aB+e4fC1BR0G",
          "session_token": "MRg3t7HIuoA...4o4BXSAcPfUD8",
          "expires_at": "2026-03-05T16:00:00Z",
          "bucket": "wazuh-cloud-cold-us-east-1/012345678ab",
          "region": "us-east-1"
        }
      }

Generating the AWS `wazuh_cloud_storage` profile
------------------------------------------------

Add the credentials to the AWS credentials file ``~/.aws/credentials``.

   .. code-block:: console
      :emphasize-lines: 4

      [wazuh_cloud_storage]
      aws_access_key_id = ASIAXXXXXXXXXXXXXXXX
      aws_secret_access_key = qEzCk63a224...5aB+e4fC1BR0G
      aws_session_token = MRg3t7HIuoA...4o4BXSAcPfUD8

Listing archive data
---------------------

This command lists the archive data files of the environment `012345678ab`.

.. code-block:: console

   # aws --profile wazuh_cloud_storage --region us-east-1 s3 ls --recursive s3://wazuh-cloud-cold-us-east-1/012345678ab/

.. code-block:: none
   :class: output

   2024-04-19 17:50:06        493 012345678ab/output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz
   2024-04-19 18:00:05      77759 012345678ab/output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2100_kdBY42OvE9QJuiia.json.gz

Examples
--------

Downloading archive data – Multiple files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command downloads the archive data files of the environment ``012345678ab`` into the ``/home/test/`` directory.

.. code-block:: console

   # aws --profile wazuh_cloud_storage --region us-east-1 s3 cp --recursive s3://wazuh-cloud-cold-us-east-1/012345678ab/ /home/test/

.. code-block:: none
   :class: output

   download: s3://wazuh-cloud-cold-us-east-1/012345678ab/output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz to output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz
   download: s3://wazuh-cloud-cold-us-east-1/012345678ab/output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2100_kdBY42OvE9QJuiia.json.gz to output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2100_kdBY42OvE9QJuiia.json.gz

Downloading archive data – Single file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This command downloads the ``012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz`` file of the environment ``012345678ab`` into the directory ``/home/test``.

.. code-block:: console

   # aws --profile wazuh_cloud_storage --region us-east-1 s3 cp s3://wazuh-cloud-cold-us-east-1/012345678ab/012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz /home/test/

.. code-block:: none
   :class: output

   download: s3://wazuh-cloud-cold-us-east-1/012345678ab/output/alerts/2024/04/19/012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz to ./012345678ab_output_alerts_20240419T2050_VqaWCpX9oPfDkRpD.json.gz
