.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh provides modules that integrate with the Google Cloud Pub/Sub and Google Cloud Storage bucket services in this section of the documentation.

Monitoring Google Cloud services
=================================

Wazuh integrates with Google Cloud :doc:`Pub/Sub </cloud-security/gcp/pubsub>` and :doc:`Cloud Storage </cloud-security/gcp/cloud-storage-buckets>` to collect security-related logs from supported Google Cloud services.

Use Pub/Sub for Cloud Audit Logs, VPC Flow Logs, firewall rule logs, and DNS query logs, which generate findings on the Wazuh dashboard. Use Cloud Storage to collect the legacy usage and storage logs of a bucket.

.. toctree::
   :maxdepth: 2

   prerequisites/index
   pubsub
   cloud-storage-buckets
   troubleshooting
