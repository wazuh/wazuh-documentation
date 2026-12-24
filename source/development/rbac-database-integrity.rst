.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: How the Wazuh manager RBAC database is created, checked, and upgraded, and how to manage it with rbac_control.

RBAC database integrity
=======================

The Wazuh manager API stores its role-based access control (RBAC) resources in ``/var/wazuh-manager/api/configuration/security/rbac.db``, a SQLite database. The integrity check keeps that database current across upgrades:

-  An upgrade that changes the RBAC database structure or the default resources migrates the existing database.
-  A missing database is created with the default resources.

The check is ``check_database_integrity()`` in ``<WAZUH_REPO>/framework/wazuh/rbac/orm.py``. It runs in three places:

-  When ``wazuh-manager-apid`` starts, on the master node.
-  On a factory reset.
-  From ``rbac_control seed``.

Who creates the database
------------------------

The credential resolver creates ``rbac.db``. The package maintainer scripts and ``install.sh`` run ``wazuh-manager-resolve-credentials``, which seeds the database through ``rbac_control seed``. It publishes the passwords of the default users to ``/etc/wazuh-manager/export/credentials.env``.

``wazuh-manager-apid`` refuses to start when ``rbac.db`` is missing or empty, with error ``2012``, Error while attempting to check RBAC database integrity. The details name the fix: start the manager with ``wazuh-manager-control start``, or run the resolver before the start:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-resolve-credentials --prestart

An integrity check that fails raises the same error ``2012``.

How the check works
-------------------

The database version is the SQLite ``pragma user_version``. The expected version is ``CURRENT_ORM_VERSION`` in ``orm.py``, which is ``1``.

When ``rbac.db`` exists:

#. The check sets its owner to ``wazuh-manager`` and its mode to ``640``.
#. It creates any table added since the database was created. Existing tables and data stay as they are.
#. It compares the stored version with ``CURRENT_ORM_VERSION``. A lower stored version starts the upgrade.

When ``rbac.db`` is absent, the check creates it, inserts the default resources, and sets the version.

How the upgrade works
---------------------

#. The check removes any leftover ``rbac.db.tmp``.
#. It creates ``rbac.db.tmp`` with the default resources of the installed version.
#. It migrates three ID ranges from the old database:

   #. Users ``1`` and ``2``, the reserved ``wazuh`` and ``wazuh-internal-client`` users. Only their password hashes carry over.
   #. IDs ``89`` to ``99``, the reserved range.
   #. IDs ``100`` and above: every user-created resource.

#. For each user-created resource that collides with a new default resource:

   #. A user or role with a default name is renamed with ``_user`` appended.
   #. A rule or policy with the body of a default one is not inserted. Its relationships move to the default rule or policy.

#. It migrates the relationships between resources. A relationship to a resource that no longer exists is removed, with a warning.
#. It sets the new version and moves ``rbac.db.tmp`` over ``rbac.db``, owned by ``wazuh-manager`` with mode ``640``.

Passwords carry over as hashes, so an upgrade changes no credential. When the migration fails, the check logs the error, removes ``rbac.db.tmp``, and leaves the previous ``rbac.db`` in place.

Log messages
------------

The check writes to ``/var/wazuh-manager/logs/api.log``. An upgrade from version ``0`` logs this sequence:

.. code-block:: none
   :class: output

   INFO: Checking RBAC database integrity...
   INFO: /var/wazuh-manager/api/configuration/security/rbac.db file was detected
   INFO: RBAC database migration required. Current version is 0 but it should be 1. Upgrading RBAC database to version 1
   WARNING: User 100 (example) is part of the new default users. Renaming it to 'example_user'
   INFO: /var/wazuh-manager/api/configuration/security/rbac.db database upgraded successfully
   INFO: RBAC database integrity check finished successfully

The ``WARNING`` line appears only when a user-created user collides with a default one. A fresh database logs resolve-credentials: seeded ``/var/wazuh-manager/api/configuration/security/rbac.db``; the passwords are in ``/etc/wazuh-manager/export/credentials.env`` in the wazuh-manager journal. A failure logs Error during the database migration. Restoring the previous database file, followed by the error details.

Manage the database with rbac_control
-------------------------------------

``/var/wazuh-manager/bin/rbac_control`` manages the database. Run it on the master node.

+---------------------+----------------------------------------------------------------+
| Subcommand          | Effect                                                         |
+=====================+================================================================+
| ``seed``            | Creates ``rbac.db`` with the default resources. With           |
|                     | ``--passwords-file``, reads a JSON object that maps default    |
|                     | usernames to passwords, from a file or from standard input     |
|                     | (``-``). Leaves an existing, non-empty database untouched.     |
+---------------------+----------------------------------------------------------------+
| ``change-password`` | Changes the password of the default users. ``-u`` selects one  |
|                     | user. ``-p`` reads the password from a file or standard input  |
|                     | and needs ``-u``. ``--passwords-file`` changes several at      |
|                     | once.                                                          |
+---------------------+----------------------------------------------------------------+
| ``factory-reset``   | Wipes the RBAC configuration and restores the default          |
|                     | resources. Asks you to type ``RESET``, unless you pass ``-f``. |
|                     | Each default user gets a new random password. The new          |
|                     | passwords take effect after                                    |
|                     | ``systemctl restart wazuh-manager``.                           |
+---------------------+----------------------------------------------------------------+

After a factory reset, set a known password for the ``wazuh`` user:

.. code-block:: console

   # /var/wazuh-manager/bin/rbac_control factory-reset
   # /var/wazuh-manager/bin/rbac_control change-password -u wazuh
   # systemctl restart wazuh-manager

The factory reset also revokes every issued token. The default users ``wazuh`` (ID ``1``) and ``wazuh-internal-client`` (ID ``2``) both hold the ``administrator`` role. The Wazuh dashboard connects to the Wazuh manager API as ``wazuh-internal-client``.
