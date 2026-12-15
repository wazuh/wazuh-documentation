.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how the Wazuh manager credential resolver sets up passwords, CAs, and TLS certificates, and how to supply values and fix start refusals.

Wazuh manager credentials and public key infrastructure (PKI)
=============================================================

The Wazuh manager uses a single program, the *credential resolver*, to set up and validate the passwords and certificates it owns or uses. The resolver runs during installation and before every startup. The Wazuh manager starts only if the resolver finds no missing, invalid, or unsafe entries. For the resolver modes, options, exit codes, output, and required file permissions, see :doc:`wazuh-manager-resolve-credentials </user-manual/reference/tools/wazuh-manager-resolve-credentials>`.

The resolver handles the following credentials:

+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+
| **Credential**                                              | **Source**                                                  | **Where it ends up**                                         |
+=============================================================+=============================================================+==============================================================+
| :doc:`Wazuh manager API </user-manual/api/index>` passwords | Supplied by you or generated                                | Seeded into ``rbac.db`` and published in                     |
| of the ``wazuh`` and ``wazuh-internal-client`` users        |                                                             | ``/etc/wazuh-manager/export/credentials.env``                |
+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+
| Password of the ``wazuh-manager`` user on the Wazuh indexer | Supplied by you or read from a Wazuh indexer on the same    | The Wazuh manager keystore                                   |
|                                                             | host                                                        |                                                              |
+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+
| The Wazuh manager certificate authority (CA)                | Minted at installation or staged by you                     | ``/etc/wazuh-manager/ca/``, published in                     |
|                                                             |                                                             | ``/etc/wazuh-manager/export/ca.pem``                         |
+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+
| Agent listener and Wazuh manager API certificate pairs      | Issued at installation or staged by you                     | ``/etc/wazuh-manager/certs/remoted.pem`` and ``apid.pem``,   |
|                                                             |                                                             | with their keys                                              |
+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+
| Wazuh indexer CA, and a client pair only when the           | Imported from a Wazuh indexer on the same host or staged by | ``/etc/wazuh-manager/certs/indexer-ca.pem``, and the client  |
| configuration names one                                     | you                                                         | pair under the names that ``<certificate>`` and ``<key>`` in |
|                                                             |                                                             | the ``<indexer>`` block set                                  |
+-------------------------------------------------------------+-------------------------------------------------------------+--------------------------------------------------------------+

The resolver stores all credentials and certificates under ``/etc/wazuh-manager``. It leaves file ownership, permissions, existing server pairs, and files you staged as they are. To change the Wazuh indexer password after installation, see :doc:`Wazuh indexer connector </user-manual/manager/wazuh-indexer-connector>`.

.. _manager_credentials_local_env:

Provide values with local.env
-----------------------------

The ``/etc/wazuh-manager/local.env`` file stores values that you provide to the resolver. You can create this file before or after installing the package. For the file format, see :ref:`local.env format <resolve_credentials_local_env_format>`.

Accepted keys
^^^^^^^^^^^^^

These keys let you set the passwords and certificate names yourself, instead of using generated or discovered values.

