.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh indexer is a highly scalable full-text search engine. Install it in a single-node or multi-node configuration.

Installing the Wazuh indexer step-by-step
=========================================

Before you start, choose a name and an IP address for every Wazuh indexer, manager, and dashboard node. You create the certificates and passwords for all nodes on the first Wazuh indexer node. Then you copy one archive to each of the other nodes.

For an all-in-one deployment, see :ref:`All-in-one deployment <wazuh_indexer_all_in_one_deployment>` before you start.

The installation process is divided into four stages:

#. `Wazuh indexer nodes installation`_
#. `Certificate creation on the first Wazuh indexer node <Certificate creation_>`_
#. `Wazuh indexer nodes configuration`_
#. `Cluster initialization`_

.. note::

   Run every command on these pages in a root shell, for example ``sudo -i``, and from the same working directory, for example ``/root``. Paste the ``wazuh_generate_password`` function and the command after it into the same shell.

Wazuh indexer nodes installation
--------------------------------

Run this stage on every Wazuh indexer node. Install the package only on the first node at this stage, as it generates the certificates and passwords for the entire deployment. Install the package on the remaining nodes later, in :ref:`Deploying certificates <wazuh_indexer_deploying_certificates>`, after you place the root CA and the passwords. A node that installs the package with nothing placed creates its own root CA and passwords. Its certificate then does not chain to the cluster's root CA, and placing files afterwards does not reconfigure it.

Installing package dependencies
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Install the following packages if they are missing:

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            # apt-get update && apt-get install -y iproute2 openssl passwd gnupg apt-transport-https curl

      .. group-tab:: Yum

         .. code-block:: console

            # yum install -y iproute openssl shadow-utils

      .. group-tab:: DNF

         .. code-block:: console

            # dnf install -y iproute openssl shadow-utils

Adding the Wazuh repository
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run the following command to import the GPG key and add the Wazuh repository. On APT, the command also updates the package information.

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # curl -fsS |WAZUH_GPG_KEY_URL| | gpg --no-default-keyring --keyring gnupg-ring:/usr/share/keyrings/wazuh.gpg --import && \
           chmod 644 /usr/share/keyrings/wazuh.gpg && \
           echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] |WAZUH_PACKAGES_URL|/5.x/apt/ |WAZUH_APT_SUITE| main" | tee /etc/apt/sources.list.d/wazuh.list && \
           apt-get update

   .. group-tab:: Yum

      .. code-block:: console

         # rpm --import |WAZUH_GPG_KEY_URL| && \
           echo -e '[wazuh]\ngpgcheck=1\ngpgkey=|WAZUH_GPG_KEY_URL|\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=|WAZUH_PACKAGES_URL|/5.x/yum/\nprotect=1' | tee /etc/yum.repos.d/wazuh.repo

   .. group-tab:: DNF

      .. code-block:: console

         # rpm --import |WAZUH_GPG_KEY_URL| && \
           echo -e '[wazuh]\ngpgcheck=1\ngpgkey=|WAZUH_GPG_KEY_URL|\nenabled=1\nname=EL-$releasever - Wazuh\nbaseurl=|WAZUH_PACKAGES_URL|/5.x/yum/\npriority=1' | tee /etc/yum.repos.d/wazuh.repo

.. _wazuh_indexer_creating_passwords:

Creating the passwords
^^^^^^^^^^^^^^^^^^^^^^

On the **first Wazuh indexer node** only, create the five deployment passwords before installing the package. The Wazuh indexer uses three of these passwords instead of generating its own. In the next stage, all five passwords are packaged into ``wazuh-certificates.tar`` for use on the other nodes.

