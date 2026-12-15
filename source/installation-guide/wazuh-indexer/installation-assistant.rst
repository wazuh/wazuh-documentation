.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install the Wazuh indexer using the assisted installation method. The Wazuh indexer is a scalable search and analytics engine that stores and indexes events forwarded by the Wazuh manager, enabling near real-time data analysis and several other features.

Installing the Wazuh indexer using the assisted installation method
===================================================================

.. note::

   To install every component on one host, use the :doc:`Quickstart </quickstart>`, which does it with one command.

Wazuh indexer cluster installation
----------------------------------

The Wazuh indexer installation process is divided into three stages:

#. Initial configuration

#. Wazuh indexer node installation

#. Cluster initialization

.. note::

   You need root user privileges to run all the commands described below. The commands use ``curl``. If ``curl`` isn't installed, install it with your package manager, for example, ``apt-get install curl`` or ``yum install curl``.

Before you start, choose the name and IP address of every Wazuh indexer, Wazuh manager, and Wazuh dashboard node. You create the certificates and passwords for all of them on one host, usually the first Wazuh indexer node. Then you copy one archive to every other node.


.. _wazuh_indexer_assisted_initial_configuration:

Initial configuration
^^^^^^^^^^^^^^^^^^^^^

Run these steps as root on one host of your deployment, for example, your first Wazuh indexer node. They configure your Wazuh deployment, create SSL certificates to encrypt communications between the Wazuh components, and generate random passwords to secure your installation. This host keeps the root CA, its private key, and the passwords in the ``wazuh-ca`` directory, beside the installation assistant.

#. Download the Wazuh installation assistant and the configuration file:

   .. code-block:: console

      # curl -fsSO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh
      # curl -fsS -o config.yml |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/config-|WAZUH_INSTALLER_VERSION|.yml

#. Edit ``./config.yml`` and replace the node names and IP values with the corresponding names and IP addresses. You need to do this for all Wazuh manager, Wazuh indexer, and Wazuh dashboard nodes. Add as many node fields as needed:

   .. code-block:: yaml
      :emphasize-lines: 4-5, 15-16, 27-28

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

        # Wazuh dashboard nodes
        dashboard:
          - name: dashboard
            ip: "<dashboard-node-ip>"

   When two components share a host, set both entries to that host's IP address.

   .. raw:: html

      <details>
      <summary><b>Other setups: manager cluster, several addresses or a DNS name, TLS proxy</b></summary>

   **Wazuh manager cluster**

   For a **Wazuh manager cluster**, uncomment ``node_type`` in every manager entry. Set ``master`` on exactly one node and ``worker`` on all other nodes. For a single Wazuh manager, leave ``node_type`` commented.

   **Nodes with more than one address or a DNS name**

   Each node needs an ``ip``, a ``dns``, or both, and each accepts a list. The certificate of the node includes every value. The installation assistant configures the components with the first ``ip`` of each node, so give every node an ``ip``.

   For example, a Wazuh manager reached at its private address, its public address, and a DNS name:

   .. code-block:: yaml

      nodes:
        manager:
          - name: manager
            ip:
              - "10.0.0.21"
              - "203.0.113.21"
            dns:
              - "manager.example.com"

   **Proxy that terminates agent TLS sessions**

   The configuration file ends with an optional ``load_balancer`` section:

   .. code-block:: yaml

      # Optional: only for a proxy that terminates the agents' TLS session. A passthrough load balancer needs --agent-san instead.
      #load_balancer:
      #  - name: lb
      #    dns:
      #      - "<load-balancer-name>"
      #    ip:
      #      - "<load-balancer-ip>"

   .. raw:: html

      </details>

#. Run the Wazuh installation assistant with the ``--generate-config-files`` option to generate the Wazuh cluster key (the shared key of the Wazuh manager cluster nodes), certificates, and passwords required for the installation. The generated files are packaged in ``./wazuh-install-files.tar``, and the assistant copies ``config.yml`` into this archive. The installation uses that copy, not the one in your working directory.

   **Agents or API clients reach the Wazuh manager through another address**

   Before you run it, check whether you need one of these options. Adding an address later means issuing the certificates again.

   -  ``-as|--agent-san <ALTERNATE_ADDRESS>``: agents reach a Wazuh manager through an address that isn't in ``config.yml``. Examples are a public IP, a NAT address, a load balancer, or the address of each Wazuh manager worker node that agents will use. Agent enrollment tokens can only be created for an address that is in the listener certificate of the Wazuh manager. ``-as`` adds the address to the listener certificate of every Wazuh manager node, the master node included, so you can create tokens for a worker node's address.

   -  ``-ap|--api-san <MANAGER_API_ADDRESS>``: scripts or other tools call the Wazuh manager API through an address that isn't in ``config.yml``, such as a DNS name or a load balancer in front of the API. The assistant adds it to the Wazuh manager API certificate, so those clients can verify the connection.

   Add the options you need to the command. For example, with both:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh --generate-config-files -id -as <ALTERNATE_ADDRESS> -ap <MANAGER_API_ADDRESS>

   If you don't need these options, run the assistant:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh --generate-config-files -id

   Where

   -  ``-id`` (``--install-dependencies``) installs the missing operating system packages that the installation requires, without asking.

   .. note::

      The root CA private key, ``root-ca.key``, stays in the ``wazuh-ca`` directory beside the installation assistant and is not included in the archive. The archive includes only the root CA certificate, ``root-ca.pem``. Back up ``wazuh-ca`` securely: you need the key to add nodes or renew certificates.

