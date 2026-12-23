.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to restore a backup of your Wazuh central components and Wazuh agents on the same system or on a new one.

Restoring from a backup
=======================

A restore copies the backed-up files to a fresh installation. Each node gets back the identity, passwords, and state it had when you backed it up.

Restore a backup only on a fresh installation of the same Wazuh version, Wazuh |WAZUH_CURRENT|. To create a backup, see :doc:`../creating/index`.

.. toctree::
   :maxdepth: 2

   wazuh-central-components
   wazuh-agent
