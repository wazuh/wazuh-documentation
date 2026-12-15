.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Create, view, copy, and delete the API keys of your organization in Wazuh Console.

API keys
========

API keys let your tools and scripts act for your organization.

Use an API key with the Wazuh Console API to download archive data. Send it in the Authorization header as ``Bearer <API_KEY>``. See :doc:`Wazuh Console API </cloud-service/apis/index>` and :doc:`Access archive data </cloud-service/archive-data/access>`.

A key belongs to the organization, not to the member who made it. It works until someone deletes it.

.. warning::

   Anyone who has an API key can act on behalf of your organization. Keep your API keys secret. Don't share them or store them in source code repositories, and delete any key that might be exposed.

Viewing API keys
----------------

#. In the sidebar, select **Organization**.

#. Select the **API Keys** tab.

The tab lists each key with its name, hidden value, and creation date.

Creating an API key
-------------------

You need the **Editor** role.

#. In the sidebar, select **Organization**.

#. In the **API Keys** tab, select **Create API key**.

#. Enter a **Name** that shows where you use the key. It must be unique and 3 to 255 characters long.

#. Select **Create API key**.

   .. thumbnail:: /images/cloud-service/create-api-key-dialog.png
      :title: Create API key dialog
      :alt: Create API key dialog with the Name field and the Create API key button.
      :align: center
      :width: 80%

Showing and copying an API key
------------------------------

You need the **Editor** role. You can copy a key at any time.

#. In the sidebar, select **Organization**.

#. In the **API Keys** tab, find the key.

#. Select the eye icon to show the key, or the clipboard icon to copy it.

Deleting an API key
-------------------

You need the **Editor** role. Tools that use a deleted key stop working.

#. In the sidebar, select **Organization**.

#. In the **API Keys** tab, open the options menu of the key and select **Delete**.

#. Confirm the deletion.