#. Create the five passwords in ``credentials.env``, in your working directory. A password must be 12 to 64 characters long and use only ``A-Z a-z 0-9 . , _ + : @ % ^ = ~ -``. It must contain at least one uppercase letter, one lowercase letter, one digit, and one symbol. You can choose them yourself, or run the following command to generate them with this function:

   .. code-block:: bash

      wazuh_generate_password() {
          local password
          while :; do
              password=$(LC_ALL=C tr -dc 'A-Za-z0-9.,_+:@%^=~-' < /dev/urandom | head -c 32)
              [[ $password =~ [A-Z] && $password =~ [a-z] && $password =~ [0-9] && $password =~ [.,_+:@%^=~-] ]] && break
          done
          printf '%s\n' "$password"
      }

   .. code-block:: console

      # install -m 0600 /dev/null credentials.env
      # cat > credentials.env <<EOF
      WAZUH_INDEXER_ADMIN_PASSWORD="$(wazuh_generate_password)"
      WAZUH_INDEXER_KIBANASERVER_PASSWORD="$(wazuh_generate_password)"
      WAZUH_INDEXER_MANAGER_PASSWORD="$(wazuh_generate_password)"
      WAZUH_MANAGER_API_PASSWORD="$(wazuh_generate_password)"
      WAZUH_MANAGER_WUI_PASSWORD="$(wazuh_generate_password)"
      EOF

   ``credentials.env`` holds the passwords of the five default users. You log in to the Wazuh dashboard as ``admin`` with ``WAZUH_INDEXER_ADMIN_PASSWORD``. Learn what each user is for in :doc:`Password management </user-manual/user-administration/password-management>`. To check the file, run ``grep -c '=""$' credentials.env``. It prints ``0`` when all five passwords are set. If it prints another number, paste the ``wazuh_generate_password`` function into this shell and run the two commands again.

#. Copy the Wazuh indexer passwords from ``credentials.env`` to ``/etc/wazuh-indexer/local.env`` on this node. The following commands create the directory and file with the required permissions, then copy only the Wazuh indexer credentials:

   .. code-block:: console

      # install -d -m 0750 /etc/wazuh-indexer
      # install -m 0600 /dev/null /etc/wazuh-indexer/local.env
      # grep '^WAZUH_INDEXER_' credentials.env > /etc/wazuh-indexer/local.env

.. important::

   Keep ``credentials.env`` in the working directory until the installation is finished. It is the only file that holds all five passwords.

.. _wazuh_indexer_installing_package:

Installing the Wazuh indexer
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. On the first Wazuh indexer node, install the Wazuh indexer package:

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            # apt-get -y install wazuh-indexer|WAZUH_INDEXER_DEB_PKG_INSTALL|

      .. group-tab:: Yum

         .. code-block:: console

            # yum -y install wazuh-indexer|WAZUH_INDEXER_RPM_PKG_INSTALL|

      .. group-tab:: DNF

         .. code-block:: console

            # dnf -y install wazuh-indexer|WAZUH_INDEXER_RPM_PKG_INSTALL|

   .. raw:: html

      <details>
      <summary><b>Checking which release candidate the repository holds</b></summary>

   To check which release candidate the repository holds before you install, read the file name with ``apt-cache show wazuh-indexer | grep Filename`` on APT, ``repoquery --location wazuh-indexer`` on Yum (from the ``yum-utils`` package), or ``dnf repoquery --location wazuh-indexer`` on DNF.

   .. raw:: html

      </details>

Checking the passwords
^^^^^^^^^^^^^^^^^^^^^^

On the first Wazuh indexer node, the package uses the three passwords created in :ref:`Creating the passwords <wazuh_indexer_creating_passwords>` instead of generating new ones. The package publishes the passwords of its three users in ``/etc/wazuh-indexer/export/credentials.env``, readable by ``root`` only. Run the following command to verify that each variable contains the value you created. The output shows three lines, one per variable.

.. code-block:: console

   # grep '^WAZUH_INDEXER_' /etc/wazuh-indexer/export/credentials.env | sort -u

To change a password after installation, see the :doc:`password management </user-manual/user-administration/password-management>` documentation.

.. _certificates_creation:

Certificate creation
--------------------

The Wazuh indexer package issues its own certificates from a root certificate authority (CA) it creates in ``/etc/wazuh-indexer/ca``, and ships the certificates tool in ``/usr/share/wazuh-indexer/tools/``.