+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| **Key**                             | **Purpose**                                                  | **When unset**                                               |
+=====================================+==============================================================+==============================================================+
| ``WAZUH_MANAGER_API_PASSWORD``      | Password of the Wazuh manager API user ``wazuh``             | Generated                                                    |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| ``WAZUH_MANAGER_WUI_PASSWORD``      | Password of ``wazuh-internal-client``, the user the Wazuh    | Generated                                                    |
|                                     | dashboard authenticates as                                   |                                                              |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| ``WAZUH_INDEXER_MANAGER_PASSWORD``  | Password of the ``wazuh-manager`` user on the Wazuh indexer  | Read from ``/etc/wazuh-indexer/export/credentials.env`` when |
|                                     |                                                              | the Wazuh indexer runs on this host. Otherwise the start     |
|                                     |                                                              | refuses with ``MISSING``.                                    |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| ``WAZUH_MANAGER_NODE_NAME``         | Common name of both server pairs, their first DNS name when  | The host name up to its first dot                            |
|                                     | the pair's SAN list is unset, and the CA common name         |                                                              |
|                                     | ``wazuh-manager-<NODE_NAME>`` when the CA is minted. It must |                                                              |
|                                     | be a valid DNS name of at most 64 characters, or at most 50  |                                                              |
|                                     | when the CA is minted.                                       |                                                              |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| ``WAZUH_MANAGER_REMOTED_CERT_SANS`` | Subject alternative names of the agent listener pair         | Discovered. See                                              |
|                                     |                                                              | :ref:`Certificate SANs <manager_credentials_sans>`.          |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+
| ``WAZUH_MANAGER_APID_CERT_SANS``    | Subject alternative names of the Wazuh manager API pair      | Discovered. See                                              |
|                                     |                                                              | :ref:`Certificate SANs <manager_credentials_sans>`.          |
+-------------------------------------+--------------------------------------------------------------+--------------------------------------------------------------+

A password you supply must meet the following rules:

-  12 to 64 characters long
-  Only the characters ``A-Z a-z 0-9`` and ``. , _ + : @ % ^ = ~ -``
-  At least one lowercase letter, one uppercase letter, one digit, and one of those symbols

A generated password is 32 characters long and follows the same rules. A value that breaks a rule is reported as ``INVALID`` and is never replaced by a generated one. The start refuses until you fix it. An empty password value counts as unset.

Create local.env
^^^^^^^^^^^^^^^^

A ``local.env`` file sets the passwords and names the resolver uses. Create it before the installation when you want the first run to use your values.

#. If the :doc:`Wazuh manager package </installation-guide/wazuh-manager/index>` isn't installed yet, create the configuration directory, and the package sets its group at installation.

   .. code-block:: console

      # install -d -m 0770 -o root -g root /etc/wazuh-manager

#. Create the file with the required owner and mode.

   .. code-block:: console

      # install -m 0600 -o root -g root /dev/null /etc/wazuh-manager/local.env

#. Add the values you want to supply to ``/etc/wazuh-manager/local.env``, as in this example:

   .. code-block:: ini

      WAZUH_INDEXER_MANAGER_PASSWORD='<INDEXER_MANAGER_PASSWORD>'
      WAZUH_MANAGER_API_PASSWORD='<API_PASSWORD>'

   Where:

   -  ``<INDEXER_MANAGER_PASSWORD>`` is the password of the ``wazuh-manager`` user on the Wazuh indexer.
   -  ``<API_PASSWORD>`` is the password you want for the Wazuh manager API user ``wazuh``.

#. Check that the file has the required owner and mode.

   .. code-block:: console

      # stat -c '%U:%G %a' /etc/wazuh-manager/local.env

   The output must be ``root:root 600`` or ``root:root 400``.

Value lookup order
^^^^^^^^^^^^^^^^^^

A key can come from more than one place, so the resolver applies a fixed precedence. The resolver looks up each key in the following order and uses the first value it finds:

#. The process environment

#. ``/etc/wazuh-manager/local.env``

#. For ``WAZUH_INDEXER_MANAGER_PASSWORD`` only, the Wazuh indexer file ``/etc/wazuh-indexer/export/credentials.env``

systemd starts the Wazuh manager with a clean environment, so put any value the start needs in ``local.env``. Only ``wazuh-manager-control start`` run by hand sees the variables exported in its shell.

To pass a value through the environment during a package installation, put the variable on the ``sudo`` command line. With ``env_reset`` active, which is the default on every distribution Wazuh supports, ``sudo`` drops exported variables before they reach the package scripts. For example, on a DEB-based system:

.. code-block:: console

   $ sudo WAZUH_INDEXER_MANAGER_PASSWORD='<INDEXER_MANAGER_PASSWORD>' apt-get install wazuh-manager

