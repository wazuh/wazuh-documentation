.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to deploy the TLS certificates of the Wazuh manager nodes from one shared root CA, and how to recover a missing root CA.

Certificates deployment
=======================

Each Wazuh manager node presents its own TLS certificates to the Wazuh agents and to the Wazuh manager API clients. All nodes must use certificates from one root certificate authority (CA), so an agent trusts every node it reaches.

The cluster connection between nodes doesn't use these certificates. The shared cluster key protects it. The cluster doesn't replicate certificates either, so you provide them on every node.

Certificates on each node
-------------------------

Every node keeps its TLS files in ``/etc/wazuh-manager/certs/``. The following table lists the files a node uses with their default names.

+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------+
| **File**                                                    | **Purpose**                                                                                  | **Issued by**                     |
+=============================================================+==============================================================================================+===================================+
| ``remoted.pem`` and ``remoted-key.pem``                     | Agent listener on port ``1517``. The enrollment service on port ``1515`` uses the same pair. | The root CA of the Wazuh manager. |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------+
| ``apid.pem`` and ``apid-key.pem``                           | Wazuh manager API on port ``55000``.                                                         | The root CA of the Wazuh manager. |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------+
| ``root-ca.pem``                                             | CA bundle that Wazuh agents trust. The agent listener serves it to the agents.               | The root CA of the Wazuh manager. |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------+
| ``indexer-ca.pem``                                          | CA that the node trusts for the Wazuh indexer.                                               | The Wazuh indexer.                |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------+

.. _certificates_deployment_shared_root_ca:

Shared root CA
--------------

When the Wazuh manager package finds no CA and no certificates at installation, it creates its own CA and issues its own certificates. On a single node, no other step is needed. In a cluster, a node with its own CA presents certificates that agents trusting another node reject. To fix such a node, see :ref:`Fix a node that created its own CA <wazuh_manager_cluster_fix_a_node_that_created_its_own_ca>`.

We recommend that you provide the same root CA to every node before you install the Wazuh manager package on it. You can do it in one of the following ways:

-  **Staged CA**: Place the shared ``root-ca.pem`` and ``root-ca.key`` files in ``/etc/wazuh-manager/ca/`` on each node. The directory belongs to ``root`` with mode ``0700``. Both files belong to ``root``, with mode ``0644`` for ``root-ca.pem`` and ``0400`` for ``root-ca.key``. The package then issues the node certificates from that CA at installation. Don't copy the ``.wazuh-manager-bootstrap-ca`` file. It marks a CA that the node created itself, and the ``--clear`` option of :doc:`wazuh-manager-resolve-credentials </user-manual/reference/tools/wazuh-manager-resolve-credentials>` deletes a CA that carries it.
-  **Issued certificates**: Issue every node pair with the :doc:`wazuh-certs-tool.sh </user-manual/reference/installation-utilities/certs-tools>` script. Place the pairs in ``/etc/wazuh-manager/certs/`` and the CA certificate in ``/etc/wazuh-manager/ca/`` on each node. The package then uses these files instead of issuing its own.

Back up the certificates of each node together with its ``/etc/wazuh-manager/ca/`` and ``/etc/wazuh-manager/export/`` directories and its ``/etc/wazuh-manager/local.env`` file. The cluster doesn't restore them. Also back up the directory that holds ``root-ca.key``, because without it you can't issue certificates for new nodes or renew existing ones.

.. _wazuh_manager_cluster_subject_alternative_names:

Subject alternative names
-------------------------

A Wazuh agent checks that the agent listener certificate names the address it dials. Each node certificate must list every address the agents use to reach that node.

-  **Direct connections**: List the IP address or DNS name of the node.
-  **Load balancer that passes TLS through**: Also list the load balancer address in the certificate of every node. The agent completes the TLS handshake with whichever node answers.
-  **Load balancer that terminates TLS**: Give the load balancer its own certificate with its address, signed by the same root CA. Each node certificate lists the name that the load balancer dials.