Run this stage once, on the first Wazuh indexer node, after its package is installed. It creates the certificates of every node and packs them, with the passwords every node needs, into ``wazuh-certificates.tar``.

All-in-one installation: skip this stage, :ref:`Deploying certificates <wazuh_indexer_deploying_certificates>`, and step 1 of :ref:`Configuring the Wazuh indexer <wazuh_indexer_configuring>`. Go to step 2 of :ref:`Configuring the Wazuh indexer <wazuh_indexer_configuring>`, the heap size. The Wazuh indexer package already issued its certificates.

.. _wazuh_indexer_generating_certificates:

Generating the SSL certificates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Edit ``/usr/share/wazuh-indexer/tools/config.yml`` and replace the node names and IP values with the corresponding names and IP addresses. Do this for all Wazuh indexer and Wazuh manager nodes. A Wazuh dashboard entry is optional, because the step-by-step Wazuh dashboard package issues its own certificate. Add as many node fields as needed. If there is more than one Wazuh manager node, each one must have a ``node_type``:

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

   .. raw:: html

      <details>
      <summary><b>Other setups: manager cluster, several addresses or a DNS name, TLS proxy</b></summary>

   **Wazuh manager cluster**

   For a Wazuh manager cluster, uncomment ``node_type`` in every manager entry. Set ``master`` on one node and ``worker`` on all others. For a single Wazuh manager, leave ``node_type`` commented. When two components share a host, give both entries that host's IP address.

   Each node needs an ``ip``, a ``dns``, or both, and each accepts a list. The node's certificate includes its name and every ``ip`` and ``dns`` value. In the step-by-step installation, Wazuh manager and Wazuh dashboard nodes use none of the certificates created for them, because each package issues its own. If a node has only a ``dns`` name, use that name wherever these sections ask for its address, for example ``network.host``.

   The shipped file also has commented examples for a node with several addresses and for a TLS-terminating load balancer. For more about certificates, see :ref:`Certificates deployment <wazuh_indexer_cluster_certificates_deployment>`.

   In the step-by-step installation, ignore the ``--agent-san`` comment: the Wazuh manager package issues its agent listener certificate. Add a passthrough load balancer's address with ``WAZUH_MANAGER_REMOTED_CERT_SANS`` when you install each Wazuh manager node, as described in :ref:`Deploying certificates and passwords <wazuh_manager_deploying_certificates>`.

   .. raw:: html

      </details>

   Run the tool to create the certificates. ``WAZUH_CA_DIR`` makes it sign them with the root CA that the package created in ``/etc/wazuh-indexer/ca``. Without it, the tool creates a second root CA, which the Wazuh manager and Wazuh dashboard don't trust. The tool writes the certificates to ``wazuh-certificates/``, beside it:

   .. code-block:: console

      # WAZUH_CA_DIR=/etc/wazuh-indexer/ca bash /usr/share/wazuh-indexer/tools/wazuh-certs-tool.sh -A

   .. note::

      The root CA private key, ``root-ca.key``, stays in ``/etc/wazuh-indexer/ca`` on this node and is not in ``wazuh-certificates.tar``. Back up ``/etc/wazuh-indexer/ca``: you need it to add nodes or renew certificates.

Adding the passwords
^^^^^^^^^^^^^^^^^^^^

#. Add the five passwords from :ref:`Creating the passwords <wazuh_indexer_creating_passwords>` to the certificates. Each Wazuh manager node reads its Wazuh indexer password and two Wazuh manager API passwords from ``/etc/wazuh-manager/local.env``. You write that file in :ref:`Deploying certificates and passwords <wazuh_manager_deploying_certificates>`. Each Wazuh dashboard node takes ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` and ``WAZUH_MANAGER_WUI_PASSWORD`` from the same archive:

   .. code-block:: console

      # install -m 0600 credentials.env /usr/share/wazuh-indexer/tools/wazuh-certificates/credentials.env

.. _wazuh_indexer_packing_copying_archive:

