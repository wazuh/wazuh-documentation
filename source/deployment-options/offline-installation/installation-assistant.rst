.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Discover the offline assisted installation method to install the Wazuh central components without connection to the Internet.

Install Wazuh components using the assisted method
==================================================

All-in-one offline installation
-------------------------------

Use the Wazuh assisted installation method to install and configure the Wazuh indexer, Wazuh manager, and Wazuh dashboard on one 64-bit (x86_64/AMD64 or AARCH64/ARM64) host.

.. note::

   You need root user privileges to run all the commands described below.

Make sure that copies of ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh`` and ``wazuh-offline.tar.gz`` are placed in your working directory.

Install the following dependencies from your local package mirror, installation media, or copied packages (see :ref:`Prerequisites <offline_installation_prerequisites>`) before you run the assistant on this host.

.. tabs::

   .. group-tab:: RPM

      -  coreutils
      -  curl
      -  diffutils
      -  findutils
      -  gawk
      -  gnupg2
      -  grep
      -  hostname
      -  iproute
      -  libcap
      -  openssl
      -  procps-ng
      -  sed
      -  shadow-utils
      -  tar
      -  util-linux

   .. group-tab:: DEB

      -  adduser
      -  curl
      -  debconf
      -  diffutils
      -  gawk
      -  gnupg
      -  hostname
      -  iproute2
      -  libcap2-bin
      -  openssl
      -  procps
      -  tar
      -  util-linux

#. Run the following command to install all the central components on this host. ``-a|--all-in-one`` installs the Wazuh indexer, Wazuh manager, and Wazuh dashboard. ``--offline-installation`` installs them from ``wazuh-offline.tar.gz`` in the same directory as the script:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation -a

   If Wazuh agents reach this host through an address it doesn't have, add the address with ``-as``. Examples are a NAT address or a public DNS name. Each ``-as`` takes one address. To add several, repeat it, as in this example:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation -a -as 203.0.113.10 -as wazuh.example.com

   If scripts or a Wazuh dashboard on other hosts call the Wazuh manager API through an address this host can't detect, add ``-ap|--api-san <MANAGER_API_ADDRESS>``. Replace ``<MANAGER_API_ADDRESS>`` with that address. The API then keeps listening on all network interfaces, and this address is added to its certificate. Repeat ``-ap`` for each address, for example, ``-ap 203.0.113.20 -ap api.example.com``. You can combine ``-as`` and ``-ap``.

   After the installation completes, the output shows the access credentials and a message confirming the installation was successful. There is one ``You can access`` line per address of the Wazuh dashboard certificate. In an interactive terminal, the ``Password:`` line shows the ``admin`` password, followed by the command that prints it again.

   .. code-block:: none
      :class: output

      INFO: --- Summary ---
      INFO: You can access the web interface https://<WAZUH_DASHBOARD_ADDRESS>:443
      INFO:     User: admin (Wazuh dashboard login and Wazuh indexer administrator)
      INFO:     Password: <ADMIN_PASSWORD>
      INFO:     To read the password again, run:
      INFO:         sudo grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-
      INFO: The passwords of the other users are in /etc/wazuh-indexer/export/credentials.env and /etc/wazuh-manager/export/credentials.env.
      INFO: --- Next steps ---
      INFO: To enroll agents, use Deploy new agent in the Wazuh dashboard, or create an enrollment token on this server:
      INFO:     sudo /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS>
      INFO: For more information, see https://documentation.wazuh.com/5.0/installation-guide/wazuh-agent/index.html
      INFO: Installation finished.

   .. note::

      Without Internet access, the **Deploy new agent** wizard of the Wazuh dashboard doesn't work, because its commands download the Wazuh agent from ``packages.wazuh.com``. Use the wizard or the ``--create-enrollment-token`` command only to create the enrollment token. Then install the Wazuh agent package that you copied to the endpoint, as :doc:`Install Wazuh agents on hosts without Internet access <install-agents>` describes.

#. Access the Wazuh web interface with your ``admin`` user credentials. This is the administrator account for the Wazuh indexer, and it allows you to access the Wazuh dashboard.

   -  **URL**: ``https://<WAZUH_DASHBOARD_ADDRESS>``
   -  **Username**: ``admin``
   -  **Password**: the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env``.

   When you first access the Wazuh dashboard, your browser displays a warning that a trusted authority did not issue the certificate. To trust it, import the Wazuh dashboard CA, ``/etc/wazuh-dashboard/export/ca.pem``, into the browser's certificate manager. Only ``root`` can read it. Run ``sudo cat /etc/wazuh-dashboard/export/ca.pem`` on this host, and save the output as ``ca.pem`` on the computer that runs the browser. You can also add an exception in the browser's advanced options.