The address of an enrollment token must also appear in the master node listener certificate. The master node refuses to mint a token for an address that its certificate doesn't name. On the master node, list every address that you pass to ``wazuh-manager-authd --create-enrollment-token --address``, including the worker node and load balancer addresses.

When the package issues the agent listener certificate, it discovers the node names and addresses. To set the list yourself, define ``WAZUH_MANAGER_REMOTED_CERT_SANS`` in ``/etc/wazuh-manager/local.env`` before installation. The file must belong to ``root`` with no group or other permissions, such as mode ``0600``. The Wazuh manager refuses to start when ``local.env`` is unsafe:

.. code-block:: console

   # [ -d /etc/wazuh-manager ] || install -d -m 0750 -o root -g root /etc/wazuh-manager
   # install -m 0600 -o root -g root /dev/null /etc/wazuh-manager/local.env
   # echo "WAZUH_MANAGER_REMOTED_CERT_SANS='DNS:<AGENT_FACING_NAME>,DNS:<NODE_NAME>,IP:<NODE_IP_ADDRESS>'" >> /etc/wazuh-manager/local.env

Run these commands before you install the Wazuh manager package. The package reads the list only at installation. Before installation, if ``/etc/wazuh-manager/local.env`` already exists, run only the echo command.

Replace ``<AGENT_FACING_NAME>`` with the load balancer name, ``<NODE_NAME>`` with the name of the node, and ``<NODE_IP_ADDRESS>`` with the IP address of the node. An explicit list replaces the discovered addresses, so include the names and addresses of the node itself. The package always adds ``localhost``, ``127.0.0.1``, and ``::1``.

To change the list later, first check whether ``/etc/wazuh-manager/ca/`` on the node holds ``root-ca.key``. The resolver can issue a new pair only on a node that holds the key. Such nodes include the all-in-one master node and a node added with the step-by-step variant. If the IP address of a node changes, follow :ref:`Changing the IP address of a worker node <wazuh_manager_cluster_changing_the_ip_address_of_a_worker_node>` or :ref:`Changing the IP address of the master node <wazuh_manager_cluster_changing_the_ip_address_of_the_master_node>` instead, because those steps also move the Wazuh agents.

Change the list on a node that holds root-ca.key
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run these commands to replace the list and issue the new pair:

.. code-block:: console

   # [ -f /etc/wazuh-manager/local.env ] || install -m 0600 -o root -g root /dev/null /etc/wazuh-manager/local.env
   # rm -f /etc/wazuh-manager/certs/remoted.pem /etc/wazuh-manager/certs/remoted-key.pem
   # sed -i '/^WAZUH_MANAGER_REMOTED_CERT_SANS=/d' /etc/wazuh-manager/local.env
   # echo "WAZUH_MANAGER_REMOTED_CERT_SANS='DNS:<AGENT_FACING_NAME>,DNS:<NODE_NAME>,IP:<NODE_IP_ADDRESS>'" >> /etc/wazuh-manager/local.env
   # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install
   # systemctl restart wazuh-manager

An all-in-one node installed with the installation assistant has no ``local.env`` file, so the first command creates it with mode ``0600``. The Wazuh manager rejects a ``local.env`` file that sets a name twice, so the ``sed`` command removes the old list first. The resolver exits with status 0 even when it can't issue the pair. If its output has a line that starts with ``MISSING``, the node has no pair and the Wazuh manager doesn't start. Then check that the agent listener certificate lists the new addresses with ``openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName``.

Change the list on a node without root-ca.key
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Don't delete the pair. On the endpoint that holds ``root-ca.key``, issue a new pair as in :ref:`Generate the Wazuh manager certificates <wazuh_manager_cluster_generate_the_wazuh_manager_certificates>`. List the node in ``config.yml`` and add ``--agent-san`` for any extra address, such as the load balancer address. Copy ``<NODE_NAME>-remoted.pem`` and ``<NODE_NAME>-remoted-key.pem`` to the node, and install them:

.. code-block:: console

   # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
   # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
   # systemctl restart wazuh-manager

