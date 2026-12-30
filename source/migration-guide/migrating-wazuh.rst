.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Migrate an all-in-one or distributed Wazuh 4.14 deployment, including Wazuh AMI, OVA, and Ansible deployments, to Wazuh 5.0 with the Wazuh migration tool.

Migrating Wazuh
===============

Each deployment type, all-in-one or distributed, supports two migration paths: migrating to new hosts or migrating on existing hosts. See :ref:`Choosing a migration path <migration_guide_choosing_a_migration_path>` to determine which option is right for your deployment.

Before you start the migration, complete the steps in :doc:`Preparing for the migration </migration-guide/preparing-for-the-migration>`.

.. _migration_guide_all_in_one_deployment:

All-in-one deployment
---------------------

An all-in-one deployment runs the Wazuh indexer, Wazuh manager, and Wazuh dashboard on a single host. Follow the procedure for the migration path you choose.

.. _migration_guide_migrating_to_a_new_host:

Migrating to a new host
^^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps:

#. Install Wazuh 5.0 on the new host. Replace ``<WAZUH_MANAGER_ADDRESS>`` with the address that your Wazuh agents use to reach Wazuh 5.0. For example, a DNS name, a load balancer address, or the Wazuh 4.14 IP address that you plan to move to this host:

   .. code-block:: console

      # curl -fsSO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh && bash ./wazuh-install-|WAZUH_INSTALLER_VERSION|.sh -a -as <WAZUH_MANAGER_ADDRESS>|WAZUH_INSTALL_PRERELEASE_OPTION|

   .. note::

      Wazuh 5.0 agents connect only to an address in the Wazuh manager certificate. The certificate always includes the IP addresses of the host network interfaces, and the ``-as`` option adds the address that you give it. If your Wazuh agents use one of those host IP addresses, you can remove ``-as <WAZUH_MANAGER_ADDRESS>`` from the command.

      Don't enroll new Wazuh agents on the new host until the import output shows ``Import finished.`` A Wazuh agent that enrolls before then can take an agent ID that a migrated Wazuh agent needs. You can point the migrated Wazuh agents to Wazuh 5.0 once the import output shows ``Agents done``.

#. Run the export on the Wazuh 4.14 host. When prompted, enter the passphrase that you chose in :ref:`Preparing the hosts <migration_guide_preparing_the_hosts>` twice. The export stops the Wazuh 4.14 manager and Filebeat before it copies your data.

   .. code-block:: console

      # ./wazuh-migrate.sh export

   The output is similar to the following:

   .. code-block:: none
      :class: output

      Exporting Wazuh 4.14.11 from wazuh-4x-aio (Wazuh 4.x is stopped before the copy)
      The passphrase needs at least 12 characters (a few words work well). You type it twice.
      Passphrase for the export file:
      Type it again:
      Keep this passphrase safe: the file cannot be opened without it.
        Agents        done (3)
        Users         done
        Settings      done
        Your rules    done (4 files)
        Dashboards    done (3)
        Old alerts    done (1,167)
        Archives      done (2,534)
      Export finished. The file: /home/ubuntu/wazuh-export-wazuh-4x-aio-20261204-195650.tar.gz.gpg (4.9M).
      Wazuh 4.x is stopped, so nothing arrives after the copy. The events your agents produce while it is stopped are lost: install Wazuh 5.0.0 and import soon.
      Next: copy the file to your Wazuh 5.0.0 machine. On this machine, as ubuntu (NEW-HOST: the address of your Wazuh 5.0.0 machine, or of a safe machine if you install Wazuh 5.0.0 on this one):
        scp /home/ubuntu/wazuh-export-wazuh-4x-aio-20261204-195650.tar.gz.gpg ubuntu@NEW-HOST:
      Then, on Wazuh 5.0.0 (the new machine, or this one once Wazuh 4.x is removed and Wazuh 5.0.0 installed), in the folder where you put wazuh-migrate.sh (for example /root; the import finds the file in your home): sudo ./wazuh-migrate.sh import wazuh-export-wazuh-4x-aio-20261204-195650.tar.gz.gpg
      Details: /root/wazuh-migrate/export-20261204-195650/report.md

   -  The export saves the file in the home folder of the ``sudo`` user, for example ``/home/ubuntu``, or in ``/root`` if you log in as ``root``. Only that user and ``root`` can read it. To save it elsewhere, use the ``-o`` option. Only ``root`` can read a file saved with ``-o``:

      .. code-block:: console

         # ./wazuh-migrate.sh export -o /var/backups/wazuh-export.tar.gz.gpg

   -  If the export reports that the disk doesn't have enough free space, put the working folder and the export file on a larger disk. Set ``WAZUH_MIGRATE_HOME`` and the ``-o`` option in the same command, and use the same ``WAZUH_MIGRATE_HOME`` value for later exports from this host. For example:

      .. code-block:: console

         # WAZUH_MIGRATE_HOME=/data/wazuh-migrate ./wazuh-migrate.sh export -o /data/wazuh-export.tar.gz.gpg

   .. note::

      The export file is encrypted and integrity-protected. It contains your Wazuh agent keys, password hashes, and archived events, which can include sensitive data. Store it as securely as the Wazuh 4.14 host.

#. Copy the export file to the new Wazuh 5.0 host. For example, with ``scp``, replace ``<NEW_HOST>`` with the address of the Wazuh 5.0 host and ``<USER>`` with a user on that host:

   .. code-block:: console

      $ scp <EXPORT_FILE_PATH> <USER>@<NEW_HOST>:

