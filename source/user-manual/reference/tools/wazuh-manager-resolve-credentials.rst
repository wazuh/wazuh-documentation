.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The wazuh-manager-resolve-credentials tool sets up and checks the passwords, certificate authority and certificates of the Wazuh manager. Learn more about it in this section of the documentation.

.. _wazuh_manager_resolve_credentials:

wazuh-manager-resolve-credentials
=================================

The ``wazuh-manager-resolve-credentials`` tool, the credential resolver, sets up and validates the passwords and certificates that the Wazuh manager owns or uses. The installer runs it at installation and upgrade, and :doc:`wazuh-manager-control </user-manual/reference/tools/wazuh-manager-control>` runs it on every start, restart, reload, and check. For the tasks that use it, see :doc:`Wazuh manager credentials and PKI </user-manual/manager/credentials>`.

Synopsis
--------

The resolver executable is ``/var/wazuh-manager/bin/wazuh-manager-resolve-credentials``. It runs as root and requires exactly one mode:

.. code-block:: none

   /var/wazuh-manager/bin/wazuh-manager-resolve-credentials {--install|--upgrade|--prestart|--check|--clear} [-q] [-H <INSTALL_DIR>]

Where:

-  ``-q`` prints only problems.
-  ``-H <INSTALL_DIR>`` names a non-default installation directory, as an absolute path. A relative path exits with code 2. The configuration directory is always ``/etc/wazuh-manager``.
-  ``-h`` or ``--help`` prints the usage information and exits.

Modes
-----

The resolver runs in one of five modes to check or configure credentials at the appropriate stage of installation, upgrade, or startup.

+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+
| **Mode**       | **When it runs**                                                                  | **What it does**                                                | **Exit codes**                                               |
+================+===================================================================================+=================================================================+==============================================================+
| ``--install``  | Package installation (DEB ``postinst``, RPM ``%post``) and                        | Seeds the Wazuh manager API passwords, stores the Wazuh         | ``0`` whatever it reports, ``2`` for the errors listed below |
|                | ``install.sh`` on a fresh install                                                 | indexer password, mints a CA when none exists, issues the       |                                                              |
|                |                                                                                   | two server pairs, and imports the Wazuh indexer trust. On       |                                                              |
|                |                                                                                   | material already in place, it only validates.                   |                                                              |
+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+
| ``--upgrade``  | Package upgrade and ``install.sh`` on an update                                   | Completes the passwords, keystore, and Wazuh indexer trust,     | ``0`` whatever it reports, ``2`` for the errors listed below |
|                |                                                                                   | and publishes the CA in ``export/ca.pem`` when that copy is     |                                                              |
|                |                                                                                   | absent or differs. Never mints a CA or issues a server pair.    |                                                              |
+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+
| ``--prestart`` | :doc:`wazuh-manager-control </user-manual/reference/tools/wazuh-manager-control>` | Runs every ``--check`` test, completes what ``--upgrade``       | ``0`` or ``1``                                               |
|                | on ``start``, ``restart``, and ``reload``, after the stop                         | completes, then runs the ``--check`` tests again. Refuses       |                                                              |
|                | and before the daemons start. Skipped while                                       | the start when anything is missing, invalid, or unsafe.         |                                                              |
|                | ``wazuh-manager-modulesd`` runs.                                                  |                                                                 |                                                              |
+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+
| ``--check``    | ``wazuh-manager-control`` on ``start``, ``restart``,                              | Read-only check. Writes nothing and takes no lock, so it is     | ``0`` or ``1``                                               |
|                | ``reload``, and ``check``, before anything is stopped                             | safe while the Wazuh manager runs.                              |                                                              |
+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+
| ``--clear``    | You, when building a container image                                              | Removes what the resolver made. See                             | ``0`` or ``1``                                               |
|                |                                                                                   | :ref:`Container images <manager_credentials_container_images>`. |                                                              |
+----------------+-----------------------------------------------------------------------------------+-----------------------------------------------------------------+--------------------------------------------------------------+

