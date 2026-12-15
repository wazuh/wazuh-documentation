.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to enable the AWS integrations on the Wazuh dashboard so that Wazuh generates findings from the AWS logs it collects.

Enable AWS integration on the Wazuh dashboard
=============================================

The AWS integrations are disabled by default. Enable them before you configure any AWS service. Wazuh discards the AWS events it receives while the integrations are disabled, and the module doesn't collect those logs again. Follow these steps to enable them. The change takes effect within about two minutes, without a Wazuh manager restart.

#. Navigate to the **Ruleset management** > **Overview** page and make sure you are in the **Standard** space. The Standard space holds the official Wazuh detection content.

#. Search for ``aws`` and click **aws** to open the integration.

   .. thumbnail:: /images/cloud-security/aws/enable-aws-integration/search-aws-integration.png
      :title: Search for the AWS integration
      :alt: Search for the AWS integration
      :align: center
      :width: 80%

#. On the integration page, click **Actions** > **Enable**.

   .. thumbnail:: /images/cloud-security/aws/enable-aws-integration/enable-aws-integration.png
      :title: Enable the AWS integration
      :alt: Enable the AWS integration
      :align: center
      :width: 80%

   .. thumbnail:: /images/cloud-security/aws/enable-aws-integration/aws-integration-enabled.png
      :title: AWS integration enabled
      :alt: AWS integration enabled
      :align: center
      :width: 80%

#. Search for and enable the following integrations the same way, as required:

   -  ``aws-amazon-security-lake``
   -  ``aws-bedrock``
   -  ``aws-fargate``
   -  ``aws-firehose``