#. Run the import on the new Wazuh 5.0 host. Replace ``<EXPORT_FILE>`` with the name of the export file, and enter the passphrase when prompted. If the file isn't in the current folder, the import looks in ``/root`` and the user home folders.

   .. code-block:: console

      # ./wazuh-migrate.sh import <EXPORT_FILE>

   The output is similar to the following:

   .. code-block:: none
      :class: output

      Importing Wazuh 4.14.11 from wazuh-4x-aio (exported 2026-12-04 19:57)
        Users         done
        Settings      done
        Your rules    done (1, switched on)
        Agents        done (3)
         Your agents are registered: you can point them to Wazuh 5.0.0 now (migration guide, "Pointing the Wazuh agents to Wazuh 5.0"). The old alerts and archives keep loading meanwhile.
        Dashboards    done (3)
        Old alerts    done (1,167)
        Archives      done (2,534)
      Import finished.
      Each Wazuh 4.x agent reloads once when it first connects, and can lose the events it kept during the stop.
      To do later:
        1. Point your Wazuh agents to Wazuh 5.0, then upgrade them (guide "Pointing the Wazuh agents to Wazuh 5.0")
        2. Windows event logs are not analysed until your Windows agents are upgraded (report.md, item 7)
        3. Wazuh 4.x let new agents enroll without a password (report.md, item 2)
        4. 1 rule to set up by hand, with written steps (report.md, item 4)
        5. Not carried, set up again if needed: 4 settings, 2 rules (report.md, items 1, 3)
        6. Install a Wazuh agent on this host to monitor it (guide "Monitoring the Wazuh manager host")
        7. Remove Wazuh 4.x from wazuh-4x-aio once Wazuh 5.0.0 works as you want (report.md, item 8)
      Details: /root/wazuh-migrate/import/report.md

   Review the ``To do later`` list and the import report, ``/root/wazuh-migrate/import/report.md``. The report lists the migrated data, the decisions the migration tool made, and the configuration it couldn't migrate.

   The import converts your custom rules and decoders to the Wazuh 5.0 format. It loads your CDB lists with the rules that use them. The ``Your rules`` line of the output shows whether your rules are switched on. The ruleset report, ``/root/wazuh-migrate/import/reports/ruleset-report.md``, says what the import did with your rules and CDB lists. For the rules to switch on, check, or set up by hand, see :ref:`Differences in rule behavior <migration_guide_differences_in_rule_behavior>`.

   .. note::

      If the import stops, the data already loaded stays in Wazuh 5.0. Run the command that the output shows to resume the import. The import doesn't load the same data twice. If the output shows ``Import finished, except dashboards``, the other data is loaded and you can connect the Wazuh agents. Load the dashboards with ``./wazuh-migrate.sh import <EXPORT_FILE> --only dashboards``.

#. Connect and upgrade the Wazuh agents, as described in :doc:`Connecting and upgrading the Wazuh agents </migration-guide/connecting-and-upgrading-the-wazuh-agents>`. Then complete the post-migration tasks. See :doc:`Post-migration tasks </migration-guide/post-migration-tasks>`.

Rolling back to Wazuh 4.14
~~~~~~~~~~~~~~~~~~~~~~~~~~

You can roll back to Wazuh 4.14 while the Wazuh agents still run Wazuh 4.14. Wazuh 4.14 and its data stay on the Wazuh 4.14 host. To roll back, perform the following steps:

#. Stop the Wazuh 5.0 manager. The Wazuh 5.0 manager drops the events that it received in its last seconds:

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Start Wazuh 4.14 on the Wazuh 4.14 host:

   .. code-block:: console

      # systemctl enable --now wazuh-manager filebeat

#. Point the Wazuh agents back to the Wazuh 4.14 host. Undo the change that you made in :ref:`Pointing the Wazuh agents to Wazuh 5.0 <migration_guide_pointing_the_wazuh_agents_to_wazuh_5_0>`.

   .. note::

      Events that Wazuh 5.0 received after the import stay in Wazuh 5.0. Wazuh 4.14 doesn't receive them. To migrate again later, run the export again on Wazuh 4.14 and import the new export file into the same Wazuh 5.0 deployment. The import loads only the agents, alerts, and archives that aren't there yet. Then point the Wazuh agents to Wazuh 5.0 again.

.. _migration_guide_migrating_on_the_existing_host:

Migrating on the existing host
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On the existing host, you remove Wazuh 4.14 before you install Wazuh 5.0. The host must already run an operating system that Wazuh 5.0 supports. After the removal, the export file and your backup are the only copies of the Wazuh 4.14 data. To roll back, you remove Wazuh 5.0, reinstall Wazuh 4.14, and restore your backup with the `Wazuh 4.14 restore guide <https://documentation.wazuh.com/4.14/migration-guide/restoring/wazuh-central-components.html#single-node-data-restoration>`__. See :ref:`Rolling back to Wazuh 4.14 <migration_guide_rolling_back_to_wazuh_4_14_on_the_existing_host>` at the end of this section.

Perform the following steps:

#. Run the export. The export stops the Wazuh 4.14 manager and Filebeat, don't start them again after the export.

   .. code-block:: console

      # ./wazuh-migrate.sh export

   The output is similar to the following:

   .. code-block:: none
      :class: output

      Exporting Wazuh 4.14.11 from wazuh-aio (Wazuh 4.x is stopped before the copy)
      The passphrase needs at least 12 characters (a few words work well). You type it twice.
      Passphrase for the export file:
      Type it again:
      Keep this passphrase safe: the file cannot be opened without it.
        Agents        done (3)
        Users         done
        Settings      done
        Your rules    done (4 files)
        Dashboards    done (3)
        Old alerts    done (1,167)
        Archives      done (2,534)
      Export finished. The file: /home/ubuntu/wazuh-export-wazuh-aio-20261204-195650.tar.gz.gpg (4.9M).
      Wazuh 4.x is stopped, so nothing arrives after the copy. The events your agents produce while it is stopped are lost: install Wazuh 5.0.0 and import soon.
      Next: copy the file to your Wazuh 5.0.0 machine. On this machine, as ubuntu (NEW-HOST: the address of your Wazuh 5.0.0 machine, or of a safe machine if you install Wazuh 5.0.0 on this one):
        scp /home/ubuntu/wazuh-export-wazuh-aio-20261204-195650.tar.gz.gpg ubuntu@NEW-HOST:
      Then, on Wazuh 5.0.0 (the new machine, or this one once Wazuh 4.x is removed and Wazuh 5.0.0 installed), in the folder where you put wazuh-migrate.sh (for example /root; the import finds the file in your home): sudo ./wazuh-migrate.sh import wazuh-export-wazuh-aio-20261204-195650.tar.gz.gpg
      Details: /root/wazuh-migrate/export-20261204-195650/report.md

#. Copy the following files and configuration settings from the Wazuh 4.14 host to a separate computer, such as your workstation or a backup server. The next steps remove Wazuh 4.14 and change this host:

   a. The export file: Contains the exported Wazuh 4.14 data. On the separate computer, copy the file with ``scp <USER>@<WAZUH_HOST>:<EXPORT_FILE_PATH> <LOCAL_FOLDER>``. Replace the placeholders with your user on the Wazuh 4.14 host, its address, the path that the export output shows, and a local folder. Store the passphrase separately from the export file.
   b. The ``wazuh-install-files.tar`` file: Contains the Wazuh 4.14 passwords. If you roll back, the Wazuh 4.14 reinstall writes a new file with new passwords, and the restore brings back the passwords of this copy.
   c. The ``<localfile>`` blocks containing ``<command>`` settings in ``/var/ossec/etc/ossec.conf``: Copy these blocks only if the Wazuh manager uses them to monitor its own host. The removal of Wazuh 4.14 deletes this configuration file. The Wazuh 5.0 manager doesn't monitor its own host. After you install a Wazuh agent on the host, add these blocks to its configuration.
   d. The backup from :ref:`Preparing the hosts <migration_guide_preparing_the_hosts>`: The Wazuh 4.14 backup guide saves it on this host, in ``/root/wazuh_files_backup/``.

#. Download the Wazuh 4.14 installation assistant if the Wazuh installation script ``wazuh-install.sh`` isn't on the host.

   .. code-block:: console

      # curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh

#. Remove Wazuh 4.14 with the Wazuh 4.14 installation assistant. The command removes the Wazuh manager, the Wazuh indexer and its data, Filebeat, and the Wazuh dashboard.

   .. code-block:: console

      # bash wazuh-install.sh -u

#. Install Wazuh 5.0 with the Wazuh installation assistant. Replace ``<WAZUH_MANAGER_ADDRESS>`` with the address that your Wazuh agents use to reach the Wazuh manager. For example, a DNS name or a load balancer address:

   .. code-block:: console

      # mkdir -p /opt/wazuh-5 && cd /opt/wazuh-5
      # curl -fsSO |WAZUH_PACKAGES_URL|/|WAZUH_CURRENT_MAJOR|/installation-assistant/wazuh-install-|WAZUH_INSTALLER_VERSION|.sh && bash ./wazuh-install-|WAZUH_INSTALLER_VERSION|.sh -a -as <WAZUH_MANAGER_ADDRESS>|WAZUH_INSTALL_PRERELEASE_OPTION|

   .. note::

      -  Wazuh 5.0 agents connect only to an address in the Wazuh manager certificate. The certificate always includes the IP addresses of the host network interfaces, and the ``-as`` option adds the address that you give it. If your Wazuh agents use one of those host IP addresses, you can remove ``-as <WAZUH_MANAGER_ADDRESS>`` from the command.
      -  The Wazuh agents reconnect as soon as Wazuh 5.0 starts, before the import registers them. Wazuh 5.0 refuses them, and they log ``Invalid password`` when they try to enroll again. The Wazuh 5.0 enrollment password stops them from taking new agent IDs. Don't turn off the enrollment password until the import output shows ``Import finished.``

#. Copy the export file back to the host, into ``/root`` or the home folder of your user, and run the import. Replace ``<EXPORT_FILE>`` with the name of the export file, and enter the passphrase when prompted:

   .. code-block:: console

      # cd /root
      # ./wazuh-migrate.sh import <EXPORT_FILE>

   The output is similar to the following:

   .. code-block:: none
      :class: output

      Importing Wazuh 4.14.11 from wazuh-aio (exported 2026-12-04 19:56)
        Users         done
        Settings      done
        Your rules    done (1, switched on)
        Agents        done (2)
        Dashboards    done (3)
        Old alerts    done (835)
        Archives      done (990)
      Import finished.
      Each Wazuh 4.x agent reloads once when it first connects, and can lose the events it kept during the stop.
      To do later:
        1. Windows event logs are not analysed until your Windows agents are upgraded (report.md, item 4)
        2. Wazuh 4.x let new agents enroll without a password (report.md, item 1)
        3. Some fields of your decoders are not kept on Wazuh 5.0.0 (report.md, item 2)
        4. Install a Wazuh agent on this host to monitor it (guide "Monitoring the Wazuh manager host")
      Details: /root/wazuh-migrate/import/report.md