Packing and copying the archive
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Compress all the necessary files and make the archive readable by ``root`` only:

   .. code-block:: console

      # tar -cvf ./wazuh-certificates.tar -C /usr/share/wazuh-indexer/tools/wazuh-certificates/ .
      # chmod 600 ./wazuh-certificates.tar
      # rm -rf /usr/share/wazuh-indexer/tools/wazuh-certificates

#. Copy ``wazuh-certificates.tar`` to the working directory of each remaining Wazuh indexer, manager, and dashboard node. Transfer it as ``root``, or stage it as your login user with permissions set to ``0600`` and remove it after use. For example, to copy it with ``scp``, run the following commands on this node. Replace ``<USER>`` with a login user on this node, ``<REMOTE_USER>`` with one on the other node, and ``<NODE_IP>`` with the other node's IP address. ``<USER>`` must be able to sign in to the other node over SSH as ``<REMOTE_USER>``. The first connection asks you to confirm the host key.

   .. code-block:: console

      # install -m 0600 -o <USER> ./wazuh-certificates.tar /home/<USER>/
      # sudo -u <USER> scp /home/<USER>/wazuh-certificates.tar <REMOTE_USER>@<NODE_IP>:
      # rm -f /home/<USER>/wazuh-certificates.tar

   Then run the following command on the other node, from its working directory:

   .. code-block:: console

      # install -m 0600 /home/<REMOTE_USER>/wazuh-certificates.tar ./ && rm -f /home/<REMOTE_USER>/wazuh-certificates.tar

.. important::

   The ``wazuh-certificates.tar`` holds the private key of every node, ``admin-key.pem`` included, and all five passwords of the deployment. Each node extracts only what it needs. Remove the archive from every node once that node is installed, as each section describes.

.. note::

   If the nodes cannot sign in to each other, replace the ``scp`` line with the following command. Run it on a workstation that can sign in to both nodes, before you run the ``rm`` line. Replace ``<FIRST_NODE_IP>`` with this node's IP address.

   .. code-block:: console

      $ scp -3 <USER>@<FIRST_NODE_IP>:/home/<USER>/wazuh-certificates.tar <REMOTE_USER>@<NODE_IP>:

Wazuh indexer nodes configuration
---------------------------------

Follow these steps on every Wazuh indexer node. All-in-one installation: skip :ref:`Deploying certificates <wazuh_indexer_deploying_certificates>` and go to step 2 of :ref:`Configuring the Wazuh indexer <wazuh_indexer_configuring>`, the heap size.

.. _wazuh_indexer_deploying_certificates:

Deploying certificates
^^^^^^^^^^^^^^^^^^^^^^

#. Run the following commands in the directory that holds ``wazuh-certificates.tar``. Replace ``<INDEXER_NODE_NAME>`` with this node's name in ``config.yml``. For example, ``indexer`` on the first node and ``indexer-2`` on the second node:

   .. code-block:: console

      # NODE_NAME=<INDEXER_NODE_NAME>
      # umask 022
      # mkdir wazuh-certificates
      # tar -xf wazuh-certificates.tar -C wazuh-certificates

#. On every Wazuh indexer node **except the first**, place the passwords and the root CA certificate of the deployment. The first node already has both, and its ``/etc/wazuh-indexer/ca`` also holds the root CA private key, which must stay there:

   .. code-block:: console

      # install -d -m 0750 /etc/wazuh-indexer /etc/wazuh-indexer/ca
      # install -m 0644 wazuh-certificates/root-ca.pem /etc/wazuh-indexer/ca/root-ca.pem
      # install -m 0600 /dev/null /etc/wazuh-indexer/local.env
      # grep '^WAZUH_INDEXER_' wazuh-certificates/credentials.env > /etc/wazuh-indexer/local.env