Replace ``<NODE_NAME>`` with the name of the node in ``config.yml``. Then check that the agent listener certificate lists the new addresses with ``openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName``.

Options of the wazuh-certs-tool.sh script
-----------------------------------------

The ``wazuh-certs-tool.sh`` script issues the certificates of every Wazuh central component from the ``config.yml`` file in the directory of the script. It writes them to the ``wazuh-certificates/`` directory beside the script. The Wazuh indexer package installs the script as ``/usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh``, with a ``config.yml`` template beside it. It creates two pairs for each Wazuh manager node in that file. They serve the agent listener and the Wazuh manager API.

The script reads the root CA from its CA directory, or from the directory in the ``WAZUH_CA_DIR`` variable. It never copies the CA private key to the output directory. The script must run as ``root``.

For every option of the script, see the :doc:`certificates tool reference </user-manual/reference/installation-utilities/certs-tools>`.

.. _wazuh_manager_cluster_generate_the_wazuh_manager_certificates:

Generate the Wazuh manager certificates
---------------------------------------

When you issue all node certificates from one place, every node stays under the same root CA. Generate them before you install the Wazuh manager package on a new node. To add one node to a running cluster, follow :ref:`Issue the certificates for the new node <wazuh_manager_cluster_issue_the_certificates_for_the_new_node>` instead.

If the master node of a step-by-step deployment holds ``root-ca.key`` in ``/etc/wazuh-manager/ca``, the Wazuh manager certificates come from that CA instead. For those deployments, follow :ref:`Add a Wazuh manager node to distributed deployments <wazuh_manager_cluster_add_a_wazuh_manager_node_to_distributed_deployments>`.

Check these prerequisites before you start:

-  The ``/usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh`` script, which the Wazuh indexer package installs
-  Root privileges on the endpoint that holds the root CA
-  The root CA files of your deployment in the CA directory of the script

On an endpoint without the Wazuh indexer, download the certificates tool and its ``config.yml`` template to a working directory instead:

.. code-block:: console

   # mkdir -p ~/certs-tool
   # curl -fsSo ~/certs-tool/wazuh-certs-tool.sh |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-certs-tool-|WAZUH_INSTALLER_VERSION|.sh
   # curl -fsSo ~/certs-tool/config.yml |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/config-|WAZUH_INSTALLER_VERSION|.yml

The downloaded ``config.yml`` has the same placeholder entries as the packaged file. In the following steps, use ``~/certs-tool/config.yml``, ``~/certs-tool/wazuh-certs-tool.sh``, and ``~/certs-tool/wazuh-certificates/`` in place of the ``/usr/share/wazuh-indexer/tools/`` paths.

Complete these steps on the endpoint that holds the root CA, then on each Wazuh manager node. To find that endpoint, see :ref:`Find the root CA of the deployment <wazuh_manager_cluster_find_the_root_ca_of_the_deployment>`.

**On the endpoint that holds the root CA**:

#. In the ``/usr/share/wazuh-indexer/tools/config.yml`` file, list every Wazuh manager node in the manager section and remove every placeholder address:

   .. code-block:: yaml

      nodes:
        manager:
          - name: master
            ip: "<MASTER_NODE_IP>"
            node_type: master
          - name: worker
            ip: "<WORKER_NODE_IP>"
            node_type: worker

   Where:

      -  ``name`` is a unique node name. The script uses it to name the certificate files.
      -  ``ip`` is the IP address of the node. Replace ``<MASTER_NODE_IP>`` and ``<WORKER_NODE_IP>`` with the IP address of each node. To add a DNS name, list it in a ``dns`` field of the node.
      -  ``node_type`` is ``master`` for one node and ``worker`` for the rest.

   The indexer and dashboard sections of the packaged file hold placeholder addresses, such as ``<indexer-node-ip>``. Remove those sections, or replace the placeholders with the addresses of your nodes. The script checks every node in the file and stops at the first placeholder.