#. **Distributed deployments only:** Copy ``wazuh-install-files.tar`` and ``wazuh-install-|WAZUH_INSTALLER_VERSION|.sh`` from the host where you generated them to every Wazuh indexer, Wazuh manager, and Wazuh dashboard node. Use ``scp`` or another secure file transfer method available in your environment.

Wazuh indexer nodes installation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Follow these steps to install and configure a single-node or multi-node Wazuh indexer.

#. Download the Wazuh installation assistant. Skip this step if the Wazuh installation assistant is already in your working directory:

   .. code-block:: console

      # curl -fsSO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh

#. Run the Wazuh installation assistant with the option ``--wazuh-indexer`` and the node name to install and configure the Wazuh indexer. The node name must be the same one used in the ``config.yml`` file for the initial configuration, for example, ``indexer``:

   .. note::

      Make sure that a copy of ``wazuh-install-files.tar`` created during the initial configuration step, is placed in your working directory.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh --wazuh-indexer indexer -id|WAZUH_INSTALL_PRERELEASE_OPTION|

   .. only:: prerelease

      Where

      -  ``-d pre-release`` downloads the release candidate packages. Remove ``-d pre-release`` for the final release.

Repeat this stage of the installation process for every Wazuh indexer node in your cluster. The command installs, configures, and starts the Wazuh indexer on the host. Then proceed with initializing your single-node or multi-node cluster in the next stage. Keep ``wazuh-install-files.tar`` on the node only until the installation is finished: it holds the private keys of every node and all the passwords. :ref:`Securing your Wazuh installation <wazuh_dashboard_assisted_securing_installation>`, at the end of the Wazuh dashboard installation, removes it from every node.

.. note::

   The installation assistant sets the Wazuh indexer heap to half of the host's RAM. If this host also runs, or will run, the Wazuh manager or the Wazuh dashboard, for example an all-in-one host installed with these sections, set the heap to a quarter of the RAM. Replace ``<HEAP>`` with that value, for example ``2g`` on a host with 8 GB, and run:

   .. code-block:: console
      :emphasize-lines: 1

      # sed -i -E 's/^-Xm([sx]).*/-Xm\1<HEAP>/' /etc/wazuh-indexer/jvm.options
      # systemctl restart wazuh-indexer

Cluster initialization
^^^^^^^^^^^^^^^^^^^^^^

The final stage of installing the Wazuh indexer single-node or multi-node cluster consists of running the security admin script. The security admin script loads the new certificates and initializes the single-node or multi-node cluster.

.. note::

   You only have to initialize the cluster *once*. Don't run it on every node.

#. Run the Wazuh installation assistant with the ``--start-cluster`` option on any Wazuh indexer node to run the security admin script:

   .. code-block:: console

      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh --start-cluster -id

Testing the cluster installation
--------------------------------

Verify that the Wazuh indexer installed correctly and the Wazuh indexer cluster is functioning as expected by following the steps below.

Run the following command on a Wazuh indexer node to print the Wazuh indexer admin user password. The same password is in ``wazuh-ca/credentials.env`` on the host where you ran ``--generate-config-files``.

.. code-block:: console

   # grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

#. Run the following command to check that every node joined the cluster. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the IP address of the node in ``config.yml``. The Wazuh indexer listens only on that address. When prompted, enter the admin password that the first command printed.

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200/_cat/nodes?v

   The output has one line for each Wazuh indexer node. This sample is from a single-node cluster. An asterisk (``*``) in the ``cluster_manager`` column marks the node that manages the cluster:

   .. code-block:: none
      :class: output

      ip             heap.percent ram.percent cpu load_1m load_5m load_15m node.role node.roles                                        cluster_manager name
      192.168.33.135           37          98  15    0.70    0.99     0.79 dimr      cluster_manager,data,ingest,remote_cluster_client *               indexer

Wazuh package updates
---------------------

The installation assistant installs the Wazuh packages from downloaded files and doesn't add a Wazuh package repository, so the package manager doesn't upgrade them.

Next steps
----------

Next, install the Wazuh manager, as described in :doc:`../wazuh-manager/installation-assistant`.
