.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Check the requirements, open the network ports, and prepare the Wazuh 4.14 and Wazuh 5.0 hosts before you migrate to Wazuh 5.0 with the Wazuh migration tool.

Preparing for the migration
===========================

Before you migrate, check the requirements, open the network ports, and prepare the hosts.

Requirements
------------

Make sure your environment meets the following requirements:

-  **Wazuh 4.14 version:** Any Wazuh 4.14 version. Upgrade earlier versions to Wazuh 4.14 before the migration.
-  **Operating system:** The Wazuh 5.0 hosts run a supported operating system: Amazon Linux 2023, Ubuntu 24.04 or 26.04, or Red Hat Enterprise Linux 9 or 10.
-  **Software:** Bash, Python 3.8 or later, and ``gpg`` on the Wazuh 4.14 and Wazuh 5.0 hosts. If the default ``python3`` is earlier than 3.8, the migration tool uses another installed Python 3.8 to 3.13. If there's none, it uses the Python included with the Wazuh 4.14 manager.
-  **Permissions:** Root access on the Wazuh 4.14 and Wazuh 5.0 hosts.
-  **Installation files:** The ``wazuh-install-files.tar`` file that the Wazuh 4.14 installation assistant created. Deployments installed another way, for example with Ansible or from the Wazuh AMI, don't have it. The export then prompts for the Wazuh 4.14 passwords it can't read.
-  **Disk space:** The Wazuh 4.14 host needs free space of about the size of its alerts and archives, without replicas, plus 200 MB. The Wazuh 5.0 indexer nodes need room for the migrated alerts and archives. The import loads the alerts only if three times their uncompressed size is free.
-  **SSH access (distributed deployments only):** OpenSSH 7.6 or later on the Wazuh manager master node, and an SSH user and key that reach the other nodes. The migration tool uses the same SSH user, key, and port for every node. The user must exist on every node and be ``root`` or a user with passwordless ``sudo``.
-  **Remote agent upgrade:** The migration tool upgrades only the Wazuh agents that connect over TCP. Switch Wazuh agents that use UDP to TCP, or upgrade them with the Wazuh 5.0 agent package. See :ref:`Upgrading the Wazuh 4.14 agents to 5.0 <migration_guide_upgrading_the_wazuh_4_14_agents_to_5_0>`.

Network ports
-------------

Open the following ports on the Wazuh 5.0 manager nodes after the import. A load balancer, proxy, or firewall in front of the Wazuh manager nodes must forward the same ports.

+----------+--------------+------------------------------------------------+
| **Port** | **Protocol** | **Purpose**                                    |
+==========+==============+================================================+
| ``1514`` | TCP          | Connection of Wazuh 4.14 agents.               |
+----------+--------------+------------------------------------------------+
| ``1515`` | TCP          | Enrollment of Wazuh 4.14 agents.               |
+----------+--------------+------------------------------------------------+
| ``1517`` | TCP          | Connection and enrollment of Wazuh 5.0 agents. |
+----------+--------------+------------------------------------------------+

.. _migration_guide_preparing_the_hosts:

Preparing the hosts
-------------------

Perform the following steps:

#. Back up your Wazuh 4.14 deployment as described in the `Wazuh 4.14 backup guide <https://documentation.wazuh.com/4.14/migration-guide/creating/wazuh-central-components.html>`__.

#. Download the ``wazuh-migrate.sh`` tool and its checksum file to ``/root`` on the Wazuh 4.14 and Wazuh 5.0 hosts. On new hosts, do this on the Wazuh 5.0 host after you install Wazuh 5.0 in step 1 of the migration procedure. On a distributed deployment, download them to the Wazuh manager master node of each version. On the existing hosts, the Wazuh 4.14 host and the Wazuh 5.0 host are the same. On the Wazuh AMI or OVA, use ``/home/wazuh-user`` instead. See :ref:`Wazuh AMI and OVA deployments <migration_guide_wazuh_ami_and_ova_deployments>`.

   .. code-block:: console

      # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh
      # curl -sO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/checksums/wazuh/|WAZUH_CURRENT|/wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh.sha512

#. Check the migration tool against its checksum file before you run it in any way, including with ``--version``. If the output isn't ``wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh: OK``, don't run the file, and download both files again. A ``no properly formatted`` message means that the download saved an error page instead of the file:

   .. code-block:: console

      # echo "$(cut -d' ' -f1 wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh.sha512)  wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh" | sha512sum -c -

#. Rename the migration tool on the Wazuh 4.14 and 5.0 hosts, restrict it to the ``root`` user, and check that the file isn't damaged:

   .. code-block:: console

      # mv wazuh-migrate-|WAZUH_INSTALLER_VERSION|.sh wazuh-migrate.sh
      # chmod 700 wazuh-migrate.sh
      # ./wazuh-migrate.sh --self-test

   The output ends with ``self-test passed``. If the check fails, download the migration tool and its checksum file again.

#. If Wazuh 4.14 checks Wazuh agent certificates against a certificate authority (CA), copy the CA file to the same path on the Wazuh 5.0 manager before you run the import. The ``<auth><ssl_agent_ca>`` setting in the Wazuh manager configuration points to this file. The import keeps the setting but not the file.

#. Choose a passphrase of at least 12 characters for the export file. The migration tool encrypts the file with it, because the file holds your Wazuh agent keys and password hashes. Store the passphrase securely and away from the export file. Nobody can open the export file without it.

   .. note::

      The Wazuh |WAZUH_CURRENT| AMI and OVA enroll a Wazuh agent on their own Wazuh manager as ID 001 at first boot. If a migrated Wazuh agent needs that ID, the import removes the local Wazuh agent and registers your Wazuh agents. It then enrolls a new local Wazuh agent with the next free ID.