#. Run the script with the CA directory of your deployment:

   .. code-block:: console

      # WAZUH_CA_DIR=<CA_DIRECTORY> bash /usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh -wm

   -  Replace ``<CA_DIRECTORY>`` with the absolute path of the directory that holds ``root-ca.pem`` and ``root-ca.key``, such as ``/root/wazuh-ca``. The script rejects a relative path. Add ``--agent-san <AGENT_FACING_ADDRESS>`` when the agents reach the nodes through a load balancer that passes TLS through.

   If you downloaded the tool, run that copy instead. It reads ``~/certs-tool/config.yml`` and writes the certificates to ``~/certs-tool/wazuh-certificates/``:

   .. code-block:: console

      # WAZUH_CA_DIR=<CA_DIRECTORY> bash ~/certs-tool/wazuh-certs-tool.sh -wm

#. Copy ``root-ca.pem`` and the files of each node from the ``/usr/share/wazuh-indexer/tools/wazuh-certificates/`` directory to that node, before you install the Wazuh manager package on it.

   -  Each node needs ``<NODE_NAME>-remoted.pem``, ``<NODE_NAME>-remoted-key.pem``, ``<NODE_NAME>-apid.pem``, and ``<NODE_NAME>-apid-key.pem``. ``<NODE_NAME>`` is the ``name`` value of the node in ``config.yml``.
   -  After you copy the files, remove the ``/usr/share/wazuh-indexer/tools/wazuh-certificates/`` directory. It holds the private keys of every node, and the script stops on its next run while the directory exists.

**On each Wazuh manager node**:

#. Install the files on the node, in the directory that holds them:

   .. code-block:: console

      # [ -d /etc/wazuh-manager ] || install -d -m 0750 -o root -g root /etc/wazuh-manager
      # [ -d /etc/wazuh-manager/certs ] || install -d -m 0750 -o root -g root /etc/wazuh-manager/certs
      # install -d -m 0700 -o root -g root /etc/wazuh-manager/ca
      # install -m 0644 root-ca.pem /etc/wazuh-manager/ca/root-ca.pem
      # install -m 0640 root-ca.pem /etc/wazuh-manager/certs/root-ca.pem
      # install -m 0640 root-ca.pem /etc/wazuh-manager/certs/indexer-ca.pem
      # install -m 0640 <NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
      # install -m 0640 <NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
      # install -m 0640 <NODE_NAME>-apid.pem /etc/wazuh-manager/certs/apid.pem
      # install -m 0640 <NODE_NAME>-apid-key.pem /etc/wazuh-manager/certs/apid-key.pem

   -  The ``indexer-ca.pem`` line applies when the same root CA signed the Wazuh indexer certificates. At installation, the package sets ``/etc/wazuh-manager/`` to owner ``root:wazuh-manager`` and mode ``0770``. It also gives the certificate files you placed owner ``root:wazuh-manager`` and mode ``0640`` before its credential check runs.

   The Wazuh manager also needs the Wazuh indexer password ``WAZUH_INDEXER_MANAGER_PASSWORD`` in ``/etc/wazuh-manager/local.env``. Place it with the Wazuh manager API passwords before you install the package, as described in :ref:`Add a Wazuh manager node to distributed deployments <wazuh_manager_cluster_add_a_wazuh_manager_node_to_distributed_deployments>`. Without it, the Wazuh manager doesn't start, and its journal shows ``MISSING WAZUH_INDEXER_MANAGER_PASSWORD``.

#. Check that the agent listener certificate of each node names the addresses the agents dial:

   .. code-block:: console

      # openssl x509 -in /etc/wazuh-manager/certs/remoted.pem -noout -ext subjectAltName

#. Check that the agent listener certificate chains to the root CA on the node:

   .. code-block:: console

      # openssl verify -CAfile /etc/wazuh-manager/certs/root-ca.pem /etc/wazuh-manager/certs/remoted.pem

   -  The output ends in ``OK``.

For the complete procedure to add a node with these files, see :ref:`Adding Wazuh manager nodes <wazuh_manager_cluster_adding_wazuh_manager_nodes>`.

.. _wazuh_manager_cluster_missing_root_ca:

Missing root CA
---------------

