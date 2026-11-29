.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to enable the Wazuh ruleset for Google Cloud on the Wazuh dashboard in this section of the documentation.

Enabling the Google Cloud integration
======================================

The Wazuh ruleset for Google Cloud, the ``gcp`` integration, ships disabled. Wazuh decodes and indexes Google Cloud events only after you enable it. Follow the steps below.

#. On the Wazuh dashboard, navigate to **Ruleset management** > **Overview**, make sure you are in the **Standard** space, and search for ``gcp``. Select the gcp integration, then click on the **Action** icon to view the integration details.

   .. thumbnail:: /images/cloud-security/gcp/gcp-enable-integration-search.png
      :title: Search for the GCP integration on the Wazuh dashboard
      :alt: Search for the GCP integration on the Wazuh dashboard
      :align: center
      :width: 80%

#. Select **Enable** from the **Actions** drop-down menu to enable the Google Cloud integration.

   .. thumbnail:: /images/cloud-security/gcp/gcp-enable-integration-action.png
      :title: Enable the GCP integration
      :alt: Enable the GCP integration
      :align: center
      :width: 80%
