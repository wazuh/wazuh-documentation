.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to enable the Wazuh ruleset for Google Cloud on the Wazuh dashboard in this section of the documentation.

Enabling the Google Cloud integration
======================================

The ``gcp`` integration is disabled by default. Enable it before you configure Wazuh to collect Google Cloud logs. While the integration is disabled, the Wazuh manager discards the Google Cloud events it receives without generating findings. Enabling the integration later doesn't recover them.

#. On the Wazuh dashboard, navigate to **Ruleset management** > **Overview** and make sure you are in the **Standard** space. Search for ``gcp`` and click ``gcp`` to open the integration.

   .. thumbnail:: /images/cloud-security/gcp/gcp-enable-integration-search.png
      :title: Search for the GCP integration on the Wazuh dashboard
      :alt: Search for the GCP integration on the Wazuh dashboard
      :align: center
      :width: 80%

#. On the integration page, click **Actions** > **Enable**.

   .. thumbnail:: /images/cloud-security/gcp/gcp-enable-integration-action.png
      :title: Enable the GCP integration
      :alt: Enable the GCP integration
      :align: center
      :width: 80%