Every node certificate on this page comes from the root CA of the deployment, which needs both ``root-ca.pem`` and its private key ``root-ca.key``. The key usually stays on one endpoint, so first find that endpoint.

.. list-table::
   :header-rows: 1
   :widths: 56 44

   * - **Situation**
     - **Section**
   * - The certificates tool stops with ``There is no valid root CA in …`` or ``The root CA in … has no private key (root-ca.key) …``.
     - :ref:`Find the root CA of the deployment <wazuh_manager_cluster_find_the_root_ca_of_the_deployment>`
   * - A new node was installed without the root CA and created its own CA.
     - :ref:`Fix a node that created its own CA <wazuh_manager_cluster_fix_a_node_that_created_its_own_ca>`

.. _wazuh_manager_cluster_find_the_root_ca_of_the_deployment:

Find the root CA of the deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The certificates tool signs only with a CA directory that holds both files. If a Wazuh manager node holds ``root-ca.pem`` without its key, the tool fails there. Run it where the key is, so the new certificates chain to the CA your agents already trust.

The following table lists where ``root-ca.key`` stays after each installation method.

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - **Deployment**
     - **Directory of root-ca.key**
   * - Distributed, installed with the :doc:`installation assistant </user-manual/reference/installation-utilities/installation-assistant>`
     - The ``wazuh-ca`` directory next to ``wazuh-install-|WAZUH_CURRENT|.sh``, on the endpoint where you ran ``--generate-config-files``. If ``WAZUH_CA_DIR`` was set, the directory it names.
   * - Distributed, installed step by step
     - ``/etc/wazuh-indexer/ca`` on the first Wazuh indexer node. If ``/etc/wazuh-manager/ca`` on the master node also holds ``root-ca.key``, that directory holds the CA of the agent listener and Wazuh manager API certificates.
   * - All-in-one
     - ``/etc/wazuh-manager/ca`` on the all-in-one endpoint. The Wazuh manager package created this CA.

Complete the first step on a Wazuh manager node and the rest on the endpoint that holds the key.

#. Print the fingerprint of the root CA that the Wazuh manager node trusts:

   .. code-block:: console

      # openssl x509 -noout -fingerprint -sha256 -in /etc/wazuh-manager/ca/root-ca.pem

#. Print the fingerprint of the candidate CA, and check that its key is beside it:

   .. code-block:: console

      # openssl x509 -noout -fingerprint -sha256 -in "<CA_DIRECTORY>/root-ca.pem"
      # ls -l "<CA_DIRECTORY>/root-ca.key"

   Replace ``<CA_DIRECTORY>`` with a directory from the table. The fingerprint must match the output of step 1.

#. **Optional**: If you run the certificates tool on another endpoint, copy both files there into a directory that only root can read:

   .. code-block:: console

      # install -d -m 0700 -o root -g root /root/wazuh-ca
      # install -m 0644 -o root -g root root-ca.pem /root/wazuh-ca/root-ca.pem
      # install -m 0400 -o root -g root root-ca.key /root/wazuh-ca/root-ca.key

   Run these commands in the directory that holds the copied files, and delete those files afterwards. Anyone who holds ``root-ca.key`` can issue certificates that your deployment trusts.

#. Issue the certificates as in steps 1 to 5 of :ref:`Issue the certificates for the new node <wazuh_manager_cluster_issue_the_certificates_for_the_new_node>`, with ``CA_DIR`` set to the root CA directory.

   The tool checks that ``root-ca.key`` matches ``root-ca.pem`` before it signs anything.

#. If you copied the root CA in step 3, remove the copy:

   .. code-block:: console

      # rm -rf /root/wazuh-ca

.. _wazuh_manager_cluster_fix_a_node_that_created_its_own_ca:

Fix a node that created its own CA
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When the Wazuh manager package finds no CA and no certificates at installation, it creates a CA for the node. The cluster connection doesn't use these certificates, so the node can still join the cluster. However, Wazuh agents that trust the root CA of the deployment reject its certificates. Replace its credentials before agents connect to it.

