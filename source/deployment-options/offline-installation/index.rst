.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn what to prepare and download to install the Wazuh central components without connection to the Internet, then choose the assisted or step-by-step installation method.

Offline installation guide
==========================

Use this guide to install Wazuh 5.0 on hosts without Internet access. You download the packages on a Linux system with Internet access, copy them to the offline hosts, and install them there. It covers all-in-one and distributed deployments on 64-bit x86_64/AMD64 and AARCH64/ARM64 hosts. The steps follow the Installation guide, with local package files in place of the Wazuh repository. Use the assisted method unless you need to place every file and setting yourself.

Check the :ref:`Requirements <installation_requirements>` section for more information about the hardware requirements and the recommended operating systems.

The download takes up to about 2.5 GB of disk space on the system with Internet access. On each offline host, the copied files and extracted packages take up to about 2.5 GB. The Wazuh components need space on top of that.

.. note::

   Root user privileges are required to run all the commands in this guide.

.. _offline_installation_prerequisites:

Prerequisites
-------------

-  Install the operating system packages in the following table on each offline host before the installation. Each host needs the rows for every host and for its installation method, plus the row for its role. Some packages appear in more than one row. The installation assistant stops with ``--offline-installation`` when ``gnupg`` is missing, because it checks the signature of every package.

   +------------------------------+------------------------------------------+------------------------------------------+
   | Host                         | RPM                                      | DEB                                      |
   +==============================+==========================================+==========================================+
   | Every host                   | curl, gnupg2, openssl, tar               | curl, gnupg, openssl, tar                |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Every host, assisted method  | coreutils, gawk, grep, libcap,           | coreutils, gawk, grep, libcap2-bin,      |
   |                              | procps-ng, sed, systemd                  | procps, sed, systemd                     |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Every host, step-by-step     | None                                     | binutils, for the package signature      |
   | method                       |                                          | check                                    |
   +------------------------------+------------------------------------------+------------------------------------------+
   | All-in-one host, assisted    | coreutils, curl, diffutils, findutils,   | adduser, curl, debconf, diffutils, gawk, |
   | method                       | gawk, gnupg2, grep, hostname, iproute,   | gnupg, hostname, iproute2, libcap2-bin,  |
   |                              | libcap, openssl, procps-ng, sed,         | openssl, procps, tar, util-linux         |
   |                              | shadow-utils, tar, util-linux            |                                          |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Wazuh indexer node, both     | coreutils, diffutils, hostname, iproute, | adduser, debconf, diffutils, iproute2,   |
   | methods                      | openssl, procps-ng, shadow-utils,        | openssl, procps                          |
   |                              | util-linux                               |                                          |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Wazuh manager node, assisted | coreutils, diffutils, findutils, gawk,   | curl, diffutils, gnupg, hostname,        |
   | method                       | grep, hostname, iproute, openssl, sed,   | iproute2, openssl, util-linux            |
   |                              | shadow-utils, util-linux                 |                                          |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Wazuh manager node,          | coreutils, shadow-utils                  | libc6 (2.18 or later), passwd            |
   | step-by-step method          |                                          |                                          |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Wazuh dashboard node,        | diffutils, libcap, openssl,              | curl, diffutils, libcap2-bin, openssl,   |
   | assisted method              | shadow-utils, util-linux                 | tar                                      |
   +------------------------------+------------------------------------------+------------------------------------------+
   | Wazuh dashboard node,        | None                                     | None                                     |
   | step-by-step method          |                                          |                                          |
   +------------------------------+------------------------------------------+------------------------------------------+

