.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh Console API lets your scripts and tools download the archive data of your Wazuh Cloud environments.

Wazuh Console API
=================

The Wazuh Console API lets your scripts and tools download the archive data of your Wazuh Cloud environments.

It has one operation: getting temporary AWS credentials to download archive data. See :doc:`Access archive data </cloud-service/archive-data/access>`.

The base URL is:

.. code-block:: none

   https://console.cloud.wazuh.com/api/v1

Requests and responses use JSON. See :doc:`Authentication </cloud-service/apis/authentication>`.

.. toctree::
   :maxdepth: 1

   authentication
   reference
