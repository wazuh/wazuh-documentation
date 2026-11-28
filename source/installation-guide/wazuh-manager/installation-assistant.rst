.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to install the Wazuh manager using the assisted installation method. The Wazuh manager analyzes event data received from Wazuh agents and forwards the processed events to the Wazuh indexer.

Installing the Wazuh manager using the assisted installation method
===================================================================

Install the Wazuh manager as a single-node or multi-node cluster on a 64-bit (x86_64/AMD64 or AARCH64/ARM64) architecture using the assisted installation method.

.. note::

   To install every component on one host, use the :doc:`Quickstart </quickstart>`, which does it with one command.

You need root user privileges to run all the commands described below.

Wazuh manager cluster installation
----------------------------------

Follow these steps on every Wazuh manager node. For a Wazuh manager cluster, install the master node first.

#. Download the Wazuh installation assistant. Skip this step if the Wazuh installation assistant is already in your working directory:

   .. code-block:: console

      # curl -sO https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh

#. Run the Wazuh installation assistant with the option ``--wazuh-manager`` followed by the node name to install the Wazuh manager. The node name must be the same one used in ``config.yml`` for the initial configuration, for example, ``manager``:

   .. note::

      Make sure that a copy of ``wazuh-install-files.tar``, created in :ref:`Initial configuration <wazuh_indexer_assisted_initial_configuration>` of the Wazuh indexer assisted installation, is in your working directory.

   .. code-block:: console

      # bash wazuh-install-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh --wazuh-manager manager -id -d pre-release

   .. raw:: html

      <details>
      <summary><b>Files the assistant creates on this node</b></summary>

   The assistant places this node's passwords in ``/etc/wazuh-manager/local.env`` and its certificates in ``/etc/wazuh-manager/certs``. It also places the root CA certificate, without its private key, in ``/etc/wazuh-manager/ca``.

   .. raw:: html

      </details>

   To check which addresses agents can use to reach this node, run:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

   The output lists them, for example ``IP Address:<WAZUH_MANAGER_ADDRESS>, DNS:manager``. Make sure that every address your agents connect to is in this list.

   .. raw:: html

      <details>
      <summary><b>If an address is missing</b></summary>

   Issue the agent listener certificates again on the host where you ran :ref:`--generate-config-files <wazuh_indexer_assisted_initial_configuration>`. That host keeps the root CA in the ``wazuh-ca`` directory and ``config.yml`` beside the installation assistant. If ``config.yml`` is gone, :ref:`download the configuration template again <wazuh_indexer_assisted_initial_configuration>` and fill it in with the same node names and addresses. Download the certificates tool to the same directory and run it with ``-wm``. Pass every address your agents use, not only the missing one, because the certificate holds only the ``-as`` values of that run:

   .. code-block:: console

      # curl -sO https://packages-staging.xdrsiem.wazuh.info/pre-release/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-certs-tool-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh
      # rm -rf wazuh-certificates
      # bash wazuh-certs-tool-|WAZUH_CURRENT|-|WAZUH_MANAGER_CURRENT_REV|.sh -wm -as <ALTERNATE_ADDRESS> -as <OTHER_ALTERNATE_ADDRESS>

   The tool issues new certificates for every Wazuh manager node in ``config.yml``, signs them with the root CA in ``wazuh-ca``, and writes them to ``wazuh-certificates/``. You only need the agent listener pair. Copy ``<MANAGER_NODE_NAME>-remoted.pem`` and ``<MANAGER_NODE_NAME>-remoted-key.pem`` to each Wazuh manager node, replacing ``<MANAGER_NODE_NAME>`` with its name in ``config.yml``. Then, on that node, run:

   .. code-block:: console

      # install -m 0640 -o root -g wazuh-manager <MANAGER_NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
      # install -m 0640 -o root -g wazuh-manager <MANAGER_NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
      # systemctl restart wazuh-manager
      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

   The last command lists the new address. When every node has its new pair, remove the ``wazuh-certificates`` directory and the copied files: they hold private keys.

   .. raw:: html

      </details>

Your Wazuh manager is now successfully installed.

To check the Wazuh manager API, run these commands on the master node. The API runs only on the master node. The first command prints the password of the ``wazuh`` API user, and the second asks for it:

.. code-block:: console

   # sed -n 's/^WAZUH_MANAGER_API_PASSWORD=//p' /etc/wazuh-manager/export/credentials.env
   # curl --cacert /etc/wazuh-manager/export/ca.pem -u wazuh -X POST "https://localhost:55000/security/user/authenticate?raw=true"

The second command asks for the password. Paste the one the first command printed. The output is a token, a long string that starts with ``eyJ``, for example:

.. code-block:: none
   :class: output

   eyJhbGciOi...

.. raw:: html

   <details>
   <summary><b>If the command fails</b></summary>

Instead of a token, the second command prints one of these errors:

-  The password you entered is wrong:

   .. code-block:: none
      :class: output

      {"title": "Unauthorized", "detail": "Invalid credentials"}

   Run the first command again and paste its output exactly when the second command asks for the password.

-  The Wazuh manager API isn't running on this host. The message depends on the curl version, for example:

   .. code-block:: none
      :class: output

      curl: (7) Failed to connect to localhost port 55000 after 0 ms: Couldn't connect to server

   Run the commands on the master node. If you're on the master node, check that the Wazuh manager is running with ``systemctl status wazuh-manager``.

.. raw:: html

   </details>

Testing the Wazuh manager cluster
---------------------------------

After you install every Wazuh manager node, run the following command on the master node. The output lists every node of the cluster:

.. code-block:: console

   # /var/wazuh-manager/bin/cluster_control -l

The command output looks similar to this:

.. code-block:: none
   :class: output

   NAME       TYPE    VERSION  ADDRESS
   manager    master  5.0.0    <WAZUH_MASTER_ADDRESS>
   manager-2  worker  5.0.0    <WAZUH_WORKER_ADDRESS>

With a single Wazuh manager, the output lists one node, ``node01``, the default name of a Wazuh manager without a cluster, with the address ``127.0.0.1``.

Wazuh package updates
---------------------

The installation assistant installs the Wazuh packages from downloaded files and doesn't add a Wazuh package repository, so the package manager doesn't upgrade them.

Next steps
----------

-  For a single Wazuh manager, everything is set. Continue with :doc:`Installing the Wazuh dashboard <../wazuh-dashboard/installation-assistant>` using the assisted installation method.

-  For a Wazuh manager cluster, continue with the Wazuh dashboard after every Wazuh manager node is installed. On each node, replace ``manager`` with that node's name in ``config.yml``, for example ``manager-2``.