-  For an all-in-one host installed with the step-by-step method, install the dependencies that :ref:`All-in-one deployment <wazuh_indexer_all_in_one_deployment>` in the Installation guide lists.
-  The ``wazuh-offline.tar.gz`` file doesn't include these packages. If a listed package is missing and you have no local package mirror, download it on a system with Internet access. That system must run the same operating system version. Copy it with the other files, and install it on the offline host:

   -  DEB: ``apt-get download`` downloads only the package you name, and ``dpkg -i`` fails when one of its dependencies is missing. To list the packages that the offline host lacks, run ``apt-get -s install <PACKAGE> | awk '/^Inst/ {print $2}'`` on the offline host. Download them with ``apt-get download <PACKAGES>`` on the system with Internet access. Copy them, then run ``dpkg -i *.deb`` in their directory on the offline host. If the offline host has no package lists, download the dependencies that ``dpkg -i`` names in its error too.
   -  RPM: run ``dnf download --resolve --destdir <DIRECTORY> <PACKAGE>``, then run ``rpm -ivh <DIRECTORY>/*.rpm`` on the offline host to install every file it downloaded. ``--resolve`` skips dependencies already installed on the download system. Add ``--alldeps`` if that system has packages the offline host lacks.


.. _offline_installation_download:

Download the packages and configuration files
---------------------------------------------

Run the Wazuh installation assistant on any Linux system with Internet access to download all files needed for offline installation. Choose the package format (RPM or DEB) and architecture (x86_64/AMD64 or AARCH64/ARM64). On this system, the installation assistant needs ``curl``, ``gawk``, and ``openssl`` for the ``-g`` command, and ``tar``, ``grep``, ``sed``, ``coreutils``, and ``procps``. If one is missing, the assistant names it and stops. To install the missing packages, add the ``-id|--install-dependencies`` option to the ``-dw`` and ``-g`` commands. The assistant removes them when it finishes.

#. Run the following commands to download and prepare the Wazuh installation assistant.

   .. code-block:: console

      # curl -sSfO https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh
      # chmod 744 wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh

#. Download packages by architecture and format:

   .. tabs::

      .. group-tab:: RPM

         **x86_64 / AMD64**

         .. code-block:: console

            # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -dw rpm -da x86_64 -d pre-release

         **AARCH64 / ARM64**

         .. code-block:: console

            # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -dw rpm -da aarch64 -d pre-release

      .. group-tab:: DEB

         **x86_64 / AMD64**

         .. code-block:: console

            # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -dw deb -da amd64 -d pre-release

         **AARCH64 / ARM64**

         .. code-block:: console

            # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -dw deb -da arm64 -d pre-release

   Where:

   -  ``-dw|--download-wazuh`` sets the package format.
   -  ``-da|--download-arch`` sets the architecture.
   -  ``-d|--development pre-release`` downloads the release candidate packages from the pre-release repository.

   The assistant downloads the Wazuh indexer, Wazuh manager, and Wazuh dashboard packages and the Wazuh GPG key. It packs them into ``wazuh-offline.tar.gz`` in the current directory, about 1.05 GB for DEB and 1.25 GB for RPM. The file doesn't include operating system dependencies. The output shows ``INFO: Creating wazuh-offline.tar.gz with all packages.`` when it packs the file.

All-in-one deployment
^^^^^^^^^^^^^^^^^^^^^

Copy ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh`` and ``wazuh-offline.tar.gz`` to the same directory on the all-in-one host, and run the installation commands from that directory. Then continue with :ref:`Next steps <offline_installation_next_steps>`.

Distributed deployment
^^^^^^^^^^^^^^^^^^^^^^

3. Download the certificate configuration file.

   .. code-block:: console

      # curl -o config.yml https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/installation-assistant/config-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.yml

#. Edit the ``config.yml`` file to prepare for certificate creation. Replace the node names and IP addresses with the corresponding values. Do this for all the Wazuh manager, Wazuh indexer, and Wazuh dashboard nodes. Add as many node fields as needed. If there is more than one Wazuh manager node, set ``node_type`` to ``master`` on one node and to ``worker`` on the others. Don't use ``127.0.0.1`` for a Wazuh manager node. The next step fails, because the agent listener certificate then names only loopback addresses.

   .. code-block:: yaml
      :emphasize-lines: 5, 16, 37

      nodes:
        # Wazuh indexer nodes
        indexer:
          - name: indexer
            ip: "<indexer-node-ip>"
          #- name: indexer-2
          #  ip: "<indexer-2-node-ip>"
          #- name: indexer-3
          #  ip: "<indexer-3-node-ip>"

        # Wazuh manager nodes
        # If there is more than one Wazuh manager
        # node, each one must have a node_type
        manager:
          - name: manager
            ip: "<wazuh-manager-ip>"
          #  node_type: master
          #- name: manager-2
          #  ip: "<wazuh-manager-2-ip>"
          #  node_type: worker
          #- name: manager-3
          #  ip: "<wazuh-manager-3-ip>"
          #  node_type: worker
          # Another way to write manager-2, use it instead of the one above. ip and dns
          # also accept a list. The first ip is the address the components use:
          #- name: manager-2
          #  ip:
          #    - "<wazuh-manager-2-ip>"
          #    - "<wazuh-manager-2-second-ip>"
          #  dns:
          #    - "<wazuh-manager-2-name>"
          #  node_type: worker

        # Wazuh dashboard nodes
        dashboard:
          - name: dashboard
            ip: "<dashboard-node-ip>"

        # Optional: only for a proxy that terminates the agents' TLS session. A passthrough load balancer needs --agent-san instead.
        #load_balancer:
        #  - name: lb
        #    dns:
        #      - "<load-balancer-name>"
        #    ip:
        #      - "<load-balancer-ip>"

   Each node needs an ``ip``, a ``dns``, or both, and each accepts a list. The certificate of the node includes every value.

#. Run the following command to create the certificates and the passwords. The command reads ``config.yml`` from the directory of the installation assistant and copies it into ``wazuh-install-files.tar``.

   .. code-block:: console

      # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -g

   If Wazuh agents reach a Wazuh manager through an address that isn't in ``config.yml``, add it with ``-as|--agent-san <ALTERNATE_ADDRESS>``. Examples are a load balancer, a NAT address, or a public DNS name. Each ``-as`` takes one address. To add several, repeat it. Enrollment tokens can only be created for an address in the agent listener certificate. For example, the following command adds a NAT address and a public DNS name to the agent listener certificate of every Wazuh manager node:

   .. code-block:: console

      # ./wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh -g -as 203.0.113.10 -as wazuh.example.com

   .. note::

      The ``-g`` option keeps the root CA, its private key ``root-ca.key``, and the five passwords in the ``wazuh-ca`` directory next to the installation assistant. Only ``root-ca.pem`` goes into ``wazuh-install-files.tar``.

      Back up the ``wazuh-ca`` directory. You need it to add nodes and to renew certificates. A later ``-g`` run from the same directory reuses this root CA and these passwords. Remove the previous ``wazuh-install-files.tar`` first, because ``-g`` doesn't overwrite it.

   The ``wazuh-install-files.tar`` archive contains the private keys for all nodes and the five passwords in ``credentials.env``. Copy this file only to the Wazuh nodes that require it during installation, and remove it immediately after installation is complete.

#. Copy the following files to the same directory on each host where you install Wazuh.

   -  ``wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh``
   -  ``wazuh-offline.tar.gz``
   -  ``wazuh-install-files.tar``

   For example, run the following command with ``scp``. Replace ``<USER>``, ``<OFFLINE_HOST_IP>``, and ``<DIRECTORY>``.

   .. code-block:: console

      # scp wazuh-install-|WAZUH_CURRENT|-|WAZUH_CURRENT_OFFLINE_INSTALL_REV|.sh wazuh-offline.tar.gz wazuh-install-files.tar <USER>@<OFFLINE_HOST_IP>:<DIRECTORY>

   On each offline host, run the installation commands from that directory.

.. _offline_installation_next_steps:

Next steps
----------

After the Wazuh files are ready and copied to the specified hosts, install the Wazuh components.

-  :doc:`Install Wazuh components using the assisted method <installation-assistant>`: the installation assistant installs and configures each component with one command. Use it unless you need to place every file and setting yourself.
-  :doc:`Install Wazuh components step by step <step-by-step>`: install each package and configure the certificates and settings yourself.
-  :doc:`Install Wazuh agents on hosts without Internet access <install-agents>`: download the agent packages separately and enroll each agent with a token.

.. toctree::
   :hidden:
   :maxdepth: 1

   installation-assistant
   step-by-step
   securing-installation
   running-offline
   install-agents