The installation output names the CA that the package created, for example ``resolve-credentials: CA CN=wazuh-manager-<HOSTNAME>,OU=Wazuh,O=Wazuh,L=California,C=US: minted``, where ``<HOSTNAME>`` is the host name of the node. The package doesn't create a CA in these other cases. It reports them instead:

-  **Node certificates without the CA**: The installation reports ``MISSING /etc/wazuh-manager/ca/root-ca.pem: stage the CA that issued the pairs``. Place ``root-ca.pem`` of the deployment in ``/etc/wazuh-manager/ca/``.
-  **CA certificate without its key, and no node certificates**: The installation prints ``The CA in /etc/wazuh-manager/ca was staged without its key, so no server certificate was issued here.`` Issue the node certificates where ``root-ca.key`` is. Then place them in ``/etc/wazuh-manager/certs/`` and start the Wazuh manager.

Check these prerequisites before you start:

-  A recently added node that serves no Wazuh agents yet, because the procedure also removes its Wazuh manager API database and keystore
-  The passwords of the deployment in ``/etc/wazuh-manager/local.env``, as the procedure for your deployment places them
-  The files of the deployment for this node, as the installation task of your procedure stages them

Complete these steps on the new node.

#. Check that the node created its own CA:

   .. code-block:: console

      # ls -a /etc/wazuh-manager/ca/

   The listing includes ``.wazuh-manager-bootstrap-ca``. This marker means that the node created the CA in that directory.

#. Stop the Wazuh manager:

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Remove the credentials that the package created:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --clear -H /var/wazuh-manager

   The command removes the CA that the node created, its agent listener and Wazuh manager API pairs, and ``/etc/wazuh-manager/certs/root-ca.pem``. It also removes the Wazuh manager API database, the keystore contents, and the contents of ``/etc/wazuh-manager/export/``. It keeps ``local.env`` and the Wazuh indexer files you placed. The output ends with ``resolve-credentials: cleared; the next --install resolves from nothing``.

#. Place the files of the deployment, as the installation task of your procedure describes.

   -  **All-in-one**: :ref:`Install the new Wazuh manager node <wazuh_manager_cluster_install_the_new_wazuh_manager_node>`
   -  **Distributed**: :ref:`Install the new Wazuh manager node <wazuh_manager_cluster_install_the_new_wazuh_manager_node_2>`

   Give each file in ``/etc/wazuh-manager/certs/`` owner ``root:wazuh-manager`` and mode ``0640``. The ``wazuh-manager`` group exists now.

#. Run the credential resolver in installation mode:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install -H /var/wazuh-manager

   This mode issues the missing pairs from the CA when its key is present, and validates the files you placed.

#. Check the credentials:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check -H /var/wazuh-manager

   The output ends with ``check: no problem found``.

#. Check that the agent listener certificate chains to the root CA of the deployment:

   .. code-block:: console

      # openssl verify -CAfile /etc/wazuh-manager/ca/root-ca.pem /etc/wazuh-manager/certs/remoted.pem

   The command prints ``/etc/wazuh-manager/certs/remoted.pem: OK``.

#. Configure the node as a worker and start it, as in :ref:`Configure the new node as a worker for all-in-one deployments <wazuh_manager_cluster_configure_the_new_node_as_a_worker>` or :ref:`for distributed deployments <wazuh_manager_cluster_configure_the_new_node_as_a_worker_2>`.

In an all-in-one deployment, remove ``/etc/wazuh-manager/ca/root-ca.key`` from the new node afterwards, as the :ref:`all-in-one procedure <wazuh_manager_cluster_add_a_wazuh_manager_node_to_all_in_one_deployments>` does.

.. _wazuh_manager_cluster_ca_rotation:

CA rotation
-----------

A CA rotation replaces the root CA that signs the agent listener certificates without disconnecting the Wazuh agents. The Wazuh agents learn the new CA before any node presents a certificate from it. Run these steps in this order with the ``wazuh-manager-certs`` tool.

