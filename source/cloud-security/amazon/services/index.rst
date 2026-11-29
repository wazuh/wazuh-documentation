.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh module for AWS enables monitoring of various AWS services by collecting and analyzing their logs with the Wazuh ruleset.

Monitoring AWS-based services
=============================

The Wazuh module for AWS collects the logs of supported AWS services and analyzes them with the Wazuh ruleset. Wazuh raises findings on EC2 instance configuration, unauthorized behavior of users and systems, data stored on S3, and more. You see them in **Amazon Web Services** > **Findings** on the Wazuh dashboard.

Each service section explains how to set up the AWS service and configure Wazuh to collect its logs. If no logs arrive, see the :doc:`Troubleshooting </cloud-security/amazon/services/troubleshooting>` section.

The Wazuh module for AWS requires dependencies and credentials to access the AWS services. Take a look at the :doc:`prerequisites </cloud-security/amazon/services/prerequisites/index>` section before proceeding.

.. toctree::
   :maxdepth: 1

   prerequisites/index
   supported-services/index
   troubleshooting