#. Place this node's certificates using the filenames expected by the package. On the first node, they replace the certificates that the package created:

   .. code-block:: console

      # install -d -m 0750 /etc/wazuh-indexer
      # install -d -m 0750 /etc/wazuh-indexer/certs
      # install -m 0400 wazuh-certificates/$NODE_NAME.pem /etc/wazuh-indexer/certs/indexer.pem
      # install -m 0400 wazuh-certificates/$NODE_NAME-key.pem /etc/wazuh-indexer/certs/indexer-key.pem
      # install -m 0400 wazuh-certificates/admin.pem /etc/wazuh-indexer/certs/admin.pem
      # install -m 0400 wazuh-certificates/admin-key.pem /etc/wazuh-indexer/certs/admin-key.pem
      # rm -rf wazuh-certificates

   On the first node, give the certificates the owners and modes the package uses. The directory must stay owned by ``root``, or the Wazuh indexer refuses to start with ``UNSAFE /etc/wazuh-indexer/certs``. On the other nodes, the package does this when you install it in step 4.

   .. code-block:: console

      # chown root:wazuh-indexer /etc/wazuh-indexer/certs && chmod 0750 /etc/wazuh-indexer/certs
      # chown root:wazuh-indexer /etc/wazuh-indexer/certs/indexer.pem /etc/wazuh-indexer/certs/indexer-key.pem
      # chmod 0640 /etc/wazuh-indexer/certs/indexer.pem /etc/wazuh-indexer/certs/indexer-key.pem
      # chown root:root /etc/wazuh-indexer/certs/admin.pem /etc/wazuh-indexer/certs/admin-key.pem
      # chmod 0600 /etc/wazuh-indexer/certs/admin.pem /etc/wazuh-indexer/certs/admin-key.pem

   The certificates tool issues each certificate with the node name from ``config.yml`` as CN. Run the following command to display the certificate subject in the format that ``plugins.security.nodes_dn`` expects:

   .. code-block:: console

      # openssl x509 -noout -subject -nameopt RFC2253 -in /etc/wazuh-indexer/certs/indexer.pem

#. On every Wazuh indexer node **except the first**, install the Wazuh indexer package now. The first node already has it from :ref:`Installing the Wazuh indexer <wazuh_indexer_installing_package>`. The package uses the passwords and certificates you placed and generates nothing. It gives the certificates to the ``wazuh-indexer`` group and keeps the admin certificate pair owned by ``root``.

   .. tabs::

      .. group-tab:: APT

         .. code-block:: console

            # apt-get -y install wazuh-indexer|WAZUH_INDEXER_DEB_PKG_INSTALL|

      .. group-tab:: Yum

         .. code-block:: console

            # yum -y install wazuh-indexer|WAZUH_INDEXER_RPM_PKG_INSTALL|

      .. group-tab:: DNF

         .. code-block:: console

            # dnf -y install wazuh-indexer|WAZUH_INDEXER_RPM_PKG_INSTALL|

#. **Recommended action**: If no other Wazuh components will be installed on this node and the installation didn't end with ``The indexer is installed but not configured``, run the following command to remove the ``wazuh-certificates.tar`` file.

   .. code-block:: console

      # rm -f ./wazuh-certificates.tar

.. _wazuh_indexer_configuring:

Configuring the Wazuh indexer
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. Edit ``/etc/wazuh-indexer/opensearch.yml`` and replace the following values:

   The package ships a working single-node configuration: one node named ``node-1``, listening on all interfaces.

   -  All-in-one installation: leave ``opensearch.yml`` as the package wrote it and go to step 2.
   -  Any deployment that created its certificates with ``config.yml``, including a single Wazuh indexer node with the Wazuh manager and Wazuh dashboard on other hosts: set the values below on every node, with the names and addresses in ``config.yml``. On a single Wazuh indexer node, leave ``discovery.seed_hosts`` commented.

   #. ``network.host``: Sets the address of this node for both HTTP and transport traffic. Accepts an IP address or a hostname. Use the same node address set in ``config.yml`` to create the SSL certificates.

   #. ``node.name``: Name of the Wazuh indexer node as defined in the ``config.yml`` file. For example, ``indexer``. The package sets ``node-1`` on every node, so change it on every node to that node's name in ``config.yml``. List the same names in ``cluster.initial_cluster_manager_nodes``.

   #. ``cluster.initial_cluster_manager_nodes``: List of the names of the master-eligible nodes. Use names defined in the ``config.yml`` file, for example, ``indexer``. For a multi-node cluster, uncomment the ``node-2`` and ``node-3`` lines, change the names, or add more lines, according to your ``config.yml`` definitions. For high availability, use at least three master-eligible nodes. With two, the cluster can stop when one of them stops.

      .. code-block:: yaml
         :emphasize-lines: 2

         cluster.initial_cluster_manager_nodes:
         - "indexer"
         #- "node-2"
         #- "node-3"

   #. ``discovery.seed_hosts``: List of the addresses of the master-eligible nodes. Each element can be either an IP address or a hostname. With a single Wazuh indexer node, leave this setting commented. For a multi-node cluster, uncomment this setting and set the addresses of each master-eligible node.

      .. code-block:: yaml

         discovery.seed_hosts:
         #  - "<WAZUH_INDEXER_1_ADDRESS>"
         #  - "<WAZUH_INDEXER_2_ADDRESS>"
         #  - "<WAZUH_INDEXER_3_ADDRESS>"

   #. ``plugins.security.nodes_dn``: the Distinguished Names (DNs) of the certificates of all Wazuh indexer nodes. In a multi-node cluster, each node knows only its own DN. On every node, list one line per Wazuh indexer node in ``config.yml``. On the first node, also replace the line with the host name that the package wrote. Each entry is ``C=US,L=California,O=Wazuh,OU=Wazuh,CN=`` followed by the node's name in ``config.yml``. Keep the fields in this order, because the Security plugin compares each entry as an exact string. The ``openssl`` command in :ref:`Deploying certificates <wazuh_indexer_deploying_certificates>` prints this node's subject in that form, so you can check it:

      .. code-block:: yaml
         :emphasize-lines: 2-3

         plugins.security.nodes_dn:
         - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=<NODE_1_NAME>"
         - "C=US,L=California,O=Wazuh,OU=Wazuh,CN=<NODE_2_NAME>"

#. Set the heap size in ``/etc/wazuh-indexer/jvm.options`` before you start the service. The package default is 1 GB. With 1 GB, the Wazuh dashboard can fail its first start with ``circuit_breaking_exception``. Use half of the system RAM when the Wazuh indexer runs alone on the host. Use a quarter when the Wazuh manager or Wazuh dashboard also runs there. For example, use ``-Xms4g`` and ``-Xmx4g`` on a dedicated node with 8 GB of RAM or a shared host with 16 GB. On an all-in-one host with 8 GB, use ``-Xms2g`` and ``-Xmx2g``. For a size that is not a whole number of gigabytes, use megabytes, for example ``1536m``. Replace ``<HEAP>`` with the size only, for example ``4g`` or ``1536m``, and run the following command. It sets both ``-Xms`` and ``-Xmx``:

   .. code-block:: console

      # sed -i -E 's/^-Xm([sx]).*/-Xm\1<HEAP>/' /etc/wazuh-indexer/jvm.options

   .. note::

      To prevent performance degradation due to JVM heap resizing at runtime, the minimum (Xms) and maximum (Xmx) size values must be the same.

Starting the service
^^^^^^^^^^^^^^^^^^^^