#. Check that the Wazuh agents show as active in **Agents management** > **Summary** on the Wazuh dashboard. They reconnect through the same address, with no change on the Wazuh agents.

#. Upgrade the Wazuh agents, as described in :ref:`Upgrading the Wazuh 4.14 agents to 5.0 <migration_guide_upgrading_the_wazuh_4_14_agents_to_5_0>`. Before you upgrade them, open port ``1517/tcp`` on the host. The Wazuh 4.14 firewall rules open only the Wazuh 4.14 ports. Then complete the post-migration tasks. See :doc:`Post-migration tasks </migration-guide/post-migration-tasks>`.

.. _migration_guide_rolling_back_to_wazuh_4_14_on_the_existing_host:

Rolling back to Wazuh 4.14
~~~~~~~~~~~~~~~~~~~~~~~~~~

You can roll back to Wazuh 4.14 while the Wazuh agents still run Wazuh 4.14. Wazuh agents that you already upgraded to Wazuh 5.0 can't connect to Wazuh 4.14 again. The rollback restores the backup that you created in :ref:`Preparing the hosts <migration_guide_preparing_the_hosts>`. The alerts, archives, and Wazuh agent registrations that Wazuh 4.14 added between the backup and the export are lost. The data that Wazuh 5.0 received after the import is also lost, because removing Wazuh 5.0 deletes it. Perform the following steps on the host:

#. Remove Wazuh 5.0. Run the Wazuh 5.0 installation assistant from the folder where you ran it, for example ``/opt/wazuh-5``:

   .. code-block:: console

      # cd /opt/wazuh-5
      # bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh -u

#. Reinstall Wazuh 4.14 with the Wazuh 4.14 installation assistant. It writes a new ``wazuh-install-files.tar`` file, with new passwords and certificates:

   .. code-block:: console

      # curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh
      # bash wazuh-install.sh -a

#. Restore your backup as described in `Single-node data restoration <https://documentation.wazuh.com/4.14/migration-guide/restoring/wazuh-central-components.html#single-node-data-restoration>`__ of the Wazuh 4.14 restore guide. If the backup isn't on the host, copy it back from the separate computer first. Skip `Preparing the data restoration <https://documentation.wazuh.com/4.14/migration-guide/restoring/wazuh-central-components.html#preparing-the-data-restoration>`__, and run the commands from your backup folder, ``/root/wazuh_files_backup/<DATE_TIME>``. On a default installation, the backup has no ``var/ossec/etc/*.pem`` files. Skip the two commands that copy them and change their owner.

#. Log in with the Wazuh 4.14 passwords of the ``wazuh-install-files.tar`` file that you copied to a separate computer before you removed Wazuh 4.14. The restore brings these passwords back, so the passwords of the new file no longer apply.

#. Check that the Wazuh agents show as active in **Agents management** > **Summary** on the Wazuh 4.14 dashboard.

   .. note::

      Wazuh agents that enrolled in Wazuh 5.0 after the import aren't in the backup. Enroll them in Wazuh 4.14 again. To migrate again later, create a new backup and run the export again, because the old ones no longer match Wazuh 4.14.

Distributed deployment
----------------------

A distributed deployment follows the all-in-one steps, with the following differences:

-  Run all migration tool commands on the Wazuh manager master node.
-  The migration tool reaches the other nodes over SSH. It asks for the SSH user, private key, and port during the export, and again during the import. The migration tool saves the answers. To change one, edit ``"user"``, ``"key"``, or ``"port"`` in the ``"ssh-access"`` entry of the decisions file on the master node. The export uses ``/root/wazuh-migrate/export-decisions.json`` on Wazuh 4.14, and the import uses ``/root/wazuh-migrate/import/decisions.json`` on Wazuh 5.0.
-  The export stops the Wazuh manager and Filebeat on every Wazuh 4.14 manager node.
-  The Wazuh agent upgrade runs on the Wazuh 5.0 manager master node and covers the Wazuh agents of all Wazuh manager nodes.

.. note::

   When the SSH user isn't ``root``, each command runs through ``sudo``, and Wazuh 4.14 raises a "successful sudo to ROOT" alert for each one. These alerts are expected during the export.

.. _migration_guide_migrating_to_new_hosts:

Migrating to new hosts
^^^^^^^^^^^^^^^^^^^^^^

Perform the following steps:

#. Install Wazuh 5.0 on the new hosts with the :doc:`assisted installation method </installation-guide/wazuh-indexer/installation-assistant>` of the :doc:`Wazuh installation guide </installation-guide/index>`, starting with the Wazuh indexer cluster installation. When you generate the configuration files with ``-g``, add the address that your Wazuh agents use to reach Wazuh 5.0 with the ``-as`` option. For example, a DNS name, a load balancer address, or the Wazuh 4.14 IP address that you plan to move to the new hosts.

   .. note::

      -  Wazuh 5.0 agents connect only to an address in the Wazuh manager certificate. On a distributed deployment, the certificate includes only the node ``ip`` or ``dns`` values of ``config.yml``, the node name, the loopback addresses, and the addresses that you give with ``-as``. Pass every address that your Wazuh agents use to reach the Wazuh manager nodes with ``-as``.
      -  Don't enroll new Wazuh agents on the new hosts until the import output shows ``Import finished.`` A Wazuh agent that enrolls before then can take an agent ID that a migrated Wazuh agent needs. You can point the migrated Wazuh agents to Wazuh 5.0 once the import output shows ``Agents done``.

