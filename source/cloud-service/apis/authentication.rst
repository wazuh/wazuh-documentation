.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Authenticate Wazuh Console API requests with an organization API key and keep your API keys secure.

Authentication
==============

Every request needs an organization API key.

Get an API key
--------------

A key can act on any environment of your organization. You need the **Editor** role. To create and copy one, see :doc:`API keys </cloud-service/organization/api-keys>`.

Send the API key
----------------

Send the key in the ``Authorization`` header:

.. code-block:: none

   Authorization: Bearer <API_KEY>

For an example request and the error responses, see :ref:`Request temporary credentials <cloud_access_request_temporary_credentials>`.

Keep your API keys secure
-------------------------

API keys don't expire, and any editor can copy them. Give the **Editor** role only to people you trust.

Keep keys in a secrets manager or environment variables, never in source control. Use one key per script, so you can delete one without breaking the others. Delete a key you no longer use or that might be exposed.
