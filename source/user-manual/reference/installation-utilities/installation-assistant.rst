.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the Wazuh Installation Assistant, a script that simplifies the deployment of Wazuh manager, indexer, and dashboard components.

.. _reference_wazuh_install_assistant:

Wazuh Installation Assistant
===============================

The Wazuh Installation Assistant, ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh``, installs and configures the Wazuh components.

Download it here: `wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh <https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh>`__.

Options list
--------------

+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| Option                                                    | Description                                                                                               |
+===========================================================+===========================================================================================================+
| -a, ``--all-in-one``                                      | Install and configure Wazuh manager, Wazuh indexer, Wazuh dashboard.                                      |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-as``, ``--agent-san <ip|dns>``                         | Adds an extra address to the subject alternative name of the agent listener certificate of                |
|                                                           | every Wazuh manager node. Repeat it for more than one. Must be used along with -a or -g.                  |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-ap``, ``--api-san <ip|dns>``                           | Adds an extra address to the subject alternative name of the Wazuh manager API certificate                |
|                                                           | of every Wazuh manager node. Repeat it for more than one. With ``-a``, the Wazuh manager API              |
|                                                           | also listens on all network interfaces instead of only on the local host. Must be used along              |
|                                                           | with -a or -g.                                                                                            |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-d [pre-release|local]``, ``--development``             | Use development repositories. By default, it uses the pre-release package repository. If local is         |
|                                                           | specified, it will use a local ``artifact_urls.yaml`` file located in the same directory as the           |
|                                                           | installation assistant script. Use it with ``-a``, ``-wm``, ``-s``, ``-wi``, ``-wd``, or ``-dw``. The     |
|                                                           | ``-g`` option downloads no packages and doesn't accept ``-d``.                                            |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| --skip-signature-check                                    | Install packages that are not signed with the Wazuh key. Only for development packages, must              |
|                                                           | be used along with -d.                                                                                    |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-dw``, ``--download-wazuh <deb|rpm>``                   | Download all the packages necessary for offline installation. Allowed package types: ``deb``, ``rpm``.    |
|                                                           | Use it with ``-da``.                                                                                      |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-da``, ``--download-arch <amd64|arm64|x86_64|aarch64>`` | Define the architecture of the packages to download for offline installation. It must match the package   |
|                                                           | type: ``amd64`` or ``arm64`` for ``deb``, and ``x86_64`` or ``aarch64`` for ``rpm``.                      |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-g``, ``--generate-config-files``                       | Generate ``wazuh-install-files.tar`` file containing the files that will be needed for                    |
|                                                           | installation from ``config.yml``. In distributed deployments, you will need to copy this file to          |
|                                                           | all hosts.                                                                                                |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-h``, ``--help``                                        | Display this help and exit.                                                                               |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-id``, ``--install-dependencies``                       | Installs the necessary dependencies for the installation automatically.                                   |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-o``, ``--overwrite``                                   | Overwrites previously installed components. This will erase all the existing configuration                |
|                                                           | and data. On a Wazuh dashboard host, this removes ``/etc/wazuh-dashboard``, including the                 |
|                                                           | Wazuh dashboard CA in ``ca/`` and the keystore. With ``-a``, the Wazuh indexer, Wazuh                     |
|                                                           | manager, and Wazuh dashboard create new CAs and new passwords. Browsers must trust the new                |
|                                                           | ``/etc/wazuh-dashboard/export/ca.pem``, and every Wazuh agent must enroll again with a new                |
|                                                           | token. With ``-wd``, the assistant places the pair from ``wazuh-install-files.tar`` again,                |
|                                                           | so browsers keep trusting ``root-ca.pem``.                                                                |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-of``, ``--offline-installation``                       | Performs an offline installation. This option must be used with -a, ``-wm``, ``-s``, ``-wi``, or ``-wd``. |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-s``, ``--start-cluster``                               | Initializes the Wazuh indexer cluster security settings. Run it once, on one Wazuh indexer                |
|                                                           | node, after the Wazuh indexer service is running on all the Wazuh indexer nodes in                        |
|                                                           | ``config.yml``.                                                                                           |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-u``, ``--uninstall``                                   | Uninstalls all Wazuh components. This will erase all the existing configuration and data.                 |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-v``, ``--verbose``                                     | Shows the complete installation output.                                                                   |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-V``, ``--version``                                     | Shows the version of the script and Wazuh packages.                                                       |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-wd``, ``--wazuh-dashboard <dashboard-node-name>``      | Install and configure Wazuh dashboard, used for distributed deployments.                                  |
|                                                           | ``<dashboard-node-name>`` is the name of a dashboard node in ``config.yml``, and                          |
|                                                           | ``wazuh-install-files.tar`` must be in the same directory as the script. Before it installs               |
|                                                           | the package, the assistant writes ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` and                             |
|                                                           | ``WAZUH_MANAGER_WUI_PASSWORD`` from the tar file to ``/etc/wazuh-dashboard/local.env``. It                |
|                                                           | also places the node's certificate pair as ``certs/dashboard.pem`` and                                    |
|                                                           | ``certs/dashboard-key.pem``, and the tar's ``root-ca.pem`` as ``certs/indexer-ca.pem`` and                |
|                                                           | ``certs/manager-ca.pem``. It stops if one of these files already exists with different                    |
|                                                           | content. After the installation, it points ``opensearch.hosts`` to the Wazuh indexer nodes                |
|                                                           | and ``wazuh_core.hosts.default.url`` to the Wazuh manager master node. Browsers trust                     |
|                                                           | ``root-ca.pem`` from ``wazuh-install-files.tar``.                                                         |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-wi``, ``--wazuh-indexer <indexer-node-name>``          | Install and configure Wazuh indexer, used for distributed deployments.                                    |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| ``-wm``, ``--wazuh-manager <manager-node-name>``          | Install and configure Wazuh manager, used for distributed deployments.                                    |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+

Install Wazuh using development packages
---------------------------------------------

The ``-d`` option installs pre-release or development packages instead of the official ones. Use it only to test builds that aren't released yet.

Use pre-release packages
^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you want to use Wazuh pre-release packages instead of the official ones, simply add the ``-d pre-release, --development pre-release`` option to the installation command. For example, to perform an all-in-one installation using pre-release packages, the command would be:

.. code-block:: console

   # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh --all-in-one --development pre-release

Or the short form:

.. code-block:: console

   # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh -a -d pre-release

Use development packages
^^^^^^^^^^^^^^^^^^^^^^^^^^^

To use packages that are in development, it is necessary to have an ``artifact_urls.yaml`` file located in the same path as the ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh`` script. This file must contain the URLs of the development packages that will be used in the installation.

It must have the following format:

.. code-block:: yaml

   wazuh_manager_aarch64_rpm: "https://example.com/wazuh-manager.aarch64.rpm"
   wazuh_manager_amd64_deb: "https://example.com/wazuh-manager_amd64.deb"
   wazuh_manager_arm64_deb: "https://example.com/wazuh-manager_arm64.deb"
   wazuh_manager_x86_64_rpm: "https://example.com/wazuh-manager.x86_64.rpm"
   wazuh_indexer_aarch64_rpm: "https://example.com/wazuh-indexer.aarch64.rpm"
   wazuh_indexer_amd64_deb: "https://example.com/wazuh-indexer_amd64.deb"
   wazuh_indexer_arm64_deb: "https://example.com/wazuh-indexer_arm64.deb"
   wazuh_indexer_x86_64_rpm: "https://example.com/wazuh-indexer.x86_64.rpm"
   wazuh_dashboard_aarch64_rpm: "https://example.com/wazuh-dashboard.aarch64.rpm"
   wazuh_dashboard_amd64_deb: "https://example.com/wazuh-dashboard_amd64.deb"
   wazuh_dashboard_arm64_deb: "https://example.com/wazuh-dashboard_arm64.deb"
   wazuh_dashboard_x86_64_rpm: "https://example.com/wazuh-dashboard.x86_64.rpm"

Then, to use these development packages in the installation, simply add the ``-d local, --development local`` option to the installation command. For example, to perform an all-in-one installation using development packages, the command would be:

.. code-block:: console

   # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh --all-in-one --development local

Or the short form:

.. code-block:: console

   # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh -a -d local

This command will automatically detect the ``artifact_urls.yaml`` file in the same path as the ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh`` script and will use the URLs specified in it to download the necessary packages for the installation.

Package signature check
^^^^^^^^^^^^^^^^^^^^^^^^^^

Before it installs a package, the assistant checks that it's signed with the Wazuh key, also in offline installations. It downloads the key from ``https://packages.wazuh.com/key/GPG-KEY-WAZUH``, or takes it from ``wazuh-offline.tar.gz`` in an offline installation, and trusts it only if its fingerprint is ``0DCF CA55 47B1 9D2A 6099 5060 96B3 EE5F 2911 1145``. An unsigned package, a package signed with another key, or a modified package stops the installation.

Packages in the nightly, pre-release and production repositories are signed. Development builds that didn't go through the signing process aren't, and need the ``--skip-signature-check`` option, which is only accepted along with ``-d``:

.. code-block:: console

   # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh -a -d local --skip-signature-check