#. Prepare the SSH access for the ``wazuh-migrate.sh`` tool. The migration tool connects only to nodes whose SSH host key is recorded for ``root`` on the master node. On the Wazuh 4.14 manager master node, record the key of every other Wazuh 4.14 node, including the Wazuh indexer and Wazuh dashboard nodes. If the Wazuh dashboard runs on the master node, also record the master node's own key. On the Wazuh 5.0 manager master node, record the key of every other Wazuh 5.0 node, including the Wazuh indexer nodes. If the master node has no SSH key for root, create one with ``ssh-keygen -t ed25519 -N "" -f /root/.ssh/id_ed25519``. Add its public key, ``/root/.ssh/id_ed25519.pub``, to ``~/.ssh/authorized_keys`` of ``<SSH_USER>`` on every other node, and on the master node itself if the Wazuh dashboard runs there. Use the same user, key, and port for every node. On each node, ``<SSH_USER>`` must own ``~/.ssh`` and ``~/.ssh/authorized_keys``, and only ``<SSH_USER>`` can write to them, for example with modes 700 and 600. Replace ``<SSH_PORT>``, ``<SSH_KEY>``, ``<SSH_USER>``, and ``<NODE_ADDRESS>`` with your values:

   .. code-block:: console

      # ssh -p <SSH_PORT> -i <SSH_KEY> <SSH_USER>@<NODE_ADDRESS> true

   When ``ssh`` shows the key fingerprint, check that it matches the output of ``ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`` on that node before you answer ``yes``.

#. Run the export on the Wazuh 4.14 manager master node.

   .. code-block:: console

      # ./wazuh-migrate.sh export

#. Copy the export file to the Wazuh 5.0 manager master node and run the import.

   .. code-block:: console

      # ./wazuh-migrate.sh import <EXPORT_FILE>

#. Connect and upgrade the Wazuh agents, as described in :doc:`Connecting and upgrading the Wazuh agents </migration-guide/connecting-and-upgrading-the-wazuh-agents>`. Then complete the post-migration tasks. See :doc:`Post-migration tasks </migration-guide/post-migration-tasks>`.

Rolling Back to Wazuh 4.14
~~~~~~~~~~~~~~~~~~~~~~~~~~

You can roll back to Wazuh 4.14 while the Wazuh agents still run Wazuh 4.14. Wazuh 4.14 and its data stay on the Wazuh 4.14 hosts. To roll back, perform the following steps:

#. Stop the Wazuh manager on each Wazuh 5.0 manager node. The Wazuh 5.0 manager nodes drop the events that they received in their last seconds:

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Start Wazuh 4.14 on each Wazuh 4.14 manager node, starting with the master node:

   .. code-block:: console

      # systemctl enable --now wazuh-manager filebeat

#. Point the Wazuh agents back to the Wazuh 4.14 manager nodes. Undo the change that you made in :ref:`Pointing the Wazuh agents to Wazuh 5.0 <migration_guide_pointing_the_wazuh_agents_to_wazuh_5_0>`.

   .. note::

      Events that Wazuh 5.0 received after the import stay in Wazuh 5.0. Wazuh 4.14 doesn't receive them. To migrate again later, run the export again on Wazuh 4.14 and import the new export file into the same Wazuh 5.0 deployment. The import loads only the agents, alerts, and archives that aren't there yet. Then point the Wazuh agents to Wazuh 5.0 again.

Migrating on the existing hosts
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

On the existing hosts, you remove Wazuh 4.14 from every node before you install Wazuh 5.0. Each host must already run an operating system that Wazuh 5.0 supports. After the removal, the export file and your backup are the only copies of the Wazuh 4.14 data. To roll back, remove Wazuh 5.0 from every node. Run ``bash wazuh-install-|WAZUH_INSTALLER_VERSION|.sh -u`` from the folder where you ran the Wazuh 5.0 installation assistant. Then reinstall Wazuh 4.14 and restore your backup as described in the `Wazuh 4.14 restore guide <https://documentation.wazuh.com/4.14/migration-guide/restoring/wazuh-central-components.html>`__. The backup doesn't hold the data that Wazuh 4.14 stored after you made it, so a rollback loses that data.

Perform the following steps:

#. Prepare the SSH access for the ``wazuh-migrate.sh`` tool. The migration tool connects only to nodes whose SSH host key is recorded for ``root`` on the master node. On the Wazuh 4.14 manager master node, record the key of every other Wazuh 4.14 node, including the Wazuh indexer and Wazuh dashboard nodes. If the Wazuh dashboard runs on the master node, also record the master node's own key. If the master node has no SSH key for root, create one with ``ssh-keygen -t ed25519 -N "" -f /root/.ssh/id_ed25519``. Add its public key, ``/root/.ssh/id_ed25519.pub``, to ``~/.ssh/authorized_keys`` of ``<SSH_USER>`` on every other node, and on the master node itself if the Wazuh dashboard runs there. Use the same user, key, and port for every node. On each node, ``<SSH_USER>`` must own ``~/.ssh`` and ``~/.ssh/authorized_keys``, and only ``<SSH_USER>`` can write to them, for example with modes 700 and 600. Replace ``<SSH_PORT>``, ``<SSH_KEY>``, ``<SSH_USER>``, and ``<NODE_ADDRESS>`` with your values:

   .. code-block:: console

      # ssh -p <SSH_PORT> -i <SSH_KEY> <SSH_USER>@<NODE_ADDRESS> true

   When ``ssh`` shows the key fingerprint, check that it matches the output of ``ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`` on that node before you answer ``yes``. If a Wazuh 5.0 node runs on a host that didn't run Wazuh 4.14, record its key the same way before the import.

