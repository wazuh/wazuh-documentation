.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Troubleshoot missing Google Cloud events on the Wazuh dashboard by checking the Wazuh agent log, the gcp integration, and the module log level.

Troubleshooting
===============

If no Google Cloud events appear on the Wazuh dashboard, check the following on the Wazuh agent:

-  Check the Wazuh agent log for messages from the Google Cloud modules.

   .. code-block:: console

      # grep -E "gcp-pubsub|gcp-bucket" /var/ossec/logs/ossec.log

-  Check that the ``gcp`` integration is enabled, as described in :doc:`Enabling the Google Cloud integration </cloud-security/gcp/prerequisites/enabling-integration>`. While it's disabled, the modules run without errors, but Wazuh doesn't decode or index the events.

-  For more detail in the log, add ``wazuh_modules.debug=2`` to ``/var/ossec/etc/local_internal_options.conf`` and restart the Wazuh agent:

   .. code-block:: console

      # echo "wazuh_modules.debug=2" >> /var/ossec/etc/local_internal_options.conf
      # systemctl restart wazuh-agent
