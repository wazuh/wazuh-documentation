.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: In this section, we outline the requirements for setting up Wazuh to retrieve logs from various AWS services.

Prerequisites
=============

Complete these steps in order before you configure an AWS service. Inspector, CloudWatch Logs, and Amazon ECR image scanning need no S3 bucket. The considerations at the end are optional tuning.

.. toctree::
   :maxdepth: 2

   dependencies
   enabling-integration
   S3-bucket
   iam-identities
   aws-policy
   credentials
   considerations