#. Run the export on the Wazuh 4.14 manager master node:

   .. code-block:: console

      # ./wazuh-migrate.sh export

#. Copy the following files and configuration settings from the Wazuh 4.14 host to a separate computer, such as your workstation or a backup server. The next steps remove Wazuh 4.14 and change this host:

   a. The export file: Contains the exported Wazuh 4.14 data. On the separate computer, copy the file with ``scp <USER>@<WAZUH_HOST>:<EXPORT_FILE_PATH> <LOCAL_FOLDER>``. Replace the placeholders with your user on the Wazuh 4.14 host, its address, the path that the export output shows, and a local folder. Store the passphrase separately from the export file.
   b. The ``wazuh-install-files.tar`` file: Contains the Wazuh 4.14 passwords and certificates that you need to reinstall Wazuh 4.14 if you roll back.
   c. The ``<localfile>`` blocks containing ``<command>`` settings in ``/var/ossec/etc/ossec.conf``: Copy these blocks only if the Wazuh manager uses them to monitor its own host. The removal of Wazuh 4.14 deletes this configuration file. The Wazuh 5.0 manager doesn't monitor its own host. After you install a Wazuh agent on the host, add these blocks to its configuration.
   d. The backup from :ref:`Preparing the hosts <migration_guide_preparing_the_hosts>`: The Wazuh 4.14 backup guide saves it on this host, in ``/root/wazuh_files_backup/``.

#. Download the Wazuh 4.14 installation assistant to every node if ``wazuh-install.sh`` isn't there:

   .. code-block:: console

      # curl -sO https://packages.wazuh.com/4.14/wazuh-install.sh

#. Remove all Wazuh 4.14 components from every node with the Wazuh 4.14 installation assistant:

   .. code-block:: console

      # bash wazuh-install.sh -u

#. Install Wazuh 5.0 with a new ``config.yml`` file, as described in the :doc:`assisted installation method </installation-guide/wazuh-indexer/installation-assistant>` of the :doc:`Wazuh installation guide </installation-guide/index>`. Start with the Wazuh indexer cluster installation. Run the Wazuh 5.0 installation assistant in a new folder on each node, for example ``/opt/wazuh-5``. The Wazuh 4.14 ``wazuh-install-files.tar`` file stays in ``/root`` for a rollback. When you generate the configuration files with ``-g``, add the address that your Wazuh agents use with the ``-as`` option. You can skip it if the Wazuh agents use the IP address or DNS name of a Wazuh manager node in ``config.yml``. The certificate of each node lists only those values, its node name, and the loopback addresses. A Wazuh agent that uses an address missing from the certificate stays on Wazuh 4.14. To add an address later, see :ref:`Adding an address to the Wazuh manager certificate <migration_guide_adding_an_address_to_the_wazuh_manager_certificate>`.

   .. note::

      The Wazuh agents reconnect as soon as Wazuh 5.0 starts, before the import registers them. Wazuh 5.0 refuses them, and they log ``Invalid password`` when they try to enroll again. The Wazuh 5.0 enrollment password stops them from taking new agent IDs. Don't turn off the enrollment password until the import output shows ``Import finished.``

#. Copy the export file to the Wazuh 5.0 manager master node and run the import there.

   .. code-block:: console

      # cd /root && ./wazuh-migrate.sh import <EXPORT_FILE>

#. Check that the Wazuh agents show as active in **Agents management** > **Summary** on the Wazuh dashboard. They reconnect through the same address, with no change on the Wazuh agents.

#. Upgrade the Wazuh agents, as described in :ref:`Upgrading the Wazuh 4.14 agents to 5.0 <migration_guide_upgrading_the_wazuh_4_14_agents_to_5_0>`. Before you upgrade them, open port ``1517/tcp`` on every Wazuh manager node. The Wazuh 4.14 firewall rules open only the Wazuh 4.14 ports. Then complete the post-migration tasks. See :doc:`Post-migration tasks </migration-guide/post-migration-tasks>`.

.. _migration_guide_wazuh_ami_and_ova_deployments:

Wazuh AMI and OVA deployments
-----------------------------

A Wazuh 4.14 deployment from the Wazuh AMI or OVA follows the :ref:`all-in-one <migration_guide_all_in_one_deployment>` procedure, with the following differences:

-  **Passwords:** The Wazuh AMI and OVA don't include the ``wazuh-install-files.tar`` file. The export prompts for the Wazuh 4.14 passwords of the Wazuh indexer ``admin`` user and the Wazuh server API ``wazuh`` user. Unless you changed them, both passwords on the AMI are the EC2 instance ID with its first letter in uppercase, for example ``I-0123456789abcdef0``. On the OVA, they're ``admin`` and ``wazuh``, and the export detects the default password of the API ``wazuh`` user. It then prompts only for the Wazuh indexer ``admin`` password.

