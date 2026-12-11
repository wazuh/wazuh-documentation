.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Enrollment registers the Wazuh agent with the Wazuh manager and gives it a unique client key. The Wazuh agent uses the key to prove its identity on every request to the Wazuh manager.

Wazuh agent enrollment
======================

Enrollment registers the Wazuh agent with the Wazuh manager and gives it a unique client key. The Wazuh agent uses the key to prove its identity on every request to the Wazuh manager.

.. note::

   When you follow the :ref:`installation guide <installing_the_wazuh_agent>`, we recommend that you pass an enrollment token in :doc:`deployment variables <deployment-variables/index>` to configure the Wazuh agent automatically. This method allows the Wazuh agent to enroll with the Wazuh manager and connect to it.

Learn about the different enrollment options and the information required for Wazuh agent enrollment in these sections.

.. toctree::
   :maxdepth: 1

   requirements
   agent-life-cycle
   enrollment-methods/index
   security-options/index
   deployment-variables/index
   enrolling-4x-agents
   troubleshooting