Exit code 2 indicates a usage error, a non-root caller, a lock held by another resolver process for 60 seconds, or an internal error. Running the resolver without specifying a mode prints the usage information and exits with code 2.

The installer does not fail the package transaction when the resolver reports an error. Instead, the package output displays :ref:`Credential resolution is incomplete <manager_credentials_start_refusals_and_troubleshooting>`, followed by the recommended next step. The Wazuh manager checks the resolver's result before startup and does not start if credential resolution remains incomplete.

Output
------

Progress messages are written to standard output and use the ``resolve-credentials:`` prefix. Each error is written as a separate line to standard error in the format ``<KIND> <SUBJECT>: <REASON>``, where ``<SUBJECT>`` is a file path or key name. The output never includes secret values.

+-------------+--------------------------------------------------------------+-------------------------------------------------------------------------------------------+
| **Kind**    | **Meaning**                                                  | **Example**                                                                               |
+=============+==============================================================+===========================================================================================+
| ``MISSING`` | Something the start needs is absent.                         | ``MISSING WAZUH_INDEXER_MANAGER_PASSWORD: set it in /etc/wazuh-manager/local.env ...``    |
+-------------+--------------------------------------------------------------+-------------------------------------------------------------------------------------------+
| ``INVALID`` | Something in place is wrong.                                 | ``INVALID /etc/wazuh-manager/certs/remoted.pem: expired``                                 |
+-------------+--------------------------------------------------------------+-------------------------------------------------------------------------------------------+
| ``UNSAFE``  | An entry root can't trust: wrong owner or mode, a link, or a | ``UNSAFE /etc/wazuh-manager/local.env: group-writable``                                   |
|             | directory where a file belongs.                              |                                                                                           |
+-------------+--------------------------------------------------------------+-------------------------------------------------------------------------------------------+
| ``WARNING`` | Wazuh indexer material that only the clock refuses (expired  | ``resolve-credentials: WARNING: /etc/wazuh-manager/certs/indexer-ca.pem: expired on ...`` |
|             | or not valid yet). It doesn't refuse the start, but the      |                                                                                           |
|             | Wazuh indexer connection fails until you renew the material  |                                                                                           |
|             | or fix the clock.                                            |                                                                                           |
+-------------+--------------------------------------------------------------+-------------------------------------------------------------------------------------------+

The ``--check`` mode reports ``MISSING`` only for what ``--prestart`` can't complete either. These entries are the CA, the agents' CA bundle, the server pairs, and Wazuh indexer files with nothing to import. It never reports the Wazuh indexer password as missing, because only ``--prestart`` reads the keystore.

Directory layout
----------------

The following table lists the required owner and permissions for each entry. Every other entry under ``/etc/wazuh-manager`` that the resolver reads must be owned by root, must not be group- or world-writable, and must have exactly one hard link. Secrets, such as ``local.env``, private keys, and published password files, must not have any group or other permission bits set. Where the table specifies an exact mode, the permissions must match it precisely. The resolver rejects any entry that violates these requirements as ``UNSAFE`` and does not modify it.

