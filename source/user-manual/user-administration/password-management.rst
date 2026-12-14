.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to use the Wazuh passwords tool to manage passwords for Wazuh indexer users and Wazuh manager API users.

Password management
===================

Use the ``wazuh-passwords-tool.sh`` script to change the passwords of the :doc:`Wazuh indexer </getting-started/components/wazuh-indexer>` users, also known as internal users, and the Wazuh manager API users.

The tool changes the passwords of the following Wazuh indexer users:

-  ``admin``: The default administrator user of the Wazuh indexer. You use it to log in to the Wazuh dashboard.
-  ``kibanaserver``: Handles communications between the Wazuh dashboard and the Wazuh indexer.
-  ``wazuh-manager``: Handles communications between the Wazuh manager and the Wazuh indexer.

The Wazuh manager API has two default users:

-  ``wazuh``: The default administrator user for the Wazuh manager API.
-  ``wazuh-internal-client``: Service account that the Wazuh dashboard uses to connect to the Wazuh manager API. It isn't a user for logging in to the Wazuh dashboard.

There are no default passwords. The Wazuh packages generate a random password for each user when you install them. To read a password, see :ref:`Where the passwords are saved <passwords_where_saved>`.

Every password must contain 12 to 64 characters, with at least one uppercase letter, one lowercase letter, one number, and one symbol. Use only A-Z, a-z, 0-9, and the symbols ``.,_+:@%^=~-`` in a password. These rules apply to the passwords you set with the tool or at installation.

The Wazuh passwords tool is located at ``/usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh`` on every Wazuh indexer node. The commands on this page run the tool from the current directory. On a Wazuh indexer node, change to the tool directory first:

.. code-block:: console

   # cd /usr/share/wazuh-indexer/tools/

On a host without the Wazuh indexer, such as the Wazuh manager master node, copy ``/usr/share/wazuh-indexer/tools/wazuh-passwords-tool.sh`` there from a Wazuh indexer node. The tool requires root privileges.

In an all-in-one deployment, the tool also writes the new passwords to the Wazuh manager and Wazuh dashboard keystores. It then restarts those services so the components keep connecting. In a distributed deployment, you must update other nodes too, depending on the user. See :ref:`Change the passwords in a distributed deployment <passwords_distributed>`.

The ``wazuh-passwords-tool.sh`` script provides the following options:

+---------------------------+----------------------------------------------------------------------------------+
| Option                    | Description                                                                      |
+===========================+==================================================================================+
| ``-a``, ``--change-all``  | Changes the passwords of all the Wazuh indexer and Wazuh manager API users       |
|                           | installed on the host, generating a random password for each one. You can't      |
|                           | combine it with ``-u`` or ``-p``.                                                |
+---------------------------+----------------------------------------------------------------------------------+
| ``-u``, ``--user <USER>`` | Specifies the user whose password to change. Without ``-p``, the tool generates  |
|                           | a random password and saves it in the credentials files of the host.             |
+---------------------------+----------------------------------------------------------------------------------+
| ``-p``, ``--password``    | Reads the new password from standard input. In a terminal, the tool asks for it  |
|                           | twice without showing it. Use it with ``-u``.                                    |
+---------------------------+----------------------------------------------------------------------------------+
| ``-v``, ``--verbose``     | Displays the full script execution output. The tool also writes its output to    |
|                           | ``/var/log/wazuh-passwords-tool.log``, so check that file when a change fails.   |
+---------------------------+----------------------------------------------------------------------------------+
| ``-h``, ``--help``        | Displays the help message.                                                       |
+---------------------------+----------------------------------------------------------------------------------+

.. _passwords_where_saved:

Where the passwords are saved
-----------------------------

The tool saves each new password in files on the host instead of printing it. It updates each of the following files that already contain the user:

-  ``/etc/wazuh-indexer/export/credentials.env``: the Wazuh indexer users.
-  ``/etc/wazuh-manager/export/credentials.env``: the Wazuh manager API users.
-  ``/etc/wazuh-indexer/local.env``, ``/etc/wazuh-manager/local.env``, and ``/etc/wazuh-dashboard/local.env``: the passwords that each component uses.
-  ``credentials.env`` in the ``wazuh-ca`` directory, which the installation assistant creates in the same directory as its script. The tool updates this file only when ``wazuh-ca`` is in the tool's directory, or in the directory set in the ``WAZUH_CA_DIR`` environment variable.

Each user has its own key. The following list shows the key and the file to read it from:

-  ``admin``: ``WAZUH_INDEXER_ADMIN_PASSWORD`` in ``/etc/wazuh-indexer/export/credentials.env``
-  ``kibanaserver``: ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` in ``/etc/wazuh-indexer/export/credentials.env``
-  ``wazuh-manager``: ``WAZUH_INDEXER_MANAGER_PASSWORD`` in ``/etc/wazuh-indexer/export/credentials.env``
-  ``wazuh``: ``WAZUH_MANAGER_API_PASSWORD`` in ``/etc/wazuh-manager/export/credentials.env``
-  ``wazuh-internal-client``: ``WAZUH_MANAGER_WUI_PASSWORD`` in ``/etc/wazuh-manager/export/credentials.env``

Run the following command on the host where you ran the tool. The example reads the admin password. For another user, replace the key and the file:

.. code-block:: console

   # grep '^WAZUH_INDEXER_ADMIN_PASSWORD=' /etc/wazuh-indexer/export/credentials.env | cut -d= -f2-

.. note::

   Editing a value in these files doesn't change the password. Use the tool to change a password. If the tool generates a password and no credentials file on the host holds the user, it can't save the password. The tool applies the password anyway and exits with an error. Use ``-p`` on such hosts to set a password you know.

.. _change_password_indexer_user:

Change the password for a Wazuh indexer user
---------------------------------------------

To change the password for a Wazuh indexer user, run the script with ``-u`` and ``-p``. The tool asks for the new password twice and doesn't show it, so the password stays out of the shell history.

.. code-block:: console

   # bash wazuh-passwords-tool.sh -u <USER> -p

Where:

-  ``<USER>`` is the name of the user whose password you want to change: ``admin``, ``kibanaserver``, or ``wazuh-manager``.
-  Type the new password when the tool prompts for it.

.. note::

   In a distributed deployment, run this command on any Wazuh indexer node.

For example, run the following command to change the password of the ``admin`` user. Enter the new password at each prompt:

.. code-block:: console

   # bash wazuh-passwords-tool.sh -u admin -p

The command output looks similar to this:

.. code-block:: none
   :class: output

   INFO: Updating the internal users.
   INFO: A backup of the internal users has been saved in the /etc/wazuh-indexer/internalusers-backup folder.
   INFO: Generating password hash
   INFO: The password of the Wazuh indexer user admin was changed.
   INFO: WAZUH_INDEXER_ADMIN_PASSWORD was updated in: /etc/wazuh-indexer/export/credentials.env.

.. _change_password_api_user:

Change the password for a Wazuh manager API user
-------------------------------------------------

The tool runs on the Wazuh manager itself, so you need root access on that node, not Wazuh manager API administrator credentials. To change the password for a Wazuh manager API user, run the script with the ``-u`` and ``-p`` options. The tool asks for the new password twice and doesn't show it:

.. code-block:: console

   # bash wazuh-passwords-tool.sh -u <USER> -p

Where:

-  ``<USER>`` is the name of the API user whose password you want to change: ``wazuh`` or ``wazuh-internal-client``.
-  Type the new password when the tool prompts for it.

.. note::

   In a distributed deployment, run this command on the Wazuh manager master node. If that node has no Wazuh indexer, copy the tool there first, as described at the start of this page.

For example, run the following command to change the password of the ``wazuh`` user. Enter the new password at each prompt:

.. code-block:: console

   # bash wazuh-passwords-tool.sh -u wazuh -p

The command output looks similar to this:

.. code-block:: none
   :class: output

   INFO: The password of the Wazuh API user wazuh was changed.
   INFO: WAZUH_MANAGER_API_PASSWORD was updated in: /etc/wazuh-manager/export/credentials.env.

.. note::

   The Wazuh manager API users are stored in the ``rbac.db`` database of the Wazuh manager master node, and the cluster doesn't synchronize it. If you promote another node to master, change the ``wazuh`` and ``wazuh-internal-client`` passwords again on that node.

.. _change_password_all:

Change all passwords
--------------------

Use the ``-a`` option to change the passwords of all the Wazuh indexer and Wazuh manager API users installed on the host. The tool generates a different random password for each user:

.. code-block:: console

   # bash wazuh-passwords-tool.sh -a

The command output looks similar to this:

.. code-block:: none
   :class: output

   INFO: Updating the internal users.
   INFO: A backup of the internal users has been saved in the /etc/wazuh-indexer/internalusers-backup folder.
   INFO: The passwords of the Wazuh indexer users were changed.
   INFO: The new password of user admin was saved as WAZUH_INDEXER_ADMIN_PASSWORD in: /etc/wazuh-indexer/export/credentials.env.
   INFO: The new password of user kibanaserver was saved as WAZUH_INDEXER_KIBANASERVER_PASSWORD in: /etc/wazuh-indexer/export/credentials.env.
   INFO: The new password of user wazuh-manager was saved as WAZUH_INDEXER_MANAGER_PASSWORD in: /etc/wazuh-indexer/export/credentials.env.
   INFO: The password of the Wazuh API user wazuh was changed.
   INFO: The new password of user wazuh was saved as WAZUH_MANAGER_API_PASSWORD in: /etc/wazuh-manager/export/credentials.env.
   INFO: The password of the Wazuh API user wazuh-internal-client was changed.
   INFO: The new password of user wazuh-internal-client was saved as WAZUH_MANAGER_WUI_PASSWORD in: /etc/wazuh-manager/export/credentials.env.

The tool updates the Wazuh manager and Wazuh dashboard keystores on the host and restarts both services. If a service is stopped, the tool doesn't start it, and the new credentials apply the next time the service starts. In a distributed deployment, see :ref:`Change all passwords in a distributed deployment <passwords_all_distributed>`.

.. _passwords_distributed:

Change the passwords in a distributed deployment
------------------------------------------------

In a distributed deployment, run the ``wazuh-passwords-tool.sh`` script on the correct node depending on the user whose password you change:

-  To :ref:`change the password of a Wazuh indexer user <change_password_indexer_user>`, run the tool on **any Wazuh indexer node**.
-  To :ref:`change the password of a Wazuh manager API user <change_password_api_user>`, run the tool on the **Wazuh manager master node**.

The tool only updates the keystores and credentials files of the host where it runs. After you change a password, update the nodes that use it on other hosts:

-  ``admin`` and ``wazuh``: No other update is needed.
-  ``kibanaserver``: Update the ``opensearch.password`` entry in the keystore of every Wazuh dashboard node, and restart the Wazuh dashboard.
-  ``wazuh-manager``: Update the keystore of every Wazuh manager node, master and workers, and restart the Wazuh manager.
-  ``wazuh-internal-client``: Update the ``wazuh_core.hosts.default.password`` entry in the keystore of every Wazuh dashboard node, and restart the Wazuh dashboard.

Read the new password from the ``export/credentials.env`` file of the node where you ran the tool. The files on the other nodes keep the previous values.

The keystore and ``sed`` commands in the following sections contain the new password, and the shell saves each command in its history. To keep them out of it, run ``set +o history`` before these commands and ``set -o history`` after them.

When you change the ``wazuh-manager`` password, each Wazuh manager node loses the events it receives between the change and its restart. To keep them, update the Wazuh manager nodes first. Choose the new password, and follow :ref:`Update the Wazuh manager nodes <update_wazuh_manager_nodes>` with it on every Wazuh manager node. Then run ``wazuh-passwords-tool.sh -u wazuh-manager -p`` on a Wazuh indexer node and enter the same password. Until then, the nodes hold their events, and they send them once the password changes.

.. _update_wazuh_manager_nodes:

Update the Wazuh manager nodes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform these steps on every Wazuh manager node after you change the ``wazuh-manager`` password. Replace ``<WAZUH_MANAGER_PASSWORD>`` with the ``WAZUH_INDEXER_MANAGER_PASSWORD`` value. Run the ``sed`` command only if the node has a ``/etc/wazuh-manager/local.env`` file:

.. code-block:: console
   :emphasize-lines: 2,3

   # echo 'wazuh-manager' | /var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k username
   # echo '<WAZUH_MANAGER_PASSWORD>' | /var/wazuh-manager/bin/wazuh-manager-keystore -f indexer -k password
   # sed -i 's|^WAZUH_INDEXER_MANAGER_PASSWORD=.*|WAZUH_INDEXER_MANAGER_PASSWORD=<WAZUH_MANAGER_PASSWORD>|' /etc/wazuh-manager/local.env
   # systemctl restart wazuh-manager

Until you update the keystore and restart the service, the Wazuh manager logs ``Unauthorized - Check indexer credentials``. After the restart, it logs ``The indexer is reachable``. To confirm the connection, run the following command:

.. code-block:: console

   # grep 'indexer is reachable' /var/wazuh-manager/logs/wazuh-manager.log | tail -1

.. _update_wazuh_dashboard_configuration:

Update the Wazuh dashboard nodes
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Perform these steps on every Wazuh dashboard node after you change the ``kibanaserver`` or ``wazuh-internal-client`` password. This includes a single Wazuh dashboard node on a different host from the one where you ran the tool.

Update the kibanaserver password
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you change the ``kibanaserver`` password, update the ``opensearch.password`` value in the Wazuh dashboard keystore. Replace ``<KIBANASERVER_PASSWORD>`` with the new password:

.. code-block:: console

   # echo '<KIBANASERVER_PASSWORD>' | OSD_PATH_CONF=/etc/wazuh-dashboard /usr/share/wazuh-dashboard/bin/opensearch-dashboards-keystore --allow-root add -f --stdin opensearch.password

Restore the keystore ownership and permissions so the ``wazuh-dashboard`` group can read it:

.. code-block:: console

   # chown root:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore
   # chmod 640 /etc/wazuh-dashboard/opensearch_dashboards.keystore

If the node has a ``/etc/wazuh-dashboard/local.env`` file, update the same key there too:

.. code-block:: console

   # sed -i 's|^WAZUH_INDEXER_KIBANASERVER_PASSWORD=.*|WAZUH_INDEXER_KIBANASERVER_PASSWORD=<KIBANASERVER_PASSWORD>|' /etc/wazuh-dashboard/local.env

Restart the Wazuh dashboard to apply the changes.

.. include:: /_templates/common/restart_dashboard.rst

To verify the change, log in to the Wazuh dashboard.

.. _update_wazuh_internal_client_password:

Update the wazuh-internal-client password
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When you change the ``wazuh-internal-client`` password, update the ``wazuh_core.hosts.default.password`` value in the Wazuh dashboard keystore. Replace ``<WAZUH_WUI_PASSWORD>`` with the new password:

.. code-block:: console

   # echo '<WAZUH_WUI_PASSWORD>' | OSD_PATH_CONF=/etc/wazuh-dashboard /usr/share/wazuh-dashboard/bin/opensearch-dashboards-keystore --allow-root add -f --stdin wazuh_core.hosts.default.password

Restore the keystore ownership and permissions so the ``wazuh-dashboard`` group can read it:

.. code-block:: console

   # chown root:wazuh-dashboard /etc/wazuh-dashboard/opensearch_dashboards.keystore
   # chmod 640 /etc/wazuh-dashboard/opensearch_dashboards.keystore

If the node has a ``/etc/wazuh-dashboard/local.env`` file, update the same key there too:

.. code-block:: console

   # sed -i 's|^WAZUH_MANAGER_WUI_PASSWORD=.*|WAZUH_MANAGER_WUI_PASSWORD=<WAZUH_WUI_PASSWORD>|' /etc/wazuh-dashboard/local.env

Restart the Wazuh dashboard to apply the changes.

.. include:: /_templates/common/restart_dashboard.rst

To verify the change, log in to the Wazuh dashboard and go to **Dashboard management** > **Server API**. The status of the default entry is **Online**.

.. _passwords_all_distributed:

Change all passwords in a distributed deployment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

#. On a Wazuh indexer node, run the tool with ``-a``. It changes the ``admin``, ``kibanaserver``, and ``wazuh-manager`` passwords.

#. On the Wazuh manager master node, run the tool with ``-a``. It changes the ``wazuh`` and ``wazuh-internal-client`` passwords.

#. On every Wazuh manager node, complete the steps in :ref:`Update the Wazuh manager nodes <update_wazuh_manager_nodes>`. Use the ``WAZUH_INDEXER_MANAGER_PASSWORD`` value of the Wazuh indexer node.

#. On every Wazuh dashboard node, set ``opensearch.password`` to the ``WAZUH_INDEXER_KIBANASERVER_PASSWORD`` value of the Wazuh indexer node. Set ``wazuh_core.hosts.default.password`` to the ``WAZUH_MANAGER_WUI_PASSWORD`` value of the Wazuh manager master node. Then restart the Wazuh dashboard once. See :ref:`Update the Wazuh dashboard nodes <update_wazuh_dashboard_configuration>` for the commands.

#. To verify the changes, log in to the Wazuh dashboard.

Add or reinstall nodes after a password change
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

If you kept the installation files bundle, ``wazuh-install-files.tar``, it still holds the passwords it was generated with. After you change a password, a node that you install or reinstall from the bundle gets the previous password and can't connect.

Before you add or reinstall a node, update ``credentials.env`` inside ``wazuh-install-files.tar`` and in the ``wazuh-ca`` directory with the current passwords. Alternatively, install the node and then update its keystores as described in :ref:`Update the Wazuh manager nodes <update_wazuh_manager_nodes>` and :ref:`Update the Wazuh dashboard nodes <update_wazuh_dashboard_configuration>`.

If you removed ``wazuh-install-files.tar``, as :ref:`Securing your Wazuh installation <wazuh_dashboard_assisted_securing_installation>` recommends, update only ``credentials.env`` in the ``wazuh-ca`` directory. A bundle that ``--generate-config-files`` creates later on that host then carries the current passwords. Don't use such a bundle to add a Wazuh manager node, because ``--generate-config-files`` also creates a new cluster key.

To update the bundle, run the following commands from the directory that holds ``wazuh-install-files.tar``. Replace ``<KEY>`` with the key of the user from the list in :ref:`Where the passwords are saved <passwords_where_saved>`, and ``<NEW_PASSWORD>`` with the new password:

.. code-block:: console
   :emphasize-lines: 2

   # mkdir /tmp/bundle && tar -xf wazuh-install-files.tar -C /tmp/bundle
   # sed -i 's|^<KEY>=.*|<KEY>=<NEW_PASSWORD>|' /tmp/bundle/wazuh-install-files/credentials.env
   # tar -cf wazuh-install-files.tar -C /tmp/bundle wazuh-install-files
   # rm -rf /tmp/bundle

:ref:`Where the passwords are saved <passwords_where_saved>` explains when the tool updates ``credentials.env`` in the ``wazuh-ca`` directory. If it didn't, run the following command from the directory that holds ``wazuh-ca``:

.. code-block:: console

   # sed -i 's|^<KEY>=.*|<KEY>=<NEW_PASSWORD>|' wazuh-ca/credentials.env