-  **Installation:** On a new host, launch the Wazuh 5.0 AMI or OVA instead of step 1 of the all-in-one procedure. Don't run the installation assistant.

-  **Wazuh agent address:** Launch the Wazuh 5.0 AMI or OVA on an address that the Wazuh agents don't use. After the import, move the Elastic IP, IP address, or DNS name of the Wazuh 4.14 instance to the new instance. The Wazuh agents reconnect with their existing keys.

-  **Wazuh manager certificate:** The certificate of the Wazuh 5.0 AMI or OVA includes only the addresses of the instance. Add the address that the Wazuh agents use before you upgrade the Wazuh agents. See :ref:`Adding an address to the Wazuh manager certificate <migration_guide_adding_an_address_to_the_wazuh_manager_certificate>`.

-  **Local Wazuh agent:** The Wazuh 5.0 OVA already monitors its own host with a Wazuh agent. Skip Monitoring the Wazuh manager host, and skip the ``To do later`` item about installing a Wazuh agent on this machine. When a migrated Wazuh agent takes ID 001, the import enrolls this local Wazuh agent again with the next free ID, named ``wazuh``. The ``To do later`` list names it among the Wazuh agents to remove. Keep it. Don't install another Wazuh agent on the host, because the enrollment fails while the host already has a key.

-  **Export file:** You log in to the AMI or OVA as ``wazuh-user``, who can't open ``/root``. Download the migration tool and its checksum file to ``/home/wazuh-user``, and run the migration tool from that folder. The export saves the export file there.

-  **Wazuh 5.0 OVA password:** The Wazuh 5.0 OVA asks for a new ``wazuh-user`` password at the first login. Change it before you copy the migration tool to the virtual machine.

-  **FIPS mode:** The Wazuh 4.14 OVA runs in FIPS mode. The migration tool uses only hashes that FIPS mode allows.

-  **Migrating on the existing host:** The OVA has no ``wazuh-install-files.tar`` file. Skip that item of step 2 of :ref:`Migrating on the existing host <migration_guide_migrating_on_the_existing_host>`. Before you copy the backup in step 2, create an archive in the ``wazuh-user`` home folder with command below:

   .. code-block:: console

      # sudo tar -C /root -czf /home/wazuh-user/wazuh_files_backup.tgz wazuh_files_backup && sudo chown wazuh-user /home/wazuh-user/wazuh_files_backup.tgz

   Then copy ``/home/wazuh-user/wazuh_files_backup.tgz`` to the separate computer. After you install Wazuh 5.0, run ``sudo systemctl disable updateIndexerHeap.service``. Otherwise, this service of the Wazuh 4.14 image doubles the Wazuh indexer memory at the next reboot. In step 6, the migration tool and the export file are still in ``/home/wazuh-user``. Run ``cd /home/wazuh-user`` instead of ``cd /root``, and skip copying the export file back.

.. _migration_guide_wazuh_ansible_deployments:

Wazuh Ansible deployments
-------------------------

A Wazuh 4.14 deployment from the wazuh-ansible playbooks follows the :ref:`distributed <migration_guide_migrating_to_new_hosts>` or :ref:`all-in-one <migration_guide_migrating_to_a_new_host>` procedure on new hosts. Perform the following steps:

#. Deploy Wazuh 5.0 on the new hosts with the ``wazuh-ansible`` |WAZUH_CURRENT_ANSIBLE| playbooks, from a new clone and a new inventory, as described in :doc:`Deployment with Ansible </deployment-options/deploying-with-ansible/index>`. Clone the repository into a new folder, for example ``/etc/ansible/roles/wazuh-ansible-5.0``, instead of the folder of the Wazuh 4.14 clone. Write the Wazuh 5.0 hosts to ``inventory.ini`` in that folder instead of ``/etc/ansible/hosts``, starting from ``inventory/cluster.ini.example`` or ``inventory/aio.ini.example``. Run the playbooks from that folder, and keep the Wazuh 4.14 clone and ``/etc/ansible/hosts`` for the next step. Before the first run, set ``agent_san`` for each Wazuh manager host of the inventory to the address that your Wazuh agents use to reach Wazuh 5.0. For example, a DNS name, a load balancer address, or the Wazuh 4.14 IP address that you plan to move to the new hosts:

   .. code-block:: ini

      manager ansible_host=<HOST_ADDRESS> private_ip=<PRIVATE_IP> agent_san="['<WAZUH_MANAGER_ADDRESS>']"

   .. note::

      -  Wazuh 5.0 agents connect only to an address in the Wazuh manager certificate. The wazuh-ansible role adds the node name, hostname, ``private_ip``, ``extra_ips``, and ``ansible_host`` values. ``agent_san`` adds the addresses that you give it. Add any other address that your Wazuh agents use to ``agent_san``.
      -  Don't enroll new Wazuh agents on the new hosts until the import output shows ``Import finished.`` A Wazuh agent that enrolls before then can take an agent ID that a migrated Wazuh agent needs. You can point the migrated Wazuh agents to Wazuh 5.0 once the import output shows ``Agents done``.