#. If you configured API access with the ``-ap`` option in step 1, skip this step. By default, the assistant makes the Wazuh manager API listen only on this host (``127.0.0.1`` and ``::1``). If scripts or a Wazuh dashboard on other hosts need to access the Wazuh manager API, set ``host: ['0.0.0.0', '::']`` in ``/var/wazuh-manager/api/configuration/api.yaml`` to allow external connections. Then run the following command to restart the Wazuh manager:

   .. code-block:: console

      # systemctl restart wazuh-manager

   The Wazuh manager API clients must then use this host's name or IP address.

If a firewall is active on this host, allow incoming connections to 443/TCP for the Wazuh dashboard and to 1517/TCP for Wazuh 5.x agents. Wazuh 4.x agents use 1514/TCP and 1515/TCP.

Next, continue with :doc:`Securing your Wazuh installation <securing-installation>`, which removes the installation files, and then read :doc:`Running Wazuh offline <running-offline>`. It lists the log messages that are expected without Internet access and explains how to update the detection content.

.. _offline_installation_multi_node:

Multi-node offline installation
-------------------------------

Make sure that copies of ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh``, ``wazuh-install-files.tar``, and ``wazuh-offline.tar.gz``, created in :ref:`Download the packages and configuration files <offline_installation_download>`, are in the working directory of every node.

If a firewall runs on the nodes, allow these incoming connections:

-  9200/TCP on the Wazuh indexer nodes, from the Wazuh manager and Wazuh dashboard nodes.
-  9300/TCP between the Wazuh indexer nodes.
-  1516/TCP between the Wazuh manager nodes.
-  55000/TCP on the Wazuh manager master node, from the Wazuh dashboard.
-  1517/TCP on the Wazuh manager nodes, from the Wazuh agents.
-  443/TCP on the Wazuh dashboard node, from the browsers.

Installing the Wazuh indexer
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Install and configure the Wazuh indexer nodes on a 64-bit (x86_64/AMD64 or AARCH64/ARM64) architecture. Install the following dependencies on the Wazuh indexer nodes, in addition to the :ref:`prerequisites <offline_installation_prerequisites>`:

.. tabs::

   .. group-tab:: RPM

      -  coreutils
      -  diffutils
      -  hostname
      -  iproute
      -  openssl
      -  procps-ng
      -  shadow-utils
      -  util-linux

   .. group-tab:: DEB

      -  adduser
      -  debconf
      -  diffutils
      -  iproute2
      -  openssl
      -  procps

#. Run the multi-node assisted method with the ``--offline-installation`` option to perform an offline installation. Use the option ``--wazuh-indexer`` and the node name to install and configure the Wazuh indexer. The node name must be the same one used in ``config.yml``, for example, ``indexer``.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation --wazuh-indexer indexer

   Repeat this step for every Wazuh indexer node in your cluster. Then, proceed with initializing your multi-node cluster in the next step.

#. Run the Wazuh installation assistant with ``--offline-installation`` and ``--start-cluster`` on any Wazuh indexer node. This loads the new certificate information and starts the cluster:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation --start-cluster

   .. note::

      You only have to initialize the cluster once; there is no need to run this command on every node. The assistant waits up to 300 seconds for the Wazuh indexer cluster to form. It names the Wazuh indexer nodes in ``config.yml`` that must be running. If the time runs out, start the Wazuh indexer service on those nodes and run ``--start-cluster`` again.

Testing the cluster installation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Run the following commands to confirm that the installation is successful. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the address of a Wazuh indexer node. When ``curl`` asks for the password, enter the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value that the first command shows. Every Wazuh indexer node holds the same value.

   .. code-block:: console

      # grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-
      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200

   The command output looks similar to this:

   .. code-block:: none
      :class: output

      {
        "name" : "indexer",
        "cluster_name" : "wazuh-cluster",
        "cluster_uuid" : "095jEW-oRJSFKLz5wmo5PA",
        "version" : {
          "distribution" : "opensearch",
          "number" : "3.6.0",
          ...
        },
        "tagline" : "The OpenSearch Project: https://opensearch.org/"
      }

#. Verify that the cluster is running correctly. Replace ``<WAZUH_INDEXER_ADDRESS>`` in the following command, then execute it and enter the same password:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200/_cat/nodes?v

   The output lists every Wazuh indexer node, and the node that manages the cluster has ``*`` in the ``cluster_manager`` column. For example:

   .. code-block:: none
      :class: output

      ip          heap.percent ram.percent cpu load_1m load_5m load_15m node.role node.roles                                        cluster_manager name
      10.0.0.1              37          89   9    0.27    0.24     0.18 dimr      cluster_manager,data,ingest,remote_cluster_client *               indexer
      10.0.0.2              44          91   5    0.09    0.09     0.02 dimr      cluster_manager,data,ingest,remote_cluster_client -               indexer-2

