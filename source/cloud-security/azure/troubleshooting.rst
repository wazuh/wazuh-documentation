.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Troubleshoot the Wazuh module for Azure and the Wazuh module for Microsoft Graph when no Microsoft Azure or Microsoft Graph events appear on the Wazuh dashboard.

Troubleshooting the Wazuh modules for Azure and Microsoft Graph
===============================================================

If no Microsoft Azure or Microsoft Graph events appear on the Wazuh dashboard, check the following on the Wazuh agent:

-  Check the Wazuh agent log for messages from the Wazuh module for Azure (``azure-logs``) and the Wazuh module for Microsoft Graph (``ms-graph``). Authentication and permission errors appear here:

   .. code-block:: console

      # grep -E "azure-logs|ms-graph" /var/ossec/logs/ossec.log

-  Check that the ``azure`` integration is enabled, as described in :ref:`Enable the Microsoft Azure integration <azure_enable_integration>`. While it's disabled, the modules run, but the Wazuh manager doesn't process the events.

-  For more detail in the log, add ``wazuh_modules.debug=2`` to ``/var/ossec/etc/local_internal_options.conf`` and restart the Wazuh agent:

   .. code-block:: console

      # echo "wazuh_modules.debug=2" >> /var/ossec/etc/local_internal_options.conf
      # systemctl restart wazuh-agent
