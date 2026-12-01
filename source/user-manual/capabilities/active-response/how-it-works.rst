.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how the Wazuh Active Response module works with Alerting monitors to run response actions on monitored endpoints.

How it works
============

Each active response goes through these steps:

#. An Alerting monitor periodically evaluates security findings stored in the Wazuh indexer against its configured trigger conditions, such as a match on the rule title.

#. When a finding matches the trigger condition, the monitor writes a response request to the ``wazuh-active-responses`` data stream.

#. The active response configuration selects the executable, location, and :ref:`type <active_response_types>`.

#. The Wazuh manager reads the request and sends the active response command, together with the relevant finding information, to the selected monitored endpoint.

#. The Wazuh agent receives the command and executes the specified active response script.

Each request in the ``wazuh-active-responses`` data stream includes details such as the active response name, executable, and execution location, which can be reviewed from the Wazuh dashboard. To check that the script ran, read the active response log on the endpoint, listed below.

Wazuh keeps the response requests for 3 days after each index rollover. To change the retention, see :ref:`Changing the active response retention <changing_active_response_retention>`.

You can find the results of active response script executions in:

-  ``/var/ossec/logs/active-responses.log`` on Linux endpoints.
-  ``/Library/Ossec/logs/active-responses.log`` on macOS endpoints.
-  ``C:\Program Files (x86)\ossec-agent\active-response\active-responses.log`` on Windows endpoints.

The following diagram shows the active response workflow.

.. thumbnail:: /images/manual/active-response/active-response-workflow.png
   :title: Active response workflow
   :alt: Diagram of the active response workflow between the monitored endpoint, the Wazuh manager, and the Wazuh indexer
   :align: center
   :width: 100%

See the :doc:`Use cases <ar-use-cases/index>` section for examples of configuring an Alerting monitor, trigger, and active response action.
