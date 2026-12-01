.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: File integrity monitoring (FIM) reports when a monitored file is created, modified, or deleted, and registry changes on Windows. Learn how it supports change management, threat detection, and compliance.

.. _manual_file_integrity:

File integrity monitoring
=========================

File integrity monitoring (FIM) reports when someone or something creates, modifies, or deletes a monitored file. On Windows endpoints, it also reports registry changes. With :ref:`who-data monitoring <who-data-monitoring>`, it shows which user and process made the change.

The Wazuh FIM module saves a baseline of each file's checksums and attributes, then compares files against it in scheduled scans or in real time. When a change matches a detection rule, Wazuh generates a finding, which you see under **Endpoint security** > **File Integrity Monitoring** on the Wazuh dashboard.

You can use FIM for the following:

-  **Change management:** Record what changed in a file or registry key and when. With :ref:`who-data <who-data-monitoring>`, also record which user and process made the change. Compare these records with your approved change requests to find unauthorized changes.
-  **Threat detection and response:** Detect new files in startup locations, new registry Run keys, modified SSH authorized keys, tampered system binaries, and permission or ownership changes. Correlate them with other Wazuh findings to investigate an attack.
-  **Regulatory compliance:** Meet file change detection requirements in standards such as PCI DSS, HIPAA, GDPR, and NIST 800-53.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      how-it-works
      basic-settings
      interpreting-fim-module-analysis
      advanced-settings
      creating-custom-fim-rules
      use-cases/index
      windows-registry-monitoring