#. Enable and start the Wazuh indexer service. The package neither enables nor starts it, and it has already reloaded systemd:

   .. tabs::

      .. group-tab:: Systemd

         .. code-block:: console

            # systemctl enable --now wazuh-indexer

   .. raw:: html

      <details>
      <summary><b id="troubleshooting-wazuh-indexer-installation-and-startup">If the Wazuh indexer doesn't start</b></summary>

   Before starting, the Wazuh indexer validates its passwords, certificates, file ownership, and permissions. If a check fails, the service does not start. The journal records one line per problem, prefixed with ``MISSING``, ``INVALID``, or ``UNSAFE``.

   Run the following command to review the reported problems:

   .. code-block:: console

      # journalctl -u wazuh-indexer --no-pager | grep -E 'MISSING|INVALID|UNSAFE|resolve-credentials'

   To check files, ownership, and permissions without starting the service, run:

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/resolve-credentials.sh --check

   This command does not report a missing root CA certificate or a password rejected by the password policy. The installation output and service startup journal report these problems instead.

   **The indexer is installed but not configured**

   If the installation ends with the message ``The indexer is installed but not configured``, the package installation has completed successfully, but the node is not configured and the service does not start.

   Review the ``resolve-credentials`` messages preceding this message to identify the problem.

   **Missing root CA certificate**

   A common cause is a node whose certificate pair is staged in ``/etc/wazuh-indexer/certs``, but the root CA certificate that issued it is missing. The installation looks for the CA certificate only in ``/etc/wazuh-indexer/``. For example, a CA certificate left in ``/etc/wazuh`` is not found.

   The installation output identifies this problem with a message similar to:

   .. code-block:: console

      # resolve-credentials: a certificate pair is staged in /etc/wazuh-indexer/certs, but no CA certificate to verify it

   To resolve it, extract the root CA certificate from ``wazuh-certificates.tar`` into the same directory as the certificate pair. Run the following commands from the directory containing the ``wazuh-certificates.tar`` archive:

   .. code-block:: console

      # tar -xf ./wazuh-certificates.tar -C /etc/wazuh-indexer/certs/ ./root-ca.pem
      # chown root:wazuh-indexer /etc/wazuh-indexer/certs/root-ca.pem
      # chmod 640 /etc/wazuh-indexer/certs/root-ca.pem

   If you already removed the archive, copy it again from the first Wazuh indexer node as described in :ref:`Packing and copying the archive <wazuh_indexer_packing_copying_archive>`.

   Then start the service with the following command.

   .. code-block:: console

      # systemctl enable --now wazuh-indexer

   After the service starts, run the security initialization script once from one Wazuh indexer node:

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh

   In a multi-node cluster, ensure ``plugins.security.nodes_dn`` contains the DN of every Wazuh indexer node, as described in :ref:`Configuring the Wazuh indexer <wazuh_indexer_configuring>`. The startup process populates this setting with the current node's DN if it is empty. Add the DNs of the remaining nodes as required. Otherwise, those nodes cannot join the cluster.

   **Other configuration failures**

   If the certificates are resolved but another value fails validation, correct the reported value before starting the service.

   For example, the following message indicates that the password configured in ``/etc/wazuh-indexer/local.env`` does not meet the password policy:

   .. code-block:: console

      # resolve-credentials: WAZUH_INDEXER_ADMIN_PASSWORD was rejected by the password policy

   Update the password in ``/etc/wazuh-indexer/local.env`` to meet the password policy, then start the service with the following command.

   .. code-block:: console

      # systemctl enable --now wazuh-indexer

   .. raw:: html

      </details>

#. On every Wazuh indexer node **except the first**, check that the node doesn't hold a root CA private key. Only the first Wazuh indexer node must hold it, in ``/etc/wazuh-indexer/ca``:

   .. code-block:: console

      # ls -A /etc/wazuh-indexer/ca 2>/dev/null

   If the command lists ``root-ca.key``, remove the key. Never run this on the first Wazuh indexer node:

   .. code-block:: console

      # rm -f /etc/wazuh-indexer/ca/root-ca.key

Repeat this stage of the installation process for every Wazuh indexer node in your multi-node cluster. Then proceed with initializing your single-node or multi-node cluster in the next stage.

Cluster initialization
----------------------

The final stage of installing the Wazuh indexer single-node or multi-node cluster consists of running the security admin script.

.. note::

   You only have to initialize the cluster once. Don't run it on every node.

Before you initialize the cluster, check on every Wazuh indexer node that its certificate chains to the root CA of the deployment:

.. code-block:: console

   # openssl verify -CAfile /etc/wazuh-indexer/ca/root-ca.pem /etc/wazuh-indexer/certs/indexer.pem