#. Set up SSH access from each master node to the other nodes. On an all-in-one deployment, skip this step. The Ansible key is on the control node, not on the master nodes. On the Wazuh 4.14 manager master node and on the Wazuh 5.0 manager master node, create an SSH key for root:

   .. code-block:: console

      # ssh-keygen -t ed25519 -N "" -f /root/.ssh/id_ed25519

   From the control node, authorize the public key of that master node, ``/root/.ssh/id_ed25519.pub``, on the other hosts of its deployment. Use the inventory of that deployment: ``/etc/ansible/hosts`` for Wazuh 4.14, and ``inventory.ini`` in the Wazuh 5.0 clone. The command uses the ``ansible.posix`` collection. If ``ansible-galaxy collection list ansible.posix`` doesn't list it, run ``ansible-galaxy collection install ansible.posix``. Replace ``<INVENTORY>``, ``<OTHER_HOSTS>``, ``<ANSIBLE_USER>``, and ``<MASTER_PUBLIC_KEY>`` with your values:

   .. code-block:: console

      # ansible -i <INVENTORY> <OTHER_HOSTS> -m ansible.posix.authorized_key -a "user=<ANSIBLE_USER> key='<MASTER_PUBLIC_KEY>'"

   The migration tool connects only to nodes whose SSH host key ``root`` has recorded on the master node. Record the key of each node once, on the master node, with the user, key, and port that the migration tool uses. When ``ssh`` shows the key fingerprint, check that it matches the output of ``ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`` on that node before you answer ``yes``:

   .. code-block:: console

      # ssh -p <ANSIBLE_PORT> -i /root/.ssh/id_ed25519 <ANSIBLE_USER>@<NODE_ADDRESS> true

   When the migration tool asks for the SSH access, enter the ``ansible_user`` value of the inventory, press Enter for the key, and enter the ``ansible_port`` value. If the inventory doesn't set ``ansible_port``, press Enter for port ``22``, and use ``22`` for ``<ANSIBLE_PORT>`` in the previous command.

#. Run the export on the Wazuh 4.14 manager master node. An Ansible deployment doesn't include ``wazuh-install-files.tar``. The export reads the Wazuh indexer ``admin`` password from the Filebeat settings. It prompts for the Wazuh server API ``wazuh`` password if your variables changed it, or if Wazuh 4.14 is already stopped, for example when you run the export again. By default, the ``wazuh-ansible`` 4.14 playbooks set this password to the user name. On a cluster, it also prompts for the Wazuh dashboard address, which isn't in any file of the master node. On an all-in-one deployment, it uses ``https://127.0.0.1:443``. To give the address in the command instead, replace ``<WAZUH_DASHBOARD_ADDRESS>``:

   .. code-block:: console

      # DASHBOARD4_URL=https://<WAZUH_DASHBOARD_ADDRESS> ./wazuh-migrate.sh export

#. Copy the export file to the Wazuh 5.0 manager master node and run the import there. If the Wazuh dashboard runs on its own host and the import can't find it, the import prompts for its address once:

   .. code-block:: console

      # ./wazuh-migrate.sh import <EXPORT_FILE>

#. Connect and upgrade the Wazuh agents, as described in :doc:`Connecting and upgrading the Wazuh agents </migration-guide/connecting-and-upgrading-the-wazuh-agents>`. Then complete the post-migration tasks. See :doc:`Post-migration tasks </migration-guide/post-migration-tasks>`.

Keep the following in mind:

-  **Later playbook runs:** You can run the |WAZUH_CURRENT_ANSIBLE| playbooks again after the import. They don't change the migrated configuration, users, Wazuh agents, enrollment password, or certificates. Skip the ``rbac_control change-password`` commands of the ``wazuh-ansible`` migration page, which belong to the ``wazuh-migrate-identity.py`` procedure.
-  **Wazuh agent disconnection time:** The Wazuh 4.14 role sets ``agents_disconnection_time`` to ``20s``. The import changes a value below 3 minutes to the Wazuh 5.0 default, ``15m``.
-  **Archives:** The Wazuh 4.14 Filebeat role doesn't index archives, and the migration tool migrates only indexed archives. The archive files stay in ``/var/ossec/logs/archives`` on the Wazuh 4.14 manager.
-  **Sample rules:** The Wazuh 4.14 manager role installs ``sample_custom_rules.xml`` and ``sample_custom_decoders.xml``. Rule ``200001`` of that file builds on rule ``5716``, which Wazuh 5.0 also has, so the import migrates it. Check the ruleset report for differences in its findings.

Migrating to a different deployment layout
------------------------------------------

The Wazuh 5.0 deployment can use a different layout, such as another cluster name, other addresses, or a different number of worker nodes. You can also migrate an all-in-one deployment to a cluster, or the reverse. To migrate an all-in-one deployment to a cluster, follow :ref:`Migrating to new hosts <migration_guide_migrating_to_new_hosts>` under Distributed deployment. The export doesn't use SSH, so record only the host keys of the Wazuh 5.0 nodes. The migration tool applies the Wazuh 4.14 configuration as follows:

-  Each Wazuh 5.0 node keeps its own ``<cluster>`` section.
-  The Wazuh 5.0 manager master node receives the configuration of the Wazuh 4.14 manager master node. The worker nodes receive the configuration of the Wazuh 4.14 worker nodes, in order. When the number of worker nodes differs, the migration tool applies the Wazuh 4.14 worker configuration if all worker nodes share it. Otherwise, it asks which configuration to apply to each Wazuh 5.0 worker node.
-  When you import an all-in-one export into a cluster, every Wazuh manager node receives the all-in-one configuration.
-  When you import a cluster export into an all-in-one deployment, the Wazuh manager receives the master node configuration.