+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| **Path**                                         | **Owner:group**        | **Mode**                                                  | **Contents**                                                         |
+==================================================+========================+===========================================================+======================================================================+
| ``/etc/wazuh-manager/``                          | ``root:wazuh-manager`` | ``0770`` (any mode that keeps the group ``rwx`` and isn't | The configuration directory                                          |
|                                                  |                        | world-writable)                                           |                                                                      |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``/etc/wazuh-manager/local.env``                 | ``root:root``          | ``0600`` or ``0400``                                      | Values you supply                                                    |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``/etc/wazuh-manager/ca/``                       | ``root:root``          | ``0700`` exactly                                          | The Wazuh manager CA                                                 |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``ca/root-ca.pem``                               | ``root:root``          | ``0644``                                                  | The CA certificate                                                   |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``ca/root-ca.key``                               | ``root:root``          | ``0400``                                                  | The CA private key. Absent when you stage the certificate            |
|                                                  |                        |                                                           | alone.                                                               |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``ca/.wazuh-manager-bootstrap-ca``               | ``root:root``          | ``0600``                                                  | Marker: this host minted the CA                                      |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``/etc/wazuh-manager/export/``                   | ``root:root``          | ``0700`` exactly                                          | What the Wazuh manager publishes for the                             |
|                                                  |                        |                                                           | :doc:`Wazuh dashboard </getting-started/components/wazuh-dashboard>` |
|                                                  |                        |                                                           | on the same host                                                     |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``export/credentials.env``                       | ``root:root``          | ``0600`` exactly                                          | The two Wazuh manager API passwords                                  |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``export/ca.pem``                                | ``root:root``          | ``0644``                                                  | Copy of ``ca/root-ca.pem``, used by clients to verify the            |
|                                                  |                        |                                                           | Wazuh manager API                                                    |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``/etc/wazuh-manager/certs/``                    | ``root:wazuh-manager`` | ``0750`` exactly                                          | TLS material the daemons read                                        |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/root-ca.pem``                            | ``root:wazuh-manager`` | ``0640`` exactly                                          | The agents' CA bundle. Written only when absent.                     |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/remoted.pem``, ``certs/remoted-key.pem`` | ``root:wazuh-manager`` | ``0640`` exactly                                          | Agent listener pair, also used by agent enrollment                   |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/apid.pem``, ``certs/apid-key.pem``       | ``root:wazuh-manager`` | ``0640`` exactly                                          | Wazuh manager API pair                                               |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/indexer-ca.pem``                         | ``root:wazuh-manager`` | ``0640`` exactly                                          | The CA the Wazuh indexer connector trusts                            |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/indexer-connector.pem``,                 | ``root:wazuh-manager`` | ``0640`` exactly                                          | Client pair the Wazuh manager presents to the Wazuh indexer,         |
| ``certs/indexer-connector-key.pem``              |                        |                                                           | only when ``<certificate>`` and ``<key>`` in the                     |
|                                                  |                        |                                                           | ``<indexer>`` block name these files                                 |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+
| ``certs/.indexer-ca.imported``,                  | ``root:wazuh-manager`` | ``0640``                                                  | Markers: these files were imported, not staged                       |
| ``certs/.indexer-connector.imported``            |                        |                                                           |                                                                      |
+--------------------------------------------------+------------------------+-----------------------------------------------------------+----------------------------------------------------------------------+

The wazuh-manager service account accesses files in certs/ through its group membership. It cannot read files in ca/, export/, or local.env.

The ``/etc/wazuh-manager`` directory must retain group read, write, and execute permissions. For example, the resolver rejects mode ``0750`` with the following error: ``UNSAFE /etc/wazuh-manager: mode is 0750, missing 0020``.

.. _resolve_credentials_local_env_format:

local.env format
----------------

The resolver reads ``local.env`` with a strict grammar, so one malformed line rejects the whole file.

The file holds ``NAME=value`` lines and follows these rules:

-  The resolver trims whitespace at the start and end of each line.
-  It skips blank lines and lines whose first non-blank character is ``#``. A ``#`` after a value is part of the value.
-  It removes one pair of matching single or double quotes around the value.
-  It doesn't expand or unescape anything.
-  It doesn't allow whitespace before the ``=``. A line such as ``NAME = value`` or ``export NAME=value`` makes the resolver reject the whole file with ``INVALID /etc/wazuh-manager/local.env:<LINE>: not a NAME=value line``, where ``<LINE>`` is the line number. Whitespace after the ``=`` becomes part of the value, so a password written as ``NAME= value`` is reported as ``INVALID``.
-  It also rejects the whole file for an unbalanced quote, a name given twice, or a line that isn't UTF-8.

When the resolver rejects ``local.env`` as unsafe or malformed, it generates and seeds nothing in that run.