Installing the Wazuh manager
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Install the following dependencies on the Wazuh manager nodes, besides the :ref:`prerequisites <offline_installation_prerequisites>`:

.. tabs::

   .. group-tab:: RPM

      -  coreutils
      -  diffutils
      -  findutils
      -  gawk
      -  grep
      -  hostname
      -  iproute
      -  openssl
      -  sed
      -  shadow-utils
      -  util-linux

   .. group-tab:: DEB

      -  curl
      -  diffutils
      -  gnupg
      -  hostname
      -  iproute2
      -  openssl
      -  util-linux

#. Run the installation assistant with the ``--offline-installation`` option to perform an offline installation. Use the option ``--wazuh-manager`` followed by the node name to install the Wazuh manager. The node name must be the same one used in ``config.yml``, for example, ``manager``.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation --wazuh-manager manager

   Repeat this step on every Wazuh manager node. To check a node, run ``systemctl status wazuh-manager``. In a cluster, run ``/var/wazuh-manager/bin/cluster_control -l`` on the master node to list every node.

Installing the Wazuh dashboard
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Install the following dependencies on the Wazuh dashboard node, besides the :ref:`prerequisites <offline_installation_prerequisites>`:

.. tabs::

   .. group-tab:: RPM

      -  diffutils
      -  libcap
      -  openssl
      -  shadow-utils
      -  util-linux

   .. group-tab:: DEB

      -  curl
      -  diffutils
      -  libcap2-bin
      -  openssl
      -  tar

#. Run the installation assistant with the ``--offline-installation`` option to perform an offline installation. Use the option ``--wazuh-dashboard`` and the node name to install and configure the Wazuh dashboard. The node name must be the same one used in ``config.yml``, for example, ``dashboard``.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh --offline-installation --wazuh-dashboard dashboard

   After the installation completes, the output shows where the access credentials are and a message that confirms that the installation was successful.

   .. code-block:: none
      :class: output

      INFO: --- Summary ---
      INFO: You can access the web interface https://<WAZUH_DASHBOARD_ADDRESS>:443
      INFO:     User: admin (Wazuh dashboard login and Wazuh indexer administrator)
      INFO:     Password: to read it from wazuh-install-files.tar, run:
      INFO:         sudo tar -xOf wazuh-install-files.tar wazuh-install-files/credentials.env | grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' | cut -d= -f2-
      INFO: The passwords of the other users are in wazuh-install-files/credentials.env of wazuh-install-files.tar.
      INFO: --- Next steps ---
      INFO: To enroll agents, use Deploy new agent in the Wazuh dashboard, or create an enrollment token on the Wazuh manager (the master node in a cluster):
      INFO:     sudo /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <WAZUH_MANAGER_ADDRESS>
      INFO: For more information, see https://documentation.wazuh.com/5.0/installation-guide/wazuh-agent/index.html
      INFO: Installation finished.

   .. note::

      Without Internet access, the **Deploy new agent** wizard of the Wazuh dashboard doesn't work, because its commands download the Wazuh agent from ``packages.wazuh.com``. Use the wizard or the ``--create-enrollment-token`` command only to create the enrollment token. Then install the Wazuh agent package that you copied to the endpoint, as :doc:`Install Wazuh agents on hosts without Internet access <install-agents>` describes.

   You have now installed and configured Wazuh.

#. Access the Wazuh web interface with your ``admin`` user credentials. This is the administrator account for the Wazuh indexer, and it allows you to access the Wazuh dashboard.

   -  **URL**: ``https://<WAZUH_DASHBOARD_ADDRESS>``
   -  **Username**: ``admin``
   -  **Password**: the ``WAZUH_INDEXER_ADMIN_PASSWORD`` value in ``wazuh-install-files/credentials.env`` of ``wazuh-install-files.tar``. Run the command that the summary shows to read it.

   When you first access the Wazuh dashboard, your browser displays a warning that a trusted authority didn't issue the certificate. You can add an exception in the browser's advanced options. For better security, import ``wazuh-install-files/root-ca.pem`` from ``wazuh-install-files.tar`` into the browser's certificate manager instead. You can also configure a certificate from a trusted authority. The certificate names only the Wazuh dashboard addresses in ``config.yml``. To reach the dashboard by another address or DNS name without the warning, add it to the dashboard node's ``ip`` or ``dns`` list in ``config.yml``. Do this before you run ``-g``.

Next, continue with :doc:`Securing your Wazuh installation <securing-installation>`, which removes the installation files, and then read :doc:`Running Wazuh offline <running-offline>`. It lists the log messages that are expected without Internet access and explains how to update the detection content.