The command prints ``/etc/wazuh-indexer/certs/indexer.pem: OK``. If it prints ``verification failed``, the certificate comes from another root CA. Create the certificates again as described in :ref:`Generating the SSL certificates <wazuh_indexer_generating_certificates>`.

#. Run the Wazuh indexer ``indexer-security-init.sh`` script on **any** Wazuh indexer node to load the new certificate information and start the single-node or multi-node cluster:

   .. code-block:: console

      # /usr/share/wazuh-indexer/bin/indexer-security-init.sh

   It loads the passwords in ``/etc/wazuh-indexer/export/credentials.env`` of the node where it runs. Any node works, because you placed the first node's passwords on the other nodes before installing them.

   The output includes the line ``Done with success``. Lines with ``java.nio.channels.ClosedSelectorException``, or a line ending in ``httpclient-dispatch-2 ERROR null``, can follow ``Done with success``. None of these lines means that the initialization failed.

Testing the cluster installation
--------------------------------

#. On the node where you ran ``indexer-security-init.sh``, run the following command to print the Wazuh indexer admin user password. Every Wazuh indexer node holds the same value.

   .. code-block:: console

      # grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

#. Run the following commands to confirm that the installation is successful. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the IP address of the Wazuh indexer. When prompted, enter the password that step 1 printed:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200

   The output is similar to the following. The ``build_type`` value is ``rpm`` or ``deb``, depending on the package.

   .. code-block:: none
      :class: output accordion-output

      {
        "name" : "indexer",
        "cluster_name" : "wazuh-cluster",
        "cluster_uuid" : "89AmEmB8QImyIJFFxkYaBQ",
        "version" : {
          "distribution" : "opensearch",
          "number" : "3.6.0",
          "build_type" : "rpm",
          "build_hash" : "1b0a897cd71105595b450b48b591581865f8b46b",
          "build_date" : "2026-10-01T01:51:00.589932681Z",
          "build_snapshot" : false,
          "lucene_version" : "10.4.0",
          "minimum_wire_compatibility_version" : "2.19.0",
          "minimum_index_compatibility_version" : "2.0.0"
        },
        "tagline" : "The OpenSearch Project: https://opensearch.org/"
      }

#. Run the following command to check if the cluster is working correctly. Replace ``<WAZUH_INDEXER_ADDRESS>`` with the IP address of the Wazuh indexer. When prompted, enter the password that step 1 printed:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200/_cat/nodes?v

   The command produces output similar to the following:

   .. code-block:: none
      :class: output

      ip             heap.percent ram.percent cpu load_1m load_5m load_15m node.role node.roles                                        cluster_manager name
      192.168.33.135           30          57  16    1.50    1.30     0.69 dimr      cluster_manager,data,ingest,remote_cluster_client *               indexer

   Run the following command to confirm that every node joined and that the cluster status is green:

   .. code-block:: console

      # curl --cacert /etc/wazuh-indexer/export/ca.pem -u admin https://<WAZUH_INDEXER_ADDRESS>:9200/_cluster/health?pretty

   The output shows ``"status" : "green"`` and ``number_of_nodes`` equal to your number of Wazuh indexer nodes. In the first minute after the initialization, the status can be yellow. If it is, wait a moment and run the command again.

Disable Wazuh updates
---------------------

After all Wazuh components on this host are installed, disable the Wazuh repository to prevent accidental upgrades. If you will also install another component on this host, do this after installing it:

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # sed -i "s/^deb /#deb /" /etc/apt/sources.list.d/wazuh.list
         # apt update

   .. group-tab:: Yum

      .. code-block:: console

         # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

   .. group-tab:: DNF

      .. code-block:: console

         # sed -i "s/^enabled=1/enabled=0/" /etc/yum.repos.d/wazuh.repo

Next steps
----------

Next, install the Wazuh manager, as described in :doc:`../wazuh-manager/step-by-step`.

To uninstall the Wazuh indexer, see :ref:`Uninstall the Wazuh indexer <uninstall_indexer>`.