Where ``<INDEXER_MANAGER_PASSWORD>`` is the password of the ``wazuh-manager`` user on the Wazuh indexer.

.. _manager_credentials_sans:

Certificate SANs
----------------

Subject alternative names (SANs) are the names and addresses a client accepts for a server certificate. Each pair must list every name that agents or clients use to reach the node.

Each server pair has its own SAN list:

-  ``WAZUH_MANAGER_REMOTED_CERT_SANS`` for the agent listener pair, ``remoted.pem``
-  ``WAZUH_MANAGER_APID_CERT_SANS`` for the Wazuh manager API pair, ``apid.pem``

The Wazuh manager API list never inherits the agent listener list. A list holds comma-separated entries in the form ``DNS:<NAME>``, ``IP:<ADDRESS>``, or a bare value. A bare value is an address when it has a colon or only digits and dots, and a name otherwise. The resolver refuses zone IDs, prefixes, and wildcards. It always appends ``localhost``, ``127.0.0.1``, and ``::1``.

.. code-block:: ini

   WAZUH_MANAGER_REMOTED_CERT_SANS=DNS:<MANAGER_FQDN>,IP:<MANAGER_IP>

Where:

-  ``<MANAGER_FQDN>`` is the DNS name agents use to reach this node.
-  ``<MANAGER_IP>`` is the IP address agents use to reach this node.

The resolver judges a SAN list on every run, including ``--check``. While an invalid list stays in the environment or in ``local.env``, every start is refused with ``Invalid credentials``, even if the pairs were issued earlier. An invalid list also stops the issuance of both pairs.

When a list is unset, the resolver discovers the names in this order:

#. The node name, then the fully qualified name when it differs

#. Every global address of every interface, including interfaces that are down or virtual. This covers every IPv4 address, secondary ones included, and the IPv6 addresses that aren't deprecated or tentative. Loopback and link-local addresses are left out.

#. The loopback names

When no address is found, the pairs name only the node and loopback, and the resolver warns which variable to set. To leave out an address you don't want in the certificates, such as a container bridge address, set the list yourself.

The SAN lists apply only when a pair is issued. To change the names in a pair that already exists, reissue it. See :ref:`Reissue a server certificate pair <manager_credentials_reissue_pair>`. For agent listener SANs in a cluster, see :ref:`Subject alternative names <wazuh_manager_cluster_subject_alternative_names>`.

.. _manager_credentials_reissue_pair:

Reissue a server certificate pair
---------------------------------

The resolver issues a server pair only during ``--install``, and only when the pair is absent and ``/etc/wazuh-manager/ca/`` holds the CA private key. At every other run, it only checks the pair. It reports a broken pair or half a pair and never repairs it.

The resolver issues the new pair with the current node name and SAN list. If ``ca/`` holds only the CA certificate, stage a new pair from your public key infrastructure (PKI) instead, with ``root:wazuh-manager`` ownership and mode ``0640``.

.. warning::

   These steps delete the current certificate and key of the pair. Copy both files to a safe location first so you can restore them if the new pair is refused.

Run these steps as root:

#. Stop the Wazuh manager so that ``--install`` can open the keystore, which a running Wazuh manager holds.

   .. code-block:: console

      # systemctl stop wazuh-manager

#. Update the SAN list in ``/etc/wazuh-manager/local.env`` if the names changed.

#. Remove both files of the pair, for example the Wazuh manager API pair:

   .. code-block:: console

      # rm /etc/wazuh-manager/certs/apid.pem /etc/wazuh-manager/certs/apid-key.pem

   For the agent listener pair, remove ``remoted.pem`` and ``remoted-key.pem`` instead.

#. Issue the missing pair.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install

#. Start the Wazuh manager.

   .. code-block:: console

      # systemctl start wazuh-manager

#. Check that the credentials pass the start checks.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check

   The output includes ``resolve-credentials: check: no problem found``.

