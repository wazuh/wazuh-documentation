.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Technical guide for developers: client keys, message formats, building from sources, cluster, packaging, logtest, RBAC and core dumps.

.. _development:

Wazuh development guide
=======================

This section of the documentation helps developers to understand Wazuh at the development level. It provides the technical resources required to understand the Wazuh architecture, extend its capabilities, and tailor the platform to specific operational requirements.

The commands use these placeholders:

-  ``<WAZUH_REPO>``: the absolute path of your clone of the wazuh repository, at the release tag: ``git clone --branch v|WAZUH_CURRENT_TAG| https://github.com/wazuh/wazuh.git <WAZUH_REPO>``.
-  ``<WAZUH_INDEXER_REPO>``: the absolute path of your clone of the wazuh-indexer repository, at the release tag: ``git clone --branch v|WAZUH_CURRENT_TAG| https://github.com/wazuh/wazuh-indexer.git <WAZUH_INDEXER_REPO>``.
-  ``<WORK_DIR>``: an absolute path to an empty working directory.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      client-keys
      message-format
      makefile
      wazuh-cluster
      packaging/index
      wazuh-logtest
      rbac-database-integrity
      coredump
