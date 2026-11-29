.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to uninstall Wazuh.

Uninstalling Wazuh
==================

This section describes how to uninstall the Wazuh central components and the Wazuh agent.

.. note::

   The commands in this section need root privileges. Run them as root or with ``sudo``.

-  :doc:`central-components`: removes the Wazuh indexer, Wazuh manager, and Wazuh dashboard. Back up their CA directories first.
-  :doc:`agent`: removes the Wazuh agent from an endpoint. Then remove the agent from the Wazuh manager.

.. toctree::
   :hidden:
   :maxdepth: 1

   central-components
   agent