Before you start, create the new CA in a new directory that only root can read, for example ``/root/new-ca``. Run the certificates tool on the endpoint where you issue certificates. The tool reads ``/usr/share/wazuh-indexer/tools/config.yml`` and stops at the first placeholder address in it, even with ``-ca``. If the file still holds placeholders, such as ``<indexer-node-ip>``, first edit it as in step 1 of :ref:`Generate the Wazuh manager certificates <wazuh_manager_cluster_generate_the_wazuh_manager_certificates>`. Then run these commands:

.. code-block:: console

   # WAZUH_CA_DIR=/root/new-ca bash /usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh -ca
   # rm -rf /usr/share/wazuh-indexer/tools/wazuh-certificates

The new CA is ``/root/new-ca/root-ca.pem``, and its key is ``/root/new-ca/root-ca.key``. The second command removes the output directory of the tool, because the next run of the tool stops while that directory exists. Use ``/root/new-ca/root-ca.pem`` as ``<NEW_CA_FILE>`` in step 1.

#. On the master node, add the new CA to the CA bundle that the Wazuh agents download:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-certs add <NEW_CA_FILE>

   The bundle then holds both CAs, and the old CA still signs every certificate the nodes present. On a deployment that never published a bundle, ``wazuh-manager-certs check`` reports it as unpublished and exits with 1 until this step. That's expected.

#. On each worker node, download the bundle from the master node:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-certs --from-master

#. Wait until the Wazuh agents download the new bundle. Wait longer than the longest time one of your Wazuh agents stays disconnected, such as a laptop switched off for a weekend. A Wazuh agent that misses the new CA can't verify the nodes after the next step. To confirm that a Wazuh agent has the new bundle, look for ``CA bundle: trust store replaced at publication <GENERATION>`` in ``/var/ossec/logs/ossec.log`` on the agent. ``<GENERATION>`` is the number that step 1 prints.

   Before step 4, make the load balancer and the Wazuh dashboard trust both CAs. Otherwise they reject each node as soon as it presents a certificate from the new CA. A load balancer in TLS passthrough needs no change. Copy ``/root/new-ca/root-ca.pem`` to each of these endpoints as ``new-ca.pem``, and run the commands in the directory that holds it.

   On an NGINX load balancer that terminates TLS:

   .. code-block:: console

      # cat /etc/nginx/certs/root-ca.pem new-ca.pem > both-ca.pem
      # install -m 0644 both-ca.pem /etc/nginx/certs/root-ca.pem
      # rm -f both-ca.pem
      # nginx -t && systemctl reload nginx

   On an HAProxy load balancer that terminates TLS:

   .. code-block:: console

      # cat /etc/haproxy/certs/root-ca.pem new-ca.pem > both-ca.pem
      # install -m 0644 both-ca.pem /etc/haproxy/certs/root-ca.pem
      # rm -f both-ca.pem
      # haproxy -c -f /etc/haproxy/haproxy.cfg && systemctl reload haproxy

   On a Wazuh dashboard endpoint that doesn't run a Wazuh manager node:

   .. code-block:: console

      # cat /etc/wazuh-dashboard/certs/manager-ca.pem new-ca.pem > both-ca.pem
      # install -m 0640 -o root -g wazuh-dashboard both-ca.pem /etc/wazuh-dashboard/certs/manager-ca.pem
      # rm -f both-ca.pem
      # systemctl restart wazuh-dashboard

   Each file then holds both CAs, so the load balancer and the Wazuh dashboard accept every node before, during, and after step 4. When the Wazuh dashboard runs on a Wazuh manager node, skip its commands. At every start, it copies the CA of that node from ``/etc/wazuh-manager/export/ca.pem``. Instead, restart it with ``systemctl restart wazuh-dashboard`` after step 4 is done on that node and on the master node.

