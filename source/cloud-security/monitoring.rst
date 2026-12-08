.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Wazuh helps increase the security of cloud platforms. Learn more about Wazuh Cloud security in this section.

.. _monitoring:

Cloud security
==============

Wazuh monitors your cloud platforms and services alongside your other endpoints. You can install the Wazuh agent on cloud instances, and you can integrate Wazuh with the logging and audit services each platform provides.

Both approaches send events to Wazuh for analysis. You can then investigate the resulting findings in the Wazuh dashboard.

The following sections explain how to monitor each platform:

-  :doc:`Amazon Web Services (AWS) </cloud-security/amazon/index>`: monitors EC2 instances and supported AWS services
-  :doc:`Microsoft Azure </cloud-security/azure/index>`: monitors Azure instances and activity across the Azure platform and services
-  :doc:`GitHub </cloud-security/github/index>`: monitors your organization's audit log, including settings changes and user activity
-  :doc:`Google Cloud </cloud-security/gcp/index>`: monitors compute instances and supported Google Cloud services
-  :doc:`Office 365 </cloud-security/office365/index>`: monitors user and administrator activity across Office 365 services

.. toctree::
   :hidden:
   :maxdepth: 2

   Monitoring AWS <amazon/index>
   azure/index
   github/index
   gcp/index
   office365/index