The resolver prints a line such as ``resolve-credentials: /etc/wazuh-manager/certs/apid.pem: issued; DN CN=<NODE_NAME>,...; SANs ...`` for the new pair, where ``<NODE_NAME>`` is the node name the pair carries.

.. _manager_credentials_trust_a_remote_wazuh_indexer:

Trust a remote Wazuh indexer
----------------------------

The Wazuh indexer connector trusts ``certs/indexer-ca.pem``. It presents a client certificate only when ``<certificate>`` and ``<key>`` in the ``<indexer>`` block name one, for a Wazuh indexer that requires client certificates. When the Wazuh indexer runs on the same host, the resolver imports the CA from ``/etc/wazuh-indexer/export/``. If you configure a client pair, stage it yourself, because the Wazuh indexer doesn't publish one. When the Wazuh indexer runs on another host, there is nothing to import, so you stage the files yourself.

A marker file in ``certs/`` decides how the resolver treats the CA, and a client pair configured under the default names ``indexer-connector.pem`` and ``indexer-connector-key.pem``.

+------------------------------------------+-------------------------------------------------------------+
| **State in certs/**                      | **What happens**                                            |
+==========================================+=============================================================+
| Absent                                   | Imported from ``/etc/wazuh-indexer/export/`` when the Wazuh |
|                                          | indexer on this host publishes it, with the marker written  |
|                                          | first. Otherwise ``MISSING``.                               |
+------------------------------------------+-------------------------------------------------------------+
| Present with its marker (imported)       | Imported again when the Wazuh indexer files change. Kept    |
|                                          | when they don't change or when the export is gone.          |
+------------------------------------------+-------------------------------------------------------------+
| Present without a marker (staged by you) | Validated at every start and never replaced                 |
+------------------------------------------+-------------------------------------------------------------+
| Only one file of the pair                | ``INVALID``, half a pair                                    |
+------------------------------------------+-------------------------------------------------------------+

The staged files must meet these requirements:

-  ``indexer-ca.pem`` holds only CA certificates within their validity window.
-  When you configure a client pair, ``indexer-connector.pem`` is issued by the Wazuh indexer CA for this node, either directly or through intermediate CAs that follow the leaf in the file.
-  The client certificate isn't a CA, matches its key, and carries an ``extendedKeyUsage`` with ``clientAuth``.

Run these steps as root on the Wazuh manager node, after installing the package and before the first start:

#. Stage the Wazuh indexer CA certificate.

   .. code-block:: console

      # install -m 0640 -o root -g wazuh-manager <INDEXER_CA_FILE> /etc/wazuh-manager/certs/indexer-ca.pem

   If the Wazuh indexer requires client certificates, stage the client certificate the Wazuh indexer CA issued for this node and stage its private key.

   .. code-block:: console

      # install -m 0640 -o root -g wazuh-manager <CLIENT_CERT_FILE> /etc/wazuh-manager/certs/indexer-connector.pem
      # install -m 0640 -o root -g wazuh-manager <CLIENT_KEY_FILE> /etc/wazuh-manager/certs/indexer-connector-key.pem

   Where:

   -  ``<INDEXER_CA_FILE>`` is the Wazuh indexer CA certificate, for example the Wazuh indexer ``export/ca.pem``.
   -  ``<CLIENT_CERT_FILE>`` and ``<CLIENT_KEY_FILE>`` are this node's certificate and key issued by the Wazuh indexer CA, needed only for a Wazuh indexer that requires client certificates. Issue them with the Wazuh indexer CA and the ``clientAuth`` extended key usage. To issue them, you need the Wazuh indexer CA and its key, ``root-ca.key``. After an installation with the :doc:`installation assistant </user-manual/reference/installation-utilities/installation-assistant>`, the key is in the ``wazuh-ca`` directory beside the installation assistant. After a step-by-step installation, it is in ``/etc/wazuh-indexer/ca`` on the first Wazuh indexer node.

#. Set ``WAZUH_INDEXER_MANAGER_PASSWORD`` in ``/etc/wazuh-manager/local.env``. See :ref:`Provide values with local.env <manager_credentials_local_env>`.

#. In ``/etc/wazuh-manager/wazuh-manager.conf``, change the ``<indexer><hosts><host>`` value from ``https://127.0.0.1:9200`` to ``https://<INDEXER_ADDRESS>:9200``. If you staged a client pair, also add ``<certificate>/etc/wazuh-manager/certs/indexer-connector.pem</certificate>`` and ``<key>/etc/wazuh-manager/certs/indexer-connector-key.pem</key>`` to the ``<ssl>`` block of ``<indexer>``. Without these options, the Wazuh manager doesn't present the pair.

   Where ``<INDEXER_ADDRESS>`` is the IP address or DNS name of the Wazuh indexer node. For the other connector options, see :doc:`Wazuh indexer connector </user-manual/manager/wazuh-indexer-connector>`.

#. Check the credentials.

   .. code-block:: console

      # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check

   The output includes ``resolve-credentials: check: no problem found``. A ``(<N> warnings)`` suffix means that the check found only warnings, which refuse nothing. A warning reports Wazuh indexer material that the clock refuses, or a malformed line in ``export/credentials.env`` before ``rbac.db`` is seeded. In the suffix, ``<N>`` is the number of warnings.

#. Start the Wazuh manager with ``systemctl start wazuh-manager``, and confirm the connection: ``/var/wazuh-manager/logs/wazuh-manager.log`` shows ``The indexer is reachable; inventory documents can be delivered.``

When the Wazuh indexer on the same host publishes its CA but no client pair, as after a deployment with the installation assistant, the resolver imports the CA and the Wazuh manager starts. A client pair is required only if you configure one. If you do, stage it as in step 1, then start the Wazuh manager.

When a client pair is configured, every run of ``--install``, ``--upgrade``, and ``--prestart`` names it, for example ``resolve-credentials: /etc/wazuh-manager/certs/indexer-connector.pem: DN CN=wazuh-manager,OU=Wazuh,O=Wazuh; SANs none``.

Cluster nodes
-------------

Every node resolves its own credentials. :doc:`The cluster doesn't synchronize </user-manual/wazuh-server-cluster/data-synchronization>` ``ca/``, ``export/``, ``local.env``, or ``certs/``.

-  Stage the same CA on every node before installing, so that agents trust whichever node they reach. A node that mints its own CA trusts only itself. See :ref:`Shared root CA <certificates_deployment_shared_root_ca>` for the procedure.
-  Each node presents its own agent listener pair, which must name the addresses agents use to reach that node.
-  Only a node configured as master seeds ``rbac.db``. A fresh install configures every node as master, so a worker also seeds ``rbac.db`` and publishes ``export/credentials.env`` at install. Once the node is a worker, those files authenticate nothing. Read the passwords on the master.
-  The cluster doesn't replicate ``rbac.db``. To make a promoted worker come up with the passwords you know, set the same ``WAZUH_MANAGER_API_PASSWORD`` and ``WAZUH_MANAGER_WUI_PASSWORD`` in every node's ``local.env`` before installing it.

.. _manager_credentials_start_refusals_and_troubleshooting:

Start refusals and troubleshooting
----------------------------------

When the credentials aren't ready, ``wazuh-manager-control`` refuses to start the Wazuh manager and names the cause, so you can fix it before any daemon runs.

On ``start``, ``restart``, and ``reload``, ``wazuh-manager-control`` checks in this order and refuses on the first failure:

#. The configuration file itself. A failure prints ``wazuh-manager.conf: Configuration error. Exiting``.

#. The credentials, with ``--check``.

#. The files the configuration names and each daemon's own test.

When the credential check fails, ``wazuh-manager-control`` relays the resolver lines to standard error and to ``/var/wazuh-manager/logs/wazuh-manager.log``, starts nothing, and exits ``1``. Under systemd, the same lines reach the journal. Use ``journalctl -u wazuh-manager`` to read them.

+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+
| **Cause**                       | **Message**                               | ``-j`` **output**                                          | **Log line**                                                   |
+=================================+===========================================+============================================================+================================================================+
| ``--check`` reports ``UNSAFE``  | ``Unsafe credentials. Exiting``           | ``{"error":22,"message":"Unsafe credentials."}``           | ``wazuh-manager-control: ERROR: unsafe credentials``           |
+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+
| ``--check`` reports ``INVALID`` | ``Invalid credentials. Exiting``          | ``{"error":22,"message":"Invalid credentials."}``          | ``wazuh-manager-control: ERROR: invalid credentials``          |
+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+
| ``--check`` reports ``MISSING`` | ``Unresolved credentials. Exiting``       | ``{"error":21,"message":"Unresolved credentials."}``       | ``wazuh-manager-control: ERROR: unresolved credentials``       |
+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+
| The check itself can't run      | ``Cannot check the credentials. Exiting`` | ``{"error":22,"message":"Cannot check the credentials."}`` | ``wazuh-manager-control: ERROR: cannot check the credentials`` |
+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+
| ``--prestart`` fails            | ``Unresolved credentials. Exiting``       | ``{"error":21,"message":"Unresolved credentials."}``       | ``wazuh-manager-control: ERROR: unresolved credentials``       |
+---------------------------------+-------------------------------------------+------------------------------------------------------------+----------------------------------------------------------------+

When ``--check`` reports more than one kind, the first of ``UNSAFE``, ``INVALID``, and ``MISSING`` names the refusal. The check can't run when the caller isn't root or the resolver has an internal error.

A ``WARNING`` refuses nothing. The ``wazuh-manager-control`` script also writes it to ``wazuh-manager.log`` as ``wazuh-manager-control: WARNING: <PATH>: ...``, where ``<PATH>`` is the file the warning names.

To see the full list of problems, run the check yourself:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --check

When the check finds no problem, the output includes ``resolve-credentials: check: no problem found``.

The ``wazuh-manager-control restart`` command runs the checks before it stops anything, so a refused restart leaves the running daemons as they are. ``systemctl restart wazuh-manager`` stops the Wazuh manager before any check, so a refusal leaves it down. Run the check before you restart with systemd:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-control check

When every check passes, the command prints ``Configuration and credentials checks passed.``

When the installation output reports that credential resolution is incomplete, fix every reported entry, then follow the next step the output names:

+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------------------------------------------------------------------+
| **What the output reports**                                 | **What to do**                                                                               | **How to confirm**                                                  |
+=============================================================+==============================================================================================+=====================================================================+
| The CA, the agents' CA bundle, or a server pair is missing, | Run                                                                                          | ``/var/wazuh-manager/bin/wazuh-manager-control check``              |
| or an entry is ``INVALID`` or ``UNSAFE``.                   | ``/var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install -H /var/wazuh-manager`` | prints ``Configuration and credentials checks passed.``             |
|                                                             | as root.                                                                                     |                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------------------------------------------------------------------+
| A server pair is missing with the reason                    | Stage this node's pairs in ``/etc/wazuh-manager/certs``,                                     | ``/var/wazuh-manager/bin/wazuh-manager-control check``              |
| ``no CA key to issue it``.                                  | then start the Wazuh manager. The node doesn't need the CA                                   | prints ``Configuration and credentials checks passed.``             |
|                                                             | private key.                                                                                 |                                                                     |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------------------------------------------------------------------+
| Only the Wazuh indexer password, the Wazuh indexer CA, or a | Supply them, then start the Wazuh manager. The start                                         | ``/var/wazuh-manager/logs/wazuh-manager.log`` shows                 |
| configured client pair is missing.                          | completes them.                                                                              | ``The indexer is reachable; inventory documents can be delivered.`` |
+-------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------------------------------------------------------------------+

.. _manager_credentials_back_up_credentials:

Back up credentials
-------------------

Back up the credentials of every node with that node, because the cluster doesn't restore them. The start checks the pairs and the agents' CA bundle against the CA in ``ca/``, so restore ``certs/`` and ``ca/`` together.

+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| **Path**                                                  | **Contents**                                                                      | **Nodes**                  |
+===========================================================+===================================================================================+============================+
| ``/etc/wazuh-manager/certs/``                             | Server pairs, the agents' CA bundle, the Wazuh indexer                            | Every node                 |
|                                                           | trust, and the import markers                                                     |                            |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| ``/etc/wazuh-manager/ca/``                                | The CA, including ``root-ca.key`` when the node issues pairs                      | Every node                 |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| ``/etc/wazuh-manager/export/``                            | Published files, including the Wazuh manager API passwords                        | Every node                 |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| ``/etc/wazuh-manager/local.env``                          | The values you supplied                                                           | Every node, when present   |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| ``/var/wazuh-manager/queue/keystore/``                    | The Wazuh indexer credentials                                                     | Every node                 |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+
| ``/var/wazuh-manager/api/configuration/security/rbac.db`` | :doc:`Wazuh manager API users, roles, and policies </user-manual/api/rbac/index>` | Master node or single node |
+-----------------------------------------------------------+-----------------------------------------------------------------------------------+----------------------------+

The backup holds the CA private key and the Wazuh indexer credentials. Restrict access to it, for example with ``chmod -R go-rwx`` on the backup directory. After a restore, return ``local.env`` to ``root:root`` ``0600`` and run ``--check`` before you start the Wazuh manager.

To back up the whole Wazuh manager, including its configuration and agent registrations, stop it and archive its state. Besides the credentials above, the archive holds ``client.keys`` and the agent registry in ``queue/db/global.db``. Run these commands as root:

.. code-block:: console

   # systemctl stop wazuh-manager
   # tar -cpzf wazuh-manager-backup.tar.gz -C / etc/wazuh-manager var/wazuh-manager/api/configuration var/wazuh-manager/queue/db var/wazuh-manager/queue/tasks var/wazuh-manager/queue/keystore var/wazuh-manager/queue/authd var/wazuh-manager/data
   # systemctl start wazuh-manager

To restore the archive on the same Wazuh manager version, stop the Wazuh manager, extract the archive, and check the configuration and credentials before you start it:

.. code-block:: console

   # systemctl stop wazuh-manager
   # tar -xpzf wazuh-manager-backup.tar.gz -C /
   # /var/wazuh-manager/bin/wazuh-manager-control check
   # systemctl start wazuh-manager

.. _manager_credentials_container_images:

Container images
----------------

An image built by installing the package carries what the installation resolved: a seeded ``rbac.db``, a minted CA with its private key, and issued pairs. Every container started from that image shares them. Clear them at the end of the image build, then resolve each container's own credentials before its first start.

Add this line at the end of the Dockerfile:

.. code-block:: docker

   RUN /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --clear

Run this command in the container entrypoint, before the first start. In a restarted container that already resolved its credentials, it changes nothing.

.. code-block:: bash

   /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --install

The ``--clear`` mode refuses while any Wazuh manager daemon runs. It removes the following:

-  The two server pairs and ``certs/root-ca.pem``
-  The Wazuh indexer files that carry an import marker, and their markers
-  The CA in ``ca/``, only when its mint marker is there
-  The contents of ``export/``
-  ``rbac.db``
-  The keystore contents

It keeps a CA you staged, Wazuh indexer files you staged, and ``local.env``. It prints a ``kept`` line for each one. A successful run ends with ``resolve-credentials: cleared; the next --install resolves from nothing``.

.. warning::

   The ``rbac.db`` database holds every Wazuh manager API user, role, policy, and rule, not only the two default users. ``--clear`` removes nothing when any entry is unsafe. A removal that fails makes the run exit ``1`` without the ``cleared`` line, so check the exit status in the Dockerfile.