#. On every node, put the new CA and the new certificate pairs in place, then restart the node. Issue the agent listener and Wazuh manager API pairs of every node from the new CA, as in :ref:`Generate the Wazuh manager certificates <wazuh_manager_cluster_generate_the_wazuh_manager_certificates>`, with ``WAZUH_CA_DIR`` set to the directory of the new CA. If the Wazuh agents connect through a load balancer, keep its address in the agent listener pairs, for example with ``--agent-san``, as in :ref:`Certificates for a load-balanced cluster <wazuh_manager_cluster_certificates_for_a_load_balanced_cluster>`. Copy ``root-ca.pem`` and the four files of each node to that node, and run these commands in the directory that holds them:

   .. code-block:: console

      # install -m 0644 -o root -g root root-ca.pem /etc/wazuh-manager/ca/root-ca.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted.pem /etc/wazuh-manager/certs/remoted.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-remoted-key.pem /etc/wazuh-manager/certs/remoted-key.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid.pem /etc/wazuh-manager/certs/apid.pem
      # install -m 0640 -o root -g wazuh-manager <NODE_NAME>-apid-key.pem /etc/wazuh-manager/certs/apid-key.pem
      # /var/wazuh-manager/bin/wazuh-manager-control check && systemctl restart wazuh-manager

   On a node whose ``/etc/wazuh-manager/ca/`` holds ``root-ca.key``, such as an all-in-one node, also replace the key with the key of the new CA before you run the last command, which fails while the old key is in place: ``install -m 0400 -o root -g root <NEW_CA_DIRECTORY>/root-ca.key /etc/wazuh-manager/ca/root-ca.key``. An old key beside the new CA stops the Wazuh manager. Don't overwrite ``/etc/wazuh-manager/certs/root-ca.pem`` or ``indexer-ca.pem``. The first is the CA bundle that ``wazuh-manager-certs`` maintains, and the second is the CA of the Wazuh indexer. On such a node, also remove the marker that says the node created its own CA: ``rm -f /etc/wazuh-manager/ca/.wazuh-manager-bootstrap-ca``. Otherwise ``wazuh-manager-resolve-credentials --clear`` deletes the new CA and its key.

   If your load balancer terminates TLS, issue its certificate from the new CA after step 4 is done on every node, and before step 5. Run the certificates tool with ``-lb`` and ``WAZUH_CA_DIR`` set to the directory of the new CA, as in :ref:`Certificates for a load-balanced cluster <wazuh_manager_cluster_certificates_for_a_load_balanced_cluster>`. Then install the files as in :ref:`Configure NGINX <wazuh_manager_cluster_configure_nginx>` or :ref:`Configure HAProxy <wazuh_manager_cluster_configure_haproxy>`, with ``root-ca.pem`` from the new CA, and reload the load balancer. After step 5, the Wazuh agents don't trust a load balancer certificate from the old CA.

#. After step 4 is done on every node, remove the old CA on the master node:

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-certs remove <OLD_CA_IDENTITY>

   To find ``<OLD_CA_IDENTITY>``, run ``/var/wazuh-manager/bin/wazuh-manager-certs inspect``. Then run step 2 again on each worker node. After that, on a Wazuh dashboard endpoint that doesn't run a Wazuh manager node, you can also replace ``/etc/wazuh-dashboard/certs/manager-ca.pem`` with ``/etc/wazuh-manager/export/ca.pem`` of the master node, which holds the new CA after step 4.

An enrollment token carries a pin of the CA it was minted under. After step 4, a Wazuh agent that enrolls, or runs ``wazuh-agent-auth --certs-only``, with a token minted before step 4 installs the old CA as its only trust anchor, and then can't verify the nodes. After step 5, ``wazuh-agent-auth`` refuses an old token with a ``pin_mismatch`` error instead, and changes nothing on the Wazuh agent. After step 4, mint new tokens on the master node, and revoke the old ones. To list the tokens with their IDs, run ``/var/wazuh-manager/bin/wazuh-manager-authd --list-enrollment-tokens``. To revoke one, run ``/var/wazuh-manager/bin/wazuh-manager-authd --revoke-enrollment-token <TOKEN_ID>``. To repair a Wazuh agent that used an old token, run ``wazuh-agent-auth --certs-only`` with a new token, as in :ref:`Move an enrolled Wazuh agent <wazuh_manager_cluster_move_an_enrolled_wazuh_agent>`.
